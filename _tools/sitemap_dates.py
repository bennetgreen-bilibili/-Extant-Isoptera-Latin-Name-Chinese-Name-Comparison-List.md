#!/usr/bin/env python3
"""按页面源文件最近一次提交日期生成发布时共用的 sitemap lastmod 表。"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def page_dates(sources: dict[str, Path], root: Path = ROOT) -> dict[str, str]:
    """只使用有完整历史、已提交且当前内容未改的页面。构建时间和数据集版本均不作补值。"""
    def git(*args: str) -> bytes:
        return subprocess.check_output(["git", *args], cwd=root)

    if not sources or git("rev-parse", "--is-shallow-repository").strip() == b"true":
        return {}

    # 用顶层目录和文件控制命令行长度。NUL 分隔的路径可包含空格和非 ASCII 字符。
    paths = {url: p.relative_to(root).as_posix() for url, p in sources.items()}
    roots = sorted({rel.partition("/")[0] for rel in paths.values()})
    tracked = set(git("ls-files", "-z", "--", *roots).decode().split("\0"))
    dirty = set(git("diff", "--no-renames", "--name-only", "-z", "HEAD", "--", *roots).decode().split("\0"))
    wanted = (set(paths.values()) & tracked) - dirty
    if not wanted:
        return {}

    # 一次遍历主线，合并提交按第一父提交比较，避免每个 URL 启动一次 git。
    history = git("log", "--first-parent", "--no-renames", "--name-only", "-z",
                  "--format=%x01%cs", "--", *roots)
    dates = {}
    today = date.today().isoformat()
    for token in history.decode().split("\0"):
        if token.startswith("\x01"):
            stamp = token[1:]
            continue
        path = token.removeprefix("\n")
        if path in wanted:
            wanted.remove(path)
            if stamp <= today:
                dates[path] = stamp
            if not wanted:
                break
    return {url: dates[path] for url, path in paths.items() if path in dates}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(ROOT / ".github" / "workflows"))
    from build_sitemap_txt import source_urls

    sources = source_urls()
    dates = page_dates(sources)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(dates, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(f"sitemap lastmod: {len(dates)}/{len(sources)} 个页面有可验证的提交日期，其余省略")


if __name__ == "__main__":
    main()
