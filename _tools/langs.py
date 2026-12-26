#!/usr/bin/env python3
"""站点多语言构建切片的单一事实源。

新增一门语言切片时，只需在这里补一条记录（并准备好 `_data/i18n.yml` 与对应页面目录）：
- `_tools/make_lang_sources.py`
- `_tools/merge_lang_sites.py`
- `.github/workflows/pages.yml`（通过 `python _tools/langs.py --json` 动态生成 matrix）
都会自动读取本模块。

用法：
    python _tools/langs.py --json        # 输出 ["zh", "en", "es"]
    python _tools/langs.py --sites       # 输出 _site-zh _site-en _site-es
"""

from __future__ import annotations

import argparse
import json

# 根语言切片（占用仓库根目录下的非 _/. 条目与 _species/）
ROOT_LANG = "zh"

# 所有参与构建与合并的语言切片（顺序即合并优先级，根语言放第一）
SLICES: tuple[str, ...] = ("zh", "en", "es", "vi", "fr", "pt", "de", "ja", "ar", "hi")

# 非根语言切片（各自对应同名的顶层目录，例如 en/、es/）
NON_ROOT_LANGS: tuple[str, ...] = tuple(lang for lang in SLICES if lang != ROOT_LANG)

# 每份切片的默认 index.html 数量下限（防某门语言整份漏构建或被截断）。
# 新接入的 L0/L1 轻量语种可将下限调低，避免未全量翻译时误触发失败。
MIN_SLICE_PAGES: dict[str, int] = {
    "zh": 2000,
    "en": 2000,
    "es": 2000,
    "vi": 2000,
    "fr": 2000,
    "pt": 2000,
    "de": 2000,
    "ja": 2000,
    "ar": 2000,
    "hi": 2000,
}

# `make_lang_sources.py --check` 的源 .md 文件数量下限
MIN_SOURCE_PAGES: dict[str, int] = {
    "zh": 1000,  # zh 按 _species/*.md 计数
    "en": 3000,  # 非根语言按 <lang>/**/*.md 计数
    "es": 3000,
    "vi": 3000,
    "fr": 3000,
    "pt": 3000,
    "de": 3000,
    "ja": 3000,
    "ar": 3000,
    "hi": 3000,
}


def main() -> int:
    ap = argparse.ArgumentParser(description="输出站点语言切片清单")
    ap.add_argument("--json", action="store_true", help="输出 JSON 数组（供 GitHub Actions matrix 使用）")
    ap.add_argument("--sites", action="store_true", help="输出空格分隔的 _site-<lang> 目录列表")
    args = ap.parse_args()
    if args.json:
        print(json.dumps(list(SLICES)))
    elif args.sites:
        print(" ".join(f"_site-{lang}" for lang in SLICES))
    else:
        print(" ".join(SLICES))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
