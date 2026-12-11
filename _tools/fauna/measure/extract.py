# -*- coding: utf-8 -*-
"""从《中国动物志》等翅目卷提取量度表 → _data/fauna_measurements/ 分片。

条目按「书名号 N + 中文名」与 _data/fauna_species/ 分片的 book_n/book_name 对齐，
再在条目范围内取「量度」表。严格 QC：项目名须映射到术语表，数值须为有序区间/整数。
不合格表与原因写 _tmp/_measure_qc.txt。
"""
import io, os, re, json, collections, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "_tools"))
import shard_io  # noqa: E402
LIB = os.path.join(ROOT, "_unpublished", "文库", "中国动物志-昆虫纲-第十七卷-等翅目")

NUM_ENTRY = re.compile(r"^\s*(\d{1,3})\s*[.、]\s*(.+)$")
GENUS_WORD = re.compile(r"(?<![A-Za-z])[A-Z][a-z]{2,}")
SPECIES_WORD = re.compile(r"(?<![A-Za-z])[a-z]{3,}")
# 书里 OCR 常把属名与种名黏成一个词（Sinocapritermesparvulus），单个 token 无法再切，
# 但长度远超任何属名（最长属名 16 字母），≥19 个小写字母即视为「属名+种名」。
MERGED_BINOMIAL = re.compile(r"(?<![A-Za-z])[A-Z][a-z]{19,}")


def has_binomial(text):
    """拉丁双名（允许 Coptotermes (P.) formosanus 这类亚属括号，也允许属种黏连）。"""
    if MERGED_BINOMIAL.search(text):
        return True
    return bool(GENUS_WORD.search(text)) and bool(SPECIES_WORD.search(text))

TERMS = collections.OrderedDict([
    ("body_length",              ("体长", "Body length", "Longitud del cuerpo", "mm")),
    ("body_length_with_wings",   ("体长（连翅）", "Body length with wings", "Longitud con alas", "mm")),
    ("body_length_without_wings",("体长（不连翅）", "Body length without wings", "Longitud sin alas", "mm")),
    ("head_length_mandible_base",("头长至上颚基", "Head length to mandible base", "Longitud de la cabeza hasta la base de las mandíbulas", "mm")),
    ("head_length_with_mandibles",("头长连上颚", "Head length with mandibles", "Longitud de la cabeza con mandíbulas", "mm")),
    ("head_length_without_mandibles",("头长不连上颚", "Head length without mandibles", "Longitud de la cabeza sin mandíbulas", "mm")),
    ("head_length_labrum_tip",   ("头长至上唇端", "Head length to labrum tip", "Longitud de la cabeza hasta el ápice del labro", "mm")),
    ("head_length_nasal_tip",    ("头长至鼻端", "Head length to nasus tip", "Longitud de la cabeza hasta el ápice del naso", "mm")),
    ("head_length_with_nasus",   ("头长连象鼻", "Head length with nasus", "Longitud de la cabeza con naso", "mm")),
    ("head_length_without_nasus",("头长不连象鼻", "Head length without nasus", "Longitud de la cabeza sin naso", "mm")),
    ("head_max_width",           ("头最宽", "Maximum head width", "Anchura máxima de la cabeza", "mm")),
    ("head_width",               ("头宽", "Head width", "Anchura de la cabeza", "mm")),
    ("head_width_with_eyes",     ("头宽（连眼）", "Head width with eyes", "Anchura de la cabeza con ojos", "mm")),
    ("head_height",              ("头高", "Head height", "Altura de la cabeza", "mm")),
    ("head_height_without_gula", ("头高（不连后颏）", "Head height without gula", "Altura de la cabeza sin gula", "mm")),
    ("head_width_mandible_base", ("头在颚基宽", "Head width at mandible base", "Anchura de la cabeza en la base de las mandíbulas", "mm")),
    ("head_width_behind_antennae",("头在触角后缘宽", "Head width behind antennal sockets", "Anchura de la cabeza tras las antenas", "mm")),
    ("left_mandible_length",     ("左上颚长", "Left mandible length", "Longitud de la mandíbula izquierda", "mm")),
    ("right_mandible_length",    ("右上颚长", "Right mandible length", "Longitud de la mandíbula derecha", "mm")),
    ("labrum_length",            ("上唇长", "Labrum length", "Longitud del labro", "mm")),
    ("labrum_width",             ("上唇宽", "Labrum width", "Anchura del labro", "mm")),
    ("postmentum_length",        ("后颏长", "Postmentum length", "Longitud del postmentón", "mm")),
    ("postmentum_max_width",     ("后颏最宽", "Postmentum maximum width", "Anchura máxima del postmentón", "mm")),
    ("postmentum_min_width",     ("后颏最狭", "Postmentum minimum width", "Anchura mínima del postmentón", "mm")),
    ("postmentum_width",         ("后颏宽", "Postmentum width", "Anchura del postmentón", "mm")),
    ("hind_tibia_length",        ("后足胫节长", "Hind tibia length", "Longitud de la tibia posterior", "mm")),
    ("hind_femur_length",        ("后足腿节长", "Hind femur length", "Longitud del fémur posterior", "mm")),
    ("hind_femur_width",         ("后足腿节宽", "Hind femur width", "Anchura del fémur posterior", "mm")),
    ("pronotum_length",          ("前胸背板长", "Pronotum length", "Longitud del pronoto", "mm")),
    ("pronotum_mid_length",      ("前胸背板中长", "Pronotum mid-length", "Longitud media del pronoto", "mm")),
    ("pronotum_max_width",       ("前胸背板最宽", "Pronotum maximum width", "Anchura máxima del pronoto", "mm")),
    ("pronotum_width",           ("前胸背板宽", "Pronotum width", "Anchura del pronoto", "mm")),
    ("mesonotum_width",          ("中胸背板宽", "Mesonotum width", "Anchura del mesonoto", "mm")),
    ("metanotum_width",          ("后胸背板宽", "Metanotum width", "Anchura del metanoto", "mm")),
    ("eye_long_diameter",        ("复眼长径", "Eye long diameter", "Diámetro mayor del ojo", "mm")),
    ("eye_short_diameter",       ("复眼短径", "Eye short diameter", "Diámetro menor del ojo", "mm")),
    ("ocellus_long_diameter",    ("单眼长径", "Ocellus long diameter", "Diámetro mayor del ocelo", "mm")),
    ("ocellus_short_diameter",   ("单眼短径", "Ocellus short diameter", "Diámetro menor del ocelo", "mm")),
    ("ocellus_length",           ("单眼长", "Ocellus length", "Longitud del ocelo", "mm")),
    ("ocellus_width",            ("单眼宽", "Ocellus width", "Anchura del ocelo", "mm")),
    ("ocellus_eye_distance",     ("单复眼间距", "Ocellus–eye distance", "Distancia ocelo–ojo", "mm")),
    ("eye_head_lower_margin",    ("复眼至头下缘距", "Eye to lower head margin", "Distancia ojo–margen inferior de la cabeza", "mm")),
    ("forewing_scale_length",    ("前翅鳞长", "Forewing scale length", "Longitud de la escama del ala anterior", "mm")),
    ("hindwing_scale_length",    ("后翅鳞长", "Hindwing scale length", "Longitud de la escama del ala posterior", "mm")),
    ("forewing_length",          ("前翅长", "Forewing length", "Longitud del ala anterior", "mm")),
    ("wing_length",              ("翅长", "Wing length", "Longitud del ala", "mm")),
    ("nasus_length",             ("鼻长", "Nasus length", "Longitud del naso", "mm")),
    ("antennal_segments",        ("触角节数", "Antennal segments", "Segmentos antenales", "count")),
])

VARIANTS = {
    "体长": "body_length", "全长": "body_length", "体全长": "body_length",
    "体长连翅": "body_length_with_wings", "头长连翅": None,
    "体长不连翅": "body_length_without_wings", "体长(不连翅)": "body_length_without_wings",
    "头长至上颚基": "head_length_mandible_base", "头长至颚基": "head_length_mandible_base",
    "头长至颚端": "head_length_mandible_base", "头长至上颚端": "head_length_mandible_base",
    "头长(至上颚基)": "head_length_mandible_base",
    "头长(至颚基)": "head_length_mandible_base", "头长至上颚基端": "head_length_mandible_base",
    "头长连上颚": "head_length_with_mandibles", "头长不连上颚": "head_length_without_mandibles",
    "头长至上唇端": "head_length_labrum_tip",
    "头长至鼻端": "head_length_nasal_tip",
    "头长连象鼻": "head_length_with_nasus", "头长不连鼻": "head_length_without_nasus",
    "头最宽": "head_max_width", "头宽": "head_width", "头宽连眼": "head_width_with_eyes",
    "头连复眼宽": "head_width_with_eyes",
    "头高": "head_height", "头高不连后颏": "head_height_without_gula",
    "头在颚基宽": "head_width_mandible_base", "头在触角后缘宽": "head_width_behind_antennae",
    "左上颚长": "left_mandible_length", "右上颚长": "right_mandible_length",
    "上唇长": "labrum_length", "上唇宽": "labrum_width",
    "后颏长": "postmentum_length", "后颏中长": "postmentum_length",
    "后颏最宽": "postmentum_max_width", "后颏最狭": "postmentum_min_width",
    "后颏宽": "postmentum_width", "后颏狭": "postmentum_min_width",
    "后足胫节长": "hind_tibia_length", "后胫长": "hind_tibia_length",
    "后足腿节长": "hind_femur_length", "后足腿节宽": "hind_femur_width",
    "前胸背板长": "pronotum_length", "前胸背板中长": "pronotum_mid_length",
    "前胸背板最宽": "pronotum_max_width", "前胸背板宽": "pronotum_width",
    "中胸背板宽": "mesonotum_width", "后胸背板宽": "metanotum_width",
    "复眼长径": "eye_long_diameter", "复眼短径": "eye_short_diameter",
    "复眼长": "eye_long_diameter",
    "单眼长径": "ocellus_long_diameter", "单眼短径": "ocellus_short_diameter",
    "单眼长": "ocellus_length", "单眼宽": "ocellus_width",
    "单复眼间距": "ocellus_eye_distance", "单复眼距": "ocellus_eye_distance",
    "复眼至头下缘距": "eye_head_lower_margin", "复眼距头下缘": "eye_head_lower_margin",
    "前翅鳞长": "forewing_scale_length", "后翅鳞长": "hindwing_scale_length",
    "前翅长": "forewing_length", "翅长": "wing_length",
    "鼻长": "nasus_length", "触角节数": "antennal_segments",
}

FIX = {
    "后频长": "后颏长", "后频最宽": "后颏最宽", "后频最狭": "后颏最狭", "后频宽": "后颏宽",
    "后频狭": "后颏最狭", "后须长": "后颏长", "后须最宽": "后颏最宽",
    "后额长": "后颏长", "后颏最狄": "后颏最狭", "后颏最窄": "后颏最狭",
    "后须狭": "后颏最狭", "后须最狭": "后颏最狭",
    "前胸背中长": "前胸背板中长", "前胸背宽": "前胸背板宽",
    "上屑长": "上唇长", "⊥唇长": "上唇长",
}



VARIANTS.update({
    "头宽(中部)": "head_width", "头宽(后部1/3处)": "head_width",
    "头宽(颚基)": "head_width_mandible_base", "头宽(触角窝后缘处)": "head_width_behind_antennae",
    "头宽（中部）": "head_width", "头长连鼻": "head_length_with_nasus",
    "上颚长": "left_mandible_length", "颚齿距": "left_mandible_length",
    "后腿宽": "hind_femur_width", "后腿长": "hind_femur_length",
    "后胫长": "hind_tibia_length", "单眼": "ocellus_length", "复眼": "eye_long_diameter",
})
FIX.update({
    "后须宽": "后颏宽", "后须最宽": "后颏最宽", "后须最狭": "后颏最狭",
    "后颜最宽": "后颏最宽", "后颜狭": "后颏最狭", "后频最宽": "后颏最宽",
    "后频最狭": "后颏最狭", "后频狭": "后颏最狭", "后额(腰)最狭处": "后颏最狭",
    "上屑宽": "上唇宽", "上孱宽": "上唇宽", "上孱长": "上唇长",
    "中胸背宽": "中胸背板宽", "后胸背宽": "后胸背板宽",
    "前胸背板最长": "pronotum_length", "头连后颏高": "头高",
    "头部最长": "body_length",
})

def norm_key(s):
    s = re.sub(r"\s+", "", s)
    s = s.replace("（", "(").replace("）", ")")
    s = FIX.get(s, s)
    return VARIANTS.get(s)


def norm_value(v):
    s = v.replace(",", ".").replace("，", ".").replace("～", "-").replace("~", "-")
    s = s.replace("—", "-").replace("–", "-").replace("‐", "-").replace("−", "-").replace("一", "-")
    s = re.sub(r"\s+", "", s)
    s = re.sub(r"-{2,}", "-", s)
    if not s:
        return None, "empty"
    if "(" in s or ")" in s:
        return s, "paren"
    m = re.fullmatch(r"(\d+\.\d{2})(\d+\.\d{2})", s)
    if m:
        a, b = float(m.group(1)), float(m.group(2))
        return ("%s–%s" % (m.group(1), m.group(2))), ("ok" if a < b else "reverse")
    if re.fullmatch(r"\d+", s):
        return s, "ok"
    if re.fullmatch(r"\d+\.\d+", s):
        return s, "ok"
    m = re.fullmatch(r"(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)", s)
    if m:
        a, b = float(m.group(1)), float(m.group(2))
        if a >= b:
            return s, "reverse"
        return "%s–%s" % (m.group(1), m.group(2)), "ok"
    return s, "shape"



# ── 多样式量度表解析（v2） ─────────────────────────────────────────────

_VARS = sorted((v for v in VARIANTS if v), key=len, reverse=True)
_FIXES = sorted(FIX.items(), key=lambda kv: len(kv[0]), reverse=True)


def is_value_cell(c):
    c = c.strip()
    if not c or not re.search(r"\d", c):
        return False
    s = re.sub(r"[\d\s.,，、\-—–~()（）×xX断①②③④⑤⑥⑦⑧⑨⑩/]+", "", c)
    return s == ""


def split_val_groups(c):
    if "×" in c:
        return [c]
    return [p for p in re.split(r"\s+", c.strip()) if p]


def _nums_split(s):
    """'2.012.042.14'/'5.835.55'/'1.151.17' → 多个拼接样本值。"""
    if re.fullmatch(r"(?:\d\.\d{2}){2,5}", s):
        return re.findall(r"\d\.\d{2}", s)
    if re.fullmatch(r"(?:\d{2}\.\d{2}){2,4}", s):
        return re.findall(r"\d{2}\.\d{2}", s)
    return [s]


def match_items(cell, unknown_items=None):
    """把一行名目格切成 [(key|None, raw_unknown)]；空格/括号 OCR 变体尽量吃进已知术语。"""
    s = re.sub(r"[\s　]", "", cell)
    s = s.replace("（", "(").replace("）", ")")
    out, i, pending = [], 0, ""
    while i < len(s):
        hit = None
        for v in _VARS:
            if s.startswith(v, i):
                hit = (len(v), VARIANTS.get(v))
                break
        if not hit:
            for f, t in _FIXES:
                if s.startswith(f, i):
                    hit = (len(f), VARIANTS.get(t) or t)
                    break
        if hit:
            if pending:
                out.append((None, pending))
                pending = ""
            out.append((hit[1], ""))
            i += hit[0]
            continue
        pending += s[i]
        i += 1
    if pending:
        out.append((None, pending))
    if unknown_items and not out:
        unknown_items[cell.strip()] += 1
    for k, raw in out:
        if k is None and raw and unknown_items:
            unknown_items[raw] += 1
    return out


def parse_value(raw):
    """返回 (value, mean, status)。支持区间、括号均值、多样本拼接/逗号、断/× 除外。"""
    s = raw.strip().replace("（", "(").replace("）", ")")
    if "断" in s or "×" in s or "x" in s or not re.search(r"\d", s):
        return None, None, "shape"
    mean = None
    # 区间两端写法： (1.43—1.58)—1.63 / 1.21—(1.32—1.43)—1.46 / (0.13—0.15)
    m = re.fullmatch(r"\((\d+\.\d+)[-—–](\d+\.\d+)\)[-—–](\d+\.\d+)", s)
    if m:
        lo, mid, hi = float(m.group(1)), float(m.group(2)), float(m.group(3))
        return "%.2f\u2013%.2f" % (lo, hi), None, "ok"
    m = re.fullmatch(r"(\d+\.\d+)[-—–]\((\d+\.\d+)[-—–](\d+\.\d+)\)[-—–](\d+\.\d+)", s)
    if m:
        lo, hi = float(m.group(1)), float(m.group(4))
        return "%.2f\u2013%.2f" % (lo, hi), None, "ok"
    m = re.fullmatch(r"\((\d+\.\d+)[-—–](\d+\.\d+)\)", s)
    if m:
        lo, hi = float(m.group(1)), float(m.group(2))
        return "%.2f\u2013%.2f" % (lo, hi), None, "ok"
    m = re.fullmatch(r"([\d.,\-—–~]+)\s*\(([^()]*)\)\s*[①-⑳]?", s)
    if m:
        s, inner = m.group(1), m.group(2)
        im = [float(x) for x in re.findall(r"\d+\.\d+", inner)]
        if len(im) == 1:
            mean = "%.2f" % im[0]
        elif len(im) >= 2:
            mean = "%.2f" % ((min(im) + max(im)) / 2)
    if "," in s or "，" in s or "、" in s:
        vals = []
        for part in re.split(r"[,，、]", s):
            v, _mn, st = parse_value(part)
            if st == "ok" and v:
                for x in v.split("\u2013"):
                    vals.append(float(fix_mm(x)))
        if not vals:
            return None, None, "shape"
        lo, hi = min(vals), max(vals)
        v = "%.2f" % lo if lo == hi else "%.2f\u2013%.2f" % (lo, hi)
        if mean is None:
            mean = "%.2f" % (sum(vals) / len(vals))
        return v, mean, "ok"
    s = re.sub(r"[—–~～‐−一]", "-", s).replace("--", "-")
    s = re.sub(r"\s+", "", s)
    if not s:
        return None, None, "empty"
    if re.fullmatch(r"\d{3}", s):
        s = fix_mm(s)
    parts = _nums_split(s)
    if len(parts) > 1:
        vals = [float(x) for x in parts]
        lo, hi = min(vals), max(vals)
        v = "%.2f" % lo if lo == hi else "%.2f–%.2f" % (lo, hi)
        if mean is None:
            mean = "%.2f" % (sum(vals) / len(vals))
        return v, mean, "ok"
    m = re.fullmatch(r"(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)", s)
    if m:
        a, b = float(m.group(1)), float(m.group(2))
        if a == b:
            return "%.2f" % a, mean, "ok"
        if a > b:
            return s, mean, "reverse"
        return "%s–%s" % (m.group(1), m.group(2)), mean, "ok"
    if re.fullmatch(r"\d+(?:\.\d+)?", s):
        return s, mean, "ok"
    return None, None, "shape"


def parse_header(header):
    """表头格 → 每块的值列标签。返回 {labels, blocks, multi} 或 None。"""
    cells = [re.sub(r"\s+", "", c) for c in header if re.sub(r"\s+", "", c)]
    if not cells or not any(c in ("项目", "项日", "项月") for c in cells):
        return None
    blocks, cur = [], []
    for c in cells:
        if c in ("项目", "项日", "项月"):
            if cur:
                blocks.append(cur)
            cur = []
        else:
            cur.append(c)
    if cur:
        blocks.append(cur)
    if not blocks:
        return None
    n = max(len(b) for b in blocks)
    if any(len(b) != n for b in blocks):
        n = min(len(b) for b in blocks)
    labels = blocks[0] if blocks else []
    if len(labels) != n or not n:
        return None
    degree_words = ("大兵", "小兵", "中兵", "兵蚁", "兵蚊")
    multi = n >= 2 and any(any(d in lab for d in degree_words) for lab in labels)
    has_range = n >= 2 and any("范围" in lab for lab in labels)
    return {"labels": labels, "blocks": blocks, "n": n, "multi": multi,
            "has_range": has_range}


def _row_dict(key, val, mean):
    d = {"key": key, "value": val}
    if mean:
        d["mean"] = mean
    return d


def check_row(key, val, mean):
    """按术语类型校验并规范化；不合法返回 None。"""
    if not key or val is None:
        return None
    tkind = TERMS[key][3]
    if tkind == "count":
        if not re.fullmatch(r"\d+(?:\u2013\d+)?", val):
            return None
        return _row_dict(key, val, mean if mean and re.fullmatch(r"\d+", mean) else None)
    parts = []
    for part in val.split("\u2013"):
        part = fix_mm(part)
        try:
            x = float(part)
        except ValueError:
            return None
        if not (0.02 <= x <= 40):
            return None
        parts.append(part)
    val = "\u2013".join(parts)
    m = None
    if mean is not None:
        mean = fix_mm(mean)
        try:
            if 0.02 <= float(mean) <= 40:
                m = "%.2f" % float(mean)
        except ValueError:
            m = None
    return _row_dict(key, val, m)


def seq_rows(data, has_mean, unknown_items):
    """按格序把名目与值配对（支持 2/4/6 格交错、名目格含多个名目、值格含多个值）。"""
    pairs = []
    for ri, cells in enumerate(data):
        names = []
        for cell in cells:
            c = cell.strip()
            if not c or c in _PLACEHOLDER:
                continue
            if is_value_cell(c):
                for g in split_val_groups(c):
                    if names:
                        key, raw = names.pop(0)
                        val, mean, st = parse_value(g)
                        if st != "ok" or not key:
                            continue
                        d = check_row(key, val, mean)
                        if d:
                            d["_c"], d["_r"], d["_i"] = 0, ri, len(pairs)
                            pairs.append(d)
                    elif has_mean and pairs and "mean" not in pairs[-1]:
                        val, mean, st = parse_value(g)
                        if st == "ok" and re.fullmatch(r"\d+(?:\.\d+)?", val):
                            pairs[-1]["mean"] = val
            else:
                names.extend(match_items(c, unknown_items))
    return pairs


def build_multi(info, data, heading, fn, line):
    """双（多）品级多列表：每块 = 名目 + 各品级一值。返回 table dict 列表。"""
    labels = info["labels"]
    nb = len(info["blocks"])
    nv = info["n"]
    per = nb * (1 + nv)
    castes = []
    for lab in labels:
        zh, en, es = lab, lab, lab
        for dzh, z2, e2, s2 in DEGREES:
            if dzh in lab:
                zh, en, es = z2, e2, s2
                break
        castes.append((zh, en, es))
    rowsets = [[] for _ in labels]
    for ri, cells in enumerate(data):
        if len(cells) < per:
            continue
        for bi in range(nb):
            chunk = cells[bi * (1 + nv):(bi + 1) * (1 + nv)]
            if len(chunk) < 1 + nv:
                continue
            names = match_items(chunk[0])
            name = names[0][0] if names else None
            if not name:
                continue
            for ci in range(nv):
                val, mean, st = parse_value(chunk[1 + ci])
                if st != "ok":
                    continue
                d = check_row(name, val, mean)
                if d:
                    d["_r"], d["_i"] = ri, len(rowsets[ci])
                    rowsets[ci].append(d)
    tables = []
    caste_map = {"兵": "soldier", "成虫": "alate", "工蚁": "worker", "若虫": "nymph"}
    base_caste = "soldier"
    if "有翅" in heading or "成虫" in heading:
        base_caste = "alate"
    elif "工蚁" in heading or "工蚊" in heading:
        base_caste = "worker"
    for ci, rows in enumerate(rowsets):
        if len(rows) < 3:
            continue
        seen, uniq = set(), []
        for r in sorted(rows, key=lambda x: (x["_r"], x["_i"])):
            if r["key"] in seen:
                continue
            seen.add(r["key"])
            r.pop("_r", None), r.pop("_i", None)
            uniq.append(r)
        if len(uniq) < 3:
            continue
        zh, en, es = castes[ci]
        tables.append({"caste": base_caste, "heading": heading.strip(),
                       "label_zh": zh + "量度", "label_en": en + " measurements",
                       "label_es": "Medidas de " + es.lower(), "unit": "mm",
                       "src_file": fn, "src_line": line, "rows": uniq})
    return tables


def build_wide(row, hdrs, heading, fn, line):
    """单行宽表（#348/#350/#452/#454）：一格装全部名目，之后每品级一列或「范围+平均」两列。

    名目格切出的名目数 == 每个值格切出的值数才认定为宽表；否则交给普通解析。"""
    if len(row) < 3:
        return None
    names = [k for k, _ in match_items(row[0]) if k]
    if not (3 <= len(names) <= 12):
        return None
    groups = [split_values(c) for c in row[1:]]
    if not all(len(g) == len(names) for g in groups):
        return None
    hdr_words = []
    for h in hdrs:
        for c in h:
            if c in HEADER_WORDS or c in _HEADER_TOKENS:
                continue
            hdr_words.append(c)
    castes = []
    for w in hdr_words:
        if not any(d in w for d in ("兵", "成虫", "有翅", "工蚁", "工蚊")):
            continue
        if not castes or castes[-1] != w:
            castes.append(w)
    if len(castes) < 2:
        return None
    if len(groups) == 2 * len(castes):
        cols = [(i, i + 1) for i in range(0, len(groups), 2)]
        mode = "pair"
    elif len(groups) == len(castes):
        cols = [(i, None) for i in range(len(groups))]
        mode = "single"
    elif len(groups) == 2 * len(castes) - 1:
        cols = [(0, None)] + [(i, i + 1) for i in range(1, len(groups), 2)]
        mode = "single+pair"
    else:
        return None
    tables = []
    for ci, lab in enumerate(castes):
        lab = lab.replace("人兵", "大兵")
        gi, gj = cols[ci]
        rows, seen = [], set()
        for ni, key in enumerate(names):
            val, mean, st = parse_value(groups[gi][ni])
            if st != "ok":
                continue
            if gj is not None:
                mval, _, mst = parse_value(groups[gj][ni])
                if mst == "ok" and re.fullmatch(r"\d+(?:\.\d+)?", mval):
                    mean = mval
            if mode == "single":
                mean = None
            d = check_row(key, val, mean)
            if d and d["key"] not in seen:
                seen.add(d["key"])
                rows.append(d)
        if len(rows) < 2:
            continue
        caste = "soldier"
        if "成虫" in lab or "有翅" in lab:
            caste = "alate"
        elif "工" in lab:
            caste = "worker"
        zh, en, es = lab, lab, lab
        for dzh, z2, e2, s2 in DEGREES:
            if dzh in lab:
                zh, en, es = z2, e2, s2
                break
        title = re.sub(r"\s+", " ", heading).strip()
        tables.append({"caste": caste, "heading": title,
                       "label_zh": zh + "量度", "label_en": en + " measurements",
                       "label_es": "Medidas de " + es.lower(), "unit": "mm",
                       "src_file": fn, "src_line": line, "rows": rows})
    return tables or None


HEADER_CHARS = "项目日月范围平均量度 \t()（）mm★*"
_HEADER_TOKENS = ("项目", "项日", "项月", "范围", "平均", "量度", "星度", "最度", "况度")
# 书里表题的用字（OCR 变体）：「量度」「测定」「置度」「星度」「最度」「况度」……
_MEAS_KW = ("量度", "测定", "测量", "置度", "星度", "最度", "况度", "裂度", "昼度", "计量")


def is_measure_caption(s):
    """表题：短、无句读、含量度/测定等用字（容忍 OCR 把「量」写成置/星/最/况/裂）；
    也接受只标品级与 mm 的裸题，如「胖头象白蚁兵蚁( mm)」。"""
    t = re.sub(r"\s+", "", s)
    if not t or len(t) >= 90 or "。" in t:
        return False
    if any(k in t for k in _MEAS_KW):
        return True
    return bool(re.search(r"mm", t, re.I)) and bool(re.search(r"(兵|工|成虫|长翅|若虫)", t))


def is_header_line(s):
    """「项 目 范 围 平 均 项 目 量 度」这类表头被误当量度标题时返回 True。

    表头至少含两个表头词（容忍「星度/最度/况度」这类「量度」的 OCR 变体）；
    真正的量度标题（如「成虫量度(mm)」）只含一个表头词，不能误判成表头。"""
    flat = re.sub(r"\s+", "", s)
    if sum(1 for w in _HEADER_TOKENS if w in flat) >= 2:
        return True
    cells = [re.sub(r"\s+", "", c) for c in s.split("\t") if re.sub(r"\s+", "", c)]
    if len(cells) >= 3:
        fuzzy = HEADER_CHARS + "池范图顷星最况"
        short = True
        for c in cells:
            rest = c
            for ch in fuzzy:
                rest = rest.replace(ch, "")
            if len(rest) > 1:
                short = False
                break
        if short:
            return True
    rest = flat
    for ch in HEADER_CHARS:
        rest = rest.replace(ch, "")
    return not rest.strip()


def fix_mm(s):
    """OCR 掉小数点的毫米值：047 → 0.47、125 → 1.25。"""
    if "." in s or not s.isdigit():
        return s
    n = int(s)
    x = n / 100.0
    if 0.02 <= x <= 40:
        return "%.2f" % x
    x = n / 10.0
    if 0.02 <= x <= 40 and n >= 100:
        return "%.1f" % x
    return s


def is_entry_line(line):
    """条目行判定：编号 + 以中文名开头 + 行内有拉丁双名。
    「52.Science Press(Beijing)…」「5.后须；6.触角」「1.头部背面观」这类文献续行/
    图注行都带「编号.」却不以中文名开头或不含双名，必须排除，否则会截断条目区间。"""
    m = NUM_ENTRY.match(line)
    if not m:
        return None
    n = int(m.group(1))
    body = m.group(2)
    if not (1 <= n <= 500):
        return None
    if not re.match(r"\s*[\u4e00-\u9fa5]", body):
        return None
    if not has_binomial(body):
        return None
    return n


def foreign_caption(caption, zh):
    """量度标题若冠以别的种的中文名（如 #71 条目区间里出现「强颚长鼻白蚁兵蚁量度」），
    不能挂到本条目下，否则网页会显示成别的种的量度。"""
    norm = caption.replace("蚊", "蚁")
    zhn = (zh or "").replace("蚊", "蚁")
    if not is_measure_caption(norm) or not zhn:
        return False
    if zhn in norm:
        return False
    return bool(re.search(r"[\u4e00-\u9fff]{2,10}?白蚁", norm))


def _cjk(s):
    return re.sub(r"[\s　]", "", s).replace("蚊", "蚁")


def caption_matches(caption, zh):
    """量度标题是否属于本种。中文名有 OCR 变体，所以比字集覆盖：
    标题去掉品级/「量度(mm)」后的种名片段，与中文名逐字比较，允许 1 个字不同
    （OCR 常见 颚↔题/颗、蚁↔蚊）；差 2 个字以上视为别的种，不能挂到本条目下。"""
    cap = _cjk(caption)
    zhn = _cjk(zh or "")
    if not zhn:
        return True  # 拿不到本种中文名时不做判断（宁可挂上，也不静默丢表）
    if zhn in cap:
        return True
    core = re.split(r"(大兵蚁|小兵蚁|兵蚁|工蚁|有翅成虫|若虫|成虫|量度|测定|置度|星度|最度|况度|裂度|昼度|计量)", cap)[0]
    if len(core) < 2:
        return True  # 裸标题（只写「兵蚁量度」）一律算本种
    core, zhn = core.replace("蚊", "蚁"), zhn.replace("蚊", "蚁")
    if abs(len(core) - len(zhn)) > 2:
        return False
    common = len(set(core) & set(zhn))
    return common >= len(zhn) - 1


def find_entries(files, book_map):
    """按 book_n + 中文名定位条目行；返回 {(file, line): entry_no} 与各自区间。"""
    hits = {}
    for fn in files:
        lines = io.open(os.path.join(LIB, fn), encoding="utf-8", errors="replace").read().split("\n")
        for i, ln in enumerate(lines):
            m = NUM_ENTRY.match(ln)
            if not m:
                continue
            n = int(m.group(1))
            if n not in book_map:
                continue
            zh = book_map[n]
            body = m.group(2)
            ok = has_binomial(body)
            if not ok and i + 1 < len(lines):
                # 种名折行（如 #195「Reticulitermes(F.)」下一行才是种名）
                ok = has_binomial(body + " " + lines[i + 1])
            if zh in body and ok:
                hits.setdefault(n, []).append((fn, i))
    return hits


def main():
    fauna = shard_io.load("fauna_species")
    book_map = {}
    url_by_n = {}
    for url, rec in fauna.items():
        try:
            n = int(rec.get("book_n") or 0)
        except (TypeError, ValueError):
            continue
        name = (rec.get("book_name") or "").strip()
        zh = re.sub(r"\s*[A-Z].*$", "", name).strip()
        if n and zh:
            book_map.setdefault(n, zh)
            url_by_n.setdefault(n, url)

    files = sorted(f for f in os.listdir(LIB) if f.endswith(".txt"))
    next_file = {}
    for _i, _f in enumerate(files):
        if _i + 1 < len(files):
            next_file[_f] = files[_i + 1]
    hits = find_entries(files, book_map)
    # 读取各文件行
    cache = {}
    def lines_of(fn):
        if fn not in cache:
            cache[fn] = io.open(os.path.join(LIB, fn), encoding="utf-8", errors="replace").read().split("\n")
        return cache[fn]

    result = {}
    qc = collections.Counter()
    skipped = []
    unknown_items = collections.Counter()
    for n, places in hits.items():
        fn, st = places[0]
        lines = lines_of(fn)
        # 终点：同一文件里下一条编号更大、且带拉丁双名的「编号. 名称」条目行
        en = len(lines)
        for k in range(st + 1, len(lines)):
            nn = is_entry_line(lines[k])
            if nn is not None and nn > n:
                en = k
                break
        # 分卷切在种草中间时（如 #6 海南堆砂白蚁），量度表会跑到下一分卷开头：
        # 本条在卷末结束 → 把下一卷的开头接到本条窗口末尾，直到出现下一条编号。
        if en == len(lines) and fn in next_file:
            aux = lines_of(next_file[fn])
            stop = len(aux)
            for k, ln in enumerate(aux):
                nn = is_entry_line(ln)
                if nn is not None and nn > n:
                    stop = k
                    break
            lines = lines + aux[:stop]
            en = len(lines)
        i = st
        dist_seen = False
        while i < en:
            s = lines[i].strip()
            s_flat = re.sub(r"\s+", "", s)
            if s_flat.startswith(("分布", "地理分布")):
                dist_seen = True
            if (is_measure_caption(s)
                    and "括号" not in s
                    and not is_header_line(s)
                    and (not dist_seen or caption_matches(s, book_map.get(n)))):
                j = i + 1
                block = []
                while j < en:
                    t = lines[j]
                    ts = t.strip()
                    if not ts:
                        if block:
                            break
                        j += 1
                        continue
                    if is_measure_caption(ts) and not is_header_line(ts):
                        break
                    if ts.startswith(("分布", "寄主", "生物学", "习性", "图", "注")) or is_entry_line(t):
                        break
                    if re.match(r"^[（(][一二三四五六七八九十百\d]+[）)]", ts):
                        break
                    if "\t" not in t and len(ts) > 45 and "。" in ts:
                        break
                    block.append(t)
                    j += 1
                    if len(block) > 40:
                        break
                tbl, why = build_table(s, block, url_by_n.get(n), unknown_items, fn, i + 1)
                if tbl:
                    tbls = tbl if isinstance(tbl, list) else [tbl]
                    for t in tbls:
                        result.setdefault(url_by_n[n], []).append(t)
                        qc["ok_tables"] += 1
                        qc["ok_rows"] += len(t["rows"])
                else:
                    qc["skip_" + why.split(":")[0]] += 1
                    skipped.append("#%d %s | %s | %s" % (n, fn, s, why))
                i = j
            else:
                i += 1

    terms = {k: {"zh": v[0], "en": v[1], "es": v[2], "kind": v[3]} for k, v in TERMS.items()}
    out_m = {}
    for url, tables in result.items():
        rec = fauna.get(url) or {}
        out_m[url] = {"book_n": str(rec.get("book_n") or "").strip(),
                      "book_name": rec.get("book_name", ""),
                      "tables": tables}
    io.open(os.path.join(ROOT, "_data", "fauna_measure_terms.json"), "w", encoding="utf-8", newline="\n").write(
        json.dumps(terms, ensure_ascii=False, indent=1, sort_keys=True))
    # sorted keys, recursively: the pre-split aggregate was dumped with
    # sort_keys=True, so sorted order keeps a no-op run from rewriting every shard
    out_m = {url: _sorted_deep(rec) for url, rec in sorted(out_m.items())}
    written, removed = shard_io.save("fauna_measurements", out_m)
    rep = ["ok_tables=%d ok_rows=%d urls=%d entries_hit=%d" % (qc["ok_tables"], qc["ok_rows"], len(out_m), len(hits))]
    rep += ["%s\t%d" % (k, v) for k, v in sorted(qc.items()) if k.startswith("skip_")]
    rep += ["", "UNKNOWN ITEMS"] + ["%s\t%d" % (k, v) for k, v in unknown_items.most_common(60)]
    rep += ["", "SKIPPED"] + skipped[:250]
    io.open(os.path.join(ROOT, "_tmp", "_measure_qc.txt"), "w", encoding="utf-8").write("\n".join(rep))
    print("ok", qc["ok_tables"], "urls", len(out_m), "shard files", written, "removed", removed,
          "hits", len(hits))


def _sorted_deep(value):
    if isinstance(value, dict):
        return {k: _sorted_deep(value[k]) for k in sorted(value)}
    if isinstance(value, list):
        return [_sorted_deep(v) for v in value]
    return value


HEADER_WORDS = ("项目", "项日", "项月", "项", "范围", "范图", "平均", "平", "量度", "量",
                "范围平均", "★", "*", "mm", "(mm)")
_PLACEHOLDER = {"一", "—", "-", "–", "～", "~", "★", "*", ""}
_ITEM_NAMES = sorted(set(VARIANTS) | set(FIX), key=len, reverse=True)
_VALUE_CHARS = re.compile(r"^[\d.\-—–～~()（），,]+$")


def split_items(cell):
    """一格→项目名列表：已知术语按最长匹配切；切不动就整格当一个未知项。"""
    s = re.sub(r"\s+", "", cell.strip())
    if not s or s in _PLACEHOLDER:
        return []
    out, rest = [], s
    while rest:
        hit = None
        for name in _ITEM_NAMES:
            if rest.startswith(name):
                hit = name
                break
        if not hit:
            return [s]
        out.append(hit)
        rest = rest[len(hit):]
    return out


def split_values(cell):
    """一格→数值列表：仅当空格分隔的每一段都像数值时才拆。"""
    s = cell.strip()
    parts = s.split()
    if len(parts) > 1 and all(_VALUE_CHARS.match(p) and re.search(r"\d", p) for p in parts):
        return parts
    return [s]


def build_table(heading, block, url, unknown_items, fn="", line=0):
    if not url:
        return None, "no_url"
    if not block:
        return None, "empty"
    data = []
    hdrs = []
    header = None
    hmean = False
    for raw in block:
        cells = [re.sub(r"\s+", " ", c).strip() for c in raw.split("\t")]
        while cells and not cells[-1]:
            cells.pop()
        if not any(cells):
            continue
        flat = [re.sub(r"\s+", "", c) for c in cells if c]
        if not any(re.search(r"\d", c) for c in cells):
            if flat:
                hdrs.append(flat)
            if header is None and flat and (all(c in HEADER_WORDS for c in flat)
                    or (any(c in ("项目", "项日", "项月") for c in flat) and len(flat) >= 4)):
                header = flat
                hmean = any("平" in c for c in flat)
            continue
        data.append(cells)
    if not data:
        return None, "nodata"
    # 单行宽表（#348 河口钩白蚁这类）：一格含全部名目，每个品级一或两列值
    if len(data) == 1:
        wide = build_wide(data[0], hdrs, heading, fn, line)
        if wide:
            return wide, ""
    six = sum(1 for c in data if len(c) == 6)
    has_mean = hmean or six * 2 >= len(data)
    info = parse_header(header) if header else None
    if info and info.get("has_range") and not info.get("multi"):
        # 地区×量度宽表（#256）：一列名目 + 多地区样本 + 末尾「范围」列 → 只取范围列；
        # 四/六格交错表（名目、范围、平均…）不能这样压，交给 seq_rows 顺序配对。
        d2 = []
        for c in data:
            if len(c) >= 5 and sum(1 for x in c if not re.search(r"\d", x)) == 1:
                d2.append([c[0], c[-1]])
            elif len(c) >= 2:
                d2.append(c)
        if len(d2) >= 3:
            data = d2
    if info and info.get("multi"):
        tables = build_multi(info, data, heading, fn, line)
        if tables:
            return tables, ""
        return None, "toofew"
    pairs = seq_rows(data, has_mean, unknown_items)
    kept = len(pairs)
    if kept < 2:
        return None, "toofew"

    # 按原书版式重排：左栏自上而下，再右栏自上而下（网页上是单列，交错顺序读起来是乱的）
    pairs.sort(key=lambda p: (p["_c"], p["_r"], p["_i"]))
    for p in pairs:
        p.pop("_c", None), p.pop("_r", None), p.pop("_i", None)
    seen = set()
    uniq = []
    for p in pairs:
        if p["key"] in seen:
            continue
        seen.add(p["key"])
        uniq.append(p)
    pairs = uniq
    title = re.sub(r"\s+", " ", heading).strip()
    title = re.sub(r"(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])", "", title)
    title = title.replace("脱翅虫蚁", "脱翅成虫").replace("兵型", "兵蚁").replace("兵蚊", "兵蚁")
    title = title.replace("〔", "(").replace("〕", ")").replace("{", "(").replace("}", ")")
    title = re.sub(r"\((?:mm|mn|mns|run|mam|mm\)|mm\})\s*$", "", title, flags=re.I).strip()
    title = re.sub(r"\((?:mm|mn|mns|run|mam)[^)]*\)\s*$", "", title, flags=re.I).strip()
    caste = "soldier"
    if "有翅" in title or "成虫" in title or "脱翅" in title or "长翅" in title:
        caste = "alate"
    elif "工蚁" in title or "工蚊" in title:
        caste = "worker"
    elif "若虫" in title:
        caste = "nymph"
    label_zh, label_en, label_es = caste_label(title)
    return {"caste": caste, "heading": title, "label_zh": label_zh, "label_en": label_en,
            "label_es": label_es, "unit": "mm", "src_file": fn, "src_line": line, "rows": pairs}, ""


DEGREES = [
    ("大兵蚁", "大兵蚁", "Major soldier", "Soldado mayor"),
    ("大兵", "大兵蚁", "Major soldier", "Soldado mayor"),
    ("中兵蚁", "中兵蚁", "Medium soldier", "Soldado mediano"),
    ("中兵", "中兵蚁", "Medium soldier", "Soldado mediano"),
    ("小兵蚁", "小兵蚁", "Minor soldier", "Soldado menor"),
    ("小兵", "小兵蚁", "Minor soldier", "Soldado menor"),
]
CASTES = [
    ("有翅成虫", "有翅成虫", "Alate", "Alado"),
    ("脱翅成虫", "脱翅成虫", "Dealate", "Dealado"),
    ("长翅成虫", "长翅成虫", "Macropterous alate", "Alado macróptero"),
    ("兵蚁", "兵蚁", "Soldier", "Soldado"),
    ("兵蚊", "兵蚁", "Soldier", "Soldado"),
    ("工蚁", "工蚁", "Worker", "Obrera"),
    ("工蚊", "工蚁", "Worker", "Obrera"),
    ("若虫", "若虫", "Nymph", "Ninfa"),
    ("王与后", "王与后", "King and queen", "Rey y reina"),
    ("成虫", "成虫", "Imago", "Imago"),
]


def caste_label(title):
    """标题 → 品级标签（去掉物种名，保留「大兵蚁」这类级别词）。"""
    deg = None
    for zh, z2, en, es in DEGREES:
        if zh in title:
            deg = (z2, en, es)
            break
    for zh, z2, en, es in CASTES:
        if zh in title:
            return (deg[0] if deg else z2) + "量度", \
                   (deg[1] if deg else en) + " measurements", \
                   "Medidas de " + ((deg[2] if deg else es).lower())
    if deg:
        return deg[0] + "量度", deg[1] + " measurements", "Medidas de " + deg[2].lower()
    return "量度", "Measurements", "Medidas"


main()
