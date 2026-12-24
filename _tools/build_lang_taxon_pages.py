#!/usr/bin/env python3
"""多线程、零 Git 膨胀的多语种分类页生成器（物种 / 属 / 亚科 / 科）。

为 `vi` / `fr` / `pt` / `de` / `ja` / `ar` / `hi` 等新增语言在**构建期**动态生成：
  <lang>/family/<id>.md       (13 页)
  <lang>/subfamily/<id>.md    (18 页)
  <lang>/genus/<id>.md       (326 页)
  <lang>/species/<slug>.md  (3,089 页)

设计原则：
- **不修改源数据**：只读取 `_species/*.md` 的 front matter 与 `_data/distribution_<lang>.json`。
- **不编造物种俗名**：全部使用国际通用拉丁学名 + 命名人/年份；自由文本回退英文并标 `sitemap: false`。
- **支持多线程**：通过 `ThreadPoolExecutor` 并发写出文件（适合本地多语批量生成）；在 CI `matrix` 中每台 runner 只跑自己那一门语言（耗时仅 ~1–3 秒）。

用法：
    python _tools/build_lang_taxon_pages.py --lang vi
    python _tools/build_lang_taxon_pages.py --lang vi,fr,pt,de,ja,ar,hi --workers 8
    python _tools/build_lang_taxon_pages.py --lang vi --out-dir _tmp/langgen-vi
"""

from __future__ import annotations

import argparse
import concurrent.futures
import html
import json
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SPECIES_DIR = REPO / "_species"
DATA_DIR = REPO / "_data"

FM_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)[ \t]*:[ \t]*(.*)$")
SUPPORTED_DEFAULT = ("vi", "fr", "pt", "de", "ja", "ar", "hi")


def _parse_fm(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    data: dict[str, str] = {}
    for line in text[3:end].splitlines():
        m = FM_RE.match(line)
        if not m:
            continue
        k, raw = m.group(1), m.group(2).strip()
        if len(raw) >= 2 and raw[0] == '"' and raw[-1] == '"':
            raw = raw[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        elif len(raw) >= 2 and raw[0] == "'" and raw[-1] == "'":
            raw = raw[1:-1].replace("''", "'")
        data[k] = raw
    return data


def _yaml_str(val: str) -> str:
    return json.dumps(val, ensure_ascii=False)


def _load_species() -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    for path in sorted(SPECIES_DIR.glob("*.md")):
        fm = _parse_fm(path.read_text(encoding="utf-8"))
        if not fm.get("latin"):
            continue
        fm.setdefault("slug", path.stem)
        records.append(fm)
    return records


def _load_dist(lang: str) -> dict[str, str]:
    p = DATA_DIR / f"distribution_{lang}.json"
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _write_file(item: tuple[Path, str]) -> None:
    path, content = item
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def build_for_lang(
    lang: str,
    records: list[dict[str, str]],
    out_root: Path,
    workers: int,
) -> tuple[int, float]:
    t0 = time.perf_counter()
    dist_map = _load_dist(lang)
    base_dir = out_root / lang

    families: dict[str, dict] = {}
    subfamilies: dict[str, dict] = {}
    genera: dict[str, dict] = {}
    tasks: list[tuple[Path, str]] = []

    for r in records:
        slug = r["slug"]
        latin = r["latin"]
        zh = r.get("zh", "")
        author_year = r.get("author_year", "")
        rank = r.get("rank", "species")
        fam_id = r.get("family_id", "")
        fam_lat = r.get("family_latin", "")
        fam_zh = r.get("family_zh", "")
        sub_id = r.get("subfamily_id", "")
        sub_lat = r.get("subfamily_latin", "")
        sub_zh = r.get("subfamily_zh", "")
        gen_id = r.get("genus_id", "")
        gen_lat = r.get("genus_latin", "")
        gen_zh = r.get("genus_zh", "")
        dist_en = r.get("distribution_en", "")
        dist_loc = dist_map.get(slug, dist_en)
        type_loc = r.get("type_locality", "")
        syn_count = r.get("synonym_count", "0")
        is_type = r.get("type", "")

        if fam_id:
            f = families.setdefault(fam_id, {"id": fam_id, "latin": fam_lat, "zh": fam_zh, "subs": set(), "genera": set(), "species": 0})
            if sub_id:
                f["subs"].add(sub_id)
            if gen_id:
                f["genera"].add(gen_id)
            f["species"] += 1
        if sub_id:
            sf = subfamilies.setdefault(sub_id, {"id": sub_id, "latin": sub_lat, "zh": sub_zh, "fam_id": fam_id, "fam_lat": fam_lat, "genera": set(), "species": 0})
            if gen_id:
                sf["genera"].add(gen_id)
            sf["species"] += 1
        if gen_id:
            g = genera.setdefault(gen_id, {"id": gen_id, "latin": gen_lat, "zh": gen_zh, "fam_id": fam_id, "fam_lat": fam_lat, "sub_id": sub_id, "sub_lat": sub_lat, "items": []})
            g["items"].append((slug, latin, author_year, rank))

        desc_parts = [f"{latin} ({author_year})" if author_year else latin]
        if fam_lat:
            desc_parts.append(fam_lat)
        if dist_loc:
            desc_parts.append(dist_loc)
        desc = " — ".join(desc_parts)

        fm_lines = [
            "---",
            "layout: species",
            f"lang: {lang}",
            f"title: {_yaml_str(latin)}",
            f"description: {_yaml_str(desc)}",
            f"permalink: /{lang}/species/{slug}/",
            f"slug: {_yaml_str(slug)}",
            f"latin: {_yaml_str(latin)}",
            f"zh: {_yaml_str(zh)}",
            f"author_year: {_yaml_str(author_year)}",
            f"rank: {_yaml_str(rank)}",
            f"family_id: {_yaml_str(fam_id)}",
            f"family_latin: {_yaml_str(fam_lat)}",
            f"family_zh: {_yaml_str(fam_zh)}",
            f"subfamily_id: {_yaml_str(sub_id)}",
            f"subfamily_latin: {_yaml_str(sub_lat)}",
            f"subfamily_zh: {_yaml_str(sub_zh)}",
            f"genus_id: {_yaml_str(gen_id)}",
            f"genus_latin: {_yaml_str(gen_lat)}",
            f"genus_zh: {_yaml_str(gen_zh)}",
            f"distribution_en: {_yaml_str(dist_en)}",
            f"type_locality: {_yaml_str(type_loc)}",
            f"synonym_count: {syn_count if syn_count.isdigit() else 0}",
            "species_page: true",
            "translation_pending: true",
            "sitemap: false",
            "hreflang_skip: true",
        ]
        if is_type:
            fm_lines.append(f"type: {is_type}")
        if r.get("parent_slug"):
            fm_lines.append(f"parent_slug: {_yaml_str(r['parent_slug'])}")
        if r.get("parent_latin"):
            fm_lines.append(f"parent_latin: {_yaml_str(r['parent_latin'])}")
        if r.get("parent_zh"):
            fm_lines.append(f"parent_zh: {_yaml_str(r['parent_zh'])}")
        fm_lines.append("---")

        body = (
            f"\n<p><em>{html.escape(latin)}</em>"
            + (f" {html.escape(author_year)}" if author_year else "")
            + f" · <a href=\"{{{{ site.base_url }}}}/{lang}/family/{fam_id}/\">{html.escape(fam_lat)}</a>"
            + (f" › <a href=\"{{{{ site.base_url }}}}/{lang}/subfamily/{sub_id}/\">{html.escape(sub_lat)}</a>" if sub_id else "")
            + f" › <a href=\"{{{{ site.base_url }}}}/{lang}/genus/{gen_id}/\"><em>{html.escape(gen_lat)}</em></a>.</p>\n"
            + (f"<p><strong>Distribution:</strong> {html.escape(dist_loc)}</p>\n" if dist_loc else "")
            + f"<p class=\"species-fallback-note\"><a href=\"{{{{ site.base_url }}}}/en/species/{slug}/\">English</a> · "
            + f"<a href=\"{{{{ site.base_url }}}}/species/{slug}/\">中文</a> · "
            + f"<a href=\"{{{{ site.base_url }}}}/es/species/{slug}/\">Español</a></p>\n"
        )
        tasks.append((base_dir / "species" / f"{slug}.md", "\n".join(fm_lines) + "\n" + body))

    # Genus pages
    for gid, g in sorted(genera.items()):
        items_sorted = sorted(g["items"], key=lambda x: x[1])
        li = "\n".join(
            f'<li><a href="{{{{ site.base_url }}}}/{lang}/species/{s}/"><em>{html.escape(lat)}</em></a>'
            + (f" {html.escape(ay)}" if ay else "")
            + "</li>"
            for s, lat, ay, _ in items_sorted
        )
        content = "\n".join([
            "---",
            "layout: default",
            f"lang: {lang}",
            f"title: {_yaml_str(g['latin'])}",
            f"description: {_yaml_str(g['latin'] + ' — ' + g['fam_lat'])}",
            f"permalink: /{lang}/genus/{gid}/",
            f"family_id: {_yaml_str(g['fam_id'])}",
            f"family_latin: {_yaml_str(g['fam_lat'])}",
            f"subfamily_id: {_yaml_str(g['sub_id'])}",
            f"genus_id: {_yaml_str(gid)}",
            "translation_pending: true",
            "sitemap: false",
            "hreflang_skip: true",
            "---",
            "",
            f"# <em>{html.escape(g['latin'])}</em>",
            "",
            f"<p><a href=\"{{{{ site.base_url }}}}/{lang}/list/\">{lang.upper()} List</a> › "
            + f"<a href=\"{{{{ site.base_url }}}}/{lang}/family/{g['fam_id']}/\">{html.escape(g['fam_lat'])}</a>"
            + (f" › <a href=\"{{{{ site.base_url }}}}/{lang}/subfamily/{g['sub_id']}/\">{html.escape(g['sub_lat'])}</a>" if g["sub_id"] else "")
            + f" · ({len(items_sorted)})</p>",
            "",
            f"<ul class=\"taxon-list\">\n{li}\n</ul>",
            "",
        ])
        tasks.append((base_dir / "genus" / f"{gid}.md", content))

    # Subfamily pages
    for sid, sf in sorted(subfamilies.items()):
        g_list = sorted((genera[gid] for gid in sf["genera"] if gid in genera), key=lambda x: x["latin"])
        li = "\n".join(
            f'<li><a href="{{{{ site.base_url }}}}/{lang}/genus/{g["id"]}/"><em>{html.escape(g["latin"])}</em></a> ({len(g["items"])})</li>'
            for g in g_list
        )
        content = "\n".join([
            "---",
            "layout: default",
            f"lang: {lang}",
            f"title: {_yaml_str(sf['latin'])}",
            f"description: {_yaml_str(sf['latin'] + ' — ' + sf['fam_lat'])}",
            f"permalink: /{lang}/subfamily/{sid}/",
            f"family_id: {_yaml_str(sf['fam_id'])}",
            f"family_latin: {_yaml_str(sf['fam_lat'])}",
            f"subfamily_id: {_yaml_str(sid)}",
            "translation_pending: true",
            "sitemap: false",
            "hreflang_skip: true",
            "---",
            "",
            f"# {html.escape(sf['latin'])}",
            "",
            f"<p><a href=\"{{{{ site.base_url }}}}/{lang}/list/\">{lang.upper()} List</a> › "
            + f"<a href=\"{{{{ site.base_url }}}}/{lang}/family/{sf['fam_id']}/\">{html.escape(sf['fam_lat'])}</a>"
            + f" · {len(g_list)} / {sf['species']}</p>",
            "",
            f"<ul class=\"taxon-list\">\n{li}\n</ul>",
            "",
        ])
        tasks.append((base_dir / "subfamily" / f"{sid}.md", content))

    # Family pages
    for fid, f in sorted(families.items()):
        if f["subs"]:
            sub_list = sorted((subfamilies[sid] for sid in f["subs"] if sid in subfamilies), key=lambda x: x["latin"])
            li = "\n".join(
                f'<li><a href="{{{{ site.base_url }}}}/{lang}/subfamily/{sf["id"]}/">{html.escape(sf["latin"])}</a> ({sf["species"]})</li>'
                for sf in sub_list
            )
        else:
            g_list = sorted((genera[gid] for gid in f["genera"] if gid in genera), key=lambda x: x["latin"])
            li = "\n".join(
                f'<li><a href="{{{{ site.base_url }}}}/{lang}/genus/{g["id"]}/"><em>{html.escape(g["latin"])}</em></a> ({len(g["items"])})</li>'
                for g in g_list
            )
        content = "\n".join([
            "---",
            "layout: default",
            f"lang: {lang}",
            f"title: {_yaml_str(f['latin'])}",
            f"description: {_yaml_str(f['latin'])}",
            f"permalink: /{lang}/family/{fid}/",
            f"family_id: {_yaml_str(fid)}",
            f"family_latin: {_yaml_str(f['latin'])}",
            "translation_pending: true",
            "sitemap: false",
            "hreflang_skip: true",
            "---",
            "",
            f"# {html.escape(f['latin'])}",
            "",
            f"<p><a href=\"{{{{ site.base_url }}}}/{lang}/list/\">{lang.upper()} List</a> · {len(f['genera'])} / {f['species']}</p>",
            "",
            f"<ul class=\"taxon-list\">\n{li}\n</ul>",
            "",
        ])
        tasks.append((base_dir / "family" / f"{fid}.md", content))

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(_write_file, tasks))

    elapsed = time.perf_counter() - t0
    return len(tasks), elapsed


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lang", required=True, help="语言代码（逗号分隔，如 vi 或 vi,fr,pt）")
    ap.add_argument("--out-dir", default=str(REPO), help="输出根目录（默认仓库根，生成 <lang>/species 等）")
    ap.add_argument("--workers", type=int, default=8, help="并发写盘线程数（默认 8）")
    args = ap.parse_args(argv)

    langs = [x.strip() for x in args.lang.split(",") if x.strip()]
    out_root = Path(args.out_dir)
    records = _load_species()
    print(f"已读取 {len(records)} 条物种源记录，使用 {args.workers} 线程生成...")

    total_files = 0
    for lang in langs:
        n, dt = build_for_lang(lang, records, out_root, args.workers)
        total_files += n
        print(f"  [{lang}] 生成 {n} 页（species+genus+subfamily+family），耗时 {dt:.2f}s")
    print(f"完成：共生成 {total_files} 页")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
