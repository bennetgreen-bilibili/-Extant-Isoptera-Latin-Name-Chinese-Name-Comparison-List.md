#!/usr/bin/env python3
"""Generate species-level morphology coverage summary and uncovered species list.

Outputs (deterministic, sorted by slug):
  _data/morphology_coverage.json   summary counts only (read by Liquid on homepages)
  data/morphology-coverage.json    summary + compact list of uncovered species
                                   (fetched by assets/morphology-coverage.js)

Coverage definition (matches _tools/morphology/build_traits.py):
  - covered:        has _data/morphology_species/<genus>/<slug>.json (or _orphan/)
                    OR has _data/fauna_species/<genus>/<slug>.json (or _orphan/)
                    with non-empty soldier/alate/worker/nymph text.
  - genus_fallback: not covered at species level, but _data/morphology_genera/<genus>.json exists.
  - none_at_all:    neither species-level nor genus-level morphology description exists.

Each entry in `items` is a 5-element array:
  [slug, latin, zh, genus_id, status]
where status is "g" (genus_fallback) or "n" (none_at_all).

Usage:
  python _tools/build_morphology_coverage.py --write
  python _tools/build_morphology_coverage.py --check
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECIES_DIR = ROOT / "_species"
MORPH_SPECIES = ROOT / "_data" / "morphology_species"
FAUNA_SPECIES = ROOT / "_data" / "fauna_species"
MORPH_GENERA = ROOT / "_data" / "morphology_genera"

OUT_SUMMARY = ROOT / "_data" / "morphology_coverage.json"
OUT_PUBLIC = ROOT / "data" / "morphology-coverage.json"

FAUNA_CASTES = ("soldier", "alate", "worker", "nymph")
LATIN_RE = re.compile(r'^latin:\s*"?(.*?)"?\s*$', re.M)
ZH_RE = re.compile(r'^zh:\s*"?(.*?)"?\s*$', re.M)
GID_RE = re.compile(r'^genus_id:\s*"?(.*?)"?\s*$', re.M)


def parse_species_head(path: Path) -> tuple[str, str, str]:
    head = path.read_text(encoding="utf-8", errors="replace")[:4000]
    m_lat = LATIN_RE.search(head)
    m_zh = ZH_RE.search(head)
    m_gid = GID_RE.search(head)
    latin = m_lat.group(1) if m_lat else path.stem
    zh = m_zh.group(1) if m_zh else ""
    gid = m_gid.group(1) if m_gid else (latin.split(" ")[0].lower() if latin else path.stem.split("-")[0])
    return latin, zh, gid


def has_species_morph(slug: str, gid: str) -> bool:
    for base in (MORPH_SPECIES / gid, MORPH_SPECIES / "_orphan"):
        if (base / f"{slug}.json").exists():
            return True
    return False


def has_fauna_caste_text(slug: str, gid: str) -> bool:
    for base in (FAUNA_SPECIES / gid, FAUNA_SPECIES / "_orphan"):
        p = base / f"{slug}.json"
        if p.exists():
            data = json.loads(p.read_text(encoding="utf-8"))
            if any((data.get(k) or "").strip() for k in FAUNA_CASTES):
                return True
    return False


def build() -> tuple[dict, dict]:
    slug_paths = sorted(SPECIES_DIR.glob("*.md"), key=lambda p: p.stem)
    total = len(slug_paths)
    covered = 0
    genus_fallback = 0
    none_at_all = 0
    items: list[list[str]] = []

    genus_cache: dict[str, bool] = {}
    for sp in slug_paths:
        slug = sp.stem
        latin, zh, gid = parse_species_head(sp)
        if has_species_morph(slug, gid) or has_fauna_caste_text(slug, gid):
            covered += 1
            continue
        if gid not in genus_cache:
            genus_cache[gid] = (MORPH_GENERA / f"{gid}.json").exists()
        if genus_cache[gid]:
            genus_fallback += 1
            status = "g"
        else:
            none_at_all += 1
            status = "n"
        items.append([slug, latin, zh, gid, status])

    uncovered = len(items)
    pct = round(covered * 100.0 / total, 1) if total else 0.0
    summary = {
        "total": total,
        "covered": covered,
        "uncovered": uncovered,
        "coverage_pct": pct,
        "genus_fallback": genus_fallback,
        "none_at_all": none_at_all,
    }
    public = {**summary, "items": items}
    return summary, public


def dump_summary(summary: dict) -> str:
    return json.dumps(summary, ensure_ascii=False, indent=2) + "\n"


def dump_public(public: dict) -> str:
    return json.dumps(public, ensure_ascii=False, separators=(",", ":")) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true", help="Write output JSON files")
    group.add_argument("--check", action="store_true", help="Check outputs are up to date")
    args = ap.parse_args()

    summary, public = build()
    s_text = dump_summary(summary)
    p_text = dump_public(public)

    if args.write:
        OUT_SUMMARY.parent.mkdir(parents=True, exist_ok=True)
        OUT_PUBLIC.parent.mkdir(parents=True, exist_ok=True)
        OUT_SUMMARY.write_text(s_text, encoding="utf-8", newline="\n")
        OUT_PUBLIC.write_text(p_text, encoding="utf-8", newline="\n")
        print(
            f"[morphology-coverage] wrote {summary['covered']}/{summary['total']} "
            f"({summary['coverage_pct']}%), uncovered={summary['uncovered']} "
            f"(genus={summary['genus_fallback']}, none={summary['none_at_all']})"
        )
        return 0

    errors = []
    for path, expected in ((OUT_SUMMARY, s_text), (OUT_PUBLIC, p_text)):
        if not path.exists():
            errors.append(f"missing {path.relative_to(ROOT)}")
        elif path.read_text(encoding="utf-8") != expected:
            errors.append(f"stale {path.relative_to(ROOT)}")
    if errors:
        for e in errors:
            print(f"[morphology-coverage] FAIL: {e}", file=sys.stderr)
        return 1
    print(
        f"[morphology-coverage] OK: {summary['covered']}/{summary['total']} "
        f"({summary['coverage_pct']}%), uncovered={summary['uncovered']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
