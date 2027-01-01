"""Small extracted-slice fixtures for the CSS and JavaScript fast path."""
import tempfile
import unittest
from pathlib import Path

import yaml

if __package__:
    from .patch_slice_assets import ROOT, fingerprint, patch_assets
else:
    from patch_slice_assets import ROOT, fingerprint, patch_assets


class AssetSliceTest(unittest.TestCase):
    def setUp(self):
        tmp = ROOT / "_tmp"
        tmp.mkdir(exist_ok=True)
        folder = tempfile.TemporaryDirectory(dir=tmp, prefix="slice-assets-")
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.site = root / "site"
        self.src = root / "src"
        self.dst = self.site / "assets"
        self.src.mkdir()
        self.dst.mkdir(parents=True)
        self.old, self.new = {}, {}
        self.base = yaml.safe_load((ROOT / "_config.yml").read_text(encoding="utf-8"))["base_url"]
        self.page = self.site / "index.html"
        self.add_asset("site.js")

    def add_asset(self, name, old=b"old", new=b"new"):
        (self.dst / name).write_bytes(old)
        (self.src / name).write_bytes(new)
        self.old[name] = fingerprint(self.dst / name)
        self.new[name] = fingerprint(self.src / name)

    def patch(self):
        return patch_assets(self.site, self.old, self.new, self.src, root=True)

    def test_only_template_urls_change(self):
        self.add_asset("custom.css")
        self.add_asset("ai-byok.js")
        self.add_asset("gallery.js", new=b"old")
        old = self.old["site.js"]
        sample = f'<script src="/assets/site.js?v={old}"></script>'
        same = (
            f'白蚁 /assets/site.js?v={old}\r\n'
            f'<a href="/assets/site.js?v={old}">download</a>'
            f'<script src="https://other.example/assets/site.js?v={old}"></script>'
            f'<script src="/assets/gallery.js?v={old}"></script>'
            f'<!--{sample}--><textarea>{sample}</textarea>'
            f'<script>var x = \'<link href="/assets/custom.css?v={old}">\';</script>'
        )

        def content(stamps):
            return (same + '\r\n'
                    f"<link rel='stylesheet' href='{self.base}/assets/custom.css?v={stamps['custom.css']}'>"
                    f'<script data-src="/assets/ai-byok.js?v={stamps["ai-byok.js"]}"></script>'
                    f'<script src="{self.base}/assets/site.js?v={stamps["site.js"]}" defer></script>'
                    '\r\n').encode()

        self.page.write_bytes(content(self.old))
        unaffected = self.site / "unchanged.html"
        unaffected.write_bytes(same.encode())
        self.assertEqual(self.patch(), 1)
        self.assertEqual(self.page.read_bytes(), content(self.new))
        self.assertEqual(unaffected.read_bytes(), same.encode())
        for name in self.new:
            self.assertEqual((self.dst / name).read_bytes(), (self.src / name).read_bytes())

    def test_secondary_slice_changes_links_only(self):
        site = self.site.parent / "site-ar"
        page = site / "ar/species/example/index.html"
        page.parent.mkdir(parents=True)
        style = site / "assets/css/style.css"
        style.parent.mkdir(parents=True)
        style.write_bytes(b"theme")
        template = '<script src="/assets/site.js?v={}"></script>'
        page.write_bytes(template.format(self.old["site.js"]).encode())
        self.assertEqual(patch_assets(site, self.old, self.new, self.src, root=False), 1)
        self.assertEqual(page.read_bytes(), template.format(self.new["site.js"]).encode())
        self.assertFalse((site / "assets/site.js").exists())
        self.assertEqual(style.read_bytes(), b"theme")

    def test_invalid_cached_tags_rebuild(self):
        for suffix in ("", "?v=stale", f'?v={self.old["site.js"]}" integrity="sha256-xxx'):
            with self.subTest(suffix=suffix):
                self.page.write_bytes(f'<script src="/assets/site.js{suffix}"></script>'.encode())
                with self.assertRaises(ValueError):
                    self.patch()

    def test_bad_fingerprints_or_unexpected_inputs_rebuild(self):
        self.page.write_bytes(b"<html></html>")
        for path in (self.src / "site.js", self.dst / "site.js"):
            original = path.read_bytes()
            path.write_bytes(b"not as recorded")
            with self.assertRaises(ValueError):
                self.patch()
            path.write_bytes(original)
        for name in ("extra.js", "../site.js"):
            with self.assertRaises(ValueError):
                patch_assets(self.site, self.old, {**self.new, name: "f" * 10}, self.src, root=True)
        self.add_asset("name-issues.js")
        with self.assertRaises(ValueError):
            self.patch()

    def test_normalized_stamp_still_copies_source_bytes(self):
        self.add_asset("site.js", old=b"x\r\n", new=b"x\n")
        self.assertEqual(self.patch(), 0)
        self.assertEqual((self.dst / "site.js").read_bytes(), b"x\n")


if __name__ == "__main__":
    unittest.main()
