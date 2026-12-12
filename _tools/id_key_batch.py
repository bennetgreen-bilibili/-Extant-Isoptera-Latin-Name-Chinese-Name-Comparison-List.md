#!/usr/bin/env python3
"""Batch pack/unpack helper for _data/id_key/ genus trait encoding.

Reduces AI token consumption by 60-75%:
  1. `status`  — show encoding progress by family / Termitidae subfamily.
  2. `pack`    — bundle a family or subfamily's genus descriptions, source IDs,
                 regex-prefilled hints, and character vocabulary into one
                 compact Markdown file for single-turn AI encoding.
  3. `unpack`  — validate a compact TSV table produced by AI against the
                 module's character schema and expand it into per-genus
                 `_data/id_key/genera/<genus_id>.json` files.

Usage:
  python _tools/id_key_batch.py status
  python _tools/id_key_batch.py pack --family rhinotermitidae
  python _tools/id_key_batch.py pack --subfamily macrotermitinae --batch-size 15 --batch 1
  python _tools/id_key_batch.py unpack --module rhinotermitidae --tsv _tmp/rhino.tsv --dry-run
  python _tools/id_key_batch.py unpack --module rhinotermitidae --tsv _tmp/rhino.tsv --write
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID_KEY_DIR = ROOT / "_data" / "id_key"
CHAR_DIR = ID_KEY_DIR / "characters"
GENERA_DIR = ID_KEY_DIR / "genera"
MORPH_GENERA_DIR = ROOT / "_data" / "morphology_genera"
GENUS_SOURCES_DIR = ROOT / "_data" / "genus_sources"
TMP_DIR = ROOT / "_tmp"

NUM_RANGE_RE = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*(?:[-–—~]|\.\.)\s*(\d+(?:\.\d+)?)\s*$")
SINGLE_NUM_RE = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*$")


def load_json(path: Path) -> dict | list:
    return json.loads(path.read_text(encoding="utf-8"))


def load_taxonomy() -> tuple[dict, dict, dict, list[dict]]:
    tax = load_json(ROOT / "_data" / "taxonomy.json")
    fams = {f["id"]: f for f in tax.get("families", [])}
    subfams = {sf["id"]: sf for sf in tax.get("subfamilies", [])}
    genera = tax.get("genera", [])
    return tax, fams, subfams, genera


def is_encoded(genus_id: str) -> bool:
    p = GENERA_DIR / f"{genus_id}.json"
    if not p.exists():
        return False
    d = load_json(p)
    return d.get("status") != "unencoded" and bool(d.get("traits"))


def load_genus_text(genus_id: str, fauna_genera: dict) -> tuple[str, list[str]]:
    """Return (compact description text, source_ids)."""
    parts: list[str] = []
    sources: list[str] = []

    mg_path = MORPH_GENERA_DIR / f"{genus_id}.json"
    if mg_path.exists():
        mg = load_json(mg_path)
        for sec in mg.get("sections", []):
            lbl = sec.get("label", "").strip()
            txt = re.sub(r"\s+", " ", str(sec.get("text", "")).strip())
            if txt:
                parts.append(f"[{lbl}] {txt}")
        for src in mg.get("sources", []):
            if isinstance(src, dict) and src.get("id"):
                sources.append(src["id"])
            elif isinstance(src, str):
                sources.append(src)

    fg = fauna_genera.get(f"/genus/{genus_id}/")
    if fg:
        for k, lbl in (("diagnosis", "动物志鉴别"), ("soldier", "动物志兵蚁"), ("alate", "动物志有翅成虫"), ("worker", "动物志工蚁")):
            txt = re.sub(r"\s+", " ", str(fg.get(k, "")).strip())
            if txt:
                parts.append(f"[{lbl}] {txt}")
        if "S0001" not in sources:
            sources.append("S0001")

    gs_path = GENUS_SOURCES_DIR / f"{genus_id}.json"
    if gs_path.exists():
        gs = load_json(gs_path)
        for src in gs.get("sources", []) if isinstance(gs, dict) else []:
            sid = src.get("id") if isinstance(src, dict) else (src if isinstance(src, str) else None)
            if sid and sid not in sources:
                sources.append(sid)

    # Deduplicate sources preserving order
    seen: set[str] = set()
    uniq_sources: list[str] = []
    for s in sources:
        if s not in seen:
            seen.add(s)
            uniq_sources.append(s)

    return "\n".join(parts), uniq_sources


def extract_regex_hints(text: str) -> dict[str, str]:
    """Extract high-confidence objective clues from Chinese genus description."""
    if not text:
        return {}
    hints: dict[str, str] = {}

    # Tibial spur formula, e.g. 3:3:3, 3-2-2, 2:2:2
    m = re.search(r"(?:胫节?距式|胫距式|端距式?)[^\d]{0,6}([1-4]\s*[:：\-–—]\s*[1-4]\s*[:：\-–—]\s*[1-4])", text)
    if m:
        hints["tibial_spurs"] = re.sub(r"\s*[:：\-–—]\s*", ":", m.group(1))

    # Antennal segment counts
    ant_matches = re.findall(r"触角\s*(\d{1,2})(?:\s*[—–\-~至到]\s*(\d{1,2}))?\s*节", text)
    if ant_matches:
        nums = []
        for a, b in ant_matches:
            nums.append(int(a))
            if b:
                nums.append(int(b))
        lo, hi = min(nums), max(nums)
        hints["antennae"] = f"{lo}-{hi}" if lo != hi else str(lo)

    # Soldierless clue
    if re.search(r"无兵蚁|兵蚁缺如|缺兵蚁|soldierless", text, re.I):
        hints["soldier"] = "absent"

    # Fontanelle clue
    if re.search(r"无囟|囟缺如|缺囟", text):
        hints["fontanelle"] = "absent"
    elif re.search(r"具囟|有囟|囟明显|囟大|囟呈|囟位于|额管|象鼻|鼻突", text):
        hints["fontanelle"] = "present"

    # Nasute / snapping / phragmotic clues
    if re.search(r"象鼻|鼻突|额管", text):
        hints["nasus_or_tube"] = "yes"
    if re.search(r"弹击|不对称上颚|扭颚", text):
        hints["asymmetric_snapping"] = "yes"

    return hints


def cmd_status(_args: argparse.Namespace) -> int:
    _, fams, subfams, genera = load_taxonomy()
    fauna_genera = load_json(ROOT / "_data" / "fauna_genera.json")
    char_mods = {p.stem for p in CHAR_DIR.glob("*.json")}

    def summarize(items: list[dict]) -> tuple[int, int, int]:
        total = len(items)
        enc = sum(1 for g in items if is_encoded(g["id"]))
        has_desc = sum(
            1 for g in items
            if (MORPH_GENERA_DIR / f"{g['id']}.json").exists()
            or f"/genus/{g['id']}/" in fauna_genera
        )
        return total, enc, total - has_desc

    print("=== BY FAMILY ===")
    print(f"{'family_id':20s} {'中文':10s} {'mod':3s} {'encoded':9s} {'no_desc':7s}")
    for fid, f in fams.items():
        gs = [g for g in genera if g.get("family") == fid]
        tot, enc, nd = summarize(gs)
        has_mod = "YES" if fid in char_mods else "-"
        print(f"{fid:20s} {f['zh']:10s} {has_mod:3s} {enc:3d}/{tot:<5d} {nd:4d}")

    print("\n=== TERMITIDAE BY SUBFAMILY ===")
    print(f"{'subfamily_id':24s} {'中文':12s} {'mod':3s} {'encoded':9s} {'no_desc':7s}")
    for sfid, sf in subfams.items():
        if sf.get("family") != "termitidae":
            continue
        gs = [g for g in genera if g.get("subfamily") == sfid]
        tot, enc, nd = summarize(gs)
        has_mod = "YES" if sfid in char_mods else "-"
        print(f"{sfid:24s} {sf['zh']:12s} {has_mod:3s} {enc:3d}/{tot:<5d} {nd:4d}")

    tot_all, enc_all, nd_all = summarize(genera)
    print(f"\nTOTAL: encoded {enc_all}/{tot_all}, remaining {tot_all - enc_all}, missing_desc {nd_all}")
    return 0


def cmd_pack(args: argparse.Namespace) -> int:
    _, fams, subfams, genera = load_taxonomy()
    fauna_genera = load_json(ROOT / "_data" / "fauna_genera.json")
    sbg = load_json(ROOT / "_data" / "species_by_genus.json")

    if args.family:
        scope_id = args.family
        scope_title = fams[scope_id]["zh"] if scope_id in fams else scope_id
        target = [g for g in genera if g.get("family") == scope_id]
    elif args.subfamily:
        scope_id = args.subfamily
        scope_title = subfams[scope_id]["zh"] if scope_id in subfams else scope_id
        target = [g for g in genera if g.get("subfamily") == scope_id]
    else:
        print("Error: specify --family or --subfamily", file=sys.stderr)
        return 2

    target.sort(key=lambda g: g["latin"])
    if args.only_unencoded:
        target = [g for g in target if not is_encoded(g["id"])]

    total = len(target)
    if args.batch_size > 0:
        start = (args.batch - 1) * args.batch_size
        end = start + args.batch_size
        batch_genera = target[start:end]
    else:
        batch_genera = target

    if not batch_genera:
        print(f"No genera matched for {scope_id} (total={total}, batch={args.batch}).", file=sys.stderr)
        return 1

    lines: list[str] = []
    lines.append(f"# ID Key Batch Pack: {scope_id} ({scope_title})")
    lines.append(f"- Batch: {args.batch} ({len(batch_genera)} / {total} genera)")
    lines.append("")

    # Include compact character schema if module exists
    mod_id = args.module or scope_id
    mod_path = CHAR_DIR / f"{mod_id}.json"
    trait_ids: list[str] = []
    if mod_path.exists():
        mod = load_json(mod_path)
        chars = mod.get("characters", [])
        lines.append(f"## Character Schema (`{mod_id}`, {len(chars)} traits)")
        lines.append("Use `-` for unknown/N/A; multiple states separated by `,`; numeric ranges as `min-max`.")
        lines.append("")
        for c in chars:
            cid = c["id"]
            trait_ids.append(cid)
            ctype = c.get("type", "categorical")
            zh_lbl = c.get("label", {}).get("zh-CN", "")
            if ctype == "categorical":
                st = ", ".join(f"{s['id']}({s.get('zh-CN','')})" for s in c.get("states", []))
                lines.append(f"- `{cid}` [{c.get('caste','')}] {zh_lbl}: {st}")
            else:
                unit = c.get("unit", "")
                lines.append(f"- `{cid}` [{c.get('caste','')}] {zh_lbl}: NUMERIC ({unit})")
        lines.append("")
        header = "\t".join(["genus_id", "status", "sources", "note_zh"] + trait_ids)
        lines.append("## Expected TSV Header")
        lines.append("```tsv")
        lines.append(header)
        lines.append("```")
        lines.append("")
    else:
        lines.append(f"> Note: `_data/id_key/characters/{mod_id}.json` does not exist yet. Design the character schema first, then fill TSV.")
        lines.append("")

    lines.append("## Genera Descriptions")
    lines.append("")
    for g in batch_genera:
        gid = g["id"]
        sp_cnt = len(sbg.get(gid, []))
        desc, srcs = load_genus_text(gid, fauna_genera)
        hints = extract_regex_hints(desc)
        hint_str = ", ".join(f"{k}={v}" for k, v in hints.items()) if hints else "none"
        src_str = ",".join(srcs) if srcs else "NONE"
        lines.append(f"### `{gid}` — *{g['latin']}* ({g['zh']}, {sp_cnt} spp.) | src: {src_str} | hints: {hint_str}")
        if desc:
            if args.max_chars > 0 and len(desc) > args.max_chars:
                desc = desc[:args.max_chars] + "…"
            lines.append(desc)
        else:
            lines.append("[NO_DESC] 站内无属级描述，请核查文库或标记 status=partial/unencoded。")
        lines.append("")

    out_text = "\n".join(lines)
    if args.out:
        out_path = Path(args.out)
    else:
        TMP_DIR.mkdir(parents=True, exist_ok=True)
        suffix = f"-b{args.batch}" if args.batch_size > 0 else ""
        out_path = TMP_DIR / f"id_key_pack_{scope_id}{suffix}.md"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out_text, encoding="utf-8")
    print(f"Packed {len(batch_genera)} genera -> {out_path} ({len(out_text.encode('utf-8')) / 1024:.1f} KB)")
    return 0


def parse_trait_value(raw: str, char_def: dict) -> list | None:
    s = (raw or "").strip()
    if not s or s in ("-", "?", "NA", "N/A", "null", "none"):
        return None
    ctype = char_def.get("type", "categorical")
    if ctype == "categorical":
        allowed = {st["id"] for st in char_def.get("states", [])}
        vals = [v.strip() for v in re.split(r"[,|;]+", s) if v.strip()]
        bad = [v for v in vals if v not in allowed]
        if bad:
            raise ValueError(f"invalid state(s) {bad} for '{char_def['id']}' (allowed: {sorted(allowed)})")
        return vals
    else:
        m = NUM_RANGE_RE.match(s)
        if m:
            a, b = float(m.group(1)), float(m.group(2))
            if a.is_integer() and b.is_integer():
                return [int(min(a, b)), int(max(a, b))]
            return [min(a, b), max(a, b)]
        m2 = SINGLE_NUM_RE.match(s)
        if m2:
            v = float(m2.group(1))
            iv = int(v) if v.is_integer() else v
            return [iv, iv]
        raise ValueError(f"invalid numeric value '{s}' for '{char_def['id']}'")


def cmd_unpack(args: argparse.Namespace) -> int:
    mod_path = CHAR_DIR / f"{args.module}.json"
    if not mod_path.exists():
        print(f"Error: character module not found: {mod_path}", file=sys.stderr)
        return 2
    mod = load_json(mod_path)
    char_by_id = {c["id"]: c for c in mod.get("characters", [])}

    _, _, _, genera = load_taxonomy()
    genera_by_id = {g["id"]: g for g in genera}
    fauna_genera = load_json(ROOT / "_data" / "fauna_genera.json")

    tsv_text = Path(args.tsv).read_text(encoding="utf-8-sig")
    # Strip markdown code fences if user pasted raw fenced TSV
    tsv_lines = [
        ln for ln in tsv_text.splitlines()
        if ln.strip() and not ln.strip().startswith("```")
    ]
    reader = csv.DictReader(io.StringIO("\n".join(tsv_lines)), delimiter="\t")
    if not reader.fieldnames or "genus_id" not in reader.fieldnames:
        print("Error: TSV must have a tab-separated header containing 'genus_id'.", file=sys.stderr)
        return 2

    unknown_cols = [
        c for c in reader.fieldnames
        if c not in ("genus_id", "status", "sources", "note_zh", "note_en", "note_es")
        and c not in char_by_id
    ]
    if unknown_cols:
        print(f"Error: unknown trait column(s) not in {args.module}.json: {unknown_cols}", file=sys.stderr)
        return 2

    errors: list[str] = []
    planned: list[tuple[Path, dict]] = []

    for row_idx, row in enumerate(reader, start=2):
        gid = (row.get("genus_id") or "").strip().strip("`")
        if not gid:
            continue
        if gid not in genera_by_id:
            errors.append(f"line {row_idx}: unknown genus_id '{gid}'")
            continue

        g_meta = genera_by_id[gid]
        out_path = GENERA_DIR / f"{gid}.json"
        existing = load_json(out_path) if out_path.exists() else {}

        status = (row.get("status") or "").strip() or existing.get("status") or "verified"
        if status not in ("verified", "partial", "unencoded"):
            errors.append(f"line {row_idx} ({gid}): invalid status '{status}'")
            continue

        raw_srcs = (row.get("sources") or "").strip()
        if raw_srcs and raw_srcs not in ("-", "NONE"):
            srcs = [s.strip() for s in re.split(r"[,|;\s]+", raw_srcs) if s.strip()]
        else:
            _, auto_srcs = load_genus_text(gid, fauna_genera)
            srcs = existing.get("sources") or auto_srcs

        notes = dict(existing.get("notes", {}))
        for col, lang in (("note_zh", "zh-CN"), ("note_en", "en"), ("note_es", "es")):
            val = (row.get(col) or "").strip()
            if val and val != "-":
                notes[lang] = val

        traits = {} if args.overwrite else dict(existing.get("traits", {}))
        for cid, cdef in char_by_id.items():
            if cid not in row:
                continue
            try:
                parsed = parse_trait_value(row[cid], cdef)
            except ValueError as exc:
                errors.append(f"line {row_idx} ({gid}): {exc}")
                continue
            if parsed is not None:
                traits[cid] = parsed

        doc = {
            "genus_id": gid,
            "family_id": g_meta.get("family"),
            "status": status,
            "sources": srcs,
            "notes": notes,
            "traits": traits,
        }
        if g_meta.get("subfamily"):
            doc["subfamily_id"] = g_meta["subfamily"]

        planned.append((out_path, doc))

    if errors:
        print(f"Validation failed with {len(errors)} error(s):", file=sys.stderr)
        for e in errors:
            print("  -", e, file=sys.stderr)
        return 1

    if args.dry_run or not args.write:
        print(f"OK (dry-run): {len(planned)} genus files validated cleanly.")
        for p, d in planned[:5]:
            print(f"  {p.name}: status={d['status']}, traits={len(d['traits'])}, sources={d['sources']}")
        if len(planned) > 5:
            print(f"  ... and {len(planned) - 5} more.")
        return 0

    GENERA_DIR.mkdir(parents=True, exist_ok=True)
    for p, d in planned:
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(planned)} genus JSON file(s) to {GENERA_DIR.relative_to(ROOT)}.")
    print("Next: python _tools/build_id_index.py --write")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Batch pack/unpack helper for _data/id_key/ genus trait encoding.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Show encoding progress by family and subfamily.")

    p_pack = sub.add_parser("pack", help="Pack a family/subfamily into one compact Markdown prompt.")
    p_pack.add_argument("--family", help="Target family_id (e.g. rhinotermitidae).")
    p_pack.add_argument("--subfamily", help="Target subfamily_id (e.g. macrotermitinae).")
    p_pack.add_argument("--module", help="Character module id if different from family/subfamily.")
    p_pack.add_argument("--only-unencoded", action="store_true", help="Include only unencoded genera.")
    p_pack.add_argument("--batch-size", type=int, default=20, help="Genera per batch (0 = all). Default: 20.")
    p_pack.add_argument("--batch", type=int, default=1, help="1-based batch index. Default: 1.")
    p_pack.add_argument("--max-chars", type=int, default=1800, help="Truncate long genus descriptions (0 = no limit).")
    p_pack.add_argument("--out", help="Output Markdown path (defaults to _tmp/id_key_pack_<scope>.md).")

    p_unpack = sub.add_parser("unpack", help="Validate and expand a compact TSV into per-genus JSON files.")
    p_unpack.add_argument("--module", required=True, help="Character module id (matches _data/id_key/characters/<id>.json).")
    p_unpack.add_argument("--tsv", required=True, help="Input TSV file path.")
    p_unpack.add_argument("--dry-run", action="store_true", help="Validate only, do not write files.")
    p_unpack.add_argument("--write", action="store_true", help="Write expanded JSON files.")
    p_unpack.add_argument("--overwrite", action="store_true", help="Replace existing traits instead of merging.")

    args = ap.parse_args()
    if args.cmd == "status":
        return cmd_status(args)
    if args.cmd == "pack":
        return cmd_pack(args)
    if args.cmd == "unpack":
        return cmd_unpack(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
