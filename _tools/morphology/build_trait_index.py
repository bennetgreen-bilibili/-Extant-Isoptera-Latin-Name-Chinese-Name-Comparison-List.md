#!/usr/bin/env python3
"""Build per-trait morphology indexes for the public API and the on-site AI search.

Reads the per-species records written by `_tools/morphology/build_traits.py`
and writes one compact JSON per trait:

    api/v1/morphology/<trait>.json

Each entry keeps the verbatim sentences (truncated to a readable length) plus
the basis: `species` when the description is species-specific, `genus` when the
record only carries the genus-level description. Consumers must present the
basis: a genus-level sentence describes the genus, not necessarily that species.

Usage:
  python _tools/morphology/build_trait_index.py --write
  python _tools/morphology/build_trait_index.py --check
  python _tools/morphology/build_trait_index.py --stats
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "_tools"))

from morphology.build_traits import TRAITS, OUT_DATA  # noqa: E402

DATA_DIR = ROOT / "_data" / OUT_DATA
OUT_DIR = ROOT / "api" / "v1" / "morphology"
SITE = "https://termite-extant-isoptera.org"
API_VERSION = "1"
MAX_TEXT = 220  # 每个特性的截断长度：保留完整句子，便于核对

CASTE_ORDER = ("soldier", "worker", "alate", "nymph")


def meta() -> tuple[str, str]:
    path = ROOT / "dataset" / "data" / "isoptera-taxonomy.json"
    if not path.is_file():
        return "", ""
    tax = json.loads(path.read_text(encoding="utf-8"))
    return str(tax.get("version") or ""), str(tax.get("dateModified") or "")


def compact_text(sentences: list[str], limit: int = MAX_TEXT) -> str:
    out = []
    used = 0
    for sentence in sentences:
        if used and used + len(sentence) > limit:
            break
        out.append(sentence)
        used += len(sentence)
    return "".join(out).strip()


def collect() -> dict[str, list[dict]]:
    buckets: dict[str, list[dict]] = {key: [] for key in TRAITS}
    for path in sorted(DATA_DIR.glob("*/*.json")):
        record = json.loads(path.read_text(encoding="utf-8"))
        if record.get("status") != "ok" or not record.get("castes"):
            continue
        slug = path.stem
        latin = record.get("latin") or slug
        zh = record.get("zh") or ""
        genus = record.get("genus") or ""
        basis = record.get("basis") or "species"
        for key in TRAITS:
            sentences: list[str] = []
            castes: list[str] = []
            for caste in CASTE_ORDER:
                found = (record["castes"].get(caste) or {}).get(key) or []
                if found:
                    castes.append(caste)
                    for sentence in found:
                        if sentence not in sentences:
                            sentences.append(sentence)
            if not sentences:
                continue
            buckets[key].append({
                "s": slug,
                "z": zh,
                "l": latin,
                "g": genus,
                "b": basis,
                "c": castes,
                "t": compact_text(sentences),
            })
    for key in buckets:
        buckets[key].sort(key=lambda item: (item["l"] or "").lower())
    return buckets


def render(buckets: dict[str, list[dict]]) -> dict[str, str]:
    version, date_modified = meta()
    files = {}
    for key, entries in buckets.items():
        label = TRAITS[key][0]
        payload = {
            "apiVersion": API_VERSION,
            "version": version,
            "dateModified": date_modified,
            "baseUrl": f"{SITE}/api/v1/",
            "trait": key,
            "label": label,
            "count": len(entries),
            "note": "b=species 为种级记录；b=genus 为该属的属级描述，不能直接当作该种的自有特征。",
            "entries": entries,
        }
        files[f"morphology/{key}.json"] = json.dumps(
            payload, ensure_ascii=False, indent=1, sort_keys=True
        ) + "\n"
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="生成 api/v1/morphology/<trait>.json")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    group.add_argument("--stats", action="store_true")
    args = parser.parse_args()

    if not DATA_DIR.is_dir():
        print(f"[trait-index] 缺少 {DATA_DIR.relative_to(ROOT).as_posix()}/，先跑 build_traits.py --write", file=sys.stderr)
        return 2

    buckets = collect()
    files = render(buckets)
    if args.stats:
        total = sum(len(v) for v in buckets.values())
        print(f"[trait-index] {len(buckets)} 个特性，{total} 条记录")
        for key in sorted(buckets, key=lambda k: -len(buckets[k])):
            print(f"  {key:14s} {TRAITS[key][0]:8s} {len(buckets[key]):5d}")
        return 0

    if args.check:
        missing = []
        for rel, text in files.items():
            path = ROOT / "api" / "v1" / rel
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                missing.append(rel)
        if missing:
            print(f"[trait-index] 与生成结果不一致：{len(missing)} 个文件，跑 --write", file=sys.stderr)
            return 2
        print(f"[trait-index] api/v1/morphology 与生成结果一致（{len(files)} 个文件）")
        return 0

    for rel, text in files.items():
        path = ROOT / "api" / "v1" / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    print(f"[trait-index] 写入 {len(files)} 个文件到 {OUT_DIR.relative_to(ROOT).as_posix()}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
