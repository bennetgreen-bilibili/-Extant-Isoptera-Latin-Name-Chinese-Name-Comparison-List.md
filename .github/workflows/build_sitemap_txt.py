#!/usr/bin/env python3
"""生成 sitemap.txt：纯文本格式的站点地图（每行一个绝对 URL，无注释、无 XML 标签）。

Google / Bing 支持的 sitemap.txt 格式就是「每行一个 URL」的 UTF-8 纯文本：
  https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap

站点本身已有 jekyll-sitemap 插件在构建时生成的 sitemap.xml；本脚本生成的
sitemap.txt 是同一批页面（页面 + 文章 + 物种页）的纯文本版本，放在仓库根目录，
构建时由 Jekyll 作为静态文件复制到 _site/sitemap.txt。

用法：
  python .github/workflows/build_sitemap_txt.py          # 生成/更新 sitemap.txt
  python .github/workflows/build_sitemap_txt.py --check  # 只校验是否与仓库内文件一致
  python .github/workflows/build_sitemap_txt.py --out <路径>

收录范围（与 sitemap.xml 一致，均为 Jekyll 实际渲染出的 HTML 页面）：
  1. 根目录与子目录中带 front matter 的 Markdown 页面（permalink，缺省按 Jekyll 规则推导）
  2. _posts 下的文章（permalink，缺省用 _config.yml defaults 里的 /blog/:year/:month/:day/:slug/）
  3. _species 集合的全部物种页（permalink /species/:name/）
不收录静态资源（assets/、data/、downloads/、search-index.json 等），与 jekyll-sitemap 行为一致。
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from fnmatch import fnmatchcase
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "_config.yml"
DEFAULT_OUT = ROOT / "sitemap.txt"

# 首批常用页面置顶；只有实际可收录的页面才会进入结果。
CORE_ORDER = ["/", "/list/", "/search/", "/papers/", "/stats/", "/data/", "/download/", "/blog/", "/guestbook/"]
TAXONOMY_DIRS = ("family", "subfamily", "genus")

# 只遍历页面目录。隐藏目录和以下划线开头的目录在进入前剪枝，集合另行处理。
SKIP_DIRS = {"assets", "data", "downloads"}


def read_config() -> dict:
    return yaml.safe_load(CONFIG.read_text(encoding="utf-8"))


def site_base(config: dict) -> str:
    return config["url"].rstrip("/") + (config.get("baseurl") or "").rstrip("/")


def front_matter(path: Path) -> str | None:
    """返回 front matter 文本；没有 front matter 的文件不是 Jekyll 页面（返回 None）。"""
    with path.open(encoding="utf-8-sig") as stream:
        if stream.readline().strip() != "---":
            return None
        lines = []
        for line in stream:
            if line.strip() == "---":
                return "".join(lines)
            lines.append(line)
    return None


def page_sources(config: dict):
    """先按 Jekyll 排除规则剪枝，再处理普通页面和两种单独发布的集合。"""
    excluded = {name.strip("/") for name in config.get("exclude", [])}
    excluded.update(SKIP_DIRS)
    for default in config.get("defaults", []):
        if default.get("values", {}).get("sitemap") is False:
            path = default.get("scope", {}).get("path")
            if path:
                excluded.add(path.strip("/"))
    for lang in config["langs"]:
        if not lang["taxon_translated"]:
            for kind in (*TAXONOMY_DIRS, "species"):
                excluded.add(f"{lang['prefix']}/{kind}".lstrip("/"))
    patterns = [p for p in excluded if any(c in p for c in "*?[")]

    def keep(path: Path) -> bool:
        rel = path.relative_to(ROOT).as_posix()
        return not (path.name.startswith((".", "_")) or rel in excluded
                    or any(fnmatchcase(rel, pattern) for pattern in patterns))

    for directory, children, files in os.walk(ROOT):
        parent = Path(directory)
        children[:] = sorted(name for name in children if keep(parent / name))
        for name in sorted(files):
            if name.endswith(".md") and keep(parent / name):
                yield parent / name
    for collection in ("_posts", "_species"):
        if collection not in excluded:
            yield from (p for p in sorted((ROOT / collection).glob("*.md")) if keep(p))


def page_url(path: Path, permalink: str | None) -> str:
    """页面 URL：优先 front matter 的 permalink，否则按 Jekyll 页面规则推导。"""
    if permalink:
        return permalink if permalink.startswith("/") else "/" + permalink
    if path.parent == ROOT / "_posts":
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})-(.+)$", path.stem)
        if not m:
            sys.exit(f"error: 文章文件名不符合 Jekyll 约定，无法推导 URL: {path.name}")
        year, month, day, slug = m.groups()
        return f"/blog/{year}/{month}/{day}/{slug}/"
    if path.parent == ROOT / "_species":
        name = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
        return f"/species/{name}/"
    rel = path.relative_to(ROOT).as_posix()
    if path.name == "index.md":
        return "/" + rel[: -len("index.md")]
    return "/" + rel[: -len(".md")] + ".html"


def source_urls() -> dict[str, Path]:
    """按 sitemap.txt 顺序返回绝对 URL → 源文件，供 lastmod 生成器复用。"""
    config = read_config()
    root = site_base(config)
    pages: dict[str, Path] = {}
    for path in page_sources(config):
        fm = front_matter(path)
        if fm is None:
            continue
        try:
            meta = yaml.load(fm, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}
        except yaml.YAMLError as exc:
            sys.exit(f"error: {path.relative_to(ROOT)} 的 front matter 不合法：{exc}")
        if (meta.get("sitemap") is False or meta.get("published") is False
                or meta.get("noindex") or meta.get("translation_pending")):
            continue
        url = page_url(path, meta.get("permalink"))
        if not url.startswith("/") or any(ch.isspace() for ch in url):
            sys.exit(f"error: 生成的 URL 非法: {url!r}")
        if url in pages:
            sys.exit(f"error: 重复 URL {url!r}：{pages[url]} 与 {path}")
        pages[url] = path

    # 保持原有输出顺序，便于与仓库中的文件逐行比较。
    translated = [lang["prefix"] + "/" for lang in config["langs"]
                  if lang["prefix"] and lang["taxon_translated"]]

    def order(url: str) -> tuple[int, str]:
        if url in CORE_ORDER:
            return CORE_ORDER.index(url) - len(CORE_ORDER), ""
        if pages[url].parent == ROOT / "_species":
            return len(translated) + 2, url.casefold()
        if pages[url].parent == ROOT / "_posts":
            return len(translated) + 1, pages[url].name
        for rank, prefix in enumerate(translated, 1):
            if url.startswith(prefix):
                return rank, url
        return 0, url

    return {root + url: pages[url] for url in sorted(pages, key=order)}


def build_sitemap() -> list[str]:
    return list(source_urls())


def read_urls(base: str) -> list[str]:
    """核心地图与各分片使用同一份已生成的 URL 清单。"""
    if not DEFAULT_OUT.is_file():
        sys.exit("error: 缺少 sitemap.txt，请先生成站点地图")
    urls = DEFAULT_OUT.read_text(encoding="utf-8").splitlines()
    if not urls or len(set(urls)) != len(urls):
        sys.exit("error: sitemap.txt 为空或存在重复 URL")
    for url in urls:
        if not url.startswith(base + "/") or any(ch.isspace() for ch in url):
            sys.exit(f"error: sitemap.txt 中的 URL 非法: {url!r}")
    return urls


def main() -> int:
    parser = argparse.ArgumentParser(description="生成 sitemap.txt（纯文本站点地图）")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help=f"输出路径（默认 {DEFAULT_OUT.name}）")
    parser.add_argument("--check", action="store_true", help="只校验仓库内文件是否与生成结果一致")
    args = parser.parse_args()

    urls = build_sitemap()
    content = "\n".join(urls) + "\n"
    out = args.out if args.out.is_absolute() else ROOT / args.out

    if args.check:
        current = out.read_text(encoding="utf-8") if out.exists() else ""
        if current != content:
            print(f"error: {out.name} 已过期，请重新运行本脚本", file=sys.stderr)
            return 1
        print(f"ok: {out.name} 与生成结果一致（{len(urls)} 个 URL）")
        return 0

    out.write_text(content, encoding="utf-8", newline="\n")
    print(f"已写入 {out}：{len(urls)} 个 URL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
