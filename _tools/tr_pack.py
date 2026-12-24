#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bundle translation shards into web-Gemini-sized packs and import the replies.

Sits on top of translations_split.py / translations_merge.py (same _tmp/tr/ layout):

    python _tools/translations_split.py --files morphology_genera,morphology_species,fauna_families,fauna_genera,fauna_species,fauna_keys --langs fr --reset
    python _tools/tr_pack.py export fr            # -> _tmp/tr/packs/fr/pack-NNN.json + PROMPT.md
    #   upload pack-NNN.json to gemini.google.com with PROMPT.md, save the reply as
    #   _tmp/tr/packs/fr/reply-NNN.json (raw paste is fine, ``` fences are stripped)
    python _tools/tr_pack.py import fr            # -> _tmp/tr/out/fr/<shard>.json + validation
    python _tools/tr_pack.py status fr
    python _tools/translations_merge.py --all --langs fr   # write _data/translations_fr/

Only shards that are missing or fail validation are exported again, so a bad or
truncated reply simply comes back in the next `export`.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_tools"))

import shard_io  # noqa: E402
import translations_merge as tm  # noqa: E402

TR = os.path.join(ROOT, "_tmp", "tr")
# small, high-visibility data first; the 1,904 species descriptions last
ORDER = ["fauna_families", "fauna_keys", "fauna_genera", "morphology_genera",
         "fauna_species", "morphology_species"]
LANG_NAMES = {
    "fr": "French (fr)", "de": "German (de)", "pt": "Portuguese (pt)",
    "vi": "Vietnamese (vi)", "ja": "Japanese (ja)", "ar": "Arabic (ar)",
    "hi": "Hindi (hi)", "es": "Spanish (es)", "en": "English (en)",
}

PROMPT = """You are a professional scientific translator specialising in termite (Isoptera) taxonomy and morphology.

The uploaded JSON file is one translation pack. Translate it into {lang_name}.

INPUT
- "source_zh": {{shard_file: {{page_key: data}}}}. The Chinese text in it is the authoritative source.
- "reference_en": the existing English translation of the same entries, where one exists. Use it only to help with terminology and meaning. Translate from the Chinese.

OUTPUT: return exactly one JSON object and nothing else. Do not add any commentary.
- The output object must have exactly the same shard_file keys, page_keys, nesting, field names, array lengths and order as "source_zh". Replace only the string values with their translations. Do not output "reference_en".
- An empty string "" must stay "".
- Keep these exactly as written: Latin names (genera, species, families, authors; keep italics markers such as *...*), author names, years, all digits, measurements and units (mm, μm), Arabic numerals, ranges such as 1.2–1.5, citations, URLs, and markdown/HTML markup.
- Write numbers as digits, never as words: write 3, not "trois".
- Section labels: 鉴别要点 → "{lbl_diag}", 有翅成虫 → "{lbl_alate}", 兵蚁 → "{lbl_soldier}", 工蚁 → "{lbl_worker}", 若虫 → "{lbl_nymph}".
- Use standard {lang_name} entomological terminology, for example mandible, pronotum, fontanelle, postclypeus, tarsus and tibia rendered with the established terms of that language. Use the same term for the same concept every time.
- The output must contain no Chinese characters. Do not summarise, omit, merge or add anything. Never invent facts.
- If the answer would be too long, still return complete, valid JSON for as many shard_files as fit, in order, and drop whole shard_files from the end. Never cut a shard_file in half.
"""


def _dirs(lang):
    packs = os.path.join(TR, "packs", lang)
    out = os.path.join(TR, "out", lang)
    os.makedirs(os.path.join(packs, "done"), exist_ok=True)
    os.makedirs(out, exist_ok=True)
    return packs, out


def _manifests():
    mans = []
    for name in ORDER:
        p = os.path.join(TR, "manifest_%s.json" % name)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as fh:
                mans.append((name, json.load(fh)))
    return mans


def _valid(name, lang, shard):
    dst, problems = tm.validate_shard(name, lang, shard)
    return dst is not None and not problems, problems


def cmd_export(lang, max_cjk):
    packs, _ = _dirs(lang)
    for fn in os.listdir(packs):
        if fn.startswith("pack-") and fn.endswith(".json"):
            os.remove(os.path.join(packs, fn))
    ref_all = shard_io.load("translations_en") if lang != "en" else {}
    todo = []
    for name, man in _manifests():
        for shard in man["shards"]:
            if not os.path.exists(os.path.join(TR, lang, shard["file"])):
                raise SystemExit("missing source shard %s - run translations_split.py --langs %s" % (shard["file"], lang))
            ok, _ = _valid(name, lang, shard)
            if not ok:
                todo.append((name, shard))
    groups, cur, cur_n = [], [], 0
    for name, shard in todo:
        if cur and cur_n + shard["chars"] > max_cjk:
            groups.append(cur)
            cur, cur_n = [], 0
        cur.append((name, shard))
        cur_n += shard["chars"]
    if cur:
        groups.append(cur)
    for i, group in enumerate(groups, 1):
        src, ref = {}, {}
        for name, shard in group:
            with open(os.path.join(TR, lang, shard["file"]), encoding="utf-8") as fh:
                src[shard["file"]] = json.load(fh)
            block = ref_all.get(name) or {}
            r = {k: block[k] for k in shard["keys"] if k in block}
            if r:
                ref[shard["file"]] = r
        pack = {"target_language": LANG_NAMES.get(lang, lang), "source_zh": src, "reference_en": ref}
        with open(os.path.join(packs, "pack-%03d.json" % i), "w", encoding="utf-8") as fh:
            json.dump(pack, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
    lbl = tm.LABELS.get(lang, {})
    with open(os.path.join(packs, "PROMPT.md"), "w", encoding="utf-8") as fh:
        fh.write(PROMPT.format(
            lang_name=LANG_NAMES.get(lang, lang),
            lbl_diag=lbl.get("鉴别要点", "?"), lbl_alate=lbl.get("有翅成虫", "?"),
            lbl_soldier=lbl.get("兵蚁", "?"), lbl_worker=lbl.get("工蚁", "?"),
            lbl_nymph=lbl.get("若虫", "?")))
    total = sum(s["chars"] for _, s in todo)
    print("[%s] %d shards to do (%d CJK chars) -> %d packs in %s"
          % (lang, len(todo), total, len(groups), os.path.relpath(packs, ROOT)))
    return 0


def _parse_reply(text):
    text = text.strip().lstrip("\ufeff")
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if m:
        text = m.group(1).strip()
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("no JSON object found")
    obj = json.loads(text[start:end + 1])
    if "source_zh" in obj and isinstance(obj["source_zh"], dict):
        obj = obj["source_zh"]
    return obj


def cmd_import(lang):
    packs, out = _dirs(lang)
    shard_name = {}
    for name, man in _manifests():
        for shard in man["shards"]:
            shard_name[shard["file"]] = (name, shard)
    replies = sorted(fn for fn in os.listdir(packs) if fn.startswith("reply-"))
    if not replies:
        print("[%s] no reply-*.json in %s" % (lang, os.path.relpath(packs, ROOT)))
        return 1
    bad = 0
    for fn in replies:
        path = os.path.join(packs, fn)
        try:
            with open(path, encoding="utf-8") as fh:
                obj = _parse_reply(fh.read())
        except Exception as exc:  # noqa: BLE001
            print("  %s: unreadable (%s) - fix or delete it" % (fn, exc))
            bad += 1
            continue
        good_n, bad_list = 0, []
        for shard_file, data in obj.items():
            if shard_file not in shard_name:
                bad_list.append("%s (unknown shard)" % shard_file)
                continue
            name, shard = shard_name[shard_file]
            with open(os.path.join(out, shard_file), "w", encoding="utf-8") as fh:
                json.dump(data, fh, ensure_ascii=False, indent=1)
                fh.write("\n")
            ok, problems = _valid(name, lang, shard)
            if ok:
                good_n += 1
            else:
                bad_list.append("%s: %s" % (shard_file, "; ".join(problems[:3])))
        print("  %s: %d shards OK, %d failed" % (fn, good_n, len(bad_list)))
        for b in bad_list[:10]:
            print("    -", b[:300])
        bad += len(bad_list)
        shutil.move(path, os.path.join(packs, "done", fn))
    print("[%s] import done; %d problems (failed shards are re-exported by `export`)" % (lang, bad))
    return 0


def cmd_status(lang):
    _dirs(lang)
    done_n = total_n = done_c = total_c = 0
    for name, man in _manifests():
        d = sum(1 for s in man["shards"] if _valid(name, lang, s)[0])
        dc = sum(s["chars"] for s in man["shards"] if _valid(name, lang, s)[0])
        n, c = len(man["shards"]), sum(s["chars"] for s in man["shards"])
        print("  %-20s %4d/%4d shards  %7d/%7d CJK chars" % (name, d, n, dc, c))
        done_n += d; total_n += n; done_c += dc; total_c += c
    pct = 100.0 * done_c / total_c if total_c else 0
    print("[%s] %d/%d shards, %.1f%% of source text" % (lang, done_n, total_n, pct))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("action", choices=("export", "import", "status"))
    ap.add_argument("lang")
    ap.add_argument("--max-cjk", type=int, default=20000,
                    help="CJK source chars per pack (default 20000; lower it if replies get truncated)")
    args = ap.parse_args()
    if args.action == "export":
        return cmd_export(args.lang, args.max_cjk)
    if args.action == "import":
        return cmd_import(args.lang)
    return cmd_status(args.lang)


if __name__ == "__main__":
    sys.exit(main())
