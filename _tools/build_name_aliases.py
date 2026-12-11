#!/usr/bin/env python3
"""收集白蚁俗名 → 学名映射，供站内 AI 的俗名解析使用。

输入：api/v1/names.json（已接受种及其中文正名）
输出：_data/name_aliases.json（单文件；build_api.py 会派生成 api/v1/name_aliases.json）

默认只用脚本内的 SEED（GBIF 取证、可离线复现）；`--harvest` 再查 Wikidata 扩充。
只保留能唯一对应到站内一个种的俗名；泛称（白蚁、大水蚁）、品级（兵蚁/工蚁）、
科/属级名称和歧义名称一律丢弃——它们不是“某个种”的俗名。

用法：
    python _tools/build_name_aliases.py --write
    python _tools/build_name_aliases.py --check
    python _tools/build_name_aliases.py --write --harvest   # 需联网
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAMES = ROOT / "api" / "v1" / "names.json"
OUT = ROOT / "_data" / "name_aliases.json"
SPARQL = "https://query.wikidata.org/sparql"
UA = "termite-checklist-site/1.0 (name alias build; contact: site owner)"

# 常见繁体字 → 简体字（只覆盖分类名/俗名里高频出现的字；转换后再查一次，提高大陆用户命中率）
T2S = str.maketrans({
    "蟻": "蚁", "臺": "台", "灣": "湾", "螞": "蚂", "黃": "黄", "屬": "属",
    "種": "种", "亞": "亚", "蠟": "蜡", "蟬": "蝉", "隻": "只", "個": "个",
    "為": "为", "與": "与", "這": "这", "裡": "里", "裏": "里", "東": "东",
    "區": "区", "國": "国", "學": "学", "術": "术", "會": "会", "長": "长",
    "門": "门", "傢": "家",
})

GENERIC = {
    "白蚁", "白蟻", "白蚂蚁", "白螞蟻", "蚂蚁", "螞蟻", "蚁", "蟻",
    "termite", "termites", "white ant", "white ants", "isoptera",
    "等翅目", "蜚蠊目", "有翅成虫", "繁殖蚁", "飞蚁", "飛蟻", "大水蚁",
    "大水蟻", "兵蚁", "兵蟻", "工蚁", "工蟻", "若虫", "若蟲",
}
RANK_WORDS = re.compile(r"(科|亞科|亚科|属|屬|族|目|總科|总科)$")
BAD_CHARS = re.compile(r"[0-9（）()\[\]{}<>《》\"'“”‘’|/\\×+:;；,，。.．]")
BINOMIAL = re.compile(r"^[A-Z][a-z]{2,}\s+[a-z]{2,}$")
EN_OK = re.compile(r"(termite|white ant)", re.I)
ZH_OK = re.compile(r"[蚁蟻]")

# 种子表：站内已核实、可离线复现的俗名（GBIF vernacularNames，见 S0815/S0816）。
# --write 只用种子即可写表；--harvest 再用 Wikidata 扩充（需联网）。
SEED = {
    "家白蚁": ("coptotermes-formosanus", "台湾乳白蚁", "Coptotermes formosanus"),
    "家白蟻": ("coptotermes-formosanus", "台湾乳白蚁", "Coptotermes formosanus"),
    "台湾家白蚁": ("coptotermes-formosanus", "台湾乳白蚁", "Coptotermes formosanus"),
    "臺灣家白蟻": ("coptotermes-formosanus", "台湾乳白蚁", "Coptotermes formosanus"),
    "格斯特家白蚁": ("coptotermes-gestroi", "格斯特乳白蚁", "Coptotermes gestroi"),
    "格斯特家白蟻": ("coptotermes-gestroi", "格斯特乳白蚁", "Coptotermes gestroi"),
}
SOURCE = (
    "种子：GBIF vernacularNames（S0815 Coptotermes formosanus、S0816 Coptotermes gestroi）"
    "经繁简转换；扩充：Wikidata SPARQL（P225 + rdfs:label/skos:altLabel）。"
    "家白蚁的原名说明见 _data/taxon_literature/species/coptotermes-formosanus.json（S0001）。"
)
NOTE = "别名只收站内名录里真实存在的种；同一别名对应多个种时须在 note 里写明（当前种子表未发现歧义）。"


def fetch_json(url: str, tries: int = 3) -> dict:
    last = None
    for i in range(tries):
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": UA,
                "Accept": "application/sparql-results+json, application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=90) as res:
                return json.load(res)
        except Exception as exc:  # noqa: BLE001 - 网络错误统一重试
            last = exc
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"Wikidata request failed: {last}")


def sparql_batch(names: list[str]) -> dict[str, list[tuple[str, str, str]]]:
    """返回 {学名: [(俗名, 语言, QID)]}。"""
    values = " ".join('"%s"' % n.replace('"', '') for n in names)
    query = (
        "SELECT ?latin ?item ?label ?alt WHERE { "
        f"VALUES ?latin {{ {values} }} "
        "?item wdt:P225 ?latin . "
        'OPTIONAL { ?item rdfs:label ?label FILTER(lang(?label) IN ("zh","zh-hant","zh-hans","en")) } '
        'OPTIONAL { ?item skos:altLabel ?alt FILTER(lang(?alt) IN ("zh","zh-hant","zh-hans","en")) } '
        "}"
    )
    url = SPARQL + "?format=json&query=" + urllib.parse.quote(query)
    data = fetch_json(url)
    out: dict[str, list[tuple[str, str, str]]] = {}
    for b in data.get("results", {}).get("bindings", []):
        latin = (b.get("latin") or {}).get("value", "")
        qid = (b.get("item") or {}).get("value", "").rsplit("/", 1)[-1]
        for key in ("label", "alt"):
            v = b.get(key) or {}
            text = (v.get("value") or "").strip()
            lang = v.get("xml:lang") or ""
            if text:
                out.setdefault(latin, []).append((text, lang, qid))
    return out


def clean_alias(alias: str, lang: str) -> str:
    a = re.sub(r"\s+", " ", alias).strip()
    if not a or len(a) < 2 or len(a) > 40:
        return ""
    if BAD_CHARS.search(a):
        return ""
    if BINOMIAL.match(a):
        return ""
    low = a.lower()
    if low in GENERIC or a in GENERIC:
        return ""
    if RANK_WORDS.search(a):
        return ""
    if lang.startswith("en"):
        if not EN_OK.search(a) or len(a) > 40:
            return ""
    else:
        if not ZH_OK.search(a) or len(a) > 16:
            return ""
    return a


def variants(alias: str, lang: str) -> list[tuple[str, str]]:
    """原形 + 简体化变体。"""
    out = [(alias, lang)]
    if lang.startswith("zh"):
        s = alias.translate(T2S)
        if s != alias:
            out.append((s, "zh-hans"))
    return out


def build(harvest: bool = False) -> tuple[dict, dict]:
    if not NAMES.exists():
        raise SystemExit("缺少 api/v1/names.json，先跑 python _tools/build_api.py --write")
    names = json.loads(NAMES.read_text(encoding="utf-8"))
    species: dict[str, dict] = {}
    for entry in names.values():
        if not isinstance(entry, dict):
            continue
        if entry.get("rank") != "species" or entry.get("match") != "accepted":
            continue
        latin = " ".join(str(entry.get("latin") or "").split()[:2])
        if not BINOMIAL.match(latin):
            continue
        species.setdefault(latin, {"slug": entry.get("slug"), "zh": entry.get("zh") or ""})
    latin_names = sorted(species)
    print(f"[aliases] species: {len(latin_names)}", file=sys.stderr)

    aliases: dict[str, dict] = {}
    for key, (slug, zh, latin) in SEED.items():
        target = species.get(latin)
        if not target or target["slug"] != slug:
            raise SystemExit(f"seed alias {key} -> {slug} / {latin} 不在 names.json")
        aliases[key] = {"slug": slug, "zh": zh, "latin": latin, "lang": "zh"}

    hits: dict[str, list[tuple[str, str, str]]] = {}
    batch = 150
    if harvest:
        for i in range(0, len(latin_names), batch):
            part = latin_names[i:i + batch]
            for attempt in range(2):
                try:
                    got = sparql_batch(part)
                    break
                except Exception as exc:  # noqa: BLE001
                    print(f"[aliases] batch {i} failed ({exc}); retry", file=sys.stderr)
                    time.sleep(3)
                    got = {}
            for k, v in got.items():
                hits.setdefault(k, []).extend(v)
            print(f"[aliases] {min(i + batch, len(latin_names))}/{len(latin_names)} queried", file=sys.stderr)
            time.sleep(0.4)

    # alias -> set(slug)
    cand: dict[str, dict] = {}
    ambiguous: dict[str, set[str]] = {}
    for latin, rows in hits.items():
        target = species.get(latin)
        if not target:
            continue
        seen = set()
        for text, lang, qid in rows:
            alias = clean_alias(text, lang)
            if not alias:
                continue
            for a, l in variants(alias, lang):
                key = a.lower() if l.startswith("en") else a
                if key in seen:
                    continue
                seen.add(key)
                ambiguous.setdefault(key, set()).add(target["slug"])
                cand[key] = {"slug": target["slug"], "zh": target["zh"], "latin": latin, "lang": l, "qid": qid}

    # 同一俗名指向多个种 → 丢弃（宁可解析不到，也不张冠李戴）
    for key, slugs in ambiguous.items():
        if len(slugs) != 1 or key in aliases:
            continue
        aliases[key] = cand[key]

    # 与站内某个种的中文正名冲突、但指向另一个种 → 丢弃（种子键不参与）
    zh_to_slug = {}
    for latin, target in species.items():
        if target["zh"]:
            zh_to_slug[target["zh"]] = target["slug"]
    for key in list(aliases):
        if key in SEED:
            continue
        if key in zh_to_slug and zh_to_slug[key] != aliases[key]["slug"]:
            del aliases[key]

    payload = {
        "generated": time.strftime("%Y-%m-%d"),
        "source": SOURCE,
        "note": NOTE,
        "count": len(aliases),
        "aliases": dict(sorted(aliases.items())),
    }
    stats = {"species": len(latin_names), "aliases": len(aliases), "ambiguous": sum(1 for v in ambiguous.values() if len(v) > 1)}
    return payload, stats


def dump(obj: dict) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=False) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Build termite vernacular-name alias table from Wikidata")
    ap.add_argument("--write", action="store_true", help="write _data/name_aliases.json")
    ap.add_argument("--check", action="store_true", help="verify _data/name_aliases.json is up to date")
    ap.add_argument("--harvest", action="store_true", help="再用 Wikidata 扩充（需联网）")
    args = ap.parse_args()
    payload, stats = build(harvest=args.harvest)
    text = dump(payload)
    if args.check:
        if not OUT.exists():
            print("[aliases] missing output; run --write", file=sys.stderr)
            return 1
        if OUT.read_text(encoding="utf-8") != text:
            print("[aliases] output stale; run --write", file=sys.stderr)
            return 1
        print(f"[aliases] OK {stats}", file=sys.stderr)
        return 0
    if args.write or not args.check:
        OUT.write_text(text, encoding="utf-8")
        print(f"[aliases] wrote {OUT.relative_to(ROOT)} ({stats})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
