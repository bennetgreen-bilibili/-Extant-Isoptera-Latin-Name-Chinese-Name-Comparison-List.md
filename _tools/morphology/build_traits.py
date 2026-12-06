#!/usr/bin/env python3
"""Build structured morphology traits for every species page.

Source text (already curated, never generated):
  _data/morphology_species/<genus>/<slug>.json   sections labelled 兵蚁/工蚁/有翅成虫/若虫/鉴别要点
  _data/fauna_species/<genus>/<slug>.json        soldier/alate/worker/nymph paragraphs (Fauna Sinica)
  _data/morphology_genera/<genus>.json           genus-level sections, used as labelled fallback

Output:
  _data/morphology_traits/<genus>/<slug>.json
    {latin, zh, genus, basis: species|genus|none, status: ok|no_source,
     castes: {soldier:{head:[...], pronotum:[...]}, ...}, diagnosis:[...],
     source: {...} }

Traits are verbatim sentences picked from the source by explicit anatomical terms, so
every string can be checked against the source.  No sentence is rewritten here; the
optional --llm pass only compresses the picked sentences into a short value and keeps
the sentence list as its quote.

Usage:
  python _tools/morphology/build_traits.py --stats
  python _tools/morphology/build_traits.py --write [--limit N] [--only slug]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "_tools"))
import shard_io  # noqa: E402

OUT_DATA = "morphology_traits"

# trait key -> (label, regex).  Order matters only for reporting.
TRAITS = {
    "head":       ("头部",   r"头部|头壳|头长|头宽|头高|头形|头呈|头顶|头背|头侧|头后|头前|头近|头矩|头卵|头圆|头方|头扁|头的|头色|头草|头黄|头褐|头深|头淡|头较|头略"),
    "fontanelle": ("囟",     r"囟"),
    "antennae":   ("触角",   r"触角"),
    "labrum":     ("上唇",   r"上唇"),
    "mandibles":  ("上颚",   r"上颚|大颚|颚齿"),
    "postmentum": ("后颏",   r"后颏|下颚须|下唇须"),
    "pronotum":   ("前胸背板", r"前胸背板|前胸"),
    "legs":       ("足",     r"胫节|跗节|后足|前足|中足|爪|腿"),
    "wings":      ("翅",     r"翅"),
    "eyes":       ("眼",     r"复眼|单眼|眼径|眼面"),
    "pilosity":   ("毛被",   r"毛被|被毛|生毛|毛序|刚毛|细毛"),
    "color":      ("颜色",   r"颜色|色泽|体色|浅褐|深褐|淡黄|草黄|黄褐|黑褐|红褐|暗褐|暗黄|淡褐|灰褐|棕褐|栗褐|色"),
    "measurements": ("量度", r"量度|体长|mm|毫米|头宽|头长|前翅长"),
}

CASTE_LABELS = {
    "兵蚁": "soldier", "soldier": "soldier",
    "工蚁": "worker", "worker": "worker",
    "有翅成虫": "alate", "alate": "alate", "成虫": "alate", "imago": "alate",
    "若虫": "nymph", "nymph": "nymph",
}
FAUNA_KEYS = {"soldier": "soldier", "alate": "alate", "worker": "worker", "nymph": "nymph"}
SENT_SPLIT = re.compile(r"(?<=[。！？；;!?])|\n+")


def clean(t: str) -> str:
    return re.sub(r"\s+", " ", t or "").strip()


def sentences(text: str) -> list[str]:
    out = []
    for s in SENT_SPLIT.split(text or ""):
        s = clean(s)
        if len(s) >= 6:
            out.append(s)
    return out


def classify(sent: str) -> list[str]:
    """一句话归到命中次数最多的特性；并列时最多保留两个，避免颜色句被记成触角句。"""
    scored = []
    for key, (_, pat) in TRAITS.items():
        hits = len(re.findall(pat, sent))
        if hits:
            scored.append((hits, key))
    if not scored:
        return []
    best = max(hits for hits, _ in scored)
    keys = [key for hits, key in scored if hits == best]
    # a sentence that is only a measurement goes to measurements alone
    if "measurements" in keys and len(keys) > 1 and not re.search(r"[^\d\s.,，。；;：:（）()—\-~～至]", sent):
        keys = ["measurements"]
    return keys[:2]


def add(caste: dict, sent: str) -> None:
    for key in classify(sent):
        bucket = caste.setdefault(key, [])
        if sent not in bucket and len(bucket) < 12:
            bucket.append(sent)


def from_sections(sections: list[dict]) -> tuple[dict, list[str]]:
    castes: dict = {}
    diagnosis: list[str] = []
    for sec in sections or []:
        label = clean(sec.get("label", ""))
        text = sec.get("text", "")
        ck = CASTE_LABELS.get(label)
        if ck is None:
            if any(k in label for k in ("鉴别", "区别", "比较", "备注", "其他", "说明")):
                for s in sentences(text):
                    if s not in diagnosis and len(diagnosis) < 12:
                        diagnosis.append(s)
            continue
        castes.setdefault(ck, {})
        for s in sentences(text):
            add(castes[ck], s)
    return castes, diagnosis


def species_meta(slug: str) -> dict:
    p = ROOT / "_species" / f"{slug}.md"
    head = p.read_text(encoding="utf-8")[:4000]
    def fm(key):
        m = re.search(rf'^{key}: "?(.*?)"?$', head, re.M)
        return m.group(1) if m else ""
    return {
        "latin": fm("latin"),
        "zh": fm("zh"),
        "genus": fm("genus_id") or (fm("latin").split(" ")[0].lower() if fm("latin") else slug.split("-")[0]),
    }


def morph_file(slug: str, genus: str):
    p = ROOT / "_data/morphology_species" / genus / f"{slug}.json"
    if not p.exists():
        p = ROOT / "_data/morphology_species" / "_orphan" / f"{slug}.json"
    return p if p.exists() else None


def fauna_file(slug: str, genus: str):
    p = ROOT / "_data/fauna_species" / genus / f"{slug}.json"
    if not p.exists():
        p = ROOT / "_data/fauna_species" / "_orphan" / f"{slug}.json"
    return p if p.exists() else None


def genus_file(genus: str):
    p = ROOT / "_data/morphology_genera" / f"{genus}.json"
    return p if p.exists() else None


def build_one(slug: str) -> dict:
    meta = species_meta(slug)
    genus = meta["genus"]
    rec = {"latin": meta["latin"], "zh": meta["zh"], "genus": genus}

    p = morph_file(slug, genus)
    if p:
        d = json.loads(p.read_text(encoding="utf-8"))
        castes, diagnosis = from_sections(d.get("sections"))
        src = (d.get("sources") or ([d["source"]] if d.get("source") else [{}]))[0]
        rec.update({"basis": "species", "status": "ok" if castes else "no_source",
                    "castes": castes, "diagnosis": diagnosis,
                    "source": {k: src.get(k) for k in ("id", "citation", "locator") if src.get(k)}})
        return rec

    p = fauna_file(slug, genus)
    if p:
        d = json.loads(p.read_text(encoding="utf-8"))
        castes: dict = {}
        for k, ck in FAUNA_KEYS.items():
            txt = d.get(k) or ""
            if not txt:
                continue
            castes.setdefault(ck, {})
            for s in sentences(txt):
                add(castes[ck], s)
        rec.update({"basis": "species", "status": "ok" if castes else "no_source",
                    "castes": castes, "diagnosis": sentences(d.get("taxonomy_note") or "")[:8],
                    "source": {"citation": "《中国动物志·昆虫纲 第十七卷 等翅目》（黄复生等，2000）",
                               "locator": d.get("book_ref") or ""}})
        return rec

    gp = genus_file(genus)
    if gp:
        d = json.loads(gp.read_text(encoding="utf-8"))
        castes, diagnosis = from_sections(d.get("sections"))
        src = (d.get("sources") or ([d["source"]] if d.get("source") else [{}]))[0]
        rec.update({"basis": "genus", "status": "ok" if castes else "no_source",
                    "castes": castes, "diagnosis": diagnosis,
                    "source": {k: src.get(k) for k in ("id", "citation", "locator") if src.get(k)}})
        return rec

    rec.update({"basis": "none", "status": "no_source", "castes": {}, "diagnosis": [], "source": {}})
    return rec


def all_slugs() -> list[str]:
    return sorted(p.stem for p in (ROOT / "_species").glob("*.md"))


def save(slug: str, rec: dict) -> None:
    genus = rec["genus"]
    d = ROOT / "_data" / OUT_DATA / genus
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{slug}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1, sort_keys=True),
                                    encoding="utf-8", newline="")


def stats(records: dict) -> None:
    from collections import Counter
    c = Counter((r["basis"], r["status"]) for r in records.values())
    trait_count = Counter()
    for r in records.values():
        for caste, bucket in (r.get("castes") or {}).items():
            for k in bucket:
                trait_count[k] += 1
    print("records", len(records))
    for k, v in sorted(c.items()):
        print(f"  {k[0]:7s} {k[1]:9s} {v}")
    print("trait coverage (records with the trait):")
    for k, v in trait_count.most_common():
        print(f"  {k:12s} {v}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only", default="")
    args = ap.parse_args()

    slugs = all_slugs()
    if args.only:
        slugs = [s for s in slugs if s == args.only]
    if args.limit:
        slugs = slugs[: args.limit]

    records = {}
    for i, slug in enumerate(slugs, 1):
        rec = build_one(slug)
        records[slug] = rec
        if args.write:
            save(slug, rec)
        if i % 200 == 0:
            print(f"  {i}/{len(slugs)}", file=sys.stderr)
    if args.stats or not args.write:
        stats(records)
    print(f"done {len(records)} species" + (" (written)" if args.write else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
