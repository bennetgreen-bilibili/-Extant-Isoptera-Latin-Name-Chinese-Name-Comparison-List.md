#!/usr/bin/env python3
"""把 sitemap.txt 的 URL 集合拆成按「语言 + 页面类型」分片的 sitemap XML。

为什么拆（见 _reports/搜索表现优化方案-2026-11-29.md §4 P0-4）：
2026-11-27 的 Search Console 导出里，全站 11,298 个 sitemap URL 只有 836 个拿到过
展示（7.4%），而 sitemap.xml 是整份提交的，Search Console 的「已编入索引」对整份文件
只给一个总数，看不出缺口落在哪个语言、哪一类页面上——「en 390 个页面有展示 / es 213 /
zh 233」这种差异只能靠猜。分片提交后，Sitemaps 报告直接给出每一片自己的收录数。

分片规则（按 URL 路径前缀，判定顺序即下表顺序）：

  sitemap-species-zh.xml   /species/
  sitemap-species-en.xml   /en/species/
  sitemap-species-es.xml   /es/species/
  sitemap-taxonomy.xml     /family/ /subfamily/ /genus/（三语）
  sitemap-pages.xml        其余（首页、名录、栏目页、文章、博客…）

条数对得上：species 每片 3,295 = 3,089 物种页 + 206 个 `/photos/` 图集页；
taxonomy 1,374 = 1,071 类群页（13 科 + 18 亚科 + 326 属，各三语）+ 303 个 `/photos/` 图集页；
pages 35；合计 11,294 = `sitemap.txt` 的行数（脚本有断言，`--check` 会拦）。

五份分片与 sitemap.xml 覆盖同一批 URL，Google 会自行去重：分片只增加「按文件看收录」
的可观测性，不改变提交给搜索引擎的 URL 集合，也不影响任何页面的 canonical。

故意不写 <lastmod>：站点所有页面的 last_modified_at 都来自 _config.yml 里同一个
全站日期（全站同一天），写进分片只是把一个不精确的信号复制五份，不如不写。

用法：
  python .github/workflows/build_sitemap_shards.py          # 生成/更新五份分片
  python .github/workflows/build_sitemap_shards.py --check   # 只校验与仓库内文件一致
  python .github/workflows/build_sitemap_shards.py --out <目录>
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "_config.yml"
SITEMAP_TXT = ROOT / "sitemap.txt"

# 分片名 → 判定用的路径前缀（顺序敏感：先判语言，再判 taxonomy，最后落 pages）
SHARDS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("sitemap-species-zh.xml", ("/species/",)),
    ("sitemap-species-en.xml", ("/en/species/",)),
    ("sitemap-species-es.xml", ("/es/species/",)),
    (
        "sitemap-taxonomy.xml",
        (
            "/family/", "/subfamily/", "/genus/",
            "/en/family/", "/en/subfamily/", "/en/genus/",
            "/es/family/", "/es/subfamily/", "/es/genus/",
        ),
    ),
)
PAGES_SHARD = "sitemap-pages.xml"


def read_base() -> str:
    text = CONFIG.read_text(encoding="utf-8")

    def grab(key: str) -> str:
        m = re.search(rf"^{key}:\s*(.+?)\s*$", text, re.MULTILINE)
        return m.group(1).strip().strip("'\"").rstrip("/") if m else ""

    url = grab("url")
    if not url:
        sys.exit("error: 无法从 _config.yml 读取 url")
    return url + grab("baseurl")


def read_urls(base: str) -> list[str]:
    """读 sitemap.txt 的绝对 URL，校验都在本站域名下，返回按路径排序的结果。"""
    if not SITEMAP_TXT.exists():
        sys.exit(f"error: 缺少 {SITEMAP_TXT.name}，请先运行 build_sitemap_txt.py")
    urls: list[str] = []
    seen: set[str] = set()
    for line in SITEMAP_TXT.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if not line.startswith(base + "/"):
            sys.exit(f"error: {SITEMAP_TXT.name} 里有不属于本站的 URL: {line!r}")
        if line not in seen:
            seen.add(line)
            urls.append(line)
    if not urls:
        sys.exit(f"error: {SITEMAP_TXT.name} 里没有任何 URL")
    return urls


def split(urls: list[str], base: str) -> dict[str, list[tuple[str, str]]]:
    """返回 {分片文件名: [(完整 URL, 路径)]}。"""
    buckets: dict[str, list[tuple[str, str]]] = {name: [] for name, _ in SHARDS}
    buckets[PAGES_SHARD] = []
    for url in urls:
        path = url[len(base):] or "/"
        for name, prefixes in SHARDS:
            if path.startswith(prefixes):
                buckets[name].append((url, path))
                break
        else:
            buckets[PAGES_SHARD].append((url, path))
    for name in buckets:
        buckets[name].sort(key=lambda item: item[1])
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

    base = read_base()
    urls = read_urls(base)
    buckets = split(urls, base)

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

    print(f"已写入 {len(buckets)} 份分片（合计 {total} 条）：")
    for name, entries in buckets.items():
        print(f"  {name:28s} {len(entries):6d} 条")
    return 0


if __name__ == "__main__":
    sys.exit(main())
