#!/usr/bin/env python3
"""从 sitemap.txt 生成按语言拆分的物种地图、分类地图与普通页面地图。

物种和分类页按 _config.yml 中的 taxon_translated 分组。普通页面包括全部
已发布语言的首页、名录、栏目等。各分片互不重叠，合并后应等于 sitemap.txt。
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from build_sitemap_txt import ROOT, TAXONOMY_DIRS, read_config, read_urls, site_base

PAGES_SHARD = "sitemap-pages.xml"
TAXONOMY_SHARD = "sitemap-taxonomy.xml"


def split(urls: list[str], base: str, config: dict | None = None) -> dict[str, list[tuple[str, str]]]:
    """按网址前缀分配物种、分类和普通页面，拒绝未翻译的分类或物种链接。"""
    if config is None:
        config = read_config()
    buckets: dict[str, list[tuple[str, str]]] = {}
    destinations: dict[str, str | None] = {}
    for lang in config["langs"]:
        prefix = lang["prefix"]
        translated = lang["taxon_translated"]
        key = prefix.strip("/") or "zh"
        species_shard = f"sitemap-species-{key}.xml"
        if translated:
            buckets[species_shard] = []
        destinations[f"{prefix}/species/"] = species_shard if translated else None
        for kind in TAXONOMY_DIRS:
            destinations[f"{prefix}/{kind}/"] = TAXONOMY_SHARD if translated else None
    buckets[TAXONOMY_SHARD] = []
    buckets[PAGES_SHARD] = []
    for url in urls:
        path = url[len(base):]
        name = next((dest for prefix, dest in destinations.items() if path.startswith(prefix)), PAGES_SHARD)
        if name is None:
            sys.exit(f"error: sitemap.txt 含未翻译的分类或物种页：{url}")
        buckets[name].append((url, path))
    for entries in buckets.values():
        entries.sort(key=lambda item: item[1])
    return buckets


def render(entries: list[tuple[str, str]]) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for url, _path in entries:
        lines.append(f"  <url>\n    <loc>{escape(url)}</loc>\n  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="生成按语言/页面类型分片的 sitemap")
    parser.add_argument("--out", type=Path, default=ROOT, help=f"输出目录（默认 {ROOT}）")
    parser.add_argument("--check", action="store_true", help="只校验仓库内分片是否最新")
    args = parser.parse_args()

    config = read_config()
    base = site_base(config)
    urls = read_urls(base)
    buckets = split(urls, base, config)

    total = sum(len(v) for v in buckets.values())
    if total != len(urls):
        sys.exit(f"error: 分片合计 {total} 条，与 sitemap.txt 的 {len(urls)} 条不一致")
    for name, entries in buckets.items():
        if not entries:
            sys.exit(f"error: {name} 为空——分片前缀规则与站点实际 URL 结构不一致")

    out_dir = args.out if args.out.is_absolute() else ROOT / args.out
    stale: list[str] = []
    for name, entries in buckets.items():
        content = render(entries)
        path = out_dir / name
        if args.check:
            current = path.read_text(encoding="utf-8") if path.exists() else ""
            if current != content:
                stale.append(f"{name}（{len(entries)} 条，期望值不同）")
        else:
            path.write_text(content, encoding="utf-8", newline="\n")

    if args.check:
        if stale:
            print("error: 分片已过期，请重新运行本脚本：" + "、".join(stale), file=sys.stderr)
            return 1
        print(f"ok: {len(buckets)} 份分片与 sitemap.txt 一致（共 {total} 条）")
        return 0

    print(f"已写入 {len(buckets)} 份分片（合计 {total} 条）")
    for name, entries in buckets.items():
        print(f"  {name:28s} {len(entries):6d} 条")
    return 0


if __name__ == "__main__":
    sys.exit(main())
