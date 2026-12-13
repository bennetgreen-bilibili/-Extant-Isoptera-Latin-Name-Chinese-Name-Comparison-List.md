"""零依赖的 MCP（Model Context Protocol）stdio 服务器。

实现最小可用子集：``initialize`` / ``tools/list`` / ``tools/call`` / ``ping``，
JSON-RPC 2.0，按行分隔（一行一条消息）。不依赖任何第三方库，装好包就能跑::

    termite-names-mcp          # 或 python -m termite_names.mcp_server
    termite-names mcp

Claude Desktop / Cursor / DSH 等客户端配置 ``command`` 指向上述命令即可。
"""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from . import __version__
from .core import TermiteNames

PROTOCOL_VERSION = "2025-06-18"
SERVER_NAME = "termite-names"
INSTRUCTIONS = (
    "查询现存等翅下目（白蚁）拉丁学名与中文正名的对照关系。"
    "数据版本与 DOI 见 dataset_info；结果引用时请注明 "
    "“班奈特格林. 现存等翅下目（白蚁）拉丁学名—中文正名对照名录, 2026.12.11. "
    "DOI: 10.5281/zenodo.25093898, CC BY 4.0”。"
)

TOOLS: list[dict[str, Any]] = [
    {
        "name": "lookup_name",
        "description": (
            "查一个拉丁学名（可带命名人与年份、亚属括号，或采用属名缩写）或中文正名，"
            "返回中文正名、分类等级、页面地址；输入旧异名时自动归一到接受名。"
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "学名或中文名，如 Coptotermes formosanus"},
            },
            "required": ["name"],
        },
    },
    {
        "name": "convert_names",
        "description": "批量把学名转换为中文正名（每项一条，最多 500 条）。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "names": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "学名列表",
                }
            },
            "required": ["names"],
        },
    },
    {
        "name": "search_names",
        "description": "按子串检索拉丁名或中文名，返回候选条目。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "检索词"},
                "limit": {"type": "integer", "description": "条数上限，默认 20", "minimum": 1, "maximum": 200},
            },
            "required": ["query"],
        },
    },
    {
        "name": "dataset_info",
        "description": "数据集版本、DOI、许可协议与条目统计。",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _content(payload: Any) -> dict[str, Any]:
    return {
        "content": [
            {"type": "text", "text": json.dumps(payload, ensure_ascii=False, indent=2)}
        ],
        "isError": False,
    }


def _error_content(message: str) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": message}], "isError": True}


def call_tool(tbl: TermiteNames, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "dataset_info":
        return _content(tbl.info())
    if name == "lookup_name":
        value = arguments.get("name")
        if not isinstance(value, str) or not value.strip():
            return _error_content("参数 name 必填且为非空字符串")
        return _content(tbl.lookup(value).to_dict())
    if name == "convert_names":
        values = arguments.get("names")
        if not isinstance(values, list) or not all(isinstance(v, str) for v in values):
            return _error_content("参数 names 必须是字符串数组")
        if len(values) > 500:
            return _error_content("一次最多 500 条，请分批调用")
        matches = tbl.convert(values)
        return _content([m.to_dict() for m in matches])
    if name == "search_names":
        query = arguments.get("query")
        if not isinstance(query, str) or not query.strip():
            return _error_content("参数 query 必填且为非空字符串")
        limit = arguments.get("limit", 20)
        try:
            limit = max(1, min(200, int(limit)))
        except (TypeError, ValueError):
            return _error_content("参数 limit 必须是整数")
        return _content([m.to_dict() for m in tbl.search(query, limit=limit)])
    return _error_content(f"未知工具：{name}")


def handle_message(tbl: TermiteNames, message: Any) -> dict[str, Any] | None:
    """处理一条 JSON-RPC 消息，返回响应；通知类消息返回 None。"""
    if not isinstance(message, dict) or not isinstance(message.get("method"), str):
        return {
            "jsonrpc": "2.0",
            "id": message.get("id") if isinstance(message, dict) else None,
            "error": {"code": -32600, "message": "Invalid Request"},
        }
    method = message["method"]
    msg_id = message.get("id")
    params = message.get("params") or {}
    is_notification = "id" not in message

    if method.startswith("notifications/"):
        return None

    if method == "initialize":
        params = params if isinstance(params, dict) else {}
        result: dict[str, Any] = {
            "protocolVersion": params.get("protocolVersion") or PROTOCOL_VERSION,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": SERVER_NAME, "version": __version__},
            "instructions": INSTRUCTIONS,
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        if not isinstance(params, dict):
            return _rpc_error(msg_id, -32602, "Invalid params")
        name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(name, str) or not isinstance(arguments, dict):
            return _rpc_error(msg_id, -32602, "Invalid params")
        result = call_tool(tbl, name, arguments)
    else:
        return None if is_notification else _rpc_error(msg_id, -32601, f"Method not found: {method}")

    if is_notification:
        return None
    return {"jsonrpc": "2.0", "id": msg_id, "result": result}


def _rpc_error(msg_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": code, "message": message}}


def serve(stdin: TextIO | None = None, stdout: TextIO | None = None) -> None:
    """按行读 JSON-RPC 请求，逐条回写响应（stdout 只放协议消息）。"""
    inp = stdin or sys.stdin
    out = stdout or sys.stdout
    tbl = TermiteNames()
    for line in inp:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except ValueError as exc:
            response: Any = _rpc_error(None, -32700, f"Parse error: {exc}")
        else:
            if isinstance(message, list):  # JSON-RPC 批量
                batch = [r for r in (handle_message(tbl, m) for m in message) if r is not None]
                response = batch or None
            else:
                response = handle_message(tbl, message)
        if response is None:
            continue
        out.write(json.dumps(response, ensure_ascii=False) + "\n")
        out.flush()


def main() -> int:
    try:
        serve()
    except KeyboardInterrupt:  # pragma: no cover
        return 130
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
