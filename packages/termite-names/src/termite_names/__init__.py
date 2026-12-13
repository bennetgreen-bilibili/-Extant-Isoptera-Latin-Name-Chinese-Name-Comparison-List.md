"""termite-names —— 白蚁拉丁学名 ↔ 中文正名查找（离线、可批量、自带 MCP 服务器）。

快速上手::

    from termite_names import lookup, convert

    lookup("Coptotermes formosanus").zh        # '台湾乳白蚁'
    [m.zh for m in convert(["Nasutitermes takasagoensis"])]

数据许可 CC BY 4.0（见 README）；代码 MIT。
"""

from __future__ import annotations

__version__ = "0.1.0"

from .core import (  # noqa: E402
    DATA_DIR,
    META_PATH,
    NAMES_PATH,
    Match,
    TermiteNames,
    convert,
    dataset_info,
    lookup,
    normalize_name,
    search,
    table,
)

__all__ = [
    "DATA_DIR",
    "META_PATH",
    "NAMES_PATH",
    "Match",
    "TermiteNames",
    "__version__",
    "convert",
    "dataset_info",
    "lookup",
    "normalize_name",
    "search",
    "table",
]
