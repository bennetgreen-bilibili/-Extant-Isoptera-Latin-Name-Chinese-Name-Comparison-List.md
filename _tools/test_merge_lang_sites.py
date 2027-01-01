"""站点地图合并回归测试。只在项目 _tmp 下创建临时夹具。"""

import io
import json
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

if __package__:
    from . import merge_lang_sites as merge
else:
    import merge_lang_sites as merge


HOME = "https://example.org/"
NS = merge.NS


def write_slice(site, *urls):
    root = ET.Element(NS + "urlset")
    for url in urls:
        entry = ET.SubElement(root, NS + "url")
        ET.SubElement(entry, NS + "loc").text = url
        ET.SubElement(entry, NS + "lastmod").text = "2026-12-11T00:00:00+00:00"
    ET.ElementTree(root).write(site / "sitemap.xml", encoding="utf-8", xml_declaration=True)


class MergeSitemapTests(unittest.TestCase):
    def setUp(self):
        tmp = merge.REPO / "_tmp"
        tmp.mkdir(exist_ok=True)
        folder = tempfile.TemporaryDirectory(dir=tmp, prefix="sitemap-merge-")
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.ref = self.root / "sitemap.txt"
        self.ref.write_text(HOME + "\n", encoding="utf-8")
        self.site = self.root / "site-zh"
        self.site.mkdir()
        write_slice(self.site, HOME)

    def merge(self, dates=None):
        return merge._merge_sitemaps(
            [("zh", self.site)], self.root, dates, sitemap_txt=self.ref,
        )

    def test_cli_merges_all_slices_and_deduplicates_shared_urls(self):
        sites = []
        shared = HOME + "posts/shared/"
        urls = [shared]
        for lang in merge.SLICES:
            site = self.root / f"site-{lang}"
            sites.append(site.name)
            prefix = "" if lang == merge.ROOT_LANG else f"{lang}/"
            page = site / prefix / "index.html"
            page.parent.mkdir(exist_ok=True, parents=True)
            page.write_text(lang, encoding="utf-8")
            urls.append(HOME + prefix)
            write_slice(site, shared, HOME + prefix)
        self.ref.write_text("\n".join(urls), encoding="utf-8")
        dates = {HOME: "2026-12-24"}
        (self.root / "dates.json").write_text(json.dumps(dates), encoding="utf-8")
        argv = ["merge", "--sites", *sites, "--dest", "merged", "--lastmod-json",
                "dates.json", "--min-lang-pages", "1", "--min-pages", str(len(sites))]
        with patch.object(merge, "REPO", self.root), patch.object(sys, "argv", argv):
            with redirect_stdout(io.StringIO()):
                self.assertEqual(merge.main(), 0)
        root = ET.parse(self.root / "merged" / "sitemap.xml").getroot()
        self.assertEqual(root.tag, NS + "urlset")
        self.assertEqual([e.findtext(NS + "loc") for e in root], sorted(urls))
        self.assertEqual([e.text for e in root.iter(NS + "lastmod")], list(dates.values()))
        self.assertEqual(root[0].findtext(NS + "lastmod"), dates[HOME])

    def test_no_dates_omits_automatic_lastmod(self):
        self.merge()
        xml = ET.parse(self.root / "sitemap.xml")
        self.assertIsNone(xml.find(".//" + NS + "lastmod"))

    def test_invalid_date_rejected(self):
        with self.assertRaisesRegex(ValueError, "lastmod"):
            self.merge({HOME: "2026-02-29"})

    def test_wrong_url_with_same_total_rejected(self):
        write_slice(self.site, HOME + "wrong/")
        with self.assertRaisesRegex(ValueError, "缺少 1 条.*多出 1 条.*wrong"):
            self.merge()

    def test_single_omission_rejected(self):
        self.ref.write_text(HOME + "\n" + HOME + "fr/", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "缺少 1 条.*fr/"):
            self.merge()

    def test_missing_xml_rejected_even_if_other_slice_covers_expected_urls(self):
        with self.assertRaisesRegex(ValueError, "fr 切片缺少"):
            merge._merge_sitemaps([("zh", self.site), ("fr", self.root)],
                                  self.root, sitemap_txt=self.ref)

    def test_invalid_slice_rejected(self):
        for body in ("<url>", "", "<url/>", "<url><loc>/relative/</loc></url>",
                     "<url><loc>https://a/</loc><loc>https://b/</loc></url>"):
            with self.subTest(body=body):
                xml = f'<urlset xmlns="{merge.SITEMAP_NS}">{body}</urlset>'
                (self.site / "sitemap.xml").write_text(xml, encoding="utf-8")
                with self.assertRaises(ValueError):
                    self.merge()

    def test_duplicates_rejected_within_each_source(self):
        write_slice(self.site, HOME, HOME)
        with self.assertRaisesRegex(ValueError, "sitemap.xml 网址重复"):
            self.merge()
        write_slice(self.site, HOME)
        self.ref.write_text(HOME + "\n" + HOME, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "sitemap.txt 网址重复"):
            self.merge()


if __name__ == "__main__":
    unittest.main()
