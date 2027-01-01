"""Run with python -m unittest discover -s _tools -p 'test_build*.py'."""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import yaml
from langs import SLICES
import pages_plan as planner

ROOT = Path(__file__).resolve().parents[1]
SP = "_species/g-a.md"
OLD = "---\nlatin: G a\ngenus_id: g\nfamily_id: f\nsubfamily_id: s\ndistribution_zh: A\n---\n"
NEW = OLD.replace(": A", ": B")
HOME = "---\nlayout: default\ntitle: H\npermalink: /\n---\n"


def simulate(changes, old=None, new=None):
    translated = {"en/species/g-a.md", "es/species/g-a.md"}
    a = {**dict.fromkeys(translated, OLD), SP: OLD, "index.md": HOME, **(old or {})}
    b = {**dict.fromkeys(translated, NEW), SP: NEW, "index.md": HOME + "New", **(new or {})}
    return planner.plan(changes, SLICES, lambda p: a.get(p, "{}"), lambda p: b.get(p, "{}"))


class IncrementalPlan(unittest.TestCase):
    def test_docs_assets_and_early_classification(self):
        self.assertEqual(planner.classify_early({"_meta/PIPELINE.md": "M"}), ("skip", False))
        self.assertEqual(planner.classify_early({"assets/site.js": "M"}), ("assets", True))
        self.assertEqual(planner.classify_early({"assets/site.js": "M", "_data/build.json": "M"}),
                         ("assets", True))
        self.assertEqual(planner.classify_early({"index.md": "M"}, lambda _: True), ("skip", True))
        for path in ("index.md", "_data/translations_es/genus/g.json", "README.md", "_config.yml"):
            self.assertEqual(planner.classify_early({path: "M"}), ("full", True))
        result = simulate({"assets/site.js": "M", "_data/build.json": "M"})
        self.assertEqual(set(result), set(SLICES))
        self.assertTrue(all(s["assets"] and s["mode"] == "reuse" for s in result.values()))

    def test_localized_home_and_translation(self):
        result = simulate({"index.md": "M", "_data/translations_ja/fauna_species/g/g-a.json": "M"})
        self.assertEqual(result["zh"]["pages"], {"index.md": "index.html"})
        self.assertEqual(result["ja"]["mode"], "full")
        self.assertEqual(sum(s["mode"] == "reuse" for s in result.values()), len(SLICES) - 2)
        result = simulate({"en/species/g-a.md": "M", "_data/translations_en/fauna_species/g/g-a.json": "A"})
        self.assertEqual(result["en"]["mode"], "full")
        self.assertTrue(all(v["mode"] == "reuse" for k, v in result.items() if k != "en"))

    def test_japanese_text_only(self):
        doc = HOME.replace("permalink: /", "permalink: /ja/search/")
        paths = {"ja/search.md": "M"}
        result = simulate(paths, {"ja/search.md": doc}, {"ja/search.md": doc + "全サイト検索"})
        self.assertEqual(result["ja"]["pages"], {"ja/search.md": "ja/search/index.html"})
        self.assertEqual(sum(i["mode"] == "reuse" for i in result.values()), 9)
        with self.assertRaises(ValueError):
            simulate(paths, {"ja/search.md": doc}, {"ja/search.md": HOME})

    def test_distribution_refreshes_all_related_outputs(self):
        changes = dict.fromkeys([SP, "en/species/g-a.md", "es/species/g-a.md",
                                 "dataset/README.md", "dataset/datapackage.json", "dataset/CHECKSUMS.sha256",
                                 "api/v1/species/g-a.json", "downloads/checklist.zip", "data/id-species/g.json",
                                 "_data/distribution_es.json"], "M")
        result = simulate(changes, new={"_data/distribution_es.json": '{"g-a":"B"}'})
        for lang in SLICES:
            item = result[lang]
            self.assertEqual(item["mode"], "partial")
            prefix = "" if lang == "zh" else lang + "/"
            for path in ("species/g-a", "family/f", "subfamily/s", "genus/g", "download"):
                self.assertIn(prefix + path + "/index.html", item["pages"].values())
            self.assertIn("downloads/checklist.zip", item["static"])
            self.assertEqual("api/v1/species/g-a.json" in item["static"], lang == "zh")
        self.assertIn("dataset/README.md", result["zh"]["pages"])
        with self.assertRaises(ValueError):
            simulate(changes, new={"_data/distribution_es.json": '{"other":"B"}'})

    def test_morphology_addition_refreshes_coverage(self):
        result = simulate({"_data/fauna_species/g/g-a.json": "A", ".sources/records/S1234.md": "A",
                           "_data/morphology_coverage.json": "M", "data/morphology-coverage.json": "M"})
        self.assertIn("index.md", result["zh"]["pages"])
        self.assertIn("ja/index.md", result["ja"]["pages"])
        self.assertIn("es/species/g-a.md", result["es"]["pages"])

    def test_fail_closed_on_identity_route_or_shared_changes(self):
        for changes, new in [
            ({SP: "M"}, {SP: OLD.replace("genus_id: g", "genus_id: b")}),
            ({SP: "A"}, {}), ({SP: "D"}, {}), ({"assets/a.js": "D"}, {}),
            ({"index.md": "M"}, {"index.md": HOME.replace("permalink: /", "permalink: /new/")}),
            ({"_data/i18n.yml": "M"}, {}), ({"_layouts/species.html": "M"}, {}),
            ({"_data/taxonomy.json": "M"}, {}), ({"_data/build.json": "M"}, {}),
            ({"_data/translations_xx/a.json": "M"}, {}), ({"sitemap.txt": "M"}, {}),
        ]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                simulate(changes, new=new)

    def test_workflow_publish_gates(self):
        doc = yaml.load((ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        jobs = doc["jobs"]
        self.assertTrue({"push", "schedule", "workflow_dispatch"} <= doc["on"].keys())
        self.assertIn("validate.yml", jobs["validate"]["uses"])
        self.assertIn("needs.prepare.outputs.langs", jobs["build-lang"]["strategy"]["matrix"]["lang"])
        self.assertIn("build-lang", jobs["merge-and-upload"]["needs"])
        self.assertIn("merge-and-upload", jobs["deploy"]["needs"])
        self.assertFalse(any("--refresh" in s.get("run", "") for s in jobs["prepare"]["steps"]))

    def test_ci_overlay_keeps_incremental_for_deployment_only_files(self):
        from contextlib import chdir
        tmp = ROOT / "_tmp"
        tmp.mkdir(exist_ok=True)
        # Keep the process environment intact. Clearing it on Windows drops
        # empty Git configuration values needed by later subprocesses.
        env = dict(os.environ, GITHUB_EVENT_NAME="push", GITHUB_REF="refs/heads/main",
                   GITHUB_STEP_SUMMARY="", GITHUB_OUTPUT="_tmp/outputs", FULL_INPUTS="false")
        with tempfile.TemporaryDirectory(dir=tmp) as d, chdir(d), patch.object(os, "environ", env):
            planner.git("init", "--quiet")
            def snapshot():
                planner.git("add", "assets", *sorted(planner.DYNAMIC))
                planner.git("-c", "user.email=test@example.invalid", "-c", "user.name=Fixture",
                            "-c", "commit.gpgsign=false", "commit", "-m", "fixture")
                return planner.git("rev-parse", "HEAD").decode().strip()

            Path("assets").mkdir()
            asset = Path("assets/site.js")
            asset.write_bytes(b"old")
            for name in planner.DYNAMIC:
                Path(name).write_bytes(b"offline")
            os.environ["BASE_SHA"] = snapshot()
            asset.write_bytes(b"new")
            current = snapshot()
            for name in planner.DYNAMIC:
                Path(name).write_bytes(b"enriched")
            planner.prepare()
            meta = json.loads((planner.PREP / "plan.json").read_text())
            self.assertEqual(meta["sha"], current)
            self.assertEqual(set(meta["slices"]), set(SLICES))
            self.assertTrue(all(s["mode"] == "reuse" for s in meta["slices"].values()))
            self.assertIn("index=true", Path("_tmp/outputs").read_text())
            for name in planner.DYNAMIC:
                Path(name).write_bytes(b"offline")
            planner.apply_overlay()
            self.assertTrue(all(Path(name).read_bytes() == b"enriched" for name in planner.DYNAMIC))
            Path("surprise.md").write_bytes(b"new")
            planner.prepare()
            meta = json.loads((planner.PREP / "plan.json").read_text())
            self.assertTrue(all(s["mode"] == "full" for s in meta["slices"].values()))
            self.assertIn("cacheable=false", Path("_tmp/outputs").read_text())

    def test_last_successful_revision_is_used_across_failed_pushes(self):
        tmp = ROOT / "_tmp"
        tmp.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=tmp) as d:
            prior = Path.cwd()
            try:
                os.chdir(d)
                def commit(name):
                    path = Path(name)
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text("new", encoding="utf-8")
                    planner.git("add", name)
                    planner.git("-c", "user.email=test@example.invalid", "-c", "user.name=Fixture",
                                "-c", "commit.gpgsign=false", "commit", "-m", "fixture")
                    return planner.git("rev-parse", "HEAD").decode().strip()
                planner.git("init", "--quiet")
                base = commit("_meta/a.md")
                commit("assets/site.js")
                commit("_meta/b.md")
                self.assertEqual(planner.changes_since(base), {"assets/site.js": "A", "_meta/b.md": "A"})
                planner.PREP.mkdir(parents=True)
                planner.MARKER.write_text(json.dumps({"sha": base, "batch": "1-2"}))
                env = dict(os.environ, GITHUB_EVENT_NAME="push", GITHUB_RUN_ID="2",
                           GITHUB_RUN_ATTEMPT="1", GITHUB_OUTPUT="fixture.out")
                with patch.object(os, "environ", env):
                    planner.preflight()
                    self.assertIn("regeneration=full", Path("fixture.out").read_text())
                    self.assertIn("publish=true", Path("fixture.out").read_text())
                with self.assertRaises((ValueError, subprocess.CalledProcessError)):
                    planner.changes_since("0" * 40)
            finally:
                os.chdir(prior)


if __name__ == "__main__":
    unittest.main()
