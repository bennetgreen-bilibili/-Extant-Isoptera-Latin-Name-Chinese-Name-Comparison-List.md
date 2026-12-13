#!/usr/bin/env python3
"""Zero-token regex extractor for species-level measurements.

Scans curated Chinese species descriptions in:
  - _data/morphology_species/<genus>/<slug>.json
  - _data/fauna_species/<genus>/<slug>.json

Extracts structured measurement ranges aligned to `_data/fauna_measure_terms.json`
and writes `_data/id_key/species_measurements.json` (used by `build_id_index.py`
to supplement `_data/fauna_measurements/` without modifying Fauna Sinica tables).

Design safeguards:
  - Only parses caste sections (soldier / alate / worker); skips diagnosis/comparison.
  - Tracks sentence-level anatomical subject (head / labrum / mandible / postmentum /
    pronotum / nasus / wing / eye / tibia) so unqualified "长 / 宽" never misbinds.
  - Excludes ratios, indices (e.g. "之比", "指数", "Ti/Tw", "La/Li"), and fractions.
  - Enforces biological sanity bounds per measurement term.

Usage:
  python _tools/extract_species_measurements.py --stats
  python _tools/extract_species_measurements.py --sample 15
  python _tools/extract_species_measurements.py --write
  python _tools/extract_species_measurements.py --check
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MORPH_SP_DIR = ROOT / "_data" / "morphology_species"
FAUNA_SP_DIR = ROOT / "_data" / "fauna_species"
FAUNA_MEAS_DIR = ROOT / "_data" / "fauna_measurements"
OUT_PATH = ROOT / "_data" / "id_key" / "species_measurements.json"

# Biological sanity bounds (mm, except antennal_segments which is count)
SANITY_BOUNDS: dict[str, tuple[float, float]] = {
    "antennal_segments": (8, 32),
    "body_length": (1.5, 35.0),
    "body_length_with_wings": (3.0, 45.0),
    "body_length_without_wings": (2.0, 30.0),
    "head_length_with_mandibles": (0.6, 12.0),
    "head_length_without_mandibles": (0.4, 9.0),
    "head_length_mandible_base": (0.4, 9.0),
    "head_length_with_nasus": (0.6, 6.0),
    "head_length_without_nasus": (0.4, 4.5),
    "head_length_nasal_tip": (0.6, 6.0),
    "head_length_labrum_tip": (0.5, 9.0),
    "head_width": (0.28, 7.5),
    "head_max_width": (0.28, 7.5),
    "head_width_with_eyes": (0.4, 5.5),
    "head_height": (0.25, 5.5),
    "nasus_length": (0.12, 3.5),
    "left_mandible_length": (0.18, 5.5),
    "right_mandible_length": (0.18, 5.5),
    "labrum_length": (0.05, 2.5),
    "labrum_width": (0.08, 2.5),
    "postmentum_length": (0.2, 6.5),
    "postmentum_max_width": (0.1, 2.5),
    "postmentum_min_width": (0.05, 2.0),
    "pronotum_length": (0.08, 4.5),
    "pronotum_mid_length": (0.08, 4.5),
    "pronotum_width": (0.2, 6.5),
    "hind_tibia_length": (0.3, 8.0),
    "forewing_length": (2.5, 42.0),
    "forewing_scale_length": (0.25, 5.0),
    "hindwing_scale_length": (0.2, 4.5),
    "eye_long_diameter": (0.08, 1.8),
    "eye_short_diameter": (0.06, 1.5),
    "ocellus_long_diameter": (0.03, 0.8),
    "ocellus_short_diameter": (0.02, 0.6),
    "ocellus_eye_distance": (0.0, 0.8),
    "pcl_w_ratio": (0.10, 0.75),
    "la_li_ratio": (0.20, 2.20),
    "ra_ri_ratio": (0.20, 2.20),
    "ti_tw_ratio": (2.00, 8.50),
}

# Number or range pattern (captures lo and optional hi)
# Supports: 1.20, 1.20–1.45, 1.20—1.45, 1.20-1.45, 1.20~1.45, 1.20至1.45
VAL_PAT = r"(?:约|达|为|长约|宽约|约达)?\s*(\d+(?:\.\d+)?)(?:\s*(?:[—–\-~～至到])\s*(\d+(?:\.\d+)?))?\s*(?:mm|毫米)?"
VAL_MM_REQ = r"(?:约|达|为)?\s*(\d+(?:\.\d+)?)(?:\s*(?:[—–\-~～至到])\s*(\d+(?:\.\d+)?))?\s*(?:mm|毫米)"

# Ratio / non-mm guard right before or after a match
RATIO_PRE_RE = re.compile(r"(?:之比|指数|比例|Ti/Tw|La/Li|Ra/Ri|第\s*)$")
RATIO_POST_RE = re.compile(r"^\s*(?:倍|%|％|/|节|根|枚|条|对|个|°|度)")

# Explicit patterns (order matters: more specific before generic)
EXPLICIT_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("body_length_with_wings", re.compile(r"(?:连翅体长|体长\s*[（(]?连翅[）)]?)\s*[:：]?\s*" + VAL_PAT)),
    ("body_length_without_wings", re.compile(r"(?:不连翅体长|无翅体长|体长\s*[（(]?(?:不连翅|无翅)[）)]?)\s*[:：]?\s*" + VAL_PAT)),
    ("body_length", re.compile(r"(?:(?<!连翅)(?<!无翅)体长)\s*[:：]?\s*" + VAL_PAT)),
    ("head_length_with_mandibles", re.compile(r"(?:头连上颚长|头长\s*[（(]?连上颚[）)]?|头连颚长|连上颚头长)\s*[:：]?\s*" + VAL_PAT)),
    ("head_length_without_mandibles", re.compile(r"(?:头不连上颚长|头长\s*[（(]?(?:不连上颚|无上颚)[）)]?|无上颚头长|不连上颚头长|头长至上颚基|至上颚基部?之?头?长|无上颚时长)\s*[:：]?\s*" + VAL_PAT)),
    ("head_length_with_nasus", re.compile(r"(?:头连(?:象鼻|鼻|喙)长|头长\s*[（(]?连(?:象鼻|鼻|喙)[）)]?|头长至(?:鼻端|喙端)|连(?:象鼻|鼻|喙)长)\s*[:：]?\s*" + VAL_PAT)),
    ("head_length_without_nasus", re.compile(r"(?:头(?:不连|无)(?:象鼻|鼻|喙)长|头长\s*[（(]?(?:不连|无)(?:象鼻|鼻|喙)[）)]?|(?:不连|无)(?:象鼻|鼻|喙)长)\s*[:：]?\s*" + VAL_PAT)),
    ("head_length_labrum_tip", re.compile(r"(?:头长\s*[（(]?(?:连上唇|至上唇端)[）)]?|头连上唇长|头长至上唇端)\s*[:：]?\s*" + VAL_PAT)),
    ("head_width_with_eyes", re.compile(r"(?:头连眼宽|头宽\s*[（(]?连眼[）)]?|连复眼头宽)\s*[:：]?\s*" + VAL_PAT)),
    ("head_max_width", re.compile(r"(?:头最[大]?宽|头壳最[大]?宽)\s*[:：]?\s*" + VAL_PAT)),
    ("head_width", re.compile(r"(?:头宽|头壳宽)\s*[:：]?\s*" + VAL_PAT)),
    ("head_height", re.compile(r"(?:头高|头壳高)\s*[:：]?\s*" + VAL_PAT)),
    ("nasus_length", re.compile(r"(?<![连无])(?<!不连)(?:象鼻长|喙长|鼻突长|鼻长)\s*[:：]?\s*" + VAL_PAT)),
    ("left_mandible_length", re.compile(r"(?:左上颚长|左颚长)\s*[:：]?\s*" + VAL_PAT)),
    ("right_mandible_length", re.compile(r"(?:右上颚长|右颚长)\s*[:：]?\s*" + VAL_PAT)),
    ("labrum_length", re.compile(r"(?:上唇长)\s*[:：]?\s*" + VAL_PAT)),
    ("labrum_width", re.compile(r"(?:上唇宽|上唇最[大]?宽)\s*[:：]?\s*" + VAL_PAT)),
    ("postmentum_length", re.compile(r"(?:后颏长)\s*[:：]?\s*" + VAL_PAT)),
    ("postmentum_max_width", re.compile(r"(?:后颏最[大]?宽)\s*[:：]?\s*" + VAL_PAT)),
    ("postmentum_min_width", re.compile(r"(?:后颏最[小狭]?宽|后颏腰宽)\s*[:：]?\s*" + VAL_PAT)),
    ("pronotum_mid_length", re.compile(r"(?:前胸背板中(?:部)?长)\s*[:：]?\s*" + VAL_PAT)),
    ("pronotum_length", re.compile(r"(?:前胸背板(?:全)?长)\s*[:：]?\s*" + VAL_PAT)),
    ("pronotum_width", re.compile(r"(?:前胸背板(?:最[大]?)?宽)\s*[:：]?\s*" + VAL_PAT)),
    ("hind_tibia_length", re.compile(r"(?:后足?胫节长|后胫节长)\s*[:：]?\s*" + VAL_PAT)),
    ("forewing_scale_length", re.compile(r"(?:前翅鳞长)\s*[:：]?\s*" + VAL_PAT)),
    ("hindwing_scale_length", re.compile(r"(?:后翅鳞长)\s*[:：]?\s*" + VAL_PAT)),
    ("forewing_length", re.compile(r"(?:前翅长)\s*[:：]?\s*" + VAL_PAT)),
    ("eye_long_diameter", re.compile(r"(?:复眼(?:最[大]?)?(?:长)?径|复眼直径)\s*[:：]?\s*" + VAL_PAT)),
    ("eye_short_diameter", re.compile(r"(?:复眼短径)\s*[:：]?\s*" + VAL_PAT)),
    ("ocellus_long_diameter", re.compile(r"(?:单眼(?:最[大]?)?(?:长)?径|单眼长)\s*[:：]?\s*" + VAL_PAT)),
    ("ocellus_short_diameter", re.compile(r"(?:单眼短径|单眼宽)\s*[:：]?\s*" + VAL_PAT)),
    ("ocellus_eye_distance", re.compile(r"(?:眼单眼间距|单复眼间距|单眼(?:与|距)复眼(?:距|间距|距离))\s*[:：]?\s*" + VAL_PAT)),
]

# Unqualified "头长" (ambiguous whether with/without mandibles): map to head_length_without_mandibles
# only when not preceded by 连上颚/连象鼻/连上唇
GENERIC_HEAD_LEN_RE = re.compile(r"(?<![连无])头长\s*[:：]?\s*" + VAL_PAT)
# Sands 1972 worker head width notation: "W 0.48–0.57 mm"
SANDS_W_RE = re.compile(r"\bW\s*[:：]?\s*" + VAL_MM_REQ)
# Generic "上颚长" -> left_mandible_length (exclude 头连上颚长 / 无上颚长)
GENERIC_MANDIBLE_LEN_RE = re.compile(r"(?<![左右连无])(?<!不连)上颚长\s*[:：]?\s*" + VAL_PAT)
# Antennal segment count: "触角 14—15 节" or "触角十三至十五节"
ANTENNA_RE = re.compile(r"触角\s*(\d{1,2})(?:\s*(?:[—–\-~～至到或、/])\s*(\d{1,2}))?\s*节")
ZH_NUM_PAT = r"[一二三四五六七八九十]{1,3}"
ANTENNA_ZH_RE = re.compile(r"触角(?:一般|大多|多为|为)?\s*(" + ZH_NUM_PAT + r")(?:\s*(?:[—–\-~～至到或、/])\s*(" + ZH_NUM_PAT + r"))?\s*节")

# Sands (1972) worker/alate diagnostic ratios (e.g. "Pcl/W 0.27", "Pcl/W 指数 0.25–0.30", "La/Li 0.51–0.65", "Ti/Ty 4.02")
RATIO_VAL_PAT = r"(?:\s*(?:指数|比值|为))?\s*[:：=]?\s*(\d+\.\d+)(?:\s*(?:[—–\-~～至到])\s*(\d+\.\d+))?"
SANDS_RATIO_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("pcl_w_ratio", re.compile(r"\bPcl/W" + RATIO_VAL_PAT)),
    ("la_li_ratio", re.compile(r"\bLa/Li" + RATIO_VAL_PAT)),
    ("ra_ri_ratio", re.compile(r"\bRa/Ri" + RATIO_VAL_PAT)),
    ("ti_tw_ratio", re.compile(r"\bT[i1l]/T[wy]" + RATIO_VAL_PAT)),
]

ZH_DIGITS = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def parse_zh_int(s: str) -> int | None:
    if not s:
        return None
    if s == "十":
        return 10
    if "十" in s:
        a, b = s.split("十", 1)
        tens = ZH_DIGITS.get(a, 1) if a else 1
        ones = ZH_DIGITS.get(b, 0) if b else 0
        return tens * 10 + ones
    if len(s) == 1 and s in ZH_DIGITS:
        return ZH_DIGITS[s]
    return None

# Subject markers for clause-level unqualified "长 / 宽 / 最大宽 / 腰宽"
SUBJECT_MARKERS: list[tuple[str, re.Pattern[str]]] = [
    ("pronotum", re.compile(r"前胸背板")),
    ("postmentum", re.compile(r"后颏")),
    ("labrum", re.compile(r"(?<![连至])上唇(?!端)")),
    ("mandible", re.compile(r"(?<![连无至])(?<!不连)(?:左|右)?上颚(?!基|时)")),
    ("nasus", re.compile(r"(?<![连无至])(?<!不连)(?:象鼻|(?<!前胸背板)喙(?!基)|鼻突)")),
    ("forewing", re.compile(r"前翅(?!鳞)")),
    ("eye", re.compile(r"复眼")),
    ("head", re.compile(r"头壳|头部|(?<![前中后])头(?=长|宽|呈|近|亚|卵|圆|方|矩|扁|粗|大|小|黄|褐|红|淡|深|暗|色)")),
]

SUBJ_LEN_RE = re.compile(r"(?<![头体翅鼻喙唇颚颏板节胫腿鳞眼全中时])长\s*[:：(]?\s*" + VAL_PAT)
SUBJ_MAX_W_RE = re.compile(r"(?<![头唇板颏])最大宽\s*[:：(]?\s*" + VAL_PAT)
SUBJ_MIN_W_RE = re.compile(r"(?<![头唇板颏])(?:最小宽|最狭宽|腰宽)\s*[:：(]?\s*" + VAL_PAT)
SUBJ_W_RE = re.compile(r"(?<![头唇板颏最大最小腰])宽\s*[:：(]?\s*" + VAL_PAT)

CASTE_MAP = {
    "兵蚁": "soldier",
    "大型兵蚁": "soldier_major",
    "小型兵蚁": "soldier_minor",
    "中型兵蚁": "soldier_medium",
    "大兵蚁": "soldier_major",
    "小兵蚁": "soldier_minor",
    "中兵蚁": "soldier_medium",
    "soldier": "soldier",
    "有翅成虫": "alate",
    "成虫": "alate",
    "alate": "alate",
    "工蚁": "worker",
    "大型工蚁": "worker_major",
    "小型工蚁": "worker_minor",
    "大工蚁": "worker_major",
    "小工蚁": "worker_minor",
    "拟工蚁": "worker",
    "假工蚁": "worker",
    "若虫": "worker",
    "worker": "worker",
    "pseudergate": "worker",
}

SUBCASTE_SPLIT_RE = re.compile(
    r"(大(?:型)?兵(?:蚁)?|中(?:型)?兵(?:蚁)?|小(?:型)?兵(?:蚁)?)\s*[:：]"
)


def split_soldier_subcastes(text: str) -> list[tuple[str, str]]:
    """Split a soldier description into subcaste chunks if major/medium/minor headers exist."""
    matches = list(SUBCASTE_SPLIT_RE.finditer(text))
    if not matches:
        return [("soldier", text)]
    chunks: list[tuple[str, str]] = []
    if matches[0].start() > 0:
        prefix = text[:matches[0].start()].strip()
        if prefix:
            chunks.append(("soldier", prefix))
    for i, m in enumerate(matches):
        hdr = m.group(1)
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        if not body:
            continue
        if hdr.startswith("大"):
            sc = "soldier_major"
        elif hdr.startswith("中"):
            sc = "soldier_medium"
        else:
            sc = "soldier_minor"
        chunks.append((sc, body))
    return chunks


def valid_range(key: str, lo: float, hi: float) -> list[float] | None:
    if lo > hi:
        lo, hi = hi, lo
    bounds = SANITY_BOUNDS.get(key)
    if bounds:
        b_lo, b_hi = bounds
        if lo < b_lo or hi > b_hi:
            return None
        # Reject absurdly wide spans caused by mismatched numbers (e.g. 0.4–15)
        if key != "antennal_segments" and hi > lo * 3.5 and (hi - lo) > 2.0:
            return None
    return [round(lo, 3), round(hi, 3)]


def merge_range(bucket: dict[str, list[float]], key: str, rng: list[float] | None) -> None:
    if rng is None:
        return
    if key in bucket:
        bucket[key] = [min(bucket[key][0], rng[0]), max(bucket[key][1], rng[1])]
    else:
        bucket[key] = rng


def check_match_clean(text: str, m: re.Match[str], require_decimal_or_mm: bool = True) -> list[float] | None:
    pre = text[max(0, m.start() - 10):m.start()]
    post = text[m.end():min(len(text), m.end() + 6)]
    if RATIO_PRE_RE.search(pre) or RATIO_POST_RE.search(post):
        return None
    s1, s2 = m.group(1), m.group(2)
    matched_str = m.group(0)
    has_mm = ("mm" in matched_str.lower()) or ("毫米" in matched_str)
    has_dec = ("." in s1) or (s2 is not None and "." in s2)
    # Require either decimal point or explicit mm unit (or context already states 量度（mm）)
    if require_decimal_or_mm and not (has_mm or has_dec):
        return None
    lo = float(s1)
    hi = float(s2) if s2 is not None else lo
    return [lo, hi]


def extract_from_text(text: str, caste: str) -> dict[str, list[float]]:
    out: dict[str, list[float]] = {}
    if not text:
        return out

    # Normalize full-width punctuation spaces slightly
    text = text.replace("（", "(").replace("）", ")")
    has_mm_header = bool(re.search(r"量度\s*\(?\s*mm|毫米", text, re.I))

    # 1. Antennal segments (integer count: Arabic + Chinese numerals)
    for m in ANTENNA_RE.finditer(text):
        lo = float(m.group(1))
        hi = float(m.group(2)) if m.group(2) else lo
        merge_range(out, "antennal_segments", valid_range("antennal_segments", lo, hi))
    for m in ANTENNA_ZH_RE.finditer(text):
        lo_i = parse_zh_int(m.group(1))
        hi_i = parse_zh_int(m.group(2)) if m.group(2) else lo_i
        if lo_i is not None and hi_i is not None:
            merge_range(out, "antennal_segments", valid_range("antennal_segments", float(lo_i), float(hi_i)))

    # 1b. Sands (1972) diagnostic ratios
    for rkey, rpat in SANDS_RATIO_RULES:
        for m in rpat.finditer(text):
            lo = float(m.group(1))
            hi = float(m.group(2)) if m.group(2) else lo
            merge_range(out, rkey, valid_range(rkey, lo, hi))

    # 2. Split by sentence to avoid cross-sentence contamination & skip comparison sentences
    for sent in re.split(r"[。！？\n]+", text):
        sent = sent.strip()
        if not sent:
            continue
        # Skip sentences primarily comparing with another species/genus
        if re.search(r"区别于|不同于|与本属其他|较\s*[A-Z][a-z]+", sent):
            continue

        # 2a. Explicit named measurement patterns (mask matched spans so 2e never double-matches)
        masked_chars = list(sent)
        for key, pat in EXPLICIT_RULES:
            for m in pat.finditer(sent):
                rng = check_match_clean(sent, m, require_decimal_or_mm=not has_mm_header)
                if rng:
                    merge_range(out, key, valid_range(key, rng[0], rng[1]))
                    for idx in range(m.start(), m.end()):
                        masked_chars[idx] = " "
        masked_sent = "".join(masked_chars)

        # 2b. Generic "头长" (only on unmasked text)
        for m in GENERIC_HEAD_LEN_RE.finditer(masked_sent):
            rng = check_match_clean(masked_sent, m, require_decimal_or_mm=not has_mm_header)
            if rng:
                merge_range(out, "head_length_without_mandibles", valid_range("head_length_without_mandibles", rng[0], rng[1]))
                for idx in range(m.start(), m.end()):
                    masked_chars[idx] = " "
        masked_sent = "".join(masked_chars)

        # 2c. Generic "上颚长" (only on unmasked text)
        for m in GENERIC_MANDIBLE_LEN_RE.finditer(masked_sent):
            rng = check_match_clean(masked_sent, m, require_decimal_or_mm=not has_mm_header)
            if rng:
                merge_range(out, "left_mandible_length", valid_range("left_mandible_length", rng[0], rng[1]))
                for idx in range(m.start(), m.end()):
                    masked_chars[idx] = " "
        masked_sent = "".join(masked_chars)

        # 2d. Sands 1972 worker head width "W 0.48–0.57 mm"
        if caste == "worker":
            for m in SANDS_W_RE.finditer(masked_sent):
                rng = check_match_clean(masked_sent, m, require_decimal_or_mm=False)
                if rng:
                    merge_range(out, "head_width", valid_range("head_width", rng[0], rng[1]))

        # 2e. Subject-tracked unqualified "长 / 宽 / 最大宽 / 腰宽" across clauses (split by ；)
        for clause in re.split(r"[；;]+", masked_sent):
            clause = clause.strip()
            if not clause:
                continue
            # Find the earliest subject marker in this clause
            subj = None
            best_pos = 10**9
            for sname, spat in SUBJECT_MARKERS:
                sm = spat.search(clause)
                if sm and sm.start() < best_pos:
                    best_pos = sm.start()
                    subj = sname
            if not subj:
                continue

            # Map unqualified length/width to the active subject
            len_map = {
                "pronotum": "pronotum_length",
                "postmentum": "postmentum_length",
                "labrum": "labrum_length",
                "mandible": "left_mandible_length",
                "nasus": "nasus_length",
                "forewing": "forewing_length",
            }
            w_map = {
                "head": "head_width",
                "pronotum": "pronotum_width",
                "labrum": "labrum_width",
            }
            maxw_map = {
                "head": "head_max_width",
                "postmentum": "postmentum_max_width",
                "pronotum": "pronotum_width",
            }
            minw_map = {
                "postmentum": "postmentum_min_width",
            }

            if subj in len_map:
                for m in SUBJ_LEN_RE.finditer(clause):
                    rng = check_match_clean(clause, m, require_decimal_or_mm=not has_mm_header)
                    if rng:
                        merge_range(out, len_map[subj], valid_range(len_map[subj], rng[0], rng[1]))
            if subj in maxw_map:
                for m in SUBJ_MAX_W_RE.finditer(clause):
                    rng = check_match_clean(clause, m, require_decimal_or_mm=not has_mm_header)
                    if rng:
                        merge_range(out, maxw_map[subj], valid_range(maxw_map[subj], rng[0], rng[1]))
            if subj in minw_map:
                for m in SUBJ_MIN_W_RE.finditer(clause):
                    rng = check_match_clean(clause, m, require_decimal_or_mm=not has_mm_header)
                    if rng:
                        merge_range(out, minw_map[subj], valid_range(minw_map[subj], rng[0], rng[1]))
            if subj in w_map:
                for m in SUBJ_W_RE.finditer(clause):
                    rng = check_match_clean(clause, m, require_decimal_or_mm=not has_mm_header)
                    if rng:
                        merge_range(out, w_map[subj], valid_range(w_map[subj], rng[0], rng[1]))

    return out


def build_all() -> dict[str, dict[str, dict[str, list[float]]]]:
    result: dict[str, dict[str, dict[str, list[float]]]] = {}

    def add_extracted(sp_meas: dict, caste_key: str, extracted: dict[str, list[float]]) -> None:
        if not extracted:
            return
        bucket = sp_meas.setdefault(caste_key, {})
        for k, rng in extracted.items():
            merge_range(bucket, k, rng)
        # Also aggregate into parent caste bucket for backward-compatible summary
        if caste_key.startswith("soldier_"):
            parent = sp_meas.setdefault("soldier", {})
            for k, rng in extracted.items():
                merge_range(parent, k, rng)
        elif caste_key.startswith("worker_"):
            parent = sp_meas.setdefault("worker", {})
            for k, rng in extracted.items():
                merge_range(parent, k, rng)

    # 1. morphology_species
    for p in sorted(MORPH_SP_DIR.rglob("*.json")):
        slug = p.stem
        doc = json.loads(p.read_text(encoding="utf-8"))
        sp_meas: dict[str, dict[str, list[float]]] = {}
        for sec in doc.get("sections", []):
            caste = CASTE_MAP.get(sec.get("label", "").strip())
            if not caste:
                continue
            txt = str(sec.get("text", ""))
            if caste == "soldier":
                for sub_c, chunk in split_soldier_subcastes(txt):
                    add_extracted(sp_meas, sub_c, extract_from_text(chunk, "soldier"))
            else:
                base_c = "worker" if caste.startswith("worker") else ("soldier" if caste.startswith("soldier") else caste)
                add_extracted(sp_meas, caste, extract_from_text(txt, base_c))
        if sp_meas:
            result[slug] = sp_meas

    # 2. fauna_species (supplement any species lacking fauna_measurements or missing antennal counts)
    for p in sorted(FAUNA_SP_DIR.rglob("*.json")):
        slug = p.stem
        doc = json.loads(p.read_text(encoding="utf-8"))
        sp_meas = result.get(slug, {})
        for caste in ("soldier", "alate", "worker"):
            txt = doc.get(caste)
            if not txt:
                continue
            if caste == "soldier":
                for sub_c, chunk in split_soldier_subcastes(str(txt)):
                    add_extracted(sp_meas, sub_c, extract_from_text(chunk, "soldier"))
            else:
                add_extracted(sp_meas, caste, extract_from_text(str(txt), caste))
        if sp_meas:
            result[slug] = sp_meas

    return result


def main() -> int:
    ap = argparse.ArgumentParser(description="Extract structured species measurements from morphology descriptions.")
    ap.add_argument("--stats", action="store_true", help="Print extraction coverage statistics.")
    ap.add_argument("--sample", type=int, default=0, help="Print N sample extracted species.")
    ap.add_argument("--write", action="store_true", help="Write _data/id_key/species_measurements.json.")
    ap.add_argument("--check", action="store_true", help="Check _data/id_key/species_measurements.json is up to date.")
    args = ap.parse_args()

    if not (args.stats or args.sample or args.write or args.check):
        args.stats = True

    data = build_all()

    if args.stats:
        existing_fm = {p.stem for p in FAUNA_MEAS_DIR.rglob("*.json")}
        extracted_slugs = set(data.keys())
        new_slugs = extracted_slugs - existing_fm
        union_slugs = extracted_slugs | existing_fm
        term_counts = Counter()
        caste_counts = Counter()
        for sp_meas in data.values():
            for caste, kv in sp_meas.items():
                caste_counts[caste] += 1
                for k in kv:
                    term_counts[k] += 1
        print(f"Existing fauna_measurements: {len(existing_fm)} species")
        print(f"Extracted from text:         {len(extracted_slugs)} species")
        print(f"Newly covered species:       +{len(new_slugs)} species")
        print(f"Combined measurement total:  {len(union_slugs)} species")
        print("By caste:", dict(caste_counts))
        print("Top terms:")
        for k, cnt in term_counts.most_common(15):
            print(f"  {k:32s}: {cnt}")

    if args.sample > 0:
        existing_fm = {p.stem for p in FAUNA_MEAS_DIR.rglob("*.json")}
        shown = 0
        for slug, sp_meas in data.items():
            if slug in existing_fm:
                continue
            print(f"\n=== {slug} ===")
            print(json.dumps(sp_meas, ensure_ascii=False, indent=2))
            shown += 1
            if shown >= args.sample:
                break

    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"

    if args.check:
        if not OUT_PATH.exists() or OUT_PATH.read_text(encoding="utf-8") != payload:
            print(f"Stale: {OUT_PATH.relative_to(ROOT)} (run python _tools/extract_species_measurements.py --write)", file=sys.stderr)
            return 1
        print(f"OK: {OUT_PATH.relative_to(ROOT)} up to date ({len(data)} species).")
        return 0

    if args.write:
        OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUT_PATH.write_text(payload, encoding="utf-8")
        print(f"Wrote {OUT_PATH.relative_to(ROOT)} ({len(data)} species, {len(payload.encode('utf-8')) / 1024:.1f} KB).")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
