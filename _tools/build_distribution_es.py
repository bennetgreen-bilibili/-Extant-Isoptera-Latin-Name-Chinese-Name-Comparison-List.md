#!/usr/bin/env python3
"""为 es 物种页生成西班牙语化的分布文本（`_data/distribution_es.json`）。

## 为什么需要

物种页的 `distribution_zh` / `distribution_en` 是两种语言的整句自由文本，没有 `distribution_es`
源字段；es 页此前直接显示英文。这里不改动源数据，只在构建时把 `distribution_en` 里**逐段的地名**
换成西班牙语（如 `Brazil` → `Brasil`，`French Guiana` → `Guayana Francesa`），其余词句保持原文，
生成一张 `slug → 文本` 的查找表供 `_layouts/species.html` 使用，并由 `build_api.py` 复用同一函数，
写进 API 的 `distribution.es`。

对照表在 `_data/place_names_es.yml`；未收录的片段原样保留 —— 宁可不翻，也不猜一个西语名。
纯文本替换是确定性的：同一输入永远得到同一输出，`--check` 可逐字节校验。

## 用法

    python _tools/build_distribution_es.py            # 写盘
    python _tools/build_distribution_es.py --check    # 只校验（CI 用）
    python _tools/build_distribution_es.py --stats    # 覆盖率与未翻译片段
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SPECIES = REPO / "_species"
MAP_FILE = REPO / "_data" / "place_names_es.yml"
OUT_FILE = REPO / "_data" / "distribution_es.json"
DIST_RE = re.compile(r'^distribution_en:\s*"?(.+?)"?\s*$', re.M)


def load_map(path: Path = MAP_FILE) -> dict[str, str]:
    """读取 `"key": "value"` 形式的 YAML 对照表（不引入 PyYAML 依赖）。"""
    mapping: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if not line.startswith('"'):
            raise SystemExit(f"无法解析的对照表行: {line}")
        try:
            obj = json.loads("{" + line + "}")
        except json.JSONDecodeError as exc:
            raise SystemExit(f"无法解析的对照表行: {line} ({exc})") from exc
        mapping.update(obj)
    return mapping


def _split_top(text: str, sep: str) -> list[str]:
    """按顶层分隔符切分，括号内的分隔符保留（`East Africa (Kenya, Tanzania)`）。"""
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


def _translate_part(part: str, mapping: dict[str, str]) -> str:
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
    for prefix, repl in (
        ("introduced to ", "introducido en "),
        ("introduced: ", "introducido: "),
        ("native to ", "nativa de "),
    ):
        if low.startswith(prefix):
            rest = part[len(prefix):]
            pieces = _split_top(rest, ",")
            if len(pieces) > 1:
                # 前缀后面是地名清单：逐段翻译后拼回，避免整段因一个词不认识而留英文。
                return repl + ", ".join(_translate_part(x, mapping) for x in pieces)
            inner = _translate_part(rest, mapping)
            # 单句只认得一半时整段保留，避免 "introducido en Europe through trade" 这种半英半西。
            return repl + inner if (inner != rest or rest in mapping) else part
    m = re.match(r"^(.*?) \((.*)\)$", part)
    if m:
        head, tail = m.group(1), m.group(2)
        head = _translate_part(head, mapping) if head else head
        inner = _split_top(tail, ",")
        tail = ", ".join(_translate_part(x, mapping) for x in inner)
        return f"{head} ({tail})" if head else f"({tail})"
    if "/" in part:
        pieces = part.split("/")
        return "/".join(_translate_part(p, mapping) for p in pieces)
    return part


def translate_distribution(text: str, mapping: dict[str, str] | None = None) -> str:
    """把逗号/分号分隔的地名逐段换成西语，未收录的片段保持原文。"""
    if mapping is None:
        mapping = _MAP_CACHE
    out: list[str] = []
    for chunk in _split_top(text, ";"):
        names = [_translate_part(p, mapping) for p in _split_top(chunk, ",")]
        out.append(", ".join(names))
    return "; ".join(out)


def collect(use_map: dict[str, str] | None = None) -> tuple[dict[str, str], list[str]]:
    """返回 (slug → es 文本, 未翻译片段列表)。"""
    mapping = use_map if use_map is not None else load_map()
    result: dict[str, str] = {}
    leftover: list[str] = []
    for path in sorted(SPECIES.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        m = DIST_RE.search(text)
        if not m:
            continue
        raw = m.group(1).strip().strip('"')
        slug_m = re.search(r"^slug:\s*(\S+)\s*$", text, re.M)
        slug = slug_m.group(1) if slug_m else path.stem
        result[slug] = translate_distribution(raw, mapping)
        for chunk in _split_top(raw, ";"):
            for part in _split_top(chunk, ","):
                if _translate_part(part, mapping) == part and part not in mapping:
                    leftover.append(part)
    return result, leftover


_MAP_CACHE = load_map()


def render(data: dict[str, str]) -> str:
    return json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="只校验，不写盘")
    ap.add_argument("--stats", action="store_true", help="打印覆盖率与未翻译片段")
    args = ap.parse_args(argv)

    data, leftover = collect()
    if args.stats:
        total = len(data)
        untranslated = sorted({x for x in leftover})
        print(f"物种数: {total}")
        print(f"未翻译片段: {len(untranslated)} 种")
        for item in untranslated[:80]:
            print("  -", item)
        if len(untranslated) > 80:
            print(f"  … 另有 {len(untranslated) - 80} 种")

    content = render(data)
    if args.check:
        current = OUT_FILE.read_text(encoding="utf-8") if OUT_FILE.exists() else ""
        if current != content:
            print(f"过期: {OUT_FILE.relative_to(REPO)}（运行 python _tools/build_distribution_es.py）",
                  file=sys.stderr)
            return 1
        print(f"OK {OUT_FILE.relative_to(REPO)}  ({len(data)} 条)")
        return 0

    OUT_FILE.write_text(content, encoding="utf-8", newline="\n")
    print(f"写入 {OUT_FILE.relative_to(REPO)}  ({len(data)} 条, {len(leftover)} 个未翻译片段)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
