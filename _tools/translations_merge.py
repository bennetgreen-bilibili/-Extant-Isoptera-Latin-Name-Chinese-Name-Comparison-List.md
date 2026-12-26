#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate translation shards and write them into the _data/translations_<lang>/ tree.

Usage:
    python _tools/translations_merge.py --files fauna_families,fauna_genera,fauna_keys,morphology_genera
    python _tools/translations_merge.py --all
    python _tools/translations_merge.py --all --check-only

Checks per shard: key set, JSON validity, structure identity, empty stays empty,
no CJK left, no numeric token lost, no Latin (genus/author) token lost.
Exit code 1 if any shard is invalid, 0 otherwise (the shards that did pass are
still written, so a partial wave can be delivered). Nothing is ever written as a
single aggregate file: _data/translations_<lang>/ is the only copy.
"""
import argparse
import copy
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "_data")
sys.path.insert(0, os.path.join(ROOT, "_tools"))

import shard_io  # noqa: E402
TR = os.path.join(ROOT, "_tmp", "tr")
LANGS = ("en", "es", "vi", "fr", "pt", "de", "ja", "ar", "hi")
ORDER = ["meta", "morphology_genera", "morphology_species", "fauna_families",
         "fauna_genera", "fauna_species", "fauna_keys"]
NAMES = [n for n in ORDER if n != "meta"]

CJK_RE = re.compile(r"[\u3400-\u9fff\uff00-\uffef]")
LATIN_RE = re.compile(r"\b[A-Z][a-z]{2,}\b")
NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")

# Capitalised non-taxonomic words that occur verbatim in the Chinese source
# (field labels, quoted German/English terms). Translating them is correct.
LATIN_IGNORE = {
    "Citation", "Description", "Diagnosis", "Imago", "Untergattung", "Soldat",
    "Arbeiter", "Grössen", "Zwei", "Family", "Subfamily", "Genus", "Subgenus",
    "Species", "Subspecies", "Type", "Holotype", "Paratype", "Lectotype",
    "Neotype", "Figure", "Table", "Plate", "Text", "Original", "Termite",
    "Termites", "Worker", "Soldier", "Alate", "Nymph", "Distribution", "Biology",
    "Note", "Key", "Keys", "Genera", "Synonym", "Synonyms", "Appendix",
    "Section", "Chinese", "English", "Latin", "Greek", "Neotropical",
    "Afrotropical", "Palaearctic", "Nearctic", "Oriental", "Indomalayan",
    "Holocene", "Miocene", "Oligocene", "Eocene", "Cretaceous", "Jurassic",
}

LABELS = {
    "en": {"鉴别要点": "Diagnostic characters", "有翅成虫": "Alate",
           "兵蚁": "Soldier", "工蚁": "Worker", "若虫": "Nymph"},
    "es": {"鉴别要点": "Caracteres diagnósticos", "有翅成虫": "Alado",
           "兵蚁": "Soldado", "工蚁": "Obrero", "若虫": "Ninfa"},
    "fr": {"鉴别要点": "Caractères diagnostiques", "有翅成虫": "Imago ailé",
           "兵蚁": "Soldat", "工蚁": "Ouvrier", "若虫": "Nymphe"},
    "vi": {"鉴别要点": "Đặc điểm chẩn đoán", "有翅成虫": "Cá thể có cánh",
           "兵蚁": "Lính", "工蚁": "Thợ", "若虫": "Thiếu trùng"},
    "pt": {"鉴别要点": "Caracteres diagnósticos", "有翅成虫": "Alado",
           "兵蚁": "Soldado", "工蚁": "Operário", "若虫": "Ninfa"},
    "de": {"鉴别要点": "Diagnostische Merkmale", "有翅成虫": "Geflügelte Imago",
           "兵蚁": "Soldat", "工蚁": "Arbeiter", "若虫": "Nymphe"},
    "ja": {"鉴别要点": "識別形質", "有翅成虫": "有翅虫",
           "兵蚁": "兵アリ", "工蚁": "働きアリ", "若虫": "若虫"},
    "ar": {"鉴别要点": "الصفات التشخيصية", "有翅成虫": "الحشرة المجنحة",
           "兵蚁": "الجندي", "工蚁": "العامل", "若虫": "الحورية"},
    "hi": {"鉴别要点": "पहचान के लक्षण", "有翅成虫": "पंखयुक्त वयस्क",
           "兵蚁": "सैनिक", "工蚁": "श्रमिक", "若虫": "निम्फ"},
}

# Number words so that "第 3 缘齿" -> "third marginal tooth" and "2 倍" -> "twice"
# are not reported as lost numbers. Only bare integers 1..29 are eligible.
_NUM_WORDS = {
    "en": {
        1: ["one", "first"], 2: ["two", "second", "twice"], 3: ["three", "third", "thrice"],
        4: ["four", "fourth", "quarter", "quarterS"], 5: ["five", "fifth"],
        6: ["six", "sixth"], 7: ["seven", "seventh"], 8: ["eight", "eighth"],
        9: ["nine", "ninth"], 10: ["ten", "tenth"], 11: ["eleven", "eleventh"],
        12: ["twelve", "twelfth"], 13: ["thirteen", "thirteenth"],
        14: ["fourteen", "fourteenth"], 15: ["fifteen", "fifteenth"],
        16: ["sixteen", "sixteenth"], 17: ["seventeen", "seventeenth"],
        18: ["eighteen", "eighteenth"], 19: ["nineteen", "nineteenth"],
        20: ["twenty", "twentieth"], 21: ["twenty-one", "twenty-first"],
        22: ["twenty-two", "twenty-second"], 23: ["twenty-three", "twenty-third"],
        24: ["twenty-four", "twenty-fourth"], 25: ["twenty-five", "twenty-fifth"],
        26: ["twenty-six", "twenty-sixth"], 27: ["twenty-seven", "twenty-seventh"],
        28: ["twenty-eight", "twenty-eighth"], 29: ["twenty-nine", "twenty-ninth"],
    },
    "es": {
        1: ["uno", "un", "una", "primero", "primera", "primer"], 2: ["dos", "segundo", "segunda", "veces"],
        3: ["tres", "tercero", "tercera", "tercio", "tercer"], 4: ["cuatro", "cuarto", "cuarta"],
        5: ["cinco", "quinto", "quinta"], 6: ["seis", "sexto", "sexta"],
        7: ["siete", "séptimo", "séptima", "sétimo"], 8: ["ocho", "octavo", "octava"],
        9: ["nueve", "noveno", "novena"], 10: ["diez", "décimo", "décima"],
        11: ["once", "undécimo"], 12: ["doce", "duodécimo"], 13: ["trece", "decimotercero"],
        14: ["catorce", "decimocuarto"], 15: ["quince", "decimoquinto"],
        16: ["dieciséis", "decimosexto"], 17: ["diecisiete", "decimoséptimo"],
        18: ["dieciocho", "decimoctavo"], 19: ["diecinueve", "decimonoveno"],
        20: ["veinte", "vigésimo"], 21: ["veintiuno", "vigésimo primero"],
        22: ["veintidós", "vigésimo segundo"], 23: ["veintitrés", "vigésimo tercero"],
        24: ["veinticuatro", "vigésimo cuarto"], 25: ["veinticinco", "vigésimo quinto"],
    },
    # forms are diacritic-free: _has_word() compares against fold(dst)
    "fr": {
        1: ["un", "une", "premier", "premiere", "seul", "seule"],
        2: ["deux", "deuxieme", "second", "seconde", "double", "moitie"],
        3: ["trois", "troisieme", "tiers", "triple"], 4: ["quatre", "quatrieme", "quart"],
        5: ["cinq", "cinquieme"], 6: ["six", "sixieme"], 7: ["sept", "septieme"],
        8: ["huit", "huitieme"], 9: ["neuf", "neuvieme"], 10: ["dix", "dixieme"],
        11: ["onze", "onzieme"], 12: ["douze", "douzieme"], 13: ["treize", "treizieme"],
        14: ["quatorze", "quatorzieme"], 15: ["quinze", "quinzieme"],
        16: ["seize", "seizieme"], 17: ["dix-sept", "dix-septieme"],
        18: ["dix-huit", "dix-huitieme"], 19: ["dix-neuf", "dix-neuvieme"],
        20: ["vingt", "vingtieme"],
    },
}

for _lang, _table in _NUM_WORDS.items():
    for _n, _forms in list(_table.items()):
        _table[_n] = [f for f in _forms if not f.endswith("S")]


def _words_for(lang, n):
    forms = _NUM_WORDS.get(lang, {}).get(n)
    if forms is None:
        return []
    return list(forms)


def _has_word(lang, dst, n):
    low = fold(dst).lower()
    for form in _words_for(lang, n):
        # allow a plural / hyphenated continuation ("two-thirds", "four-fifths")
        if re.search(r"(?<![a-z])" + re.escape(form) + r"s?(?![a-z])", low):
            return True
    return False


def num_runs(s):
    """Digit runs; decimal commas and points are equivalent (es-ES types 0,48)."""
    s = s.replace(",", ".") if re.search(r"\d,\d", s) else s
    return NUM_RE.findall(s)


PHRASES = [
    (r"one and a half", "1.5"), (r"two and a half", "2.5"),
    (r"uno y medio", "1.5"), (r"una y media", "1.5"), (r"dos y medio", "2.5"),
    (r"\bel doble\b", "2"), (r"\btwice\b", "2"), (r"\bthrice\b", "3"),
    (r"\bboth\b", "2"), (r"\bambos\b", "2"), (r"\bambas\b", "2"),
    (r"\ba single\b", "1"), (r"\bsingle\b", "1"),
    (r"\bunico\b", "1"), (r"\bunica\b", "1"),
    (r"un et demi", "1.5"), (r"une et demie", "1.5"), (r"deux et demi", "2.5"),
    (r"\ble double\b", "2"), (r"\bdeux fois\b", "2"), (r"\btrois fois\b", "3"),
    (r"\bles deux\b", "2"), (r"\bunique\b", "1"),
]


def normalize_phrases(dst):
    low = fold(dst).lower()
    for pat, rep in PHRASES:
        low = re.sub(pat, rep, low)
    return low


def missing_numbers(src, dst, lang):
    have = set(num_runs(normalize_phrases(dst)))
    # Fractions like 2/3 are legitimately rendered "two-thirds": once the
    # denominator (and an explicit numerator, if not 1) is spelled out there,
    # both terms are accounted for.
    frac_ok = set()
    for a, b in re.findall(r"(\d+)\s*/\s*(\d+)", src):
        if _has_word(lang, dst, int(b)) and (a == "1" or _has_word(lang, dst, int(a))):
            frac_ok.update([a, b])
    miss = []
    for tok in num_runs(src):
        if tok in have:
            continue
        if re.fullmatch(r"\d{1,2}", tok) and _has_word(lang, dst, int(tok)):
            continue
        if tok in frac_ok:
            continue
        miss.append(tok)
    return sorted(set(miss))


def fold(s):
    """Strip diacritics so that Grassé/Grasse compare equal (author-name check only)."""
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))


NAME_FIELDS = {"latin", "book_name"}
_VOCAB = None


def load_source(name):
    """Read one translatable source: `_data/<name>/` shards, else the single file."""
    if shard_io.exists(name):
        return shard_io.load(name)
    with open(os.path.join(DATA, name + ".json"), encoding="utf-8") as fh:
        return json.load(fh)


def build_vocab():
    """Taxonomic names and authorities that must survive translation.

    Harvested from the source data: page keys (/genus/coptotermes/ -> Coptotermes),
    plus the latin-name and citation fields. Any other capitalised word in the
    Chinese prose (Malpighian, Untergattung, Ticuna...) is a normal word that is
    supposed to be translated, so it is not checked.
    """
    vocab = set(LATIN_IGNORE)
    objs = []
    for fn in sorted(os.listdir(DATA)):
        if fn.endswith(".json"):
            try:
                with open(os.path.join(DATA, fn), encoding="utf-8") as fh:
                    objs.append(json.load(fh))
            except Exception:  # noqa: BLE001
                continue
    # The six translated sources may be shard trees now (one file per genus/species).
    for name in NAMES:
        try:
            objs.append(load_source(name))
        except Exception:  # noqa: BLE001
            continue
    for obj in objs:
        stack = [obj]
        while stack:
            cur = stack.pop()
            if isinstance(cur, dict):
                for k, v in cur.items():
                    if isinstance(k, str) and k.startswith("/") and k.endswith("/"):
                        for seg in k.strip("/").split("/"):
                            for part in seg.split("-"):
                                if len(part) >= 3:
                                    vocab.add(part[0].upper() + part[1:])
                    if isinstance(v, str) and k in NAME_FIELDS:
                        vocab.update(LATIN_RE.findall(v))
                    elif isinstance(v, (dict, list)):
                        stack.append(v)
            elif isinstance(cur, list):
                stack.extend(cur)
    return vocab


def vocab():
    global _VOCAB
    if _VOCAB is None:
        _VOCAB = build_vocab()
    return _VOCAB


def check_string(src, dst, where, problems, lang="en"):
    if not isinstance(dst, str):
        problems.append("%s: not a string" % where)
        return
    if src == "":
        if dst != "":
            problems.append("%s: expected empty string, got %r" % (where, dst[:40]))
        return
    if not dst.strip():
        problems.append("%s: empty translation for non-empty source" % where)
        return
    if lang == "ja":
        # Japanese legitimately uses Kanji and fullwidth punctuation; flag only untranslated Chinese strings.
        if dst.strip() == src.strip() and len(src.strip()) >= 8 and CJK_RE.search(src) and not re.search(r"[\u3040-\u30ff]", dst):
            problems.append("%s: untranslated Chinese in ja" % where)
    elif CJK_RE.search(dst):
        problems.append("%s: leftover CJK %r" % (where, CJK_RE.search(dst).group(0)))
    miss = missing_numbers(src, dst, lang)
    if miss:
        problems.append("%s: numeric tokens lost %s" % (where, miss))
    flat = fold(dst).replace(" ", "")
    known = vocab()
    for tok in LATIN_RE.findall(src):
        if tok in LATIN_IGNORE or tok not in known:
            continue
        if tok not in dst and fold(tok) not in flat:
            problems.append("%s: Latin token lost %r" % (where, tok))


def check_tree(src, dst, where, problems, lang="en"):
    if isinstance(src, dict):
        if not isinstance(dst, dict):
            problems.append("%s: expected object" % where)
            return
        if set(src) != set(dst):
            problems.append("%s: key mismatch %s" % (where, sorted(set(src) ^ set(dst))))
        for k in src:
            if k in dst:
                check_tree(src[k], dst[k], where + "." + str(k), problems, lang)
    elif isinstance(src, list):
        if not isinstance(dst, list):
            problems.append("%s: expected array" % where)
            return
        if len(src) != len(dst):
            problems.append("%s: array length %d -> %d" % (where, len(src), len(dst)))
            return
        for i, (a, b) in enumerate(zip(src, dst)):
            check_tree(a, b, "%s[%d]" % (where, i), problems, lang)
    elif isinstance(src, str):
        check_string(src, dst, where, problems, lang)


def validate_shard(name, lang, shard_meta):
    fn = shard_meta["file"]
    in_path = os.path.join(TR, lang, fn)
    out_path = os.path.join(TR, "out", lang, fn)
    problems = []
    if not os.path.exists(out_path):
        return None, ["%s: missing output file" % fn]
    try:
        with open(in_path, encoding="utf-8") as fh:
            src = json.load(fh)
        with open(out_path, encoding="utf-8") as fh:
            dst = json.load(fh, object_pairs_hook=dict)
    except Exception as exc:  # noqa: BLE001
        return None, ["%s: invalid JSON: %s" % (fn, exc)]
    check_tree(src, dst, fn, problems, lang)
    return dst, problems


def build_entry(name, url, src_entry, tr_entry, lang):
    """Splice translated strings back into (a copy of) the source structure."""
    if name.startswith("morphology_"):
        sections = []
        for s_src, s_tr in zip(src_entry["sections"], tr_entry["sections"]):
            label = s_tr.get("label", "")
            canon = LABELS[lang].get(s_src.get("label", ""))
            sections.append({"label": canon or label, "text": s_tr.get("text", "")})
        out = {"sections": sections}
        if "note" in src_entry:
            out["note"] = tr_entry.get("note", "")
        return out
    if name == "fauna_keys":
        out = copy.deepcopy(src_entry)
        for ki, k_tr in enumerate(tr_entry["keys"]):
            k_out = out["keys"][ki]
            for f in ("title", "caste", "note", "source", "src_short"):
                if f in k_out and f in k_tr:
                    k_out[f] = k_tr[f]
            for ci, c_tr in enumerate(k_tr["couplets"]):
                leads_out = k_out["couplets"][ci]["leads"]
                for li, l_tr in enumerate(c_tr["leads"]):
                    leads_out[li]["t"] = l_tr["t"]
        if "omitted" in tr_entry:
            out["omitted"] = tr_entry["omitted"]
        return out
    # fauna_*
    out = {}
    for f, val in src_entry.items():
        if f in ("en", "book_n"):
            continue
        if f in tr_entry:
            out[f] = tr_entry[f]
        else:
            out[f] = val
    return out


def sort_deep(obj):
    if isinstance(obj, dict):
        return {k: sort_deep(obj[k]) for k in sorted(obj)}
    if isinstance(obj, list):
        return [sort_deep(v) for v in obj]
    return obj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--files")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--langs", default="en,es")
    ap.add_argument("--check-only", action="store_true")
    ap.add_argument("--allow-soft-warnings", action="store_true",
                    help="still merge shards that only have numeric/Latin token warnings (reject only structural/CJK/empty errors)")
    args = ap.parse_args()

    names = NAMES if args.all else [x.strip() for x in (args.files or "").split(",") if x.strip()]
    langs = [x.strip() for x in args.langs.split(",") if x.strip()]
    if not names:
        ap.error("give --files or --all")

    total_bad = 0
    report = {}
    merged = {lang: {} for lang in langs}
    prev = {}
    for lang in langs:
        ds = "translations_%s" % lang
        prev[lang] = shard_io.load(ds) if shard_io.exists(ds) else {}
    for name in names:
        man_path = os.path.join(TR, "manifest_%s.json" % name)
        if not os.path.exists(man_path):
            print("[%s] no manifest - skipped" % name)
            continue
        with open(man_path, encoding="utf-8") as fh:
            man = json.load(fh)
        src_all = load_source(name)
        for lang in langs:
            good = {}
            bad_shards = []
            for shard in man["shards"]:
                dst, problems = validate_shard(name, lang, shard)
                hard = [p for p in problems if not ("numeric tokens lost" in p or "Latin token lost" in p)]
                is_bad = bool(hard) if args.allow_soft_warnings else bool(problems)
                if is_bad:
                    bad_shards.append(shard["file"])
                    total_bad += 1
                    print("[%s/%s] %s FAILED" % (name, lang, shard["file"]))
                    for p in (hard if args.allow_soft_warnings else problems)[:8]:
                        print("    -", p)
                    shown_list = hard if args.allow_soft_warnings else problems
                    if len(shown_list) > 8:
                        print("    ... %d more" % (len(shown_list) - 8))
                else:
                    good.update(dst)
            entries = {}
            missing = [u for u in src_all if u not in good]
            if missing:
                print("[%s/%s] %d keys missing: %s" % (name, lang, len(missing), missing[:5]))
            for url, src_entry in src_all.items():
                if url in good:
                    entries[url] = build_entry(name, url, src_entry, good[url], lang)
            merged[lang][name] = entries
            report[(name, lang)] = {
                "keys": len(src_all), "translated": len(entries),
                "chars": man["total_chars"], "shards": len(man["shards"]),
                "bad_shards": bad_shards,
            }
            print("[%s/%s] %d/%d keys, %d shards, %d bad"
                  % (name, lang, len(entries), len(src_all), len(man["shards"]), len(bad_shards)))

    if args.check_only:
        return 1 if total_bad else 0

    meta = {
        "schema": 1,
        "review": "machine-assisted",
        "note": ("Machine-assisted translation of the Chinese taxonomic prose in _data/*.json. "
                 "Latin names, authorities, years and measurements are kept verbatim; "
                 "the pre-existing English abstracts in the source `en` fields are not duplicated here."),
    }
    for lang in langs:
        root = {"meta": meta}
        cov = {"keys": 0, "chars": 0, "files": {}}
        for name in ORDER[1:]:
            if name in merged[lang] and merged[lang][name]:
                root[name] = sort_deep(merged[lang][name])
                cov["files"][name] = {"keys": len(merged[lang][name]),
                                      "chars": report.get((name, lang), {}).get("chars", 0)}
            elif isinstance(prev[lang].get(name), dict) and prev[lang][name]:
                # out of scope for this run (e.g. W2): carry the existing block over
                root[name] = prev[lang][name]
                pf = (prev[lang].get("meta", {}).get("coverage", {}) or {}).get("files", {}).get(name, {})
                cov["files"][name] = {"keys": len(prev[lang][name]),
                                      "chars": pf.get("chars", 0)}
            else:
                continue
            cov["keys"] += cov["files"][name]["keys"]
            cov["chars"] += cov["files"][name]["chars"]
        root["meta"] = dict(meta, coverage=cov)
        ds = "translations_%s" % lang
        written, removed = shard_io.save(ds, root)
        print("wrote _data/%s/ (%d keys, %d CJK source chars, %d shard files, %d removed)"
              % (ds, cov["keys"], cov["chars"], len(written), len(removed)))
    return 1 if total_bad else 0


if __name__ == "__main__":
    sys.exit(main())
