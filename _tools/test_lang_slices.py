"""Language inputs and incremental slices, using only temporary fixture files."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

if __package__:
    from . import make_lang_sources as slices
else:
    import make_lang_sources as slices


class SliceTests(unittest.TestCase):
    def setUp(self):
        tmp = slices.REPO / "_tmp"
        tmp.mkdir(exist_ok=True)
        fixture = tempfile.TemporaryDirectory(dir=tmp, prefix="lang-inputs-")
        self.addCleanup(fixture.cleanup)
        self.root = Path(fixture.name)
        self.out = self.root / "_langsrc"
        paths = patch.multiple(slices, REPO=self.root, OUT=self.out)
        paths.start()
        self.addCleanup(paths.stop)
        self.write("_config.yml", 'exclude:\n  - "private.md"\n')
        for name in [
            "_layouts/default.html", "_includes/map.html", "index.md", "private.md",
            "_species/a.md", "_species/b.md", "family/f.md", "assets/site.js",
            "_posts/2026-01-01-post.md", "downloads/v1.zip", "robots.txt",
            "_data/fauna_species/g/a.json", "_data/i18n.yml", "_data/translations_extra/meta.json",
        ]:
            self.write(name)
        for lang in slices.NON_ROOT_LANGS:
            for name in [
                f"{lang}/index.md", f"{lang}/species/a.md", f"_data/distribution_{lang}.json",
                f"_data/place_names_{lang}.yml", f"_data/translations_{lang}/fauna_species/g/a.json",
            ]:
                self.write(name)

    def write(self, name, content=None):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content or name, encoding="utf-8")

    def assert_inputs(self, lang, full=False):
        base = self.out / lang
        for name in [
            "_layouts/default.html", "_includes/map.html", "_posts/2026-01-01-post.md",
            "downloads/v1.zip", "robots.txt", "_data/fauna_species/g/a.json",
            "_data/i18n.yml", "_data/translations_extra/meta.json",
        ]:
            self.assertEqual((base / name).read_text(encoding="utf-8"), name)
        self.assertEqual((base / "assets/site.js").exists(), full or lang == slices.ROOT_LANG)
        for other in slices.NON_ROOT_LANGS:
            for name in [
                f"_data/translations_{other}/fauna_species/g/a.json",
                f"_data/distribution_{other}.json", f"_data/place_names_{other}.yml",
            ]:
                self.assertEqual((base / name).exists(), full or lang == other, (lang, name))

    def test_all_configured_languages(self):
        with redirect_stdout(StringIO()):
            self.assertEqual(slices.build(), 0)
            self.assertEqual(slices.check(min_zh=2, min_lang=2), 0)
        for lang in slices.SLICES:
            self.assert_inputs(lang)
            self.assertFalse((self.out / lang / "private.md").exists())

    def test_full_inputs_and_copy_fallback(self):
        with patch.object(slices.os, "link", side_effect=OSError), redirect_stdout(StringIO()):
            self.assertEqual(slices.build("fr", full_inputs=True), 0)
            self.assertEqual(slices.check(target_lang="fr", min_lang=2, full_inputs=True), 0)
        self.assert_inputs("fr", full=True)

    def test_check_rejects_missing_required_inputs(self):
        with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
            slices.build("ja")
            self.assertEqual(slices.check(target_lang="ja", min_lang=2, full_inputs=True), 1)
            self.write("_sass/extra.scss")
            self.assertEqual(slices.check(target_lang="ja", min_lang=2), 1)

    def test_selected_keeps_paths_and_excludes_unselected(self):
        slices.build_selected("zh", ["_species/a.md", "family/f.md"])
        self.assert_inputs("zh")
        self.assertTrue((self.out / "zh/_species/a.md").is_file())
        self.assertTrue((self.out / "zh/family/f.md").is_file())
        self.assertFalse((self.out / "zh/_species/b.md").exists())
        self.assertFalse((self.out / "zh/index.md").exists())
        (self.out / "en").mkdir()
        slices.build_selected("en", ["en/index.md"])
        self.assert_inputs("en")
        self.assertTrue((self.out / "en/en/index.md").is_file())
        self.assertFalse((self.out / "en/en/species").exists())
        with self.assertRaises(FileExistsError):
            slices.build_selected("en", ["en/species/a.md"])
        self.assertTrue((self.out / "en/en/index.md").is_file())

    def test_selected_rejects_invalid_inputs_before_writing(self):
        self.write("en/_drafts/hidden.md")
        for lang, names in [
            ("en", []), ("unknown", ["index.md"]), ("zh", ["private.md"]),
            ("zh", ["es/index.md"]), ("en", ["es/index.md"]), ("en", ["/en/index.md"]),
            ("en", [r"en\index.md"]), ("en", ["en/../index.md"]), ("en", ["en//index.md"]),
            ("en", ["en/_drafts/hidden.md"]), ("en", ["en/index.md:stream.md"]),
            ("en", ["en/index.md", "en/index.md"]), ("zh", ["_data/i18n.yml"]),
            ("en", ["en/index.md", "en/missing.md"]), ("zh", ["_posts/2026-01-01-post.md"]),
        ]:
            with self.subTest(lang=lang, names=names):
                with self.assertRaises((FileNotFoundError, ValueError)):
                    slices.build_selected(lang, names)
                self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
