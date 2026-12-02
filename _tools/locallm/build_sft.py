#!/usr/bin/env python3
"""从已验收的研究记述构建本地模型 SFT 数据（writing / translation）。

数据来源（只读）：
  - `_data/taxon_literature/`：已验收的三语段落，含 `src` 指向 `.sources`；
  - `.sources/index.json`：来源元数据 + 文库 chunk 路径；
  - `_tmp/review/*/draft.json`：最近 N 轮日报草稿涉及的页面，作为留出集。

每个样本的输入侧会从来源全文里定位「锚点最密集」的窗口（约 2600 字符），
`meta.grounding` 记录参考段落的锚点有多少能在窗口里找到——这个数低于 0.5 的
样本，输入其实并不含答案，训练时会教模型编造，构建完先看报告再决定是否过滤。

用法：
    python _tools/locallm/build_sft.py --limit 20 --out _tmp/locallm/smoke
    python _tools/locallm/build_sft.py --out _tmp/locallm/data --holdout-runs 5
    python _tools/locallm/build_sft.py --tasks writing --format sharegpt
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402


def holdout_keys(runs: int) -> set[str]:
    if runs <= 0:
        return set()
    keys: set[str] = set()
    used = 0
    # 从最近的评估轮次往回取；单轮超过 60 页的是整本书批量稿（如
    # 2026-11-26-baiyixue 的 378 页），不能整轮当留出集，否则训练集被挖空。
    for p in sorted(C.ROOT.glob("_tmp/review/*/draft.json"), reverse=True):
        if used >= runs:
            break
        try:
            data = C.load_json(p)
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict) or len(data) > 60:
            continue
        keys |= set(data)
        used += 1
    return keys


def sample(messages: list[dict], meta: dict, fmt: str) -> dict:
    if fmt == "sharegpt":
        system = messages[0]["content"] if messages[0]["role"] == "system" else ""
        convs = [{"from": "human", "value": m["content"]}
                 for m in messages[1:-1]]
        convs.append({"from": "gpt", "value": messages[-1]["content"]})
        return {"conversations": convs, "system": system, "meta": meta}
    return {"messages": messages, "meta": meta}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="_tmp/locallm/data")
    ap.add_argument("--tasks", default="writing,translation")
    ap.add_argument("--holdout-runs", type=int, default=5,
                    help="最近 N 轮 _tmp/review 涉及的页面留作评测；0 = 全部进训练")
    ap.add_argument("--limit", type=int, default=0, help="只处理前 N 页（冒烟用）")
    ap.add_argument("--width", type=int, default=2600, help="单窗口字符数")
    ap.add_argument("--min-grounding", type=float, default=0.0,
                    help="锚点覆盖率低于该值的样本丢弃（0 = 全留；0.5 剔除定位失败的）")
    ap.add_argument("--max-total", type=int, default=6500, help="单样本原文总字符上限")
    ap.add_argument("--format", choices=["messages", "sharegpt"], default="messages")
    ap.add_argument("--style-example", default="", help="可选：固定风格示例的文本文件")
    args = ap.parse_args()

    tasks = {t.strip() for t in args.tasks.split(",") if t.strip()}
    out_dir = C.ROOT / args.out
    out_dir.mkdir(parents=True, exist_ok=True)

    sources = C.load_sources()
    tax = C.load_taxa()
    cache: dict = {}
    holdout = holdout_keys(args.holdout_runs)

    style = ""
    if args.style_example:
        style = Path(args.style_example).read_text(encoding="utf-8").strip()

    pages = C.load_pages()
    if args.limit:
        pages = pages[: args.limit]

    fh = {}
    for split in ("train", "val"):
        for task in ("writing", "translation"):
            if task in tasks:
                fh[(split, task)] = (out_dir / f"{split}_{task}.jsonl").open(
                    "w", encoding="utf-8")

    stats = {("train", "writing"): Counter(), ("train", "translation"): Counter(),
             ("val", "writing"): Counter(), ("val", "translation"): Counter()}
    grounding_buckets = Counter()
    kinds = Counter()
    written = Counter()
    chars = Counter()
    skipped_no_text = 0
    skipped_low_grounding = 0

    sys.stderr.write(f"页面 {len(pages)}，留出页面 {len(holdout)}，来源 {len(sources)}\n")
    for i, (key, page) in enumerate(pages, 1):
        split = "val" if key in holdout else "train"
        for sec in page.get("sections") or []:
            heading = sec.get("heading") or ""
            for para in sec.get("paragraphs") or []:
                text = (para.get("text") or "").strip()
                src_ids = para.get("src") or []
                if not text or not src_ids:
                    skipped_no_text += 1
                    continue
                msgs, wins = C.build_write_messages(
                    key, tax, heading, text, src_ids, sources, cache,
                    width=args.width, max_total=args.max_total)
                hit, total = C.grounding(text, wins)
                rate = (hit / total) if total else 0.0
                if total:
                    grounding_buckets[round(rate, 1)] += 1
                low_grounding = bool(total) and rate < args.min_grounding
                kinds.update(w["kind"] for w in wins)
                meta = {
                    "page": key, "heading": heading, "src": src_ids,
                    "grounding": [hit, total],
                    "windows": [{"src": w["src"], "kind": w["kind"], "score": w["score"],
                                 "chars": len(w["text"])} for w in wins],
                }
                if "writing" in tasks and not low_grounding:
                    rec = sample(msgs + [{"role": "assistant", "content": text}], meta, args.format)
                    fh[(split, "writing")].write(json.dumps(rec, ensure_ascii=False) + "\n")
                    written[(split, "writing")] += 1
                    chars[(split, "writing")] += sum(len(m["content"]) for m in msgs)
                elif "writing" in tasks:
                    skipped_low_grounding += 1
                if "translation" in tasks:
                    tmsgs = C.build_translate_messages(text)
                    out = json.dumps({"en": para.get("text_en", ""),
                                      "es": para.get("text_es", "")}, ensure_ascii=False)
                    rec = sample(tmsgs + [{"role": "assistant", "content": out}],
                                 {"page": key, "heading": heading}, args.format)
                    fh[(split, "translation")].write(json.dumps(rec, ensure_ascii=False) + "\n")
                    written[(split, "translation")] += 1
                    chars[(split, "translation")] += sum(len(m["content"]) for m in tmsgs)
        if i % 50 == 0:
            sys.stderr.write(f"  {i}/{len(pages)} 页，样本 {dict(written)}\n")

    for f in fh.values():
        f.close()

    total_w = written[("train", "writing")] + written[("val", "writing")]
    manifest = {
        "pages": len(pages),
        "holdout_pages": sorted(holdout),
        "tasks": sorted(tasks),
        "format": args.format,
        "counts": {f"{s}_{t}": n for (s, t), n in written.items() if n},
        "avg_prompt_chars": {
            f"{s}_{t}": round(chars[(s, t)] / n, 1)
            for (s, t), n in written.items() if n},
        "grounding_hist": dict(sorted(grounding_buckets.items())),
        "window_kinds": dict(kinds),
        "skipped": skipped_no_text,
    }
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")

    low = sum(v for k, v in grounding_buckets.items() if k < 0.5)
    print(f"写入 {out_dir}")
    for k, v in sorted(written.items()):
        print(f"  {k[0]:5s} {k[1]:11s} {v:5d} 条")
    print(f"  参考段落 {total_w}，锚点覆盖率 <0.5 的 {low} 条"
          f"（{low / max(1, total_w):.0%}），见 manifest.json")
    print(f"  窗口来源 {dict(kinds)}；无可用原文跳过 {skipped_no_text}"
          f"；覆盖率不足丢弃 {skipped_low_grounding}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
