#!/usr/bin/env python3
"""从 sitemap.txt 选取所有语言的首页和名录，以及已翻译的科、亚科、属页面。

先生成 sitemap.txt，再运行本脚本。可用 --lastmod-json 指定按完整 URL
记录的真实修改日期，没有可核实日期时不输出 lastmod。
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape

from build_sitemap_txt import ROOT, TAXONOMY_DIRS, read_config, read_urls, site_base

DEFAULT_OUT = ROOT / "sitemap-core.xml"


def build_urls(lastmod: dict[str, str] | None = None) -> list[tuple[str, str]]:
    config = read_config()
    base = site_base(config)
    urls = set(read_urls(base))
    hubs = [base + lang["prefix"] + path
            for path in ("/", "/list/") for lang in config["langs"]]
    missing = set(hubs) - urls
    if missing:
        sys.exit(f"error: sitemap.txt 缺少首页或名录：{sorted(missing)}")

    selected = list(hubs)
    for lang in config["langs"]:
        if not lang["taxon_translated"]:
            continue
        for kind in TAXONOMY_DIRS:
            prefix = f"{base}{lang['prefix']}/{kind}/"
            # 只选一级分类路径，不含其下的图集等附属页面。
            pages = [url for url in urls if url.startswith(prefix)
                     and url != prefix and "/" not in url[len(prefix):].rstrip("/")]
            if not pages:
                sys.exit(f"error: sitemap.txt 缺少分类页：{prefix}")
            selected.extend(sorted(pages))
    if len(selected) != len(set(selected)):
        sys.exit("error: 核心站点地图 URL 重复，请检查 _config.yml 的语言前缀")

    dates = lastmod if lastmod is not None else {}
    if not isinstance(dates, dict):
        sys.exit("error: --lastmod-json 应为完整 URL 到 YYYY-MM-DD 日期的对象")
    entries = []
    for url in selected:
        value = dates.get(url, "")
        if value != "":
            try:
                if date.fromisoformat(value).isoformat() != value:
                    raise ValueError
            except (TypeError, ValueError):
                sys.exit(f"error: {url} 的 lastmod 不是有效的 YYYY-MM-DD 日期：{value!r}")
        entries.append((url, value))
    return entries


def render(entries: list[tuple[str, str]]) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for url, lastmod in entries:
        lines.append(f"  <url>\n    <loc>{escape(url)}</loc>")
        if lastmod:
            lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="生成 sitemap-core.xml（各语言首页、名录和已翻译分类页）")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help=f"输出路径（默认 {DEFAULT_OUT.name}）")
    parser.add_argument("--check", action="store_true", help="只校验与仓库内文件一致")
    parser.add_argument("--lastmod-json", type=Path, help="完整 URL 到 YYYY-MM-DD 的 JSON 字典")
    args = parser.parse_args()

    dates = json.loads(args.lastmod_json.read_text(encoding="utf-8")) if args.lastmod_json else None
    entries = build_urls(dates)
    content = render(entries)
    out = args.out if args.out.is_absolute() else ROOT / args.out
    if args.check:
        current = out.read_text(encoding="utf-8") if out.exists() else ""
        if current != content:
            print(f"error: {out.name} 已过期，请重新运行本脚本", file=sys.stderr)
            return 1
        print(f"ok: {out.name} 与生成结果一致（{len(entries)} 个 URL）")
        return 0

    out.write_text(content, encoding="utf-8", newline="\n")
    print(f"已写入 {out}：{len(entries)} 个核心页 URL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
