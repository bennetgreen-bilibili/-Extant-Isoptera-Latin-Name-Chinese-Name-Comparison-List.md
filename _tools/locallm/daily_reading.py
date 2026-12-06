#!/usr/bin/env python3
"""本地模型写稿：吃草稿骨架，出中文段落，跑结构校验，自动重试。

骨架就是 T4 规划阶段的 draft.json 变体：页面 → sections[].paragraphs[]，
每段至少给 src，text 留空（或给 brief 写要点）。脚本逐个空段调用本地模型，
拼回 draft.json，跑 check_taxon_literature.py，把报错页的 ERROR 行回灌再试一次。
不写 _data、不写 .sources、不提交，只落在 --out 目录里，供人审。

    python _tools/locallm/daily_reading.py --skeleton _tmp/review/2026-12-03/plan.json

    # 只试一个类群、两段
    python _tools/locallm/daily_reading.py --skeleton ... --only-page /genus/cubitermes/ --limit 2

默认端点 http://127.0.0.1:11434/v1 + qwen3.5:9b（Ollama）。--no-think 默认开启，
Ollama 下传 reasoning_effort=none；其它 OpenAI 兼容端点若不吃这个字段可加 --think。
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
from datetime import datetime
from pathlib import Path

import common as C

ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / "_tools" / "check_taxon_literature.py"


def parse_args():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skeleton", required=True, type=Path)
    ap.add_argument("--out", default="", help="输出目录；默认 _tmp/locallm/daily/<时间>")
    ap.add_argument("--endpoint", default="http://127.0.0.1:11434/v1")
    ap.add_argument("--model", default="qwen3.5:9b")
    ap.add_argument("--think", action="store_true", help="保留思考（默认关）")
    ap.add_argument("--limit", type=int, default=0, help="只生成前 N 段（冒烟）")
    ap.add_argument("--only-page", default="")
    ap.add_argument("--retries", type=int, default=1, help="校验失败后重写次数")
    ap.add_argument("--overwrite", action="store_true", help="已有 text 也重写")
    ap.add_argument("--translate", action="store_true", help="顺带生成 en/es")
    ap.add_argument("--temperature", type=float, default=0.2)
    ap.add_argument("--max-tokens", type=int, default=700)
    ap.add_argument("--width", type=int, default=2600)
    ap.add_argument("--max-total", type=int, default=6500)
    ap.add_argument("--dry-run", action="store_true")
    return ap.parse_args()


def chat(base_url: str, model: str, messages: list[dict], temperature: float,
         max_tokens: int, thinking: bool) -> str:
    payload = {"model": model, "messages": messages,
               "temperature": temperature, "max_tokens": max_tokens}
    if not thinking:
        payload["reasoning_effort"] = "none"
    req = urllib.request.Request(
        base_url.rstrip("/") + "/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    txt = (data["choices"][0]["message"].get("content") or "").strip()
    if not txt:
        raise RuntimeError("模型返回空内容（可在 Ollama 下检查 --think/--no-think 与 max_tokens）")
    return txt


def tidy(text: str) -> str:
    """把 markdown 斜体改成站点统一的 <i>；顺带收拾重复的「据摘要」。"""
    text = re.sub(r"\*\*([^*\n]{1,120})\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*([^*\n]{1,120})\*", r"<i>\1</i>", text)
    text = re.sub(r"(据摘要)[，,、]?\s*(据摘要)", r"\1", text)
    return text.strip()


def surname(a: str) -> str:
    """从 'Thomas Bourguignon' / 'Josens G.' / 'Sayyari, E.' 里取姓。"""
    a = a.split(",")[0] if "," in a else a
    toks = [t for t in re.split(r"[\s]+", a.strip()) if t]
    toks = [t for t in toks
            if not re.fullmatch(r"[A-Z](\.|-?[A-Z])*\.?", t)]
    return toks[-1].strip(".") if toks else ""


def author_warnings(text: str, src_blob: str, allowed: set[str],
                    cap: int = 6) -> list[str]:
    """「姓 等（年份）」既不在参考窗口、也不是被引文献作者 → 可能张冠李戴。"""
    out = []
    for m in re.finditer(r"([A-Z][A-Za-z\-]{2,})\s*等?\s*[（(]?\s*(\d{4})", text):
        surname, year = m.group(1), m.group(2)
        if surname in src_blob or surname in allowed:
            continue
        out.append(f"{surname}（{year}）未在参考原文出现")
        if len(out) >= cap:
            break
    return out


def run_checker(draft_path: Path) -> tuple[list[str], int]:
    p = subprocess.run([sys.executable, str(CHECKER), "--file", str(draft_path)],
                       capture_output=True, text=True, encoding="utf-8")
    lines = [ln for ln in (p.stdout + "\n" + p.stderr).splitlines() if ln.strip()]
    return lines, p.returncode


def zh_only(err: str) -> bool:
    return "text_en" in err or "text_es" in err


def error_hint(lines: list[str], key: str) -> str:
    hits = [ln for ln in lines if ln.startswith("ERROR") and key in ln]
    return "\n".join(hits[:4])


def build_refs(sources: dict, used: set[str]) -> list[dict]:
    out = []
    for sid in sorted(used):
        rec = sources.get(sid) or {}
        authors = rec.get("authors") or []
        a = authors[0] if authors else ""
        year = rec.get("year") or ""
        title = (rec.get("title") or "").rstrip(".")
        out.append({"id": sid, "citation": f"{a} {year}. {title}."})
    return out


def main() -> int:
    args = parse_args()
    skeleton = C.load_json(args.skeleton)
    sources = C.load_sources()
    tax = C.load_taxa()
    cache: dict = {}

    out_dir = Path(args.out) if args.out else Path("_tmp/locallm/daily") / datetime.now().strftime("%Y%m%d-%H%M%S")
    jobs = []  # (key, si, pi, heading, brief, src)
    for key, page in skeleton.items():
        if args.only_page and key != args.only_page:
            continue
        for si, sec in enumerate(page.get("sections") or []):
            heading = sec.get("heading") or ""
            for pi, para in enumerate(sec.get("paragraphs") or []):
                if (para.get("text") or "").strip() and not args.overwrite:
                    continue
                jobs.append((key, si, pi, heading, para.get("brief") or "",
                             list(para.get("src") or [])))
    if args.limit:
        jobs = jobs[: args.limit]

    if args.dry_run:
        print(f"骨架 {len(skeleton)} 页；待写 {len(jobs)} 段")
        for key, si, pi, heading, brief, src in jobs[:10]:
            msgs, wins = C.build_write_messages(key, tax, heading, brief, src, sources, cache,
                                                args.width, args.max_total, brief=brief)
            print(f"  {key} [{si}][{pi}] {heading} 窗口 {len(wins)} 段 / {sum(len(w['text']) for w in wins)} 字")
        return 0

    if not jobs:
        print("没有需要写的段落（骨架里 text 都非空？可用 --overwrite）")
        return 2

    gen: dict[tuple, str] = {}
    t0 = time.time()

    def generate(subset, hints=None):
        for n, (key, si, pi, heading, brief, src) in enumerate(subset, 1):
            msgs, wins = C.build_write_messages(key, tax, heading, brief, src, sources, cache,
                                                args.width, args.max_total, brief=brief)
            if hints and hints.get((key, si, pi)):
                msgs[1]["content"] += (
                    "\n\n上一稿未通过结构校验，问题：\n" + hints[(key, si, pi)] +
                    "\n请修正后重写这一段，不要输出解释。")
            gen[(key, si, pi)] = tidy(chat(args.endpoint, args.model, msgs,
                                           args.temperature, args.max_tokens, args.think))
            print(f"  [{n}/{len(subset)}] {key} [{si}][{pi}] {len(gen[(key, si, pi)])} 字 "
                  f"窗口 {len(wins)} 段 / {sum(len(w['text']) for w in wins)} 字  "
                  f"{time.time()-t0:.0f}s")
            sys.stdout.flush()

    generate(jobs)

    # 拼草稿
    draft = {}
    for key, page in skeleton.items():
        if args.only_page and key != args.only_page:
            continue
        new = {"updated": page.get("updated") or datetime.now().strftime("%Y-%m-%d")}
        used: set[str] = set()
        secs = []
        for si, sec in enumerate(page.get("sections") or []):
            ps = []
            for pi, para in enumerate(sec.get("paragraphs") or []):
                txt = gen.get((key, si, pi)) or (para.get("text") or "")
                item = {"src": para.get("src") or []}
                if para.get("brief"):
                    item["brief"] = para["brief"]
                item["text"] = txt
                if para.get("text_en") or (args.translate and txt):
                    item["text_en"] = para.get("text_en") or ""
                if para.get("text_es") or (args.translate and txt):
                    item["text_es"] = para.get("text_es") or ""
                used.update(para.get("src") or [])
                ps.append(item)
            s = {"heading": sec.get("heading") or ""}
            for f in ("heading_en", "heading_es"):
                if sec.get(f):
                    s[f] = sec[f]
            s["paragraphs"] = ps
            secs.append(s)
        new["sections"] = secs
        if used:
            new["references"] = build_refs(sources, used)
        if page.get("originals"):
            new["originals"] = page["originals"]
        draft[key] = new

    out_dir.mkdir(parents=True, exist_ok=True)
    draft_path = out_dir / "draft.json"
    draft_path.write_text(json.dumps(draft, ensure_ascii=False, indent=1), encoding="utf-8")

    lines, _ = run_checker(draft_path)

    for attempt in range(args.retries):
        errs = [ln for ln in lines if ln.startswith("ERROR") and not zh_only(ln)]
        bad_pages = {re.split(r"[：:\s]", ln)[1] for ln in errs if len(re.split(r"[：:\s]", ln)) > 1}
        bad = [j for j in jobs if j[0] in bad_pages]
        if not bad:
            break
        hints = {(j[0], j[1], j[2]): error_hint(lines, j[0]) for j in bad}
        print(f"  校验未过（{len(errs)} 条），重写 {len(bad)} 段（第 {attempt+1} 次）")
        generate(bad, hints)
        for key, si, pi, heading, brief, src in bad:
            draft[key]["sections"][si]["paragraphs"][pi]["text"] = gen[(key, si, pi)]
        draft_path.write_text(json.dumps(draft, ensure_ascii=False, indent=1), encoding="utf-8")
        lines, _ = run_checker(draft_path)

    if args.translate:
        for key, page in draft.items():
            for sec in page.get("sections") or []:
                for para in sec.get("paragraphs") or []:
                    if not para.get("text") or para.get("text_en"):
                        continue
                    msgs = C.build_translate_messages(para["text"])
                    raw = chat(args.endpoint, args.model, msgs, 0.1, 900, args.think)
                    m = re.search(r"\{.*\}", raw, re.S)
                    try:
                        obj = json.loads(m.group(0)) if m else {}
                    except json.JSONDecodeError:
                        obj = {}
                    para["text_en"] = str(obj.get("en") or "").strip()
                    para["text_es"] = str(obj.get("es") or "").strip()
        draft_path.write_text(json.dumps(draft, ensure_ascii=False, indent=1), encoding="utf-8")
        lines, _ = run_checker(draft_path)

    # 后处理提示：作者/年份是否出现在参考窗口里
    author_notes: list[str] = []
    seen_notes: set[str] = set()
    for key, si, pi, heading, brief, src in jobs:
        txt = (draft.get(key, {}).get("sections") or [{}])[si].get("paragraphs", [{}])[pi].get("text", "")
        if not txt:
            continue
        _, wins = C.build_write_messages(key, tax, heading, brief, src, sources, cache,
                                         args.width, args.max_total, brief=brief)
        blob = "\n".join(w["text"] for w in wins)
        allowed = set()
        for sid in src:
            for a in (sources.get(sid) or {}).get("authors") or []:
                sn = surname(a)
                if sn:
                    allowed.add(sn)
        for w in author_warnings(txt, blob, allowed):
            note = f"`{key}` {w}"
            if note not in seen_notes:
                seen_notes.add(note)
                author_notes.append(note)

    total_err = sum(1 for ln in lines if ln.startswith("ERROR") and not zh_only(ln))
    zh_err = sum(1 for ln in lines if ln.startswith("ERROR") and zh_only(ln))
    total_warn = sum(1 for ln in lines if ln.startswith("WARN"))
    bullets = [ln for ln in lines if ln.startswith(("ERROR", "WARN"))]
    report = [
        f"# 本地模型写稿 {datetime.now():%Y-%m-%d %H:%M}",
        "",
        f"- 骨架：`{args.skeleton}`；模型 `{args.model}`；思考 {'开' if args.think else '关'}",
        f"- 生成 {len(jobs)} 段，用时 {time.time()-t0:.0f}s",
        f"- 结构校验：写作错误 {total_err} 条（另 {zh_err} 条缺 en/es 已单列），提示 {total_warn} 条",
        "",
        "## 校验明细",
        "",
    ] + [f"- `{ln}`" for ln in bullets[:80]] + [
        "",
        f"## 后处理（斜体统一 {sum(1 for k in draft for sec in draft[k]['sections'] for p in sec['paragraphs'] if '<i>' in (p.get('text') or ''))} 段用了 <i>）",
        "",
    ] + ([f"- {n}" for n in author_notes[:40]] or ["- 作者/年份均可回溯到参考窗口"]) + [
        "",
        "草稿只落在本目录，未写入 `_data/`、未提交。人工审过后再走正式替换。",
    ]
    (out_dir / "report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    (out_dir / "checker.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"输出 {out_dir}；写作错误 {total_err} 条，缺 en/es {zh_err} 条，提示 {total_warn} 条")
    return 0 if total_err == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
