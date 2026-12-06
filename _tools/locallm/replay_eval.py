#!/usr/bin/env python3
"""回放一轮历史日报草稿，评测本地模型的写作质量。

两种模式：
  --dry-run                       不调模型，只看输入侧：窗口锚点覆盖率、提示长度；
  --endpoint http://host:8000/v1  调 OpenAI 兼容端点，逐段生成并打分。

评测口径（重要）：
  - 检索是「oracle」的：用参考段落里的拉丁名/数字去原文里定位窗口，只评写作，
    不评检索。真实流水线的检索应改用类群名+小节标题，指标会低于这里。
  - 指标为自动代理：数字/学名召回（漏事实）、不支持的数字/学名（编造）、
    3-gram F1、长度比、是否以「根据/据」开头、是否出现导语词。
  - 生成的草稿只含中文；`check_taxon_literature.py` 的「缺 en/es」错误单独剔除，
    不当作写作错误。

用法：
    python _tools/locallm/replay_eval.py --dry-run
    python _tools/locallm/replay_eval.py --review _tmp/review/2026-11-30 \
        --endpoint http://127.0.0.1:8000/v1 --model qwen3.5-9b --limit 10
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

CHECKER = C.ROOT / "_tools" / "check_taxon_literature.py"
FORBIDDEN = ("本文", "本页", "值得注意", "不难看出", "换句话说")


def nums(text: str) -> set[str]:
    return {m for m in re.findall(r"\d+(?:\.\d+)?", text) if len(m) >= 2}


def latin(text: str) -> set[str]:
    return {m for m in re.findall(r"[A-Z][a-z]{2,}(?:\s+[a-z]{2,})?", text)
            if m.split()[0] not in C.LATIN_STOP}


def ngrams(text: str, n: int = 3) -> set[str]:
    t = re.sub(r"\s+", "", text)
    return {t[i:i + n] for i in range(max(0, len(t) - n + 1))}


def f1(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return 2 * len(a & b) / (len(a) + len(b))


def chat(base_url: str, model: str, messages: list[dict],
         temperature: float, max_tokens: int,
         reasoning_effort: str = "") -> str:
    payload = {
        "model": model, "messages": messages,
        "temperature": temperature, "max_tokens": max_tokens,
    }
    if reasoning_effort:
        payload["reasoning_effort"] = reasoning_effort  # Ollama: "none" 关思考
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        base_url.rstrip("/") + "/chat/completions", data=body,
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return (data["choices"][0]["message"].get("content") or "").strip()


def reference_of(sources: dict, used: set[str]) -> list[dict]:
    out = []
    for sid in sorted(used):
        rec = sources.get(sid) or {}
        authors = rec.get("authors") or []
        a = authors[0] if authors else ""
        year = rec.get("year") or ""
        title = (rec.get("title") or "").rstrip(".")
        out.append({"id": sid, "citation": f"{a} {year}. {title}."})
    return out


def make_local_gen(args):
    import torch
    from transformers import AutoTokenizer, AutoModelForImageTextToText, BitsAndBytesConfig
    tok = AutoTokenizer.from_pretrained(args.local_model, trust_remote_code=True)
    qc = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                            bnb_4bit_use_double_quant=True,
                            bnb_4bit_compute_dtype=torch.bfloat16)
    model = AutoModelForImageTextToText.from_pretrained(
        args.local_model, quantization_config=qc, device_map="cuda:0",
        trust_remote_code=True)
    if args.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, args.adapter)
    model.eval()

    def gen(messages):
        text = tok.apply_chat_template(messages, tokenize=False,
                                       add_generation_prompt=True,
                                       enable_thinking=False)
        ids = tok(text, return_tensors="pt", add_special_tokens=False).to("cuda")
        with torch.no_grad():
            out = model.generate(**ids, max_new_tokens=args.max_tokens,
                                 do_sample=args.temperature > 0,
                                 temperature=max(args.temperature, 1e-5),
                                 pad_token_id=tok.pad_token_id or tok.eos_token_id)
        return tok.decode(out[0][ids["input_ids"].shape[1]:],
                          skip_special_tokens=True).strip()
    return gen


def latest_review() -> Path:
    dirs = [p.parent for p in C.ROOT.glob("_tmp/review/*/draft.json")]
    if not dirs:
        raise SystemExit("找不到 _tmp/review/*/draft.json")
    return sorted(dirs)[-1]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--review", default="", help="草稿目录；默认取最近一轮")
    ap.add_argument("--endpoint", default="", help="OpenAI 兼容 base URL，如 http://127.0.0.1:8000/v1")
    ap.add_argument("--model", default="qwen3.5-9b")
    ap.add_argument("--local-model", default="", help="本地模型目录（4-bit 加载，替代 --endpoint）")
    ap.add_argument("--adapter", default="", help="LoRA 适配器目录（配合 --local-model）")
    ap.add_argument("--limit", type=int, default=0, help="只评测前 N 段（冒烟）")
    ap.add_argument("--only-page", default="", help="只评测某个页面 key")
    ap.add_argument("--temperature", type=float, default=0.2)
    ap.add_argument("--max-tokens", type=int, default=700)
    ap.add_argument("--out", default="", help="输出目录；默认 _tmp/locallm/eval/<时间>")
    ap.add_argument("--width", type=int, default=2600)
    ap.add_argument("--max-total", type=int, default=6500)
    ap.add_argument("--dry-run", action="store_true", help="不调模型，只查输入")
    ap.add_argument("--no-think", action="store_true",
                    help="关闭思考（Ollama/OpenAI 兼容端点传 reasoning_effort=none）")
    ap.add_argument("--baseline", choices=["", "copy"], default="",
                    help="copy = 用参考段落代替生成，验证指标口径")
    args = ap.parse_args()

    run_dir = Path(args.review) if args.review else latest_review()
    draft_path = run_dir / "draft.json"
    if not draft_path.exists():
        raise SystemExit(f"找不到 {draft_path}")
    draft = C.load_json(draft_path)
    tag = run_dir.name

    sources = C.load_sources()
    tax = C.load_taxa()
    cache: dict = {}

    jobs = []  # (page_key, section_idx, para_idx, ref_text, src_ids, heading)
    for key, page in draft.items():
        if args.only_page and key != args.only_page:
            continue
        for si, sec in enumerate(page.get("sections") or []):
            for pi, para in enumerate(sec.get("paragraphs") or []):
                text = (para.get("text") or "").strip()
                if text:
                    jobs.append((key, si, pi, text, para.get("src") or [],
                                 sec.get("heading") or ""))
    if args.limit:
        jobs = jobs[: args.limit]

    dry = args.dry_run or (not args.endpoint and not args.local_model
                           and args.baseline != "copy")
    print(f"回放 {tag}：{len(draft)} 页，{len(jobs)} 段"
          + ("（dry-run）" if dry else ""))

    stats = Counter()
    ground = []
    kinds = Counter()
    prompts = []
    for key, si, pi, ref, src_ids, heading in jobs:
        msgs, wins = C.build_write_messages(
            key, tax, heading, ref, src_ids, sources, cache,
            width=args.width, max_total=args.max_total)
        prompts.append(msgs)
        hit, total = C.grounding(ref, wins)
        ground.append((hit, total))
        kinds.update(w["kind"] for w in wins)
        stats["paras"] += 1
        stats["prompt_chars"] += sum(len(m["content"]) for m in msgs)

    cover = [h / t for h, t in ground if t]
    avg_tok = int(stats["prompt_chars"] / max(1, len(jobs)) / 3.2)
    print(f"  窗口来源 {dict(kinds)}；锚点覆盖率 中位 {sorted(cover)[len(cover)//2]:.2f}"
          if cover else "  无可用窗口")
    print(f"  平均提示 {avg_tok} tokens；一轮约 {avg_tok * len(jobs):,} 输入 tokens")

    if dry:
        return 0

    if not args.out:
        args.out = f"_tmp/locallm/eval/{tag}-{time.strftime('%m%d-%H%M')}"
    out_dir = C.ROOT / args.out
    out_dir.mkdir(parents=True, exist_ok=True)

    gen_text: dict[tuple[str, int, int], str] = {}
    if args.baseline == "copy":
        for key, si, pi, ref, src_ids, heading in jobs:
            gen_text[(key, si, pi)] = ref
    else:
        if args.local_model:
            gen_fn = make_local_gen(args)
        else:
            def gen_fn(msgs):
                return chat(args.endpoint, args.model, msgs,
                            args.temperature, args.max_tokens,
                            "none" if args.no_think else "")
        fails = 0
        t0 = time.time()
        for n, (key, si, pi, ref, src_ids, heading) in enumerate(jobs, 1):
            try:
                gen_text[(key, si, pi)] = gen_fn(prompts[n - 1])
                fails = 0
            except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError) as e:
                fails += 1
                sys.stderr.write(f"  [{n}] 请求失败：{e}\n")
                gen_text[(key, si, pi)] = ""
                if fails >= 3:
                    raise SystemExit("连续 3 次请求失败，中止")
            if n % 10 == 0:
                sys.stderr.write(f"  {n}/{len(jobs)} 段，{(time.time() - t0) / n:.1f}s/段\n")

    # 组装草稿
    pages_out: dict[str, dict] = {}
    for key, page in draft.items():
        if args.only_page and key != args.only_page:
            continue
        sections = []
        used: set[str] = set()
        for si, sec in enumerate(page.get("sections") or []):
            paras = []
            for pi, para in enumerate(sec.get("paragraphs") or []):
                text = gen_text.get((key, si, pi), "")
                src_ids = para.get("src") or []
                used.update(src_ids)
                paras.append({"src": src_ids, "text": text})
            sections.append({
                "heading": sec.get("heading", ""),
                "heading_en": sec.get("heading_en", ""),
                "heading_es": sec.get("heading_es", ""),
                "paragraphs": paras,
            })
        pages_out[key] = {
            "updated": run_dir.name if re.match(r"\d{4}-\d{2}-\d{2}$", run_dir.name) else time.strftime("%Y-%m-%d"),
            "sections": sections,
            "references": reference_of(sources, used),
        }
    (out_dir / "draft.json").write_text(
        json.dumps(pages_out, ensure_ascii=False, indent=1), encoding="utf-8")

    # 逐段指标
    rows = []
    for key, si, pi, ref, src_ids, heading in jobs:
        gen = gen_text.get((key, si, pi), "")
        msgs, wins = C.build_write_messages(
            key, tax, heading, ref, src_ids, sources, cache,
            width=args.width, max_total=args.max_total)
        src_blob = "\n".join(w["text"] for w in wins)
        rn, gn, sn = nums(ref), nums(gen), nums(src_blob)
        rl, gl, sl = latin(ref), latin(gen), latin(src_blob)
        row = {
            "page": key,
            "src": src_ids,
            "empty": not gen.strip(),
            "len_ratio": round(len(gen) / max(1, len(ref)), 2),
            "num_recall": len(rn & gn) / len(rn) if rn else 1.0,
            "num_unsupported": len(gn - sn - rn) / len(gn) if gn else 0.0,
            "latin_recall": len(rl & gl) / len(rl) if rl else 1.0,
            "latin_unsupported": len(gl - sl - rl) / len(gl) if gl else 0.0,
            "f1": round(f1(ngrams(ref), ngrams(gen)), 3),
            "starts_ok": bool(re.match(r"^(根据|据)", gen)),
            "forbidden": sum(w in gen for w in FORBIDDEN),
        }
        rows.append(row)

    def agg(rs):
        keys = ("len_ratio", "num_recall", "num_unsupported", "latin_recall",
                "latin_unsupported", "f1")
        out = {k: round(sum(r[k] for r in rs) / max(1, len(rs)), 3) for k in keys}
        out["empty"] = round(sum(r["empty"] for r in rs) / max(1, len(rs)), 3)
        out["starts_ok"] = round(sum(r["starts_ok"] for r in rs) / max(1, len(rs)), 3)
        out["forbidden"] = sum(r["forbidden"] for r in rs)
        return out

    summary = agg(rows)
    by_page = {}
    for r in rows:
        by_page.setdefault(r["page"], []).append(r)
    page_rows = [{"page": k, **agg(v)} for k, v in sorted(by_page.items())]

    # 结构校验
    check_out = ""
    if pages_out:
        proc = subprocess.run([sys.executable, str(CHECKER), "--file", str(out_dir / "draft.json")],
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        check_out = (proc.stdout or "") + (proc.stderr or "")
    errs = [ln for ln in check_out.splitlines() if ln.startswith("ERROR")]
    warn = sum(1 for ln in check_out.splitlines() if ln.startswith("WARN"))
    zh_only = [e for e in errs if "缺少 text_en" in e or "缺少 text_es" in e]
    errs_w = len(errs) - len(zh_only)
    summary_line = (f"仅中文稿：写作错误 {errs_w} 条（另 {len(zh_only)} 条缺 en/es 已剔除），"
                    f"提示 {warn} 条") if errs else (f"错误 0；提示 {warn}")

    (out_dir / "metrics.json").write_text(json.dumps({
        "review": tag,
        "model": ("copy" if args.baseline == "copy" else
                  (f"{Path(args.local_model).name}+{Path(args.adapter).name}"
                   if args.local_model else args.model)),
        "paras": len(rows), "summary": summary, "by_page": page_rows,
        "checker": {"errors_writing": errs_w, "errors_zh_only": len(zh_only),
                    "warn": warn, "tail": check_out.strip().splitlines()[-3:]},
        "rows": rows,
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    lines = [f"# 回放评测 {tag}", "",
             f"- 模型：`{'copy' if args.baseline == 'copy' else (Path(args.local_model).name + ('+' + Path(args.adapter).name if args.adapter else '') if args.local_model else args.model)}`，段落 {len(rows)}，页 {len(pages_out)}",
             f"- 平均：数字召回 {summary['num_recall']:.2f}，不支持数字 {summary['num_unsupported']:.2f}，"
             f"学名召回 {summary['latin_recall']:.2f}，不支持学名 {summary['latin_unsupported']:.2f}，"
             f"F1 {summary['f1']:.2f}，长度比 {summary['len_ratio']:.2f}，空段 {summary['empty']:.0%}",
             f"- 「根据/据」开头 {summary['starts_ok']:.0%}；导语词 {summary['forbidden']} 处",
             f"- 结构校验：{summary_line or '未产出'}",
             "", "| 页面 | 段 | 数字召回 | 不支持数字 | 学名召回 | F1 | 长度比 |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for r in page_rows:
        lines.append(f"| {r['page']} | {len(by_page[r['page']])} | {r['num_recall']:.2f} | "
                     f"{r['num_unsupported']:.2f} | {r['latin_recall']:.2f} | {r['f1']:.2f} | {r['len_ratio']:.2f} |")
    worst = sorted(rows, key=lambda r: -(r["num_unsupported"] + r["latin_unsupported"]))[:10]
    if worst:
        lines += ["", "## 最可疑的 10 段", ""]
        for r in worst:
            if r["num_unsupported"] + r["latin_unsupported"] <= 0:
                break
            lines.append(f"- `{r['page']}` 不支持数字 {r['num_unsupported']:.2f}，"
                         f"不支持学名 {r['latin_unsupported']:.2f}")
    (out_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"输出 {out_dir}")
    print(f"  数字召回 {summary['num_recall']:.2f}，不支持 {summary['num_unsupported']:.2f}；"
          f"学名召回 {summary['latin_recall']:.2f}，不支持 {summary['latin_unsupported']:.2f}；"
          f"F1 {summary['f1']:.2f}")
    print(f"  结构校验：{summary_line or '未产出'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
