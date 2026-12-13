"""核心查询与 CLI 测试（标准库 unittest，无第三方依赖）。

本地运行::

    python -m unittest discover -s packages/termite-names/tests -v
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PKG_ROOT / "src"))

from termite_names import __version__, convert, dataset_info, lookup, normalize_name, table  # noqa: E402
from termite_names import cli  # noqa: E402
from termite_names.mcp_server import handle_message, serve  # noqa: E402

DATA = PKG_ROOT / "src" / "termite_names" / "data"


class NormalizeTest(unittest.TestCase):
    def test_fullwidth_and_spacing(self):
        self.assertEqual(normalize_name("  Coptotermes\u3000Formosanus "), "coptotermes formosanus")
        self.assertEqual(normalize_name("Acanthotermes  militaris\tminor"), "acanthotermes militaris minor")

    def test_empty(self):
        self.assertEqual(normalize_name(""), "")
        self.assertEqual(normalize_name(None), "")


class LookupTest(unittest.TestCase):
    def test_accepted_binomial(self):
        m = lookup("Coptotermes formosanus")
        self.assertTrue(m.found)
        self.assertEqual(m.match, "accepted")
        self.assertEqual(m.zh, "台湾乳白蚁")
        self.assertEqual(m.rank, "species")
        self.assertTrue(m.page and m.page.startswith("https://"))
        self.assertTrue(m.page.endswith("/species/coptotermes-formosanus/"))

    def test_authority_and_qualifier_noise(self):
        for query in (
            "Coptotermes formosanus Shiraki, 1909",
            "Coptotermes formosanus (Shiraki, 1909)",
            "Coptotermes formosanus sp.",
        ):
            m = lookup(query)
            self.assertTrue(m.found, query)
            self.assertEqual(m.latin, "Coptotermes formosanus", query)

    def test_subgenus_parentheses(self):
        m = lookup("Coptotermes (Polycrinitermes) changtaiensis")
        self.assertTrue(m.found)
        self.assertEqual(m.match, "synonym")
        self.assertEqual(m.accepted_zh, "台湾乳白蚁")

    def test_abbreviated_genus(self):
        m = lookup("C. formosanus")
        self.assertTrue(m.found)
        self.assertEqual(m.matched_via, "genus-abbreviated")
        self.assertEqual(m.zh, "台湾乳白蚁")

    def test_chinese_name(self):
        m = lookup("台湾乳白蚁")
        self.assertTrue(m.found)
        self.assertEqual(m.match, "zh")
        self.assertEqual(m.latin, "Coptotermes formosanus")

    def test_ambiguous(self):
        m = lookup("Eutermes (Constrictotermes) strelnicovi")
        self.assertTrue(m.found)
        self.assertEqual(m.match, "ambiguous")
        self.assertGreaterEqual(len(m.candidates), 1)

    def test_not_found(self):
        m = lookup("Foo bar baz")
        self.assertFalse(m.found)
        self.assertIsNone(m.zh)
        self.assertEqual(m.error, "not found")

    def test_suggestions_for_typo(self):
        m = lookup("Coptoterms formosanus")
        self.assertFalse(m.found)
        self.assertTrue(any("Coptotermes" in s for s in m.suggestions), m.suggestions)

    def test_empty_query(self):
        m = lookup("   ")
        self.assertFalse(m.found)
        self.assertEqual(m.error, "empty query")

    def test_to_dict_is_json_serialisable(self):
        payload = lookup("Coptotermes formosanus").to_dict()
        json.dumps(payload, ensure_ascii=False)
        self.assertEqual(payload["query"], "Coptotermes formosanus")


class BatchTest(unittest.TestCase):
    def test_convert_keeps_order_and_tolerates_misses(self):
        names = ["Nasutitermes takasagoensis", "not a species", "Odontotermes formosanus"]
        matches = convert(names)
        self.assertEqual([m.query for m in matches], names)
        self.assertTrue(matches[0].found)
        self.assertFalse(matches[1].found)
        self.assertEqual(matches[2].zh, "黑翅土白蚁")

    def test_search(self):
        hits = table().search("formosanus", limit=5)
        self.assertTrue(hits)
        self.assertLessEqual(len(hits), 5)
        self.assertTrue(any(m.latin == "Coptotermes formosanus" for m in hits))

    def test_info(self):
        info = dataset_info()
        self.assertGreater(info["entries"], 10000)
        self.assertIn("dataset_version", info)


class DataIntegrityTest(unittest.TestCase):
    def test_meta_matches_bundled_file(self):
        meta = json.loads((DATA / "_meta.json").read_text(encoding="utf-8"))
        digest = hashlib.sha256((DATA / "names.json").read_bytes()).hexdigest()
        self.assertEqual(meta["source_sha256"], digest)
        self.assertEqual(meta["entries"], len(table()))


class PackagingTest(unittest.TestCase):
    """pyproject 与 data/ 目录的一致性（打包配置写错时，本地测试先红）。"""

    def test_package_data_globs_resolve(self):
        try:
            import tomllib
        except ImportError:  # pragma: no cover - Python < 3.11
            self.skipTest("tomllib 需要 Python 3.11+")
        pyproject = tomllib.loads((PKG_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        globs = pyproject["tool"]["setuptools"]["package-data"]["termite_names"]
        found = {p.name for pattern in globs for p in DATA.glob(Path(pattern).name)}
        self.assertEqual(found, {"names.json", "_meta.json"})

    def test_console_scripts_importable(self):
        import termite_names.cli as cli_module
        import termite_names.mcp_server as mcp_module

        self.assertTrue(callable(cli_module.main))
        self.assertTrue(callable(mcp_module.main))


class CliTest(unittest.TestCase):
    def _run(self, argv, stdin_text=""):
        out, err = io.StringIO(), io.StringIO()
        fake_in = io.StringIO(stdin_text)
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            old_stdin = sys.stdin
            sys.stdin = fake_in
            try:
                code = cli.main(argv)
            finally:
                sys.stdin = old_stdin
        return code, out.getvalue(), err.getvalue()

    def test_lookup_success(self):
        code, out, _ = self._run(["lookup", "Coptotermes formosanus"])
        self.assertEqual(code, 0)
        self.assertIn("台湾乳白蚁", out)

    def test_lookup_missing_exit_code(self):
        code, _, err = self._run(["lookup", "Foo bar baz"])
        self.assertEqual(code, 1)

    def test_convert_csv_from_stdin(self):
        code, out, _ = self._run(["convert", "--format", "csv"], "Coptotermes formosanus\n")
        self.assertEqual(code, 0)
        first = out.splitlines()[0]
        self.assertEqual(first.split(",")[0], "query")
        self.assertIn("台湾乳白蚁", out)

    def test_convert_from_file(self):
        # 不用 TemporaryDirectory：Windows 上带 sandbox 时其 rmtree 收尾可能被拒；
        # NamedTemporaryFile(delete=False) + unlink 只动一个文件，够用且稳。
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as handle:
            handle.write("# 注释\nOdontotermes formosanus\n")
            path = Path(handle.name)
        try:
            code, out, _ = self._run(["convert", str(path), "--format", "json"])
        finally:
            path.unlink(missing_ok=True)
        self.assertEqual(code, 0)
        payload = json.loads(out)
        self.assertEqual(payload[0]["zh"], "黑翅土白蚁")

    def test_info(self):
        code, out, _ = self._run(["info"])
        self.assertEqual(code, 0)
        self.assertIn("dataset_doi", out)


class McpTest(unittest.TestCase):
    def _call(self, message):
        return handle_message(table(), message)

    def test_initialize(self):
        resp = self._call({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}})
        self.assertEqual(resp["id"], 1)
        self.assertEqual(resp["result"]["protocolVersion"], "2024-11-05")
        self.assertEqual(resp["result"]["serverInfo"]["version"], __version__)

    def test_tools_list(self):
        resp = self._call({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        names = {tool["name"] for tool in resp["result"]["tools"]}
        self.assertEqual(names, {"lookup_name", "convert_names", "search_names", "dataset_info"})

    def test_tools_call_lookup(self):
        resp = self._call(
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "lookup_name", "arguments": {"name": "Coptotermes formosanus"}},
            }
        )
        text = resp["result"]["content"][0]["text"]
        self.assertIn("台湾乳白蚁", text)
        self.assertFalse(resp["result"]["isError"])

    def test_tools_call_bad_arguments(self):
        resp = self._call(
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {"name": "lookup_name", "arguments": {}},
            }
        )
        self.assertTrue(resp["result"]["isError"])

    def test_unknown_method_and_notification(self):
        self.assertEqual(self._call({"jsonrpc": "2.0", "id": 5, "method": "nope"})["error"]["code"], -32601)
        self.assertIsNone(self._call({"jsonrpc": "2.0", "method": "notifications/initialized"}))

    def test_stdio_session(self):
        requests = "\n".join(
            [
                json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
                json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}),
                json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}),
                "not json",
                "",
            ]
        )
        out = io.StringIO()
        serve(stdin=io.StringIO(requests), stdout=out)
        responses = [json.loads(line) for line in out.getvalue().splitlines()]
        self.assertEqual(len(responses), 3)  # 通知不回包，解析错误回 -32700
        self.assertEqual(responses[0]["id"], 1)
        self.assertEqual(responses[1]["id"], 2)
        self.assertEqual(responses[2]["error"]["code"], -32700)


if __name__ == "__main__":
    unittest.main()
