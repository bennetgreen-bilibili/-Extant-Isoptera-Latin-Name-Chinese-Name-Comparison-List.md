"""Run with python _tools/test_sitemap_generators.py. No changes to tracked maps."""

from __future__ import annotations

import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".github" / "workflows"))
import build_sitemap_core as core
import build_sitemap_shards as shards
import build_sitemap_txt as txt


class SitemapGenerators(unittest.TestCase):
    def setUp(self):
        temp = ROOT / "_tmp"
        temp.mkdir(exist_ok=True)
        work = TemporaryDirectory(dir=temp)
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        stub = patch.multiple(txt, ROOT=self.root, CONFIG=self.root / "_config.yml",
                              DEFAULT_OUT=self.root / "sitemap.txt")
        stub.start()
        self.addCleanup(stub.stop)
        self.config = {
            "url": "https://example.org", "baseurl": "/site",
            "langs": [{"prefix": p, "taxon_translated": p != "/vi"} for p in ("", "/de", "/vi")],
            "exclude": ["未发布内容/", "de/draft.md", "archive/*.md"],
            "defaults": [{"scope": {"path": ""}, "values": {"last_modified_at": "2020-01-01"}}],
        }
        self.base = txt.site_base(self.config)
        txt.CONFIG.write_text(yaml.safe_dump(self.config), encoding="utf-8")

    def page(self, rel, metadata):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"---\n{metadata}\n---\n", encoding="utf-8")
        return path

    def test_discovery_prunes_excluded_sources_and_respects_front_matter(self):
        home = self.page("index.md", "title: Example")
        species = self.page("_species/a.md", "permalink: /species/a/")
        post = self.page("_posts/2026-01-02-news.md", "title: News")
        for rel in ("未发布内容/zh/faq.md", "de/draft.md", "archive/old.md", ".hidden/index.md",
                    "_private/index.md", "vi/family/a.md", "vi/species/a.md"):
            self.page(rel, "this is not: [valid YAML")
        self.page("_species/b.md", "sitemap: false")
        self.page("_posts/2026-01-03-test.md", "published: false")
        self.page("search.md", "noindex: true")
        self.page("pending.md", "translation_pending: true")
        self.assertEqual(txt.source_urls(), {
            self.base + "/": home,
            self.base + "/species/a/": species,
            self.base + "/blog/2026/01/02/news/": post,
        })

    def test_core_includes_all_hubs_and_only_supplied_dates(self):
        hubs = [self.base + lang["prefix"] + suffix
                for lang in self.config["langs"] for suffix in ("/", "/list/")]
        taxa = [self.base + prefix + "/" + kind + "/a/"
                for prefix in ("", "/de") for kind in txt.TAXONOMY_DIRS]
        other = [self.base + p for p in ("/species/a/", "/family/a/photos/", "/vi/family/a/")]
        txt.DEFAULT_OUT.write_text("\n".join(hubs + taxa + other), encoding="utf-8")
        self.assertEqual(dict(core.build_urls()), dict.fromkeys(hubs + taxa, ""))
        dates = self.root / "dates.json"
        dates.write_text(json.dumps({hubs[-1]: "2024-02-29"}), encoding="utf-8")
        output = self.root / "core.xml"
        with patch.object(sys, "argv", ["core", "--lastmod-json", str(dates), "--out", str(output)]):
            self.assertEqual(core.main(), 0)
        parsed = ET.parse(output)
        dates_by_url = {u.findtext("{*}loc"): u.findtext("{*}lastmod")
                        for u in parsed.findall("{*}url") if u.find("{*}lastmod") is not None}
        self.assertEqual(dates_by_url, {hubs[-1]: "2024-02-29"})
        with self.assertRaises(SystemExit):
            core.build_urls({hubs[0]: "2023-02-29"})
        txt.DEFAULT_OUT.write_text("\n".join(hubs[:-1] + taxa), encoding="utf-8")
        with self.assertRaises(SystemExit):
            core.build_urls()

    def test_shards_follow_translated_languages_and_partition_urls(self):
        urls = [self.base + p for p in ("/species/a/", "/de/species/a/", "/de/genus/a/", "/vi/")]
        buckets = shards.split(urls, self.base)
        self.assertEqual(set(buckets), {"sitemap-species-zh.xml", "sitemap-species-de.xml",
                                        "sitemap-taxonomy.xml", "sitemap-pages.xml"})
        self.assertCountEqual([url for group in buckets.values() for url, _ in group], urls)
        self.assertEqual(buckets["sitemap-taxonomy.xml"][0][0], urls[2])
        self.assertEqual(buckets["sitemap-pages.xml"][0][0], urls[3])
        with self.assertRaises(SystemExit):
            shards.split(urls + [self.base + "/vi/species/a/"], self.base)

    def test_duplicate_permalinks_fail(self):
        for rel in ("index.md", "other.md"):
            self.page(rel, "permalink: /")
        with self.assertRaises(SystemExit):
            txt.source_urls()


if __name__ == "__main__":
    unittest.main()
