"""Checks for the reusable validation job and isolated authority refresh."""

import importlib.util
import os
import subprocess
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import yaml


ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
spec = importlib.util.spec_from_file_location("authority", WORKFLOWS / "build_authority_links.py")
authority = importlib.util.module_from_spec(spec)
with patch.object(sys, "path", list(sys.path)):
    spec.loader.exec_module(authority)


class AuthorityRefresh(unittest.TestCase):
    def setUp(self):
        self.name = "Example species"
        self.taxa = [{"latin": self.name, "rank": "species"}]
        self.prior = {self.name: {"gbif": {"key": 1}, "col": {"id": "ABC"}, "wd": "Q1",
                                  "_d": "2000-01-01", "flags": []}}
        self.args = SimpleNamespace(refresh_all=False, refresh=True, stale_days=30, limit=0,
                                    budget=0, workers=1, col_dataset="test", no_wikidata=True,
                                    no_accepted_details=False, preserve_cache=True)
        self.gbif = {"usageKey": 2, "matchType": "EXACT", "rank": "SPECIES", "status": "ACCEPTED"}
        self.col = {"type": "exact", "usage": {"id": "DEF", "rank": "SPECIES"}}

    def refresh(self, *responses):
        with patch.object(authority, "fetch_json", side_effect=responses):
            return authority.build_entries(self.taxa, self.prior, self.args)

    def test_preserve_source_failure_and_missing_synonym_detail(self):
        synonym = dict(self.gbif, status="SYNONYM", acceptedUsageKey=3)
        for responses in [(None, self.col), (self.gbif, None), ({}, self.col),
                          (self.gbif, {}), (synonym, self.col, None), (synonym, self.col, {}),
                          ({"matchType": "EXACT"}, self.col), (self.gbif, {"type": "exact"})]:
            with self.subTest(responses=responses):
                self.assertEqual(self.refresh(*responses), self.prior)

    def test_success_keeps_wikidata_and_updates_match(self):
        fresh = self.refresh(self.gbif, self.col)[self.name]
        self.assertEqual(fresh["gbif"]["key"], 2)
        self.assertEqual(fresh["col"]["id"], "DEF")
        self.assertEqual(fresh["wd"], "Q1")
        self.assertNotEqual(fresh["_d"], self.prior[self.name]["_d"])

    def test_explicit_negative_match_is_not_a_network_error(self):
        fresh = self.refresh({"matchType": "NONE"}, {"type": "none"})[self.name]
        self.assertEqual(fresh["flags"], ["gbif_missing", "col_missing"])

    def test_no_refresh_does_not_rewrite_timestamp(self):
        with patch.object(sys, "argv", ["authority", "--write", "--refresh", "--preserve-cache"]), \
                patch.object(authority, "collect_taxa", return_value=self.taxa), \
                patch.object(authority, "load_existing", return_value=self.prior), \
                patch.object(authority, "fetch_json", return_value=None), \
                patch.object(authority, "write_outputs") as write:
            self.assertEqual(authority.main(), 0)
            write.assert_not_called()

    def test_no_persistence_if_dataset_metadata_unavailable(self):
        with patch.object(authority, "fetch_json", return_value=None), \
                patch.object(authority.shard_io, "save") as save, \
                patch.object(authority, "write_csv") as csv:
            with self.assertRaises(RuntimeError):
                authority.write_outputs(self.taxa, self.prior, self.args)
            save.assert_not_called()
            csv.assert_not_called()


class Generation(unittest.TestCase):
    def test_push_uses_one_validated_revision(self):
        workflow = yaml.load((WORKFLOWS / "validate.yml").read_text("utf-8"), Loader=yaml.BaseLoader)
        self.assertNotIn("push", workflow["on"])
        call = workflow["on"]["workflow_call"]
        self.assertEqual(call["inputs"]["regeneration"]["default"], "full")
        self.assertIn("validated_sha", call["outputs"])
        steps = workflow["jobs"]["validate"]["steps"]
        jobs = [s for s in steps if "bash _tools/regen_all.sh" in s.get("run", "")]
        self.assertEqual(len(jobs), 2)
        self.assertIn("github.event_name == 'push'", jobs[0]["if"])
        self.assertIn("github.event_name != 'push'", jobs[1]["if"])
        self.assertEqual(steps[-1]["id"], "revision")

    @unittest.skipIf(os.name == "nt", "The generation shell runs on Ubuntu")
    def test_generation_paths_and_error_propagation(self):
        # Stub all Python work. Tests must not regenerate the repository.
        def run(*args, fail=""):
            script = """
                unset GITHUB_STEP_SUMMARY
                python() { echo "$1"; if [[ "$1" == "$FAIL" ]]; then return 9; fi; }
                source _tools/regen_all.sh "$@"
            """
            return subprocess.run(["bash", "-c", script, "_tools/regen_all.sh", *args],
                                  cwd=ROOT, env={**os.environ, "FAIL": fail},
                                  capture_output=True, text=True)

        assets = run("--assets-only")
        self.assertEqual(assets.returncode, 0, assets.stderr)
        self.assertEqual(assets.stdout.splitlines(), ["_tools/stamp_assets.py", "_tools/check_lang_pages.py"])
        full = run()
        self.assertEqual(full.returncode, 0, full.stderr)
        for script in ["build_species_body.py", "build_api.py", "stamp_assets.py", "check_lang_pages.py"]:
            self.assertEqual(full.stdout.count(script), 1)
        self.assertNotIn("build_authority_links.py", full.stdout)
        self.assertEqual(run("--assets-only", fail="_tools/stamp_assets.py").returncode, 9)
        self.assertEqual(run(fail="_tools/build_list_index.py").returncode, 9)


if __name__ == "__main__":
    unittest.main()
