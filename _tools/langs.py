#!/usr/bin/env python3
"""从 Jekyll 的 _config.yml 读取切片、分类页翻译状态及按语言设置的构建检查下限。"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import yaml

# 根语言切片（占用仓库根目录下的非 _/. 条目与 _species/）
ROOT_LANG = "zh"


def language_settings(config: dict) -> dict[str, dict]:
    settings = {}
    for entry in config["langs"]:
        prefix = entry["prefix"]
        if prefix and not re.fullmatch(r"/[a-z][a-z0-9-]*", prefix):
            raise ValueError(f"_config.yml: 无效的切片前缀 {prefix!r}")
        lang = prefix[1:] if prefix else ROOT_LANG
        if lang in settings or not isinstance(entry.get("taxon_translated"), bool):
            raise ValueError(f"_config.yml: {lang} 切片重复或缺少布尔值 taxon_translated")
        if entry["taxon_translated"] and not entry["full"]:
            raise ValueError(f"_config.yml: {lang} 未启用分类页，不能声明已翻译")
        settings[lang] = entry
    if next(iter(settings), None) != ROOT_LANG or settings[ROOT_LANG]["prefix"] != "":
        raise ValueError("_config.yml: 语言列表第一项必须使用空前缀")
    if not settings[ROOT_LANG]["taxon_translated"]:
        raise ValueError("_config.yml: 根语言必须有正式分类页")
    return settings


_config = Path(__file__).resolve().parents[1] / "_config.yml"
LANGUAGES = language_settings(yaml.safe_load(_config.read_text(encoding="utf-8")))
SLICES = tuple(LANGUAGES)

# 非根语言切片（各自对应同名的顶层目录，例如 en/、es/）
NON_ROOT_LANGS: tuple[str, ...] = tuple(lang for lang in SLICES if lang != ROOT_LANG)

# 每份切片的默认 index.html 数量下限（防某门语言整份漏构建或被截断）。
# 新接入的 L0/L1 轻量语种可将下限调低，避免未全量翻译时误触发失败。
MIN_SLICE_PAGES = {lang: 2000 if item["full"] else 1 for lang, item in LANGUAGES.items()}

# `make_lang_sources.py --check` 的源 .md 文件数量下限
MIN_SOURCE_PAGES = {lang: 3000 if item["full"] else 1 for lang, item in LANGUAGES.items()}
MIN_SOURCE_PAGES[ROOT_LANG] = 1000  # 根语言只统计 _species/*.md


def main() -> int:
    ap = argparse.ArgumentParser(description="输出站点语言切片清单")
    ap.add_argument("--json", action="store_true", help="输出 JSON 数组（供 GitHub Actions matrix 使用）")
    ap.add_argument("--sites", action="store_true", help="输出空格分隔的 _site-<lang> 目录列表")
    ap.add_argument("--pending-taxa", action="store_true", help="只列出需动态生成待译分类页的语言")
    args = ap.parse_args()
    langs = [lang for lang, item in LANGUAGES.items()
             if not args.pending_taxa or (item["full"] and not item["taxon_translated"])]
    if args.json:
        print(json.dumps(langs))
    elif args.sites:
        print(" ".join(f"_site-{lang}" for lang in langs))
    else:
        print(" ".join(langs))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
