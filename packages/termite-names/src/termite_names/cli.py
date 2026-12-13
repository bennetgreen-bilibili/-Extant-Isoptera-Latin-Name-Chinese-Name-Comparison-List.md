"""命令行入口：``termite-names``。"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import unicodedata
from pathlib import Path

from . import __version__
from .core import Match, TermiteNames, normalize_name

CSV_FIELDS = [
    "query",
    "latin",
    "zh",
    "rank",
    "match",
    "accepted",
    "accepted_zh",
    "slug",
    "page",
    "matched_via",
]


def _width(text: str) -> int:
    """终端显示宽度：东亚全角字符按 2 列算。"""
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)


def _pad(text: str, width: int) -> str:
    return text + " " * max(0, width - _width(text))


def _fmt_row(m: Match) -> dict[str, str]:
    """把 Match 摊平成一行（CSV / 表格共用），空值写空串。"""
    name = m.latin or ""
    if m.match == "synonym" and m.accepted:
        name = f"{name}（次异名 → {m.accepted}）"
    zh = m.zh or m.accepted_zh or ""
    if m.match == "ambiguous":
        zh = "｜".join(str(c.get("latin") or "") for c in m.candidates)
    return {
        "query": m.query,
        "latin": name,
        "zh": zh,
        "rank": m.rank or "",
        "match": m.match or ("not found" if not m.found else ""),
        "accepted": m.accepted or "",
        "accepted_zh": m.accepted_zh or "",
        "slug": m.slug or "",
        "page": m.page or "",
        "matched_via": m.matched_via or "",
    }


def _iter_input(path: str | None) -> list[str]:
    if path in (None, "-"):
        stream = sys.stdin
        text = stream.read()
    else:
        text = Path(path).read_text(encoding="utf-8-sig")
    names: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        names.append(line)
    return names


def _print_table(rows: list[dict[str, str]]) -> None:
    if not rows:
        return
    cols = ["query", "latin", "zh", "rank"]
    headers = {"query": "输入", "latin": "拉丁名", "zh": "中文正名", "rank": "等级"}
    widths = {
        c: max([_width(headers[c])] + [_width(r[c]) for r in rows]) + 2 for c in cols
    }
    print("".join(_pad(headers[c], widths[c]) for c in cols).rstrip())
    for row in rows:
        print("".join(_pad(row[c], widths[c]) for c in cols).rstrip())
    missing = [r for r in rows if r["match"] == "not found"]
    if missing:
        print(f"\n未找到 {len(missing)} 条：", file=sys.stderr)
        for r in missing:
            print(f"  - {r['query']}", file=sys.stderr)


def _emit(rows: list[dict[str, str]], fmt: str) -> None:
    if fmt == "json":
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    elif fmt in ("csv", "tsv"):
        writer = csv.DictWriter(
            sys.stdout,
            fieldnames=CSV_FIELDS,
            delimiter="," if fmt == "csv" else "\t",
            lineterminator="\n",
            extrasaction="ignore",
        )
        writer.writeheader()
        writer.writerows(rows)
    else:
        _print_table(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="termite-names",
        description="现存等翅下目（白蚁）拉丁学名 ↔ 中文正名查找与批量转换（离线）。",
    )
    parser.add_argument("--version", action="version", version=f"termite-names {__version__}")
    parser.add_argument(
        "--data",
        metavar="PATH",
        help="使用自备的 names.json（默认读包内数据）",
    )
    sub = parser.add_subparsers(dest="command")

    p_lookup = sub.add_parser("lookup", help="查一个或多个学名（异名会自动归一到接受名）")
    p_lookup.add_argument("names", nargs="+", metavar="NAME")
    p_lookup.add_argument("--json", action="store_true", help="输出 JSON")

    p_convert = sub.add_parser("convert", help="批量转换：每行一个学名（文件或 stdin）")
    p_convert.add_argument("file", nargs="?", metavar="FILE", help="输入文件；省略或 - 读 stdin")
    p_convert.add_argument(
        "--format",
        choices=["table", "csv", "tsv", "json"],
        default="table",
        help="输出格式（默认 table；csv 可直接进 Excel / R）",
    )

    p_search = sub.add_parser("search", help="子串检索（拉丁名或中文名）")
    p_search.add_argument("query", metavar="QUERY")
    p_search.add_argument("--limit", type=int, default=20)
    p_search.add_argument("--json", action="store_true")

    sub.add_parser("info", help="数据集版本、DOI、许可与条目统计")

    sub.add_parser("mcp", help="以 MCP stdio 服务器方式运行（供 Claude / Cursor / DSH 等调用）")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 2

    if args.command == "mcp":
        from .mcp_server import serve

        serve()
        return 0

    tbl = TermiteNames(args.data) if args.data else TermiteNames()

    if args.command == "info":
        print(json.dumps(tbl.info(), ensure_ascii=False, indent=2))
        return 0

    if args.command == "lookup":
        matches = [tbl.lookup(name) for name in args.names]
        if args.json:
            print(json.dumps([m.to_dict() for m in matches], ensure_ascii=False, indent=2))
        else:
            _emit([_fmt_row(m) for m in matches], "table")
            for m in matches:
                if not m.found and m.suggestions:
                    print(f"  {m.query} 的近似写法：{'、'.join(m.suggestions)}", file=sys.stderr)
        return 0 if all(m.found for m in matches) else 1

    if args.command == "convert":
        names = _iter_input(args.file)
        matches = tbl.convert(names)
        _emit([_fmt_row(m) for m in matches], args.format)
        return 0 if all(m.found for m in matches) else 1

    if args.command == "search":
        limit = max(1, min(200, int(args.limit)))
        matches = tbl.search(args.query, limit=limit)
        if args.json:
            print(json.dumps([m.to_dict() for m in matches], ensure_ascii=False, indent=2))
        else:
            _emit([_fmt_row(m) for m in matches], "table")
        return 0 if matches else 1

    parser.print_help()
    return 2


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
