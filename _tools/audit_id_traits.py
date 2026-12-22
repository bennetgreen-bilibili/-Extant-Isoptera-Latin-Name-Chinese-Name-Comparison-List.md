#!/usr/bin/env python3
"""Quality audit & regression check for identification key traits.

Checks:
  1. Species traits schema consistency (every trait_id and state_id exists in species_characters.json).
  2. Multi-state conflict rate per single-valued species trait stays below strict thresholds.
  3. Genus modules schema consistency (every genus trait_id & state_id exists in its module).
  4. Caste coverage report across genus modules and species traits.

Usage:
  python _tools/audit_id_traits.py
  python _tools/audit_id_traits.py --strict
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repo_io import load_json  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
ID_KEY_DIR = ROOT / "_data" / "id_key"

# Traits where two states can legitimately co-occur in one species (e.g. T-mark + concolorous, hairy + papillose)
MULTI_ALLOWED_TRAITS = {
    "sp_a_pronotum_vs_head",
    "sp_a_wing_surface",
    "sp_s_head_sides",
    "sp_s_nasus_tube",
    # 肠瓣内垫常分两段（近端鳞状、远端网纹），同一标本可同时命中两态。
    "sp_w_ev_cushions",
}


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit identification key trait quality & schema consistency.")
    ap.add_argument("--strict", action="store_true", help="Exit non-zero if conflict thresholds or schema checks fail.")
    args = ap.parse_args()

    errors: list[str] = []

    # 1. Species traits validation
    sp_schema = load_json(ID_KEY_DIR / "species_characters.json")
    sp_chars = {c["id"]: c for c in sp_schema.get("characters", [])}
    sp_allowed = {cid: {s["id"] for s in c.get("states", [])} for cid, c in sp_chars.items()}
    sp_traits = load_json(ID_KEY_DIR / "species_traits.json")

    tot_cnt = Counter()
    multi_cnt = Counter()
    for slug, castes in sp_traits.items():
        for ck, kv in castes.items():
            for tid, vals in kv.items():
                if tid not in sp_chars:
                    errors.append(f"species {slug} [{ck}]: unknown trait_id '{tid}'")
                    continue
                bad = [v for v in vals if v not in sp_allowed[tid]]
                if bad:
                    errors.append(f"species {slug} [{ck}] {tid}: invalid state(s) {bad}")
                if ck in ("soldier", "alate", "worker"):
                    tot_cnt[tid] += 1
                    if len(vals) > 1:
                        multi_cnt[tid] += 1

    print("=== SPECIES TRAIT CONFLICT AUDIT (parent castes) ===")
    high_conflict = []
    for tid, tot in tot_cnt.most_common():
        mc = multi_cnt[tid]
        rate = mc / tot * 100
        if tid not in MULTI_ALLOWED_TRAITS and rate > 5.0:
            high_conflict.append((tid, mc, tot, rate))
            errors.append(f"high multi-state rate on single-valued trait {tid}: {mc}/{tot} ({rate:.1f}%)")
    if high_conflict:
        for tid, mc, tot, rate in high_conflict:
            print(f"  FAIL {tid:26s}: {mc}/{tot} ({rate:.1f}%)")
    else:
        max_sv = max(
            ((multi_cnt[t] / tot * 100, t, multi_cnt[t], tot)
             for t, tot in tot_cnt.items() if t not in MULTI_ALLOWED_TRAITS),
            default=(0.0, "-", 0, 0),
        )
        print(f"  PASS: All single-valued traits <= 5.0% multi-state rate (max: {max_sv[1]} {max_sv[2]}/{max_sv[3]} = {max_sv[0]:.1f}%).")

    # 2. Genus module & caste coverage audit
    print("\n=== GENUS MODULE CASTE COVERAGE ===")
    char_dir = ID_KEY_DIR / "characters"
    mod_by_fam = {}
    mod_by_sf = {}
    mod_schemas = {}
    for p in sorted(char_dir.glob("*.json")):
        m = load_json(p)
        mid = m["module_id"]
        mod_schemas[mid] = {c["id"]: c for c in m.get("characters", [])}
        if m.get("subfamily_id"):
            mod_by_sf[m["subfamily_id"]] = mid
        elif m.get("family_id"):
            mod_by_fam[m["family_id"]] = mid
        cc = Counter(c.get("caste") for c in m.get("characters", []))
        print(f"  {mid:22s}: S={cc.get('soldier',0):2d}  A={cc.get('alate',0):2d}  W={cc.get('worker',0):2d}  (total={sum(cc.values()):2d})")

    # 3. Validate per-genus JSON files against their module
    genera_dir = ID_KEY_DIR / "genera"
    checked_genera = 0
    for gp in sorted(genera_dir.glob("*.json")):
        gd = load_json(gp)
        gid = gd.get("genus_id", gp.stem)
        mid = mod_by_sf.get(gd.get("subfamily_id")) or mod_by_fam.get(gd.get("family_id"))
        if not mid or mid not in mod_schemas:
            continue
        checked_genera += 1
        schema = mod_schemas[mid]
        for tid, val in gd.get("traits", {}).items():
            if tid not in schema:
                errors.append(f"genus {gid} ({mid}): unknown trait_id '{tid}'")
                continue
            cdef = schema[tid]
            if cdef.get("type", "categorical") == "categorical":
                allowed = {s["id"] for s in cdef.get("states", [])}
                if not isinstance(val, list) or any(v not in allowed for v in val):
                    errors.append(f"genus {gid} ({mid}) {tid}: invalid categorical value {val}")
            else:
                if not (isinstance(val, list) and len(val) == 2 and all(isinstance(x, (int, float)) for x in val)):
                    errors.append(f"genus {gid} ({mid}) {tid}: invalid numeric range {val}")

    print(f"\nValidated {checked_genera} genus JSON files and {len(sp_traits)} species trait entries.")
    if errors:
        print(f"\nFound {len(errors)} error(s):", file=sys.stderr)
        for e in errors[:30]:
            print("  -", e, file=sys.stderr)
        return 1 if args.strict else 0
    print("OK: All schema & precision checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
