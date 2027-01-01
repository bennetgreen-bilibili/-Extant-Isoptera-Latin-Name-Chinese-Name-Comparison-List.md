"""Offline tests of Pages slice packaging, reuse, partial updates and recovery."""
from __future__ import annotations

from contextlib import chdir, contextmanager, redirect_stdout
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch


TOOLS = Path(__file__).resolve().parent
with patch.object(sys, "path", [str(TOOLS), *sys.path]):
    import pages_slice as slices
    from stamp_assets import fingerprint

BASE, CURRENT = "a" * 40, "b" * 40
INDEX_LANGUAGES = {cfg["code"].lower(): {} for cfg in slices.LANGUAGES.values()}


def write_files(folder, files):
    for rel, data in files.items():
        path = folder / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return folder


def site(lang, content):
    prefix = "" if lang == slices.ROOT_LANG else lang + "/"
    files = {prefix + p: content for p in (
        "index.html", "list/index.html", "search/index.html", "species/one/index.html",
        "species/two/index.html", "genus/example/index.html", "family/f/index.html",
        "subfamily/s/index.html", "download/index.html",
    )}
    files.update({"sitemap.xml": b"<urlset/>", "downloads/example.zip": b"archive"})
    if lang == slices.ROOT_LANG:
        files.update({"assets/custom.css": b"css", "assets/site.js": b"js",
                      "dataset/index.html": b"dataset", **{k: b"old" for k in slices.DYNAMIC}})
    return files


def index(label):
    return {"pagefind.js": label, "pagefind-ui.js": label,
            "pagefind-entry.json": json.dumps({"version": "1.5.2", "languages": INDEX_LANGUAGES}).encode(),
            "index/word.pf_index": label, "fragment/page.pf_fragment": label}


class SliceBuildTests(unittest.TestCase):
    @contextmanager
    def workspace(self):
        """Use relative CI paths in a fresh fixture, never the project's build outputs."""
        tmp = TOOLS.parent / "_tmp"
        tmp.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="slice-build-", dir=tmp) as root, chdir(root), \
                patch.dict(os.environ, GITHUB_STEP_SUMMARY="", REUSE_INDEX="true"), \
                redirect_stdout(io.StringIO()):
            self.rendered = []
            self.delta = {}
            self.search_runs = 0
            write_files(Path("."), {"_species/one.md": b"one", "_species/two.md": b"two",
                                    "genus/example.md": b"example", "family/f.md": b"f", "subfamily/s.md": b"s",
                                    "assets/site.js": b"js", "assets/custom.css": b"css",
                                    "_tmp/prep/deleted.json": b"[]", "_site/index.html": b"home"})
            self.stamps = {n: fingerprint(Path("assets") / n) for n in ("site.js", "custom.css")}
            with tarfile.open("_tmp/prep/overlay.tar", "w") as tar:
                for rel, data in {"_data/build.json": json.dumps({"assets": self.stamps}).encode(),
                                  **{k: b"fresh" for k in slices.DYNAMIC}}.items():
                    info = tarfile.TarInfo(rel)
                    info.size = len(data)
                    tar.addfile(info, io.BytesIO(data))

            run = subprocess.run

            def local_only(cmd, **kwargs):
                if cmd[0] == "tar":
                    return run(cmd, **kwargs)
                if cmd[:3] == [sys.executable, "-m", "pagefind"]:
                    self.search_runs += 1
                    write_files(Path("_site/pagefind"), index(b"fresh"))
                elif cmd[:3] != [sys.executable, "-m", "pip"]:
                    self.fail(f"unexpected external command: {cmd}")
                return subprocess.CompletedProcess(cmd, 0)

            def render(lang, pages):
                self.rendered.append((lang, pages))
                if pages:
                    return write_files(Path("delta"), self.delta)
                files = site(lang, b"rebuilt")
                if lang == slices.ROOT_LANG:
                    files.update({k: Path(k).read_bytes() for k in slices.DYNAMIC})
                return write_files(Path("full"), files)

            with patch.object(subprocess, "run", side_effect=local_only), \
                    patch.object(slices, "render", side_effect=render):
                yield

    def assert_bundle(self, folder, language, expected):
        # Check the package as received by the merge job, including all untouched files.
        dest = Path("received")
        stamps = slices.unpack(folder, dest, language, CURRENT)
        if language != "pagefind":
            self.assertEqual(stamps, self.stamps)
        with tarfile.open(folder / "files.tar") as tar:
            files = {m.name.removeprefix("./") for m in tar if m.isfile()}
        self.assertEqual(files, set(expected))
        self.assertEqual({p: (dest / p).read_bytes() for p in expected}, expected)

    def build(self, lang, *, pages=None, static=(), assets=False):
        item = {"mode": "partial" if pages else "reuse", "pages": pages or {},
                "static": list(static), "assets": assets}
        slices.build(lang, {"base": BASE, "sha": CURRENT, "slices": {lang: item}})

    def test_partial_replaces_only_requested_outputs(self):
        with self.workspace():
            saved = site("ar", "باقٍ".encode())
            slices.pack(write_files(Path("saved"), saved), slices.BUNDLE, "ar", BASE, self.stamps)
            pages = {"ar/species/one.md": "ar/species/one/index.html",
                     "ar/genus/example.md": "ar/genus/example/index.html",
                     "ar/download.md": "ar/download/index.html"}
            updates = {name: name.encode() for name in pages.values()}
            static = {"downloads/example.zip": b"new archive"}
            write_files(Path("."), static)
            self.delta = {**updates, "sitemap.xml": b"partial", "ar/index.html": b"not requested"}
            self.build("ar", pages=pages, static=static)
            self.assertEqual(self.rendered, [("ar", pages)])
            self.assert_bundle(slices.BUNDLE, "ar", {**saved, **updates, **static})

    def test_root_refreshes_dated_sitemap_and_enriched_index_without_render(self):
        with self.workspace():
            saved = site("zh", b"same")
            slices.pack(write_files(Path("saved"), saved), slices.BUNDLE, "zh", BASE, self.stamps)
            self.build("zh")
            self.assertEqual(self.rendered, [])
            self.assert_bundle(slices.BUNDLE, "zh", {**saved, **{k: b"fresh" for k in slices.DYNAMIC}})

    def test_asset_only_preserves_full_archive_and_updates_references(self):
        with self.workspace():
            files = site("zh", b"unused")
            files["assets/site.js"] = b"old script"
            files["assets/custom.css"] = b"old styles"
            saved = write_files(Path("saved"), files)
            old = {name: fingerprint(saved / "assets" / name) for name in self.stamps}

            def pages(stamps):
                tags = (f'<link rel="stylesheet" href="/assets/custom.css?v={stamps["custom.css"]}">'
                        f'<script src="/assets/site.js?v={stamps["site.js"]}"></script>')
                return {p: (p + tags).encode()
                        for p in files if p.endswith(".html")}

            write_files(saved, pages(old))
            slices.pack(saved, slices.BUNDLE, "zh", BASE, old)
            self.build("zh", assets=True)
            self.assertEqual(self.rendered, [])
            self.assert_bundle(slices.BUNDLE, "zh", {
                **files, **pages(self.stamps), "assets/site.js": b"js", "assets/custom.css": b"css",
                **{k: b"fresh" for k in slices.DYNAMIC},
            })

    def test_dataset_readme_follows_renderer_route_or_falls_back(self):
        for target in ("dataset/index.html", "dataset/README.html"):
            with self.subTest(target=target), self.workspace():
                saved = site("zh", b"same")
                slices.pack(write_files(Path("saved"), saved), slices.BUNDLE, "zh", BASE, self.stamps)
                self.delta = {target: b"new dataset page"}
                pages = {"dataset/README.md": "dataset/README.md"}
                self.build("zh", pages=pages)
                if target in saved:
                    self.assertEqual(self.rendered, [("zh", pages)])
                    expected = {**saved, **self.delta}
                else:
                    self.assertEqual(self.rendered, [("zh", pages), ("zh", {})])
                    expected = site("zh", b"rebuilt")
                self.assert_bundle(slices.BUNDLE, "zh", {**expected, **{k: b"fresh" for k in slices.DYNAMIC}})

    def test_bad_language_cache_rebuilds_entire_slice(self):
        for problem in ("missing", "corrupt", "language", "revision", "truncated", "rank", "empty", "stamps"):
            with self.subTest(problem=problem), self.workspace():
                saved = site("fr", b"stale")
                if problem == "truncated":
                    del saved["fr/species/two/index.html"]
                if problem == "rank":
                    del saved["fr/subfamily/s/index.html"]
                if problem == "empty":
                    saved["fr/list/index.html"] = b""
                if problem != "missing":
                    slices.pack(write_files(Path("saved"), saved), slices.BUNDLE,
                                "de" if problem == "language" else "fr",
                                CURRENT if problem == "revision" else BASE,
                                {} if problem == "stamps" else self.stamps)
                if problem == "corrupt":
                    with (slices.BUNDLE / "files.tar").open("ab") as archive:
                        archive.write(b"unexpected data")
                self.build("fr")
                self.assertEqual(self.rendered, [("fr", {})])
                self.assert_bundle(slices.BUNDLE, "fr", site("fr", b"rebuilt"))

    def test_archive_link_rejected_even_when_checksum_matches(self):
        with self.workspace():
            bundle = slices.BUNDLE
            slices.pack(write_files(Path("saved"), site("ja", b"stale")), bundle, "ja", BASE, self.stamps)
            archive = bundle / "files.tar"
            with tarfile.open(archive, "a") as tar:
                link = tarfile.TarInfo("ja/link.html")
                link.type, link.linkname = tarfile.SYMTYPE, "index.html"
                tar.addfile(link)
            info = json.loads((bundle / "info.json").read_text(encoding="utf-8"))
            info["checksum"] = hashlib.sha256(archive.read_bytes()).hexdigest()
            (bundle / "info.json").write_text(json.dumps(info), encoding="utf-8")
            self.build("ja")
            self.assertEqual(self.rendered, [("ja", {})])
            self.assert_bundle(bundle, "ja", site("ja", b"rebuilt"))

    def test_incomplete_delta_never_reaches_the_merge_job(self):
        with self.workspace():
            saved = site("es", b"stale")
            slices.pack(write_files(Path("saved"), saved), slices.BUNDLE, "es", BASE, self.stamps)
            pages = {"es/index.md": "es/index.html", "es/species/one.md": "es/species/one/index.html"}
            self.delta = {"es/index.html": b"partial"}
            self.build("es", pages=pages)
            self.assertEqual(self.rendered, [("es", pages), ("es", {})])
            self.assert_bundle(slices.BUNDLE, "es", site("es", b"rebuilt"))

    def test_search_reuse_and_fallback(self):
        missing_ar = dict(INDEX_LANGUAGES)
        del missing_ar["ar"]
        bad_entries = {
            "empty": b"", "malformed": b'{"version":', "not-object": b"[]",
            "no-version": json.dumps({"languages": INDEX_LANGUAGES}).encode(),
            "no-languages": b'{"version":"1.5.2"}',
            "missing-language": json.dumps({"version": "1.5.2", "languages": missing_ar}).encode(),
        }
        for case in ("valid", "disabled", "missing", "corrupt", "incomplete", "revision", *bad_entries):
            with self.subTest(case=case), self.workspace():
                cached = index(b"cached")
                if case in bad_entries:
                    cached["pagefind-entry.json"] = bad_entries[case]
                if case == "incomplete":
                    del cached["pagefind-ui.js"]
                if case != "missing":
                    slices.pack(write_files(Path("saved"), cached), slices.INDEX, "pagefind",
                                CURRENT if case == "revision" else BASE)
                if case == "corrupt":
                    (slices.INDEX / "files.tar").write_bytes(b"bad")
                if case == "disabled":
                    os.environ["REUSE_INDEX"] = "false"
                slices.search_index({"base": BASE, "sha": CURRENT})
                self.assertEqual(self.search_runs, 0 if case == "valid" else 1)
                expected = index(b"cached" if case == "valid" else b"fresh")
                self.assert_bundle(slices.INDEX, "pagefind", expected)
                for name, data in expected.items():
                    self.assertEqual((Path("_site/pagefind") / name).read_bytes(), data)


if __name__ == "__main__":
    unittest.main()
