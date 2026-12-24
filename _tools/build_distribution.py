#!/usr/bin/env python3
"""通用多语种物种分布文本生成器（读取 `_data/place_names_<lang>.yml`）。

把 `_species/*.md` 中的 `distribution_en` 逐段替换为目标语言地名，生成
`_data/distribution_<lang>.json`（`slug → 本地化文本`）。

设计目标：
- 与 `_tools/build_distribution_es.py` 算法完全兼容，但**一次扫描 `_species/`** 即可生成任意多门语言。
- 未收录的片段原样保留，绝不猜测或编造地名。
- 默认仅产出本地/CI 构建期文件，不要求把生成的 `distribution_<lang>.json`（除既有 `es` 外）提交进 Git。

用法：
    python _tools/build_distribution.py --lang vi              # 生成单语种
    python _tools/build_distribution.py --lang vi,fr,pt,de,ja,ar,hi
    python _tools/build_distribution.py --lang all             # 生成所有存在 place_names_<lang>.yml 的语种
    python _tools/build_distribution.py --lang vi --stats      # 打印覆盖率与未翻译片段
    python _tools/build_distribution.py --lang all --check     # 校验已生成文件是否最新
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SPECIES = REPO / "_species"
DATA_DIR = REPO / "_data"
DIST_RE = re.compile(r'^distribution_en:\s*"?(.+?)"?\s*$', re.M)
SLUG_RE = re.compile(r"^slug:\s*(\S+)\s*$", re.M)

# 各语种的常见分布前缀替换规则（(英文小写前缀, 目标语前缀)）
PREFIXES: dict[str, tuple[tuple[str, str], ...]] = {
    "es": (
        ("introduced to ", "introducido en "),
        ("introduced: ", "introducido: "),
        ("native to ", "nativa de "),
    ),
    "vi": (
        ("introduced to ", "du nhập vào "),
        ("introduced: ", "du nhập: "),
        ("native to ", "bản địa tại "),
    ),
    "fr": (
        ("introduced to ", "introduit en "),
        ("introduced: ", "introduit : "),
        ("native to ", "originaire de "),
    ),
    "pt": (
        ("introduced to ", "introduzido em "),
        ("introduced: ", "introduzido: "),
        ("native to ", "nativa de "),
    ),
    "de": (
        ("introduced to ", "eingeschleppt nach "),
        ("introduced: ", "eingeschleppt: "),
        ("native to ", "heimisch in "),
    ),
    "ja": (
        ("introduced to ", "移入: "),
        ("introduced: ", "移入: "),
        ("native to ", "原産: "),
    ),
    "ar": (
        ("introduced to ", "مُدخَل إلى "),
        ("introduced: ", "مُدخَل: "),
        ("native to ", "موطنه الأصلي "),
    ),
    "hi": (
        ("introduced to ", "प्रवेशित: "),
        ("introduced: ", "प्रवेशित: "),
        ("native to ", "मूल निवासी: "),
    ),
}


def available_langs() -> list[str]:
    return sorted(
        p.stem.removeprefix("place_names_")
        for p in DATA_DIR.glob("place_names_*.yml")
    )


def load_map(path: Path) -> dict[str, str]:
    """读取 `"key": "value"` 形式的 JSON 兼容对照表。"""
    mapping: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if not line.startswith('"'):
            raise SystemExit(f"无法解析的对照表行 ({path.name}): {line}")
        try:
            obj = json.loads("{" + line + "}")
        except json.JSONDecodeError as exc:
            raise SystemExit(f"无法解析的对照表行 ({path.name}): {line} ({exc})") from exc
        mapping.update(obj)
    return mapping


def _split_top(text: str, sep: str) -> list[str]:
    parts: list[str] = []
    buf: list[str] = []
    depth = 0
    for ch in text:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if ch == sep and depth == 0:
            parts.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    parts.append("".join(buf))
    return [p.strip() for p in parts if p.strip()]


def _translate_part(part: str, mapping: dict[str, str], prefixes: tuple[tuple[str, str], ...]) -> str:
    part = part.strip()
    if not part:
        return part
    trail = ""
    while part and part[-1] in ".;:":
        trail = part[-1] + trail
        part = part[:-1].rstrip()
    if part in mapping:
        return mapping[part] + trail
    low = part.lower()
    for prefix, repl in prefixes:
        if low.startswith(prefix):
            rest = part[len(prefix):]
            pieces = _split_top(rest, ",")
            if len(pieces) > 1:
                return repl + ", ".join(_translate_part(x, mapping, prefixes) for x in pieces)
            inner = _translate_part(rest, mapping, prefixes)
            return repl + inner if (inner != rest or rest in mapping) else part
    m = re.match(r"^(.*?) \((.*)\)$", part)
    if m:
        head, tail = m.group(1), m.group(2)
        head = _translate_part(head, mapping, prefixes) if head else head
        inner = _split_top(tail, ",")
        tail = ", ".join(_translate_part(x, mapping, prefixes) for x in inner)
        return f"{head} ({tail})" if head else f"({tail})"
    if "/" in part:
        return "/".join(_translate_part(p, mapping, prefixes) for p in part.split("/"))
    return part


def translate_distribution(text: str, mapping: dict[str, str], lang: str) -> str:
    prefixes = PREFIXES.get(lang, ())
    out: list[str] = []
    for chunk in _split_top(text, ";"):
        names = [_translate_part(p, mapping, prefixes) for p in _split_top(chunk, ",")]
        out.append(", ".join(names))
    return "; ".join(out)


def load_species_distributions() -> list[tuple[str, str]]:
    """一次性读取全部 `_species/*.md` 的 `(slug, distribution_en)`。"""
    entries: list[tuple[str, str]] = []
    for path in sorted(SPECIES.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        m = DIST_RE.search(text)
        if not m:
            continue
        raw = m.group(1).strip().strip('"')
        slug_m = SLUG_RE.search(text)
        slug = slug_m.group(1) if slug_m else path.stem
        entries.append((slug, raw))
    return entries


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lang", default="all", help="目标语言代码（逗号分隔，或 all）")
    ap.add_argument("--out-dir", default=str(DATA_DIR), help="输出目录（默认 _data/）")
    ap.add_argument("--check", action="store_true", help="只校验，不写盘")
    ap.add_argument("--stats", action="store_true", help="打印覆盖率与未翻译片段数量")
    args = ap.parse_args(argv)

    avail = available_langs()
    if args.lang == "all":
        langs = avail
    else:
        langs = [x.strip() for x in args.lang.split(",") if x.strip()]
        unknown = [x for x in langs if x not in avail]
        if unknown:
            print(f"未找到地名词表: {', '.join(unknown)}（可用: {', '.join(avail)}）", file=sys.stderr)
            return 1

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    entries = load_species_distributions()
    failed = False

    for lang in langs:
        mapping = load_map(DATA_DIR / f"place_names_{lang}.yml")
        prefixes = PREFIXES.get(lang, ())
        result: dict[str, str] = {}
        leftover_set: set[str] = set()
        for slug, raw in entries:
            result[slug] = translate_distribution(raw, mapping, lang)
            if args.stats:
                for chunk in _split_top(raw, ";"):
                    for part in _split_top(chunk, ","):
                        if _translate_part(part, mapping, prefixes) == part and part not in mapping:
                            leftover_set.add(part)

        out_file = out_dir / f"distribution_{lang}.json"
        content = json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
        if args.check:
            current = out_file.read_text(encoding="utf-8") if out_file.exists() else ""
            if current != content:
                print(f"过期: {out_file}（运行 python _tools/build_distribution.py --lang {lang}）", file=sys.stderr)
                failed = True
            else:
                print(f"OK {out_file.name} ({len(result)} 条)")
            continue

        out_file.write_text(content, encoding="utf-8", newline="\n")
        extra = f", 未翻译片段 {len(leftover_set)} 种" if args.stats else ""
        print(f"写入 {out_file.name} ({len(result)} 条{extra})")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
