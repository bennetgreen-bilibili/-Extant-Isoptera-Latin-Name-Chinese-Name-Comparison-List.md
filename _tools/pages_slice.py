"""Build, validate and transport a single language, or the shared search index."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import time
from contextlib import contextmanager

from langs import LANGUAGES, ROOT_LANG, SLICES
from pages_plan import DYNAMIC, PREP, apply_overlay, safe_path
from patch_slice_assets import patch_assets

TMP = Path("_tmp")
BUNDLE = TMP / "slice"
INDEX = TMP / "index"
PLAN = PREP / "plan.json"


@contextmanager
def stage(label):
    started = time.monotonic()
    print(f"::group::{label}", flush=True)
    try:
        yield
    finally:
        dt = time.monotonic() - started
        print(f"::endgroup::\n{label} ({dt:.1f}s)", flush=True)
        if os.getenv("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as out:
                print(f"- {label} · {dt:.1f} s", file=out)


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def pack(folder, dest, lang, sha, stamps=None):
    dest.mkdir(parents=True, exist_ok=True)
    archive = dest / "files.tar"
    # A single archive avoids per-file artifact uploads for thousands of pages.
    subprocess.run(["tar", "-cf", str(archive), "-C", str(folder), "."], check=True)
    meta = {"sha": sha, "lang": lang, "checksum": digest(archive), "assets": stamps}
    (dest / "info.json").write_text(json.dumps(meta), encoding="utf-8")


def unpack(src, folder, lang, sha):
    meta = json.loads((src / "info.json").read_text(encoding="utf-8"))
    archive = src / "files.tar"
    if (not sha or meta["sha"] != sha or meta["lang"] != lang
            or digest(archive) != meta["checksum"]):
        raise ValueError(f"cache mismatch: {lang}")
    folder.mkdir(parents=True, exist_ok=False)
    with tarfile.open(archive, "r:") as tar:
        for member in tar:
            if not member.isfile() and not member.isdir():
                raise ValueError("links and special files are not published")
            tar.extract(member, folder, filter="data")
    return meta["assets"]


def verify(site, lang, species):
    prefix = site if lang == ROOT_LANG else site / lang
    for required in [site / "sitemap.xml", prefix / "index.html", prefix / "search/index.html",
                     prefix / "list/index.html", *(prefix / "species" / slug / "index.html" for slug in species)]:
        if not required.is_file() or not required.stat().st_size:
            raise ValueError(f"incomplete {lang} slice: {required}")
    if LANGUAGES[lang]["full"]:
        for rank in ("family", "subfamily", "genus"):
            for src in Path(rank).glob("*.md"):
                if src.stem != "index" and not (prefix / rank / src.stem / "index.html").is_file():
                    raise ValueError(f"missing {lang} {rank} page: {src.stem}")
    if lang == ROOT_LANG:
        for path in DYNAMIC | {"assets/site.js", "assets/custom.css"}:
            if not (site / path).is_file():
                raise ValueError(f"missing root artifact: {path}")


def refresh_files(site, files, source=Path(".")):
    for rel in files:
        part = safe_path(rel)
        target, src = site / part, source / part
        if not target.is_file() or not src.is_file() or src.is_symlink():
            raise ValueError(f"cannot update {rel} in place")
        shutil.copyfile(src, target)


def render(lang, partial):
    import make_lang_sources as sources

    cfg = LANGUAGES[lang]
    out = TMP / "rendered" if partial else Path("_site-" + lang)
    if cfg["full"] and not cfg["taxon_translated"] and (
            not partial or any("/species/" in path for path in partial)):
        with stage(f"{lang} · distribution and taxonomy sources"):
            subprocess.run([sys.executable, "_tools/build_distribution.py", "--lang", lang], check=True)
            subprocess.run([sys.executable, "_tools/build_lang_taxon_pages.py",
                            "--lang", lang, "--workers", "4"], check=True)
    with stage(f"{lang} · prepare inputs"):
        if partial:
            sources.build_selected(lang, list(partial))
        else:
            full = os.getenv("FULL_INPUTS") == "true"
            if sources.build(lang, full_inputs=full) or sources.check(target_lang=lang, full_inputs=full):
                raise ValueError("language source checks failed")

    image = os.environ["PAGES_IMAGE"]
    with stage(f"{lang} · Jekyll ({len(partial) if partial else 'all'})"):
        log = TMP / f"jekyll-{lang}.log"
        cmd = ["docker", "run", "--rm", "-e", "GITHUB_WORKSPACE=/src",
               "-e", f"INPUT_SOURCE=_langsrc/{lang}", "-e", f"INPUT_DESTINATION={out.as_posix()}",
               "-e", "INPUT_TOKEN", "-e", "INPUT_BUILD_REVISION", "-e", "INPUT_VERBOSE=false",
               "-e", "INPUT_FUTURE=false", "-e", "GITHUB_REPOSITORY", "-e", "GITHUB_API_URL",
               "-v", f"{Path.cwd()}:/src", image]
        with log.open("wb") as f:
            rc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT).returncode
        print("\n".join(log.read_text(encoding="utf-8", errors="replace").splitlines()[-40:]))
        if rc:
            raise subprocess.CalledProcessError(rc, ["docker", "run", image])
    return out


def update(lang, item, base, stamps, *, renderer=None):
    work = TMP / "restored"
    with stage(f"{lang} · verify cached pages"):
        old = unpack(BUNDLE, work, lang, base)
        if item["assets"]:
            count = patch_assets(work, old, stamps, Path("assets"), root=lang == ROOT_LANG)
            print(f"Updated {count} HTML files")
        elif old != stamps:
            raise ValueError("asset mismatch")
        files = set(item["static"])
        if lang == ROOT_LANG:
            files.update(DYNAMIC)
        refresh_files(work, files)
    if item["pages"]:
        delta = (renderer or render)(lang, item["pages"])
        outputs = set(item["pages"].values())
        if "dataset/README.md" in outputs:
            outputs.remove("dataset/README.md")
            candidates = {"dataset/index.html", "dataset/README.html", "dataset/README.md", "dataset/README/index.html"}
            targets = {p for p in candidates if (delta / p).is_file()}
            if not targets or targets != {p for p in candidates if (work / p).is_file()}:
                raise ValueError("dataset README routing changed")
            outputs.update(targets)
        refresh_files(work, outputs, delta)
    return work


RECOVERABLE = (OSError, ValueError, KeyError, TypeError, tarfile.TarError, EOFError, subprocess.CalledProcessError)


def build(lang, meta):
    apply_overlay()
    item = meta["slices"][lang]
    stamps = json.loads(Path("_data/build.json").read_text(encoding="utf-8"))["assets"]
    species = [p.stem for p in Path("_species").glob("*.md")] if LANGUAGES[lang]["full"] else []
    site = None
    if item["mode"] != "full":
        try:
            candidate = update(lang, item, meta["base"], stamps)
            verify(candidate, lang, species)
            site = candidate
        except RECOVERABLE as exc:
            print(f"::warning::{lang} incremental build unavailable ({exc}); rendering complete slice")
    if site is None:
        site = render(lang, {})
        verify(site, lang, species)
    with stage(f"{lang} · package"):
        pack(site, BUNDLE, lang, meta["sha"], stamps)


def merge(meta):
    apply_overlay()
    with stage("Verify language archives and merge"):
        dirs = []
        for lang in SLICES:
            directory = Path("site-" + lang)
            unpack(TMP / "artifacts" / directory, directory, lang, meta["sha"])
            dirs.append(str(directory))
        subprocess.run([sys.executable, "_tools/merge_lang_sites.py", "--sites", *dirs,
                        "--dest", "_site", "--lastmod-json", str(PREP / "lastmod.json")], check=True)


def check_index(folder):
    for name in ("pagefind.js", "pagefind-ui.js", "pagefind-entry.json"):
        if not (folder / name).stat().st_size:
            raise ValueError(f"empty Pagefind file: {name}")
    entry = json.loads((folder / "pagefind-entry.json").read_text(encoding="utf-8"))
    if not isinstance(entry, dict) or not entry.get("version") or not isinstance(entry.get("languages"), dict):
        raise ValueError("invalid Pagefind manifest")
    missing = {cfg["code"].lower() for cfg in LANGUAGES.values()} - entry["languages"].keys()
    if missing:
        raise ValueError(f"missing Pagefind languages: {sorted(missing)}")


def search_index(meta):
    out = Path("_site/pagefind")
    if os.getenv("REUSE_INDEX") == "true":
        try:
            cache = TMP / "restored-index"
            unpack(INDEX, cache, "pagefind", meta["base"])
            check_index(cache)
            cache.rename(out)
        except RECOVERABLE as exc:
            print(f"::warning::Index cache unavailable ({exc}); rebuilding")
    if not out.exists():
        with stage("Pagefind · full index"):
            subprocess.run([sys.executable, "-m", "pip", "install", "pagefind[extended]==1.5.2"], check=True)
            subprocess.run([sys.executable, "-m", "pagefind", "--site", "_site"], check=True)
    check_index(out)
    pack(out, INDEX, "pagefind", meta["sha"])


if __name__ == "__main__":
    manifest = json.loads(PLAN.read_text(encoding="utf-8"))
    if sys.argv[1] == "merge":
        merge(manifest)
    elif sys.argv[1] == "index":
        search_index(manifest)
    else:
        build(sys.argv[1], manifest)
