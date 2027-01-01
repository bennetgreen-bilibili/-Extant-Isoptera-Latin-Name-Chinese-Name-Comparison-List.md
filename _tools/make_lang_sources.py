#!/usr/bin/env python3
"""按 _config.yml 语言矩阵为 Jekyll 准备独立的硬链接切片。

根切片负责静态资源、_species 和各语言目录之外的公共页面，合并后所有语言共享。
每份切片保留原始资料和本语言的翻译，硬链接无法使用时退回普通复制。各容器内的
文件都是普通文件，不依赖 Jekyll 安全模式禁止的符号链接。

    python _tools/make_lang_sources.py --lang en          # 省略 --lang 生成所有切片
    python _tools/make_lang_sources.py --lang en --check  # 检查切片
    python _tools/make_lang_sources.py --full-inputs      # 对照模式，保留所有翻译和静态资源

--min-zh/--min-lang 可调低样站的页面数下限。
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path, PurePosixPath

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "_langsrc"

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from langs import MIN_SOURCE_PAGES, NON_ROOT_LANGS, ROOT_LANG, SLICES  # noqa: E402

# 下载页用 site.static_files 枚举 downloads，博客使用 site.posts。
# 缺 robots.txt 会触发 jekyll-sitemap 自动生成另一份内容不同的文件。
SHARED = (
    "_config.yml", "_layouts", "_includes", "_data", "_sass", "_plugins",
    "_posts", "downloads", "robots.txt",
)
# assets 由根切片发布。其他切片的主题仍可生成 assets/css/style.css，
# merge_lang_sites.py 会检查同路径的文件内容是否完全一致。
_SHARED_TOP = {*SHARED, "assets"}

# 只筛选已知的本地化数据。原始中文分片、术语表、共用图文与未知数据一律保留。
# 物种页分布回退到 page.distribution_en，形态和动物志模板还会引用共用的中文数据。
_LOCALIZED_DATA = {
    name: lang
    for lang in NON_ROOT_LANGS
    for name in (f"translations_{lang}", f"distribution_{lang}.json", f"place_names_{lang}.yml")
}


def _hardlink_or_copy(src: str, dst: str) -> str:
    """`shutil.copytree` 的 copy_function：优先硬链接，跨卷/无权限时退回复制。"""
    try:
        os.link(src, dst)
        return dst
    except OSError:
        return shutil.copy2(src, dst)


def _mirror(src: Path, dst: Path) -> None:
    """切片必须是新建的，避免覆盖硬链接或跟随旧的符号链接。"""
    if dst.is_symlink() or dst.exists():
        raise FileExistsError(dst)
    if src.is_dir():
        shutil.copytree(src, dst, copy_function=_hardlink_or_copy)
    else:
        _hardlink_or_copy(str(src), str(dst))


def _shared_inputs(lang: str, full_inputs: bool) -> list[str]:
    names = list(SHARED)
    if lang == ROOT_LANG or full_inputs:
        names.append("assets")
    return names


def _copy_input(name: str, lang: str, full_inputs: bool) -> None:
    src, dst = REPO / name, OUT / lang / name
    if name == "_data" and not full_inputs:
        dst.mkdir()
        for entry in src.iterdir():
            if _LOCALIZED_DATA.get(entry.name, lang) == lang:
                _mirror(entry, dst / entry.name)
    else:
        _mirror(src, dst)


def _config_excludes() -> set[str]:
    """读 `_config.yml` 的 exclude 列表（站里被排除的根条目不必链进切片）。

    只认 `exclude:` 下面那串 `  - "名字"` 的简单列表——本站的 exclude 一直是这个形状，
    写成多行流式或锚点时会读不到，但那种情况极少数见，宁可少链几个也不会链错。
    """
    text = (REPO / "_config.yml").read_text(encoding="utf-8")
    names: set[str] = set()
    in_block = False
    for line in text.splitlines():
        if line.startswith("exclude:"):
            in_block = True
            continue
        if in_block:
            if line.startswith(("  - ", "- ")):
                value = line.split("- ", 1)[1].split("#", 1)[0].strip().strip('"').strip("'")
                if value:
                    names.add(value)
            elif line.strip() and not line.startswith((" ", "\t")):
                in_block = False
    return names


def _root_entries_for_zh() -> list[str]:
    """根目录里归中文切片的东西：所有非 `_`/`.` 开头的条目（文件与目录都算）。"""
    excluded = _config_excludes()
    names = []
    for entry in sorted(os.listdir(REPO)):
        if entry.startswith(("_", ".")):
            continue
        if entry in NON_ROOT_LANGS:
            continue
        if entry in excluded:  # _config.yml 已排除的发布面卫生条目，无需链入
            continue
        if entry in _SHARED_TOP:
            continue
        names.append(entry)
    return names


def build_selected(lang: str, paths: list[str]) -> None:
    """在空切片内只准备选中的页面和构建依赖，供增量渲染使用。"""
    if lang not in SLICES or not paths:
        raise ValueError("增量构建必须指定有效语言和非空页面列表")
    dest = OUT / lang
    if OUT.is_symlink() or dest.is_symlink() or dest.resolve() != OUT.resolve() / lang:
        raise ValueError(f"切片目录不可为链接：{dest}")
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        raise FileExistsError(f"拒绝覆盖已有切片：{dest}")

    allowed = {"_species", *_root_entries_for_zh()} if lang == ROOT_LANG else {lang}
    root = REPO.resolve()
    sources: set[Path] = set()
    for raw in paths:
        if not isinstance(raw, str):
            raise ValueError(f"无效的增量路径：{raw!r}")
        rel = PurePosixPath(raw)
        if (rel.as_posix() != raw or rel.suffix != ".md" or rel.is_absolute()
                or "\\" in raw or ":" in raw or "\x00" in raw or rel.parts[0] not in allowed
                or any(part.startswith("_") for part in rel.parts[1:])
                or any(part.startswith(".") or part.endswith((" ", ".")) for part in rel.parts)):
            raise ValueError(f"{lang} 切片不允许页面 {raw!r}")
        src = REPO / rel
        if src in sources or src.resolve() != root / rel:
            raise ValueError(f"重复或间接路径：{raw!r}")
        if not src.is_file():
            raise FileNotFoundError(src)
        sources.add(src)

    dest.mkdir(parents=True, exist_ok=True)
    for name in _shared_inputs(lang, False):
        if (REPO / name).exists():
            _copy_input(name, lang, False)
    for src in sorted(sources):
        target = dest / src.relative_to(REPO)
        target.parent.mkdir(parents=True, exist_ok=True)
        _mirror(src, target)


def build(target_lang: str = "all", *, full_inputs: bool = False) -> int:
    langs = SLICES if target_lang == "all" else (target_lang,)
    if target_lang == "all":
        if OUT.exists():
            shutil.rmtree(OUT)
    else:
        if target_lang not in SLICES:
            print(f"::error::未知语言切片：{target_lang}（可选：{', '.join(SLICES)}）", file=sys.stderr)
            return 1
        target_dir = OUT / target_lang
        if target_dir.exists():
            shutil.rmtree(target_dir)
    total = 0
    for lang in langs:
        slice_dir = OUT / lang
        slice_dir.mkdir(parents=True, exist_ok=True)
        wanted = _shared_inputs(lang, full_inputs)
        if lang == ROOT_LANG:
            wanted += ["_species", *_root_entries_for_zh()]
        else:
            wanted.append(lang)
        missing = []
        for name in wanted:
            src = REPO / name
            if not src.exists():
                missing.append(name)  # _sass/_plugins 之类本仓库没有的目录，跳过即可
                continue
            _copy_input(name, lang, full_inputs)
            total += 1
        print(f"  {lang:2s}: {len(wanted) - len(missing):3d} 个条目"
              f"{'（缺: ' + ', '.join(missing) + '）' if missing else ''}")
    print(f"切片完成：{OUT}（{total} 个条目）")
    return 0


def check(
    min_zh: int | None = None,
    min_lang: int | None = None,
    target_lang: str = "all",
    *,
    full_inputs: bool = False,
) -> int:
    problems: list[str] = []
    if not OUT.exists():
        print(f"::error::切片目录不存在：{OUT}（先运行 python _tools/make_lang_sources.py）", file=sys.stderr)
        return 1

    if target_lang != "all" and target_lang not in SLICES:
        print(f"::error::未知语言切片：{target_lang}（可选：{', '.join(SLICES)}）", file=sys.stderr)
        return 1
    langs = SLICES if target_lang == "all" else (target_lang,)

    pages: dict[str, set[str]] = {}
    for lang in langs:
        slice_dir = OUT / lang
        if not slice_dir.is_dir():
            problems.append(f"缺切片目录 {slice_dir}")
            continue
        for name in _shared_inputs(lang, full_inputs):
            if name in ("_config.yml", "_layouts", "_includes", "_data") or (REPO / name).exists():
                if not (slice_dir / name).exists():
                    problems.append(f"{lang} 切片缺 {name}")
        for key, owner in _LOCALIZED_DATA.items():
            if (full_inputs or owner == lang) and (REPO / "_data" / key).exists():
                if not (slice_dir / "_data" / key).exists():
                    problems.append(f"{lang} 切片缺 _data/{key}")
        found = set()
        # 在进入目录前过滤，不递归枚举共享数据和静态资源。
        for entry in slice_dir.iterdir():
            if entry.name in _SHARED_TOP:
                continue
            if entry.is_file():
                found.add(entry.name)
            else:
                found.update(path.relative_to(slice_dir).as_posix()
                             for path in entry.rglob("*") if path.is_file())
        pages[lang] = found

    # 互不重叠：同一个页面不能出现在两份切片里（仅全量校验时比对跨切片）
    if len(langs) > 1:
        for i, a in enumerate(langs):
            for b in langs[i + 1:]:
                if a in pages and b in pages:
                    overlap = pages[a] & pages[b]
                    if overlap:
                        sample = ", ".join(sorted(overlap)[:5])
                        problems.append(f"{a} 与 {b} 切片有 {len(overlap)} 个重叠文件，例如 {sample}")

    non_root_prefixes = tuple(f"{l}/" for l in NON_ROOT_LANGS)

    # 语言目录归属：根语言不许有其他语言目录；非根语言切片不许有自身目录之外的东西
    if ROOT_LANG in pages:
        leaked = sorted(p for p in pages[ROOT_LANG] if p.startswith(non_root_prefixes))
        if leaked:
            problems.append(f"{ROOT_LANG} 切片混进了 {len(leaked)} 个非根语言页面，例如 {leaked[0]}")
    for lang in langs:
        if lang == ROOT_LANG or lang not in pages:
            continue
        foreign = sorted(p for p in pages[lang] if not p.startswith(lang + "/"))
        if foreign:
            problems.append(f"{lang} 切片混进了 {len(foreign)} 个非 {lang}/ 文件，例如 {foreign[0]}")
        other_prefixes = tuple(f"{l}/" for l in NON_ROOT_LANGS if l != lang)
        if other_prefixes:
            leaked = sorted(p for p in pages[lang] if p.startswith(other_prefixes))
            if leaked:
                problems.append(f"{lang} 切片混进了 {len(leaked)} 个其他语言页面，例如 {leaked[0]}")

    # 量级体检：物种页与根页面都在，非根语言达到配置的源页下限
    if ROOT_LANG in pages:
        zh_floor = MIN_SOURCE_PAGES.get(ROOT_LANG, 1000) if min_zh is None else min_zh
        n_species = sum(1 for p in pages[ROOT_LANG] if p.startswith("_species/") and p.endswith(".md"))
        if n_species < zh_floor:
            problems.append(f"{ROOT_LANG} 切片只有 {n_species} 个 _species 页面，明显不对（应在 {zh_floor} 以上）")
        if not any(p == "index.md" for p in pages[ROOT_LANG]):
            problems.append(f"{ROOT_LANG} 切片缺根页面 index.md")
    for lang in langs:
        if lang == ROOT_LANG or lang not in pages:
            continue
        lang_floor = MIN_SOURCE_PAGES.get(lang, 1) if min_lang is None else min_lang
        n = sum(1 for p in pages[lang] if p.startswith(lang + "/") and p.endswith(".md"))
        if n < lang_floor:
            problems.append(f"{lang} 切片只有 {n} 个 {lang}/ 页面（应在 {lang_floor} 以上）")

    if problems:
        for p in problems:
            print(f"::error::{p}", file=sys.stderr)
        return 1
    counts = ", ".join(f"{k}={len(v)}" for k, v in sorted(pages.items()))
    print(f"切片体检通过：{counts}（不含模板/数据目录）")
    return 0


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[attr-defined]
        except Exception:  # noqa: BLE001 - 老 Python / 非标准流时保持原样
            pass
    ap = argparse.ArgumentParser(description="生成/校验多语言构建切片（_langsrc/）")
    ap.add_argument("--check", action="store_true", help="只校验切片，不重建")
    ap.add_argument("--full-inputs", action="store_true", help="保留所有语言数据和静态资源用于对照构建")
    ap.add_argument("--lang", default="all",
                    help=f"只构建/校验单个语言切片（默认 all；可选：{', '.join(SLICES)}）")
    ap.add_argument("--min-zh", type=int, default=None,
                    help="zh 切片 _species 页面数的下限（默认读 langs.py）")
    ap.add_argument("--min-lang", type=int, default=None,
                    help="非根语言切片各语言页面数的下限（默认读 langs.py）")
    args = ap.parse_args()
    if args.check:
        return check(min_zh=args.min_zh, min_lang=args.min_lang, target_lang=args.lang,
                     full_inputs=args.full_inputs)
    print("生成语言切片：")
    return build(target_lang=args.lang, full_inputs=args.full_inputs)


if __name__ == "__main__":
    raise SystemExit(main())
