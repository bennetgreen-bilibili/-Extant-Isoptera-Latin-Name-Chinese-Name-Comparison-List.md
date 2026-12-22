"""Zero-dependency shared I/O helpers for _tools/ scripts.

Provides compact JSON read/write, YAML front-matter parsing (single-line
key/value subset used across Jekyll _species/*.md), and deterministic
iteration over species Markdown files.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterator

ROOT: Path = Path(__file__).resolve().parent.parent
SPECIES_DIR: Path = ROOT / "_species"

_MISSING: Any = object()


def load_json(
    path: Path | str,
    default: Any = _MISSING,
    *,
    encoding: str = "utf-8",
) -> Any:
    """Read JSON; return ``default`` if given and missing (``utf-8-sig`` for BOM)."""
    p = Path(path)
    if default is not _MISSING and not p.is_file():
        return default
    with p.open("r", encoding=encoding) as fh:
        return json.load(fh)


def dump_json(
    path: Path | str,
    data: Any,
    *,
    indent: int | None = None,
    ensure_ascii: bool = False,
    sort_keys: bool = False,
    atomic: bool = False,
    trailing_newline: bool = True,
) -> None:
    """Write UTF-8 LF JSON (compact ``(',', ':')`` by default); creates parent dirs."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(
        data,
        ensure_ascii=ensure_ascii,
        indent=indent,
        separators=(",", ":") if indent is None else None,
        sort_keys=sort_keys,
    ) + ("\n" if trailing_newline else "")
    if atomic:
        tmp = p.with_suffix(p.suffix + ".tmp")
        tmp.write_text(text, encoding="utf-8", newline="\n")
        tmp.replace(p)
    else:
        p.write_text(text, encoding="utf-8", newline="\n")


def parse_front_matter_text(
    text: str,
    *,
    require: bool = False,
    unescape: bool = True,
) -> dict[str, str]:
    """Parse top-level ``key: value`` lines from Jekyll YAML front matter text."""
    body = text.lstrip("\ufeff")
    if not body.startswith("---"):
        if require:
            raise ValueError("missing opening front matter delimiter '---'")
        return {}
    end = body.find("\n---", 3)
    if end < 0:
        if require:
            raise ValueError("unclosed front matter delimiter '---'")
        return {}
    fields: dict[str, str] = {}
    for line in body[3:end].splitlines():
        if not line or line[0] in (" ", "\t", "#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        k = key.strip()
        if not k:
            continue
        v = value.strip()
        if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
            v = v[1:-1]
            if unescape:
                v = v.replace('\\"', '"').replace("\\\\", "\\")
        elif len(v) >= 2 and v[0] == "'" and v[-1] == "'":
            v = v[1:-1]
        fields[k] = v
    return fields


def parse_front_matter(
    path: Path | str,
    *,
    require: bool = False,
    unescape: bool = True,
    encoding: str = "utf-8",
) -> dict[str, str]:
    """Read a Markdown file and return its top-level front-matter mapping."""
    text = Path(path).read_text(encoding=encoding)
    return parse_front_matter_text(text, require=require, unescape=unescape)


def iter_species_files(species_dir: Path | str = SPECIES_DIR) -> Iterator[Path]:
    """Yield sorted ``*.md`` paths under ``_species/`` (or ``species_dir``)."""
    return iter(sorted(Path(species_dir).glob("*.md")))
