#!/usr/bin/env python3
"""将各语言切片按 langs.py 的顺序合并到 `_site`。

校验每份切片的页面数量和目录归属。相同路径的文件必须内容一致。
每份 sitemap.xml 都应有效，按网址去重后的并集必须与 sitemap.txt 完全一致。
若提供 --lastmod-json，仅写入该字典中明确记录的页面日期。

`_posts`、`downloads/` 与 `assets/` 是各切片共用的源（`blog.md` 用 `site.posts`、
`download.md` 用 `site.static_files`、模板用 `assets/` 下的样式与图标），所以每份产物里
都会出现它们的输出（外加 `robots.txt`）；这些路径按「共享产物」放行，内容不同才算冲突。

用法：python _tools/merge_lang_sites.py [--sites ...] [--dest _site] [--lastmod-json FILE]
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

REPO = Path(__file__).resolve().parent.parent

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from langs import MIN_SLICE_PAGES, NON_ROOT_LANGS, ROOT_LANG, SLICES  # noqa: E402

# 切片的产物边界由 langs.py 与传入的 --sites 动态推导：
# 根语言不许出现其他语言目录；非根语言只许有自身语言目录。
# 这两条一旦破了，说明切片没把别的语言挡住（白渲染几千页）或整份语言漏构建，
# 而合并这一步是唯一能在发布前发现它的地方。
# jekyll-sitemap 在没有 robots.txt 时会自己生成一份（内容只取决于 site.url），
# 各切片都会各产一份同名文件；内容一致就只留一份，不算切片泄漏。
SHARED_ROOT = {"robots.txt"}

# `_posts` 与 `downloads/` 是各切片共用的源（见 make_lang_sources.py 的 SHARED），
# 于是每份产物里都会出现它们的输出：`downloads/**` 静态复制、每篇 post 的 permalink。
# 这些路径出现在任何一份切片里都正常，不属于「泄漏」，内容不同才是问题（交给冲突检查）。
SHARED_PREFIXES = ("downloads/", "assets/")
POST_PERMALINK = re.compile(r"^permalink:\s*['\"]?([^'\"\s#]+)", re.M)
POST_FILE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})-(.+)\.(?:md|markdown|html)$")
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
NS = f"{{{SITEMAP_NS}}}"


def _is_shared_output(rel: str, shared_posts: frozenset[str]) -> bool:
    """该产物路径是各切片都会产出的共享源输出吗？

    比对用全小写：Windows 上 Jekyll 会把顶层 `downloads/` 输出成 `Downloads/`
    （大小写由文件系统/Host 决定，Linux 上仍是 `downloads/`），两种写法都不该判成泄漏。
    语言目录（`en/`、`es/`）仍按原样严格比对——那里的大小写变了才是真问题。
    """
    low = rel.lower()
    return (
        low in SHARED_ROOT
        or low in shared_posts
        or low.startswith(SHARED_PREFIXES)
    )


def _shared_outputs() -> frozenset[str]:
    """共享源在各切片里产生的路径（`_posts` 的输出路径）。

    `downloads/` 按前缀放行，这里只算 post。permalink 是站内既有写法
    （`_posts/*.md` 都显式写了），没有时按 Jekyll 默认 `/:year/:month/:day/:title.html` 兜底。
    """
    exact: set[str] = set()
    posts_dir = REPO / "_posts"
    if not posts_dir.is_dir():
        return frozenset()
    for path in sorted(posts_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in {".md", ".markdown", ".html"}:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        front = text.split("---", 2)[1] if text.startswith("---") else ""
        m = POST_PERMALINK.search(front)
        if m:
            url = m.group(1).strip("/")
            exact.add(url if url.endswith(".html") else f"{url}/index.html")
            continue
        fm = POST_FILE.match(path.name)
        if fm:
            year, month, day, slug = fm.groups()[:4]
            exact.add(f"{year}/{month}/{day}/{slug}.html")
    return frozenset(p.lower() for p in exact)


def _walk(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*") if p.is_file())


def _check_url(url: str, where: str) -> None:
    parsed = urlsplit(url)
    if (parsed.scheme not in ("https", "http") or not parsed.hostname
            or parsed.fragment or any(ch.isspace() for ch in url)):
        raise ValueError(f"{where} 网址无效：{url!r}")


def _slice_urls(lang: str, path: Path) -> dict[str, ET.Element]:
    if not path.is_file():
        raise ValueError(f"{lang} 切片缺少 {path}")
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, LookupError) as exc:
        raise ValueError(f"{path} XML 解析失败：{exc}") from exc
    if root.tag != NS + "urlset" or len(root) == 0:
        raise ValueError(f"{path} 缺少有效的 sitemap urlset 或没有网址")

    entries = {}
    for idx, entry in enumerate(root, 1):
        locs = entry.findall(NS + "loc")
        if entry.tag != NS + "url" or len(locs) != 1 or len(locs[0]):
            raise ValueError(f"{path} 第 {idx} 项应为包含一个 loc 的 url")
        loc = locs[0].text or ""
        _check_url(loc, f"{path} 第 {idx} 项")
        if loc in entries:
            raise ValueError(f"{path} 网址重复：{loc}")
        entries[loc] = entry
    return entries


def _check_reference(actual: set[str], path: Path) -> None:
    expected = set()
    for idx, url in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        _check_url(url, f"{path} 第 {idx} 行")
        if url in expected:
            raise ValueError(f"{path} 网址重复：{url}")
        expected.add(url)
    if not expected:
        raise ValueError(f"{path} 没有网址")
    if actual != expected:
        diff = []
        for label, urls in (("缺少", expected - actual), ("多出", actual - expected)):
            if urls:
                diff.append(f"{label} {len(urls)} 条，例如 " + "、".join(sorted(urls)[:5]))
        raise ValueError(f"sitemap.xml 与 {path} 不一致：" + "；".join(diff))


def _merge_sitemaps(
    slices: list[tuple[str, Path]], dest: Path,
    lastmods: dict[str, str] | None = None, *, sitemap_txt: Path | None = None,
) -> tuple[int, str]:
    """跨切片共享页只保留第一次出现的记录，按 URL 排序后输出。"""
    seen: dict[str, ET.Element] = {}
    for lang, site in slices:
        for loc, entry in _slice_urls(lang, site / "sitemap.xml").items():
            seen.setdefault(loc, entry)
    _check_reference(set(seen), sitemap_txt or REPO / "sitemap.txt")

    ET.register_namespace("", SITEMAP_NS)
    root = ET.Element(NS + "urlset")
    for loc, entry in sorted(seen.items()):
        # Jekyll 可回填构建时间或默认日期，无法据此判断页面的实际更新时间。
        for child in entry.findall(NS + "lastmod"):
            entry.remove(child)
        if lastmods and loc in lastmods:
            stamp = lastmods[loc]
            try:
                if date.fromisoformat(stamp).isoformat() != stamp:
                    raise ValueError
            except (TypeError, ValueError) as exc:
                raise ValueError(f"{loc} 的 lastmod 应为 YYYY-MM-DD，收到 {stamp!r}") from exc
            modified = ET.Element(NS + "lastmod")
            modified.text = stamp
            entry.insert(1, modified)
        root.append(entry)
    ET.indent(root)
    ET.ElementTree(root).write(dest / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    return len(seen), f"合并 {len(slices)} 份 sitemap.xml → {len(seen)} 条 URL，与 TXT 完全一致"


def main() -> int:
    ap = argparse.ArgumentParser(description="合并多语言构建产物")
    ap.add_argument("--sites", nargs="+", default=[f"_site-{lang}" for lang in SLICES],
                    help="各语言切片产物目录（顺序即优先级，默认读 langs.py）")
    ap.add_argument("--dest", default="_site", help="合并后的站点目录")
    ap.add_argument("--min-pages", type=int, default=10500,
                    help="合并后 index.html 总数的合格下限（本机小样本调试时可调小）")
    ap.add_argument("--sitemap-txt", type=Path, default=Path("sitemap.txt"),
                    help="合并结果必须与此文件的网址集合完全一致")
    ap.add_argument("--lastmod-json", type=Path,
                    help="完整网址到 YYYY-MM-DD 的 JSON 对象，未提供日期的页面省略 lastmod")
    ap.add_argument("--min-urls", type=int, default=0, help="额外指定 sitemap.xml URL 数的下限")
    ap.add_argument("--min-lang-pages", type=int, default=None,
                    help="覆盖所有切片的 index.html 下限（未指定时按 langs.py MIN_SLICE_PAGES 分语校验）")
    args = ap.parse_args()

    slices: list[tuple[str, Path]] = []
    for name in args.sites:
        path = REPO / name
        if not path.is_dir():
            print(f"::error::切片产物不存在：{path}", file=sys.stderr)
            return 1
        # Matrix artifacts use site-<lang> and local builds use _site-<lang>.
        # Keep the entire locale suffix, including any region subtag.
        lang = path.name.removeprefix("_site-").removeprefix("site-")
        slices.append((lang, path))

    active_non_root = tuple(dict.fromkeys([*NON_ROOT_LANGS, *(l for l, _ in slices if l != ROOT_LANG)]))
    zh_forbidden = tuple(f"{l}/" for l in active_non_root)
    only_prefix = {l: f"{l}/" for l in active_non_root}

    dest = REPO / args.dest
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    problems: list[str] = []
    conflicts: list[str] = []
    counts: dict[str, int] = {}
    slice_html: dict[str, int] = {}
    written: set[str] = set()
    html_total = 0
    shared_posts = _shared_outputs()

    for lang, site in slices:
        files = _walk(site)
        counts[lang] = len(files)
        html_pages = sum(1 for p in files if p.name == "index.html")
        slice_html[lang] = html_pages
        lang_floor = MIN_SLICE_PAGES.get(lang, 1) if args.min_lang_pages is None else args.min_lang_pages
        if html_pages < lang_floor:
            problems.append(
                f"{lang} 切片只产出 {html_pages} 个 index.html（下限 {lang_floor}）"
                f"——这一份构建是空的或被截断了"
            )
        for path in files:
            rel = path.relative_to(site).as_posix()
            if rel == "sitemap.xml":
                continue  # 各切片都在这里，单独合并
            # 语言目录归属体检：根语言不该出现其他语言目录；非根语言切片只该有自己的语言目录
            top = rel.split("/", 1)[0] + "/" if "/" in rel else rel
            shared_output = _is_shared_output(rel, shared_posts)
            if not shared_output:
                if lang == ROOT_LANG:
                    if top in zh_forbidden:
                        problems.append(f"{ROOT_LANG} 切片产物里出现了 {top} 路径（{rel}），切片漏了东西")
                elif top != only_prefix[lang]:
                    problems.append(
                        f"{lang} 切片产物里出现了不属于它的路径（{rel}），切片漏了东西"
                        f"——本语言目录之外，只有 `assets/`、`downloads/`、`_posts` 的 permalink 页"
                        f"和 `robots.txt` 是常见共享产物；新增的共享目录要同时写进"
                        f"`make_lang_sources.py` 的 SHARED 与这里的 SHARED_PREFIXES"
                    )
            target = dest / rel
            if rel in written:
                try:
                    same = target.read_bytes() == path.read_bytes()
                except OSError:
                    same = False
                if not same:
                    conflicts.append(f"{rel}（来自 {lang}，与已有版本内容不同）")
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
            written.add(rel)
            if rel.endswith("index.html"):
                html_total += 1

    try:
        lastmods = None
        if args.lastmod_json:
            lastmods = json.loads((REPO / args.lastmod_json).read_text(encoding="utf-8"))
            if not isinstance(lastmods, dict):
                raise ValueError(f"{args.lastmod_json} 必须为完整网址到日期的 JSON 对象")
        n_urls, note = _merge_sitemaps(
            slices, dest, lastmods, sitemap_txt=REPO / args.sitemap_txt,
        )
    except (OSError, ValueError) as exc:
        print(f"::error::站点地图合并失败：{exc}", file=sys.stderr)
        return 1
    print(f"  {note}")
    for lang, _ in slices:
        print(f"  {lang}: {counts.get(lang, 0)} 个文件，其中 {slice_html.get(lang, 0)} 个 index.html")
    print(f"  合并结果：{len(written)} 个文件（其中 {html_total} 个 index.html）")

    if html_total < args.min_pages:
        problems.append(
            f"合并后只有 {html_total} 个 index.html（下限 {args.min_pages}）——有语言整份缺失？"
        )
    if n_urls < args.min_urls:
        problems.append(f"sitemap.xml 只有 {n_urls} 条 URL（下限 {args.min_urls}）")
    if conflicts:
        problems.append(
            f"{len(conflicts)} 个文件被两份切片重复渲染且内容不同（切片该排除没排除，"
            f"或模板依赖了本语言切片里不存在的页面/数据）；前几条：" + "；".join(conflicts[:5])
        )

    if problems:
        for p in problems:
            print(f"::error::{p}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
