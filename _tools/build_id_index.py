#!/usr/bin/env python3
"""Compile interactive identification key static JSON bundles.

Sources (hand-curated / upstream):
  _data/id_key/characters/<module>.json
  _data/id_key/geo_adjacency.json
  _data/id_key/genera/<genus_id>.json
  _data/taxonomy.json
  _data/fauna_keys.json
  _data/fauna_genera.json
  _data/fauna_measure_terms.json
  _data/morphology_genera/<genus_id>.json
  _data/fauna_measurements/<genus_id>/<slug>.json
  _data/morphology_species/<genus_id>/<slug>.json
  _data/fauna_species/<genus_id>/<slug>.json
  _data/species_photos/species/<genus_id>.json
  _species/<slug>.md

Derived outputs (for client-side assets/identify.js):
  data/id-core.json
  data/id-modules/<module_id>.json
  data/id-species/<genus_id>.json

Usage:
  python _tools/build_id_index.py --write
  python _tools/build_id_index.py --check
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repo_io import load_json, parse_front_matter  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
ID_KEY_DIR = ROOT / "_data" / "id_key"
OUT_CORE = ROOT / "data" / "id-core.json"
OUT_MODULES_DIR = ROOT / "data" / "id-modules"
OUT_SPECIES_DIR = ROOT / "data" / "id-species"

REALM_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("oriental", re.compile(
        r"oriental|indomalay|southeast asia|south asia|india|sri lanka|china|taiwan|hainan|yunnan|guangdong|guangxi|fujian|"
        r"vietnam|thailand|myanmar|burma|laos|cambodia|malaysia|sarawak|sabah|borneo|indonesia|sumatra|java|sulawesi|"
        r"philippines|bangladesh|nepal|bhutan|pakistan|singapore|brunei|hong kong|macau|ryukyu|东洋|东南亚|中国|印度|马来|印尼|菲律宾|越南|泰国|缅甸",
        re.I,
    )),
    ("palearctic", re.compile(
        r"palearctic|palaearctic|europe|mediterranean|france|spain|italy|greece|portugal|turkey|cyprus|israel|syria|"
        r"lebanon|jordan|iran|iraq|afghanistan|japan|korea|northern china|shaanxi|canary|madeira|morocco|algeria|tunisia|egypt|libya|古北|欧洲|地中海|日本|韩国",
        re.I,
    )),
    ("afrotropical", re.compile(
        r"afrotropical|ethiopian|africa|kenya|tanzania|uganda|congo|zaire|cameroon|gabon|ghana|nigeria|senegal|ivory coast|"
        r"côte d'ivoire|sierra leone|liberia|angola|zambia|zimbabwe|mozambique|south africa|namibia|botswana|ethiopia|somalia|sudan|malawi|rwanda|togo|benin|非洲",
        re.I,
    )),
    ("malagasy", re.compile(
        r"malagasy|madagascar|comoros|seychelles|mauritius|réunion|reunion|aldabra|tromelin|马达加斯加|毛里求斯|塞舌尔|留尼汪",
        re.I,
    )),
    ("australian", re.compile(
        r"australian|australia|queensland|new south wales|victoria|tasmania|northern territory|western australia|papua|new guinea|new zealand|lord howe|thursday island|澳洲|澳大利亚|新几内亚|新西兰",
        re.I,
    )),
    ("oceanian", re.compile(
        r"oceanian|pacific|hawaii|fiji|samoa|tonga|vanuatu|new caledonia|solomon|guam|micronesia|polynesia|marquesas|tahiti|society islands|galapagos|galápagos|kiribati|cook islands|大洋洲|太平洋|夏威夷|斐济|萨摩亚",
        re.I,
    )),
    ("nearctic", re.compile(
        r"nearctic|united states|\busa\b|\bu\.s\.a\.|california|arizona|texas|florida|nevada|utah|new mexico|georgia|virginia|canada|baja california|sonora|northern mexico|新北|美国|加拿大",
        re.I,
    )),
    ("neotropical", re.compile(
        r"neotropical|south america|central america|caribbean|west indies|antilles|mexico|guatemala|belize|honduras|nicaragua|"
        r"costa rica|panama|colombia|venezuela|ecuador|peru|bolivia|brazil|paraguay|uruguay|argentina|chile|guyana|suriname|"
        r"trinidad|tobago|cuba|jamaica|puerto rico|hispaniola|dominican|haiti|bahamas|barbados|martinique|guadeloupe|新热带|南美|中美|加勒比|巴西|墨西哥|哥斯达黎加|巴拿马|哥伦比亚|秘鲁|委内瑞拉",
        re.I,
    )),
]

PROVINCE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("cn-yunnan", re.compile(r"\byunnan\b|云南", re.I)),
    ("cn-hainan", re.compile(r"\bhainan\b|海南", re.I)),
    ("cn-guangdong", re.compile(r"\bguangdong\b|\bkwangtung\b|\bhong kong\b|\bmacau\b|\bmacao\b|广东|香港|澳门", re.I)),
    ("cn-guangxi", re.compile(r"\bguangxi\b|\bkwangsi\b|广西", re.I)),
    ("cn-fujian", re.compile(r"\bfujian\b|\bfukien\b|福建", re.I)),
    ("cn-taiwan", re.compile(r"\btaiwan\b|\bformosa\b|台湾|臺灣", re.I)),
    ("cn-zhejiang", re.compile(r"\bzhejiang\b|\bchekiang\b|浙江", re.I)),
    ("cn-jiangxi", re.compile(r"\bjiangxi\b|\bkiangsi\b|江西", re.I)),
    ("cn-hunan", re.compile(r"\bhunan\b|湖南", re.I)),
    ("cn-guizhou", re.compile(r"\bguizhou\b|\bkweichow\b|贵州", re.I)),
    ("cn-sichuan", re.compile(r"\bsichuan\b|\bszechwan\b|四川", re.I)),
    ("cn-chongqing", re.compile(r"\bchongqing\b|\bchungking\b|重庆", re.I)),
    ("cn-hubei", re.compile(r"\bhubei\b|\bhupeh\b|湖北", re.I)),
    ("cn-anhui", re.compile(r"\banhui\b|\banhwei\b|安徽", re.I)),
    ("cn-jiangsu", re.compile(r"\bjiangsu\b|\bkiangsu\b|\bshanghai\b|江苏|上海", re.I)),
    ("cn-tibet", re.compile(r"\btibet\b|\bxizang\b|西藏", re.I)),
    ("cn-shaanxi", re.compile(r"\bshaanxi\b|\bshensi\b|陕西", re.I)),
]

NUM_RE = re.compile(r"\d+(?:\.\d+)?")


def extract_geo(text: str) -> tuple[list[str], list[str]]:
    realms = [rid for rid, pat in REALM_PATTERNS if pat.search(text)]
    provinces = [pid for pid, pat in PROVINCE_PATTERNS if pat.search(text)]
    if provinces and "oriental" not in realms:
        # Most southern Chinese provinces are Oriental; Shaanxi is Palearctic
        if any(p != "cn-shaanxi" for p in provinces):
            realms.append("oriental")
    return sorted(set(realms)), sorted(set(provinces))


def parse_range(val: str) -> list[float] | None:
    nums = [float(x) for x in NUM_RE.findall(val or "")]
    if not nums:
        return None
    if len(nums) == 1:
        return [nums[0], nums[0]]
    return [min(nums[0], nums[-1]), max(nums[0], nums[-1])]


def detect_subcaste(caste: str, tbl: dict) -> str:
    if caste != "soldier":
        return caste
    lbl = f"{tbl.get('label_zh', '')} {tbl.get('label_en', '')} {tbl.get('heading', '')}"
    has_maj = bool(re.search(r"大(?:型)?兵|major\s+soldier", lbl, re.I))
    has_min = bool(re.search(r"小(?:型)?兵|minor\s+soldier", lbl, re.I))
    has_med = bool(re.search(r"中(?:型)?兵|medium\s+soldier", lbl, re.I))
    # Only assign specific subcaste when the table is for one morph, not combined "大、小兵蚁"
    if has_maj and not has_min and not has_med:
        return "soldier_major"
    if has_min and not has_maj and not has_med:
        return "soldier_minor"
    if has_med and not has_maj and not has_min:
        return "soldier_medium"
    return caste


def load_species_measurements(
    genus_id: str,
    slug: str,
    supplement: dict[str, dict[str, list[float]]] | None = None,
) -> dict[str, dict[str, list[float]]]:
    out: dict[str, dict[str, list[float]]] = {}
    p = ROOT / "_data" / "fauna_measurements" / genus_id / f"{slug}.json"
    if p.exists():
        d = load_json(p)
        for tbl in d.get("tables", []):
            base_caste = tbl.get("caste") or "other"
            sub_caste = detect_subcaste(base_caste, tbl)
            targets = [sub_caste] if sub_caste == base_caste else [sub_caste, base_caste]
            for row in tbl.get("rows", []):
                key = row.get("key")
                rng = parse_range(row.get("value") or row.get("mean") or "")
                if not key or rng is None:
                    continue
                for tgt in targets:
                    bucket = out.setdefault(tgt, {})
                    if key in bucket:
                        bucket[key] = [min(bucket[key][0], rng[0]), max(bucket[key][1], rng[1])]
                    else:
                        bucket[key] = rng
    # Supplement missing caste/terms from regex-extracted species_measurements.json
    # (Fauna Sinica hand-curated tables always take precedence)
    if supplement:
        for caste, kv in supplement.items():
            bucket = out.setdefault(caste, {})
            for key, rng in kv.items():
                if key not in bucket:
                    bucket[key] = rng
    return out


def smart_truncate(text: str, limit: int = 360) -> str:
    s = re.sub(r"\s+", " ", str(text or "")).strip()
    if len(s) <= limit:
        return s
    head = s[:limit]
    # Prefer cutting at the last complete sentence or semicolon boundary (>= 55% of limit)
    min_cut = int(limit * 0.55)
    for sep in ("。", "；", ". ", "; "):
        pos = head.rfind(sep)
        if pos >= min_cut:
            return head[:pos + len(sep)].rstrip() + "…"
    for sep in ("，", ", "):
        pos = head.rfind(sep)
        if pos >= min_cut:
            return head[:pos].rstrip() + "…"
    return head.rstrip() + "…"


def load_species_snippets(genus_id: str, slug: str) -> dict[str, str]:
    snippets: dict[str, str] = {}
    fs = ROOT / "_data" / "fauna_species" / genus_id / f"{slug}.json"
    if fs.exists():
        d = load_json(fs)
        for k in ("soldier", "alate", "worker"):
            if d.get(k):
                snippets[k] = smart_truncate(d[k], 360)
    ms = ROOT / "_data" / "morphology_species" / genus_id / f"{slug}.json"
    if ms.exists():
        d = load_json(ms)
        label_map = {
            "兵蚁": "soldier",
            "大兵蚁": "soldier_major",
            "小兵蚁": "soldier_minor",
            "中兵蚁": "soldier_medium",
            "大型兵蚁": "soldier_major",
            "小型兵蚁": "soldier_minor",
            "中型兵蚁": "soldier_medium",
            "有翅成虫": "alate",
            "成虫": "alate",
            "工蚁": "worker",
            "拟工蚁": "worker",
            "假工蚁": "worker",
            "若虫": "worker",
            "鉴别要点": "diagnosis",
            "其他": "diagnosis",
            "生物学与巢穴": "biology",
        }
        for sec in d.get("sections", []):
            ck = label_map.get(sec.get("label", ""))
            if ck and ck not in snippets and sec.get("text"):
                snippets[ck] = smart_truncate(sec["text"], 360)
        # Build combined soldier snippet when only major/minor sections exist
        if "soldier" not in snippets:
            parts = []
            if snippets.get("soldier_major"):
                parts.append("【大兵】" + smart_truncate(snippets["soldier_major"], 140))
            if snippets.get("soldier_medium"):
                parts.append("【中兵】" + smart_truncate(snippets["soldier_medium"], 110))
            if snippets.get("soldier_minor"):
                parts.append("【小兵】" + smart_truncate(snippets["soldier_minor"], 140))
            if parts:
                snippets["soldier"] = " ".join(parts)
    return snippets


def load_species_snippets_es(genus_id: str, slug: str) -> dict[str, str]:
    """Spanish snippets, mirroring load_species_snippets: fauna texts first, then sections."""
    out: dict[str, str] = {}
    fs = ROOT / "_data" / "fauna_species" / genus_id / f"{slug}.json"
    if fs.exists():
        fd = load_json(fs)
        for k in ("soldier", "alate", "worker"):
            txt = fd.get(k + "_es") or ""
            if txt:
                out[k] = smart_truncate(txt, 360)
    ms = ROOT / "_data" / "morphology_species" / genus_id / f"{slug}.json"
    if not ms.exists():
        return out
    d = load_json(ms)
    label_map = {
        "兵蚁": "soldier",
        "大兵蚁": "soldier_major",
        "小兵蚁": "soldier_minor",
        "中兵蚁": "soldier_medium",
        "大型兵蚁": "soldier_major",
        "小型兵蚁": "soldier_minor",
        "中型兵蚁": "soldier_medium",
        "有翅成虫": "alate",
        "成虫": "alate",
        "工蚁": "worker",
        "拟工蚁": "worker",
        "假工蚁": "worker",
        "若虫": "worker",
        "鉴别要点": "diagnosis",
        "其他": "diagnosis",
    }
    for sec in d.get("sections", []):
        ck = label_map.get(sec.get("label", ""))
        txt = sec.get("es") or ""
        if ck and ck not in out and txt:
            out[ck] = smart_truncate(txt, 360)
    if "soldier" not in out:
        parts = []
        for k, tag, lim in (("soldier_major", "【mayor】", 140), ("soldier_medium", "【medio】", 110), ("soldier_minor", "【menor】", 140)):
            if out.get(k):
                parts.append(tag + smart_truncate(out[k], lim))
        if parts:
            out["soldier"] = " ".join(parts)
    if "soldier" not in out:
        fd = load_json(fs) if fs.exists() else {}
        parts = []
        for k, tag, lim in (("soldier_major_es", "【mayor】", 140), ("soldier_medium_es", "【medio】", 110), ("soldier_minor_es", "【menor】", 140)):
            if fd.get(k):
                parts.append(tag + smart_truncate(fd[k], lim))
        if parts:
            out["soldier"] = " ".join(parts)
    return out


def compute_species_desc_tier(
    genus_id: str,
    slug: str,
    meas: dict[str, dict[str, list[float]]],
    snippets: dict[str, str],
) -> tuple[str, int]:
    """Classify species-level description completeness: 'full' | 'partial' | 'none'."""
    total_chars = 0
    morph_sections = 0
    morph_labels = {"兵蚁", "大兵蚁", "小兵蚁", "中兵蚁", "大型兵蚁", "小型兵蚁", "中型兵蚁", "有翅成虫", "成虫", "工蚁", "拟工蚁", "假工蚁", "若虫", "鉴别要点"}
    fs = ROOT / "_data" / "fauna_species" / genus_id / f"{slug}.json"
    if fs.exists():
        d = load_json(fs)
        for k in ("soldier", "alate", "worker", "soldier_major", "soldier_minor"):
            txt = str(d.get(k) or "").strip()
            if txt:
                total_chars += len(txt)
                morph_sections += 1
    ms = ROOT / "_data" / "morphology_species" / genus_id / f"{slug}.json"
    if ms.exists():
        d = load_json(ms)
        for sec in d.get("sections", []):
            txt = str(sec.get("text") or "").strip()
            if not txt:
                continue
            total_chars += len(txt)
            if sec.get("label", "") in morph_labels:
                morph_sections += 1
    if total_chars == 0:
        return ("none", 0)
    has_meas = any(bool(v) for v in meas.values())
    if morph_sections >= 2 and total_chars >= 120:
        return ("full", total_chars)
    if morph_sections >= 1 and (total_chars >= 180 or (has_meas and total_chars >= 100)):
        return ("full", total_chars)
    return ("partial", total_chars)


def load_genus_photos(genus_id: str) -> dict[str, str]:
    p = ROOT / "_data" / "species_photos" / "species" / f"{genus_id}.json"
    if not p.exists():
        return {}
    d = load_json(p)
    out: dict[str, str] = {}
    if isinstance(d, dict):
        for latin, items in d.items():
            if isinstance(items, list) and items:
                src = items[0].get("src") if isinstance(items[0], dict) else None
                if src:
                    out[latin] = src
    return out


def load_genus_summary(genus_id: str, fauna_genera: dict) -> dict[str, str]:
    summary: dict[str, str] = {}
    fg = fauna_genera.get(f"/genus/{genus_id}/")
    if fg:
        if fg.get("diagnosis"):
            summary["zh-CN"] = smart_truncate(fg["diagnosis"], 280)
        elif fg.get("soldier"):
            summary["zh-CN"] = smart_truncate(fg["soldier"], 240)
        if fg.get("en"):
            summary["en"] = smart_truncate(fg["en"], 280)
    mg = ROOT / "_data" / "morphology_genera" / f"{genus_id}.json"
    if mg.exists():
        d = load_json(mg)
        for sec in d.get("sections", []):
            if sec.get("label") == "鉴别要点" and "zh-CN" not in summary:
                summary["zh-CN"] = smart_truncate(sec.get("text", ""), 280)
        if "zh-CN" not in summary and d.get("sections"):
            summary["zh-CN"] = smart_truncate(d["sections"][0].get("text", ""), 240)
    return summary


def build_all() -> dict[Path, str]:
    taxonomy = load_json(ROOT / "_data" / "taxonomy.json")
    fauna_genera = load_json(ROOT / "_data" / "fauna_genera.json")
    measure_terms = load_json(ROOT / "_data" / "fauna_measure_terms.json")
    geo_adj = load_json(ID_KEY_DIR / "geo_adjacency.json")
    species_by_genus = load_json(ROOT / "_data" / "species_by_genus.json")
    sup_meas_path = ID_KEY_DIR / "species_measurements.json"
    sup_meas_all = load_json(sup_meas_path) if sup_meas_path.exists() else {}
    sp_chars_path = ID_KEY_DIR / "species_characters.json"
    sp_chars = load_json(sp_chars_path).get("characters", []) if sp_chars_path.exists() else []
    sp_traits_path = ID_KEY_DIR / "species_traits.json"
    sp_traits_all = load_json(sp_traits_path) if sp_traits_path.exists() else {}

    genera_by_id = {g["id"]: g for g in taxonomy.get("genera", [])}
    fams_by_id = {f["id"]: f for f in taxonomy.get("families", [])}
    subfams_by_id = {sf["id"]: sf for sf in taxonomy.get("subfamilies", [])}
    tramp_set = set(geo_adj.get("tramp_genera", []))

    # Pre-aggregate realms/provinces/species counts per family & subfamily for higher_taxa module
    taxon_realms: dict[str, set[str]] = {}
    taxon_provinces: dict[str, set[str]] = {}
    taxon_sp_counts: dict[str, int] = {}
    for g in taxonomy.get("genera", []):
        gid = g["id"]
        fid = g.get("family")
        sfid = g.get("subfamily")
        sp_list = species_by_genus.get(gid, [])
        if fid:
            taxon_sp_counts[fid] = taxon_sp_counts.get(fid, 0) + len(sp_list)
        if sfid:
            taxon_sp_counts[sfid] = taxon_sp_counts.get(sfid, 0) + len(sp_list)
        for sp in sp_list:
            slug = sp["slug"] if isinstance(sp, dict) else str(sp)
            sp_md = ROOT / "_species" / f"{slug}.md"
            if not sp_md.exists():
                continue
            fm = parse_front_matter(sp_md)
            geo_text = " ".join([fm.get("distribution_en", ""), fm.get("distribution_zh", ""), fm.get("type_locality", "")])
            rs, ps = extract_geo(geo_text)
            if fid:
                taxon_realms.setdefault(fid, set()).update(rs)
                taxon_provinces.setdefault(fid, set()).update(ps)
            if sfid:
                taxon_realms.setdefault(sfid, set()).update(rs)
                taxon_provinces.setdefault(sfid, set()).update(ps)

    # Load all character modules
    char_dir = ID_KEY_DIR / "characters"
    modules_meta = []
    outputs: dict[Path, str] = {}

    for mod_path in sorted(char_dir.glob("*.json")):
        mod_doc = load_json(mod_path)
        mod_id = mod_doc["module_id"]
        family_id = mod_doc.get("family_id")
        subfamily_id = mod_doc.get("subfamily_id")

        # Select genera belonging to this module (subfamily_id takes precedence over family_id)
        if subfamily_id:
            target_genera = [g for g in taxonomy.get("genera", []) if g.get("subfamily") == subfamily_id]
        else:
            target_genera = [g for g in taxonomy.get("genera", []) if family_id and g.get("family") == family_id]
        target_genera.sort(key=lambda x: x["latin"])

        genera_rows = []
        encoded_count = 0
        species_total = 0

        for g in target_genera:
            gid = g["id"]
            g_file = ID_KEY_DIR / "genera" / f"{gid}.json"
            if g_file.exists():
                g_doc = load_json(g_file)
            else:
                g_doc = {
                    "genus_id": gid,
                    "family_id": g.get("family"),
                    "status": "unencoded",
                    "sources": [],
                    "notes": {},
                    "traits": {},
                }
            if g_doc.get("status") != "unencoded" and g_doc.get("traits"):
                encoded_count += 1

            # Build species bundle for this genus and aggregate genus geo
            sp_list = species_by_genus.get(gid, [])
            species_total += len(sp_list)
            photos_map = load_genus_photos(gid)

            g_realms: set[str] = set()
            g_provinces: set[str] = set()
            sp_rows = []

            for sp in sp_list:
                slug = sp["slug"] if isinstance(sp, dict) else str(sp)
                sp_md = ROOT / "_species" / f"{slug}.md"
                if not sp_md.exists():
                    continue
                fm = parse_front_matter(sp_md)
                latin = fm.get("latin", slug)
                zh = fm.get("zh", "")
                dist_zh = fm.get("distribution_zh", "")
                dist_en = fm.get("distribution_en", "")
                type_loc = fm.get("type_locality", "")
                geo_text = " ".join([dist_en, dist_zh, type_loc])
                realms, provinces = extract_geo(geo_text)
                g_realms.update(realms)
                g_provinces.update(provinces)

                meas = load_species_measurements(gid, slug, sup_meas_all.get(slug))
                snippets = load_species_snippets(gid, slug)
                snippets_es = load_species_snippets_es(gid, slug)
                desc_tier, desc_chars = compute_species_desc_tier(gid, slug, meas, snippets)
                photo = photos_map.get(latin)

                sp_entry = {
                    "slug": slug,
                    "latin": latin,
                    "zh": zh,
                    "author_year": fm.get("author_year", ""),
                    "type_locality": type_loc,
                    "dist_zh": dist_zh,
                    "dist_en": dist_en,
                    "realms": realms,
                    "provinces": provinces,
                    "measurements": meas,
                    "snippets": snippets,
                    "desc_tier": desc_tier,
                }
                if desc_chars > 0:
                    sp_entry["desc_chars"] = desc_chars
                if snippets_es:
                    sp_entry["snippets_es"] = snippets_es
                sp_traits = sp_traits_all.get(slug)
                sp_morphs = [
                    m for m in ("major", "medium", "minor")
                    if f"soldier_{m}" in meas
                    or f"soldier_{m}" in snippets
                    or (sp_traits and f"soldier_{m}" in sp_traits)
                ]
                if sp_morphs:
                    sp_entry["soldier_morphs"] = sp_morphs
                if sp_traits:
                    sp_entry["traits"] = sp_traits
                if photo:
                    sp_entry["photo"] = photo
                sp_rows.append(sp_entry)

            sp_rows.sort(key=lambda x: x["latin"])
            sp_bundle = {
                "genus_id": gid,
                "latin": g["latin"],
                "zh": g["zh"],
                "species_count": len(sp_rows),
                "species": sp_rows,
            }
            outputs[OUT_SPECIES_DIR / f"{gid}.json"] = (
                json.dumps(sp_bundle, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"
            )

            # Pick first available photo for genus card
            genus_photo = next((r["photo"] for r in sp_rows if r.get("photo")), None)
            summary = load_genus_summary(gid, fauna_genera)

            g_entry = {
                "id": gid,
                "latin": g["latin"],
                "zh": g["zh"],
                "family_id": g.get("family"),
                "subfamily_id": g.get("subfamily"),
                "species_count": len(sp_rows),
                "status": g_doc.get("status", "unencoded"),
                "sources": g_doc.get("sources", []),
                "tramp": gid in tramp_set,
                "realms": sorted(g_realms),
                "provinces": sorted(g_provinces),
                "notes": g_doc.get("notes", {}),
                "summary": summary,
                "traits": g_doc.get("traits", {}),
            }
            if genus_photo:
                g_entry["photo"] = genus_photo
            genera_rows.append(g_entry)

        mod_bundle = {
            "module_id": mod_id,
            "family_id": family_id,
            "subfamily_id": subfamily_id,
            "version": mod_doc.get("version", "1.0"),
            "title": mod_doc.get("title", {}),
            "groups": mod_doc.get("groups", []),
            "characters": mod_doc.get("characters", []),
            "genera_count": len(genera_rows),
            "encoded_count": encoded_count,
            "species_count": species_total,
            "genera": genera_rows,
        }
        outputs[OUT_MODULES_DIR / f"{mod_id}.json"] = (
            json.dumps(mod_bundle, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"
        )
        modules_meta.append({
            "id": mod_id,
            "family_id": family_id,
            "subfamily_id": subfamily_id,
            "title": mod_doc.get("title", {}),
            "genera_count": len(genera_rows),
            "encoded_count": encoded_count,
            "species_count": species_total,
            "file": f"data/id-modules/{mod_id}.json",
        })

    # Build hierarchical taxonomy tree (families -> subfamilies) for scope picker
    mod_by_family = {m["family_id"]: m["id"] for m in modules_meta if m.get("family_id") and not m.get("subfamily_id")}
    mod_by_subfamily = {m["subfamily_id"]: m["id"] for m in modules_meta if m.get("subfamily_id")}

    # Compile top-level higher_taxa module (12 non-Termitidae families + 18 Termitidae subfamilies)
    ht_path = ID_KEY_DIR / "higher_taxa.json"
    if ht_path.exists():
        ht_doc = load_json(ht_path)
        ht_rows = []
        for t_entry in ht_doc.get("taxa", []):
            tid = t_entry["id"]
            rank = t_entry.get("rank", "family")
            meta = subfams_by_id.get(tid) if rank == "subfamily" else fams_by_id.get(tid)
            if not meta:
                continue
            g_cnt = sum(
                1 for g in genera_by_id.values()
                if (g.get("subfamily") == tid if rank == "subfamily" else g.get("family") == tid)
            )
            tgt_mod = mod_by_subfamily.get(tid) if rank == "subfamily" else mod_by_family.get(tid)
            ht_rows.append({
                "id": tid,
                "rank": rank,
                "family_id": t_entry.get("family_id") or (tid if rank == "family" else meta.get("family")),
                "subfamily_id": tid if rank == "subfamily" else None,
                "target_module_id": tgt_mod,
                "latin": meta["latin"],
                "zh": meta["zh"],
                "genera_count": g_cnt,
                "species_count": taxon_sp_counts.get(tid, 0),
                "status": "verified",
                "sources": ["S0001", "S0002", "S0006"],
                "tramp": False,
                "realms": sorted(taxon_realms.get(tid, set())),
                "provinces": sorted(taxon_provinces.get(tid, set())),
                "notes": t_entry.get("notes", {}),
                "summary": {},
                "traits": t_entry.get("traits", {}),
            })
        ht_bundle = {
            "module_id": "higher_taxa",
            "rank": "higher",
            "version": ht_doc.get("version", "1.0"),
            "title": ht_doc.get("title", {}),
            "groups": ht_doc.get("groups", []),
            "characters": ht_doc.get("characters", []),
            "genera_count": len(ht_rows),
            "encoded_count": len(ht_rows),
            "species_count": sum(r["species_count"] for r in ht_rows),
            "genera": ht_rows,
        }
        outputs[OUT_MODULES_DIR / "higher_taxa.json"] = (
            json.dumps(ht_bundle, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"
        )
        modules_meta.insert(0, {
            "id": "higher_taxa",
            "rank": "higher",
            "family_id": None,
            "subfamily_id": None,
            "title": ht_doc.get("title", {}),
            "genera_count": len(ht_rows),
            "encoded_count": len(ht_rows),
            "species_count": ht_bundle["species_count"],
            "file": "data/id-modules/higher_taxa.json",
        })

    subfams_by_family: dict[str, list[dict]] = {}
    for sf in taxonomy.get("subfamilies", []):
        fid = sf.get("family")
        if not fid:
            continue
        subfams_by_family.setdefault(fid, []).append({
            "id": sf["id"],
            "latin": sf["latin"],
            "zh": sf["zh"],
            "genera_count": sum(1 for g in genera_by_id.values() if g.get("subfamily") == sf["id"]),
            "module_id": mod_by_subfamily.get(sf["id"]),
        })

    taxonomy_tree = [
        {
            "id": f["id"],
            "latin": f["latin"],
            "zh": f["zh"],
            "genera_count": sum(1 for g in genera_by_id.values() if g.get("family") == f["id"]),
            "module_id": mod_by_family.get(f["id"]),
            "subfamilies": subfams_by_family.get(f["id"], []),
        }
        for f in taxonomy.get("families", [])
    ]

    core_bundle = {
        "version": "2.2",
        "modules": modules_meta,
        "taxonomy_tree": taxonomy_tree,
        "geo": geo_adj,
        "measure_terms": measure_terms,
        "species_characters": sp_chars,
    }
    outputs[OUT_CORE] = (
        json.dumps(core_bundle, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"
    )
    return outputs


def main() -> int:
    ap = argparse.ArgumentParser(description="Build interactive identification key static JSON bundles.")
    ap.add_argument("--write", action="store_true", help="Write generated JSON files.")
    ap.add_argument("--check", action="store_true", help="Check generated JSON files are up to date.")
    args = ap.parse_args()
    if not args.write and not args.check:
        ap.error("Specify --write or --check")

    outputs = build_all()

    if args.check:
        stale = []
        for path, content in sorted(outputs.items()):
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        if stale:
            print("Stale identification index files:", ", ".join(stale), file=sys.stderr)
            return 1
        print(f"OK: {len(outputs)} identification index files up to date.")
        return 0

    for path, content in sorted(outputs.items()):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    total_kb = sum(len(c.encode("utf-8")) for c in outputs.values()) / 1024
    print(f"Wrote {len(outputs)} files ({total_kb:.1f} KB total).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
