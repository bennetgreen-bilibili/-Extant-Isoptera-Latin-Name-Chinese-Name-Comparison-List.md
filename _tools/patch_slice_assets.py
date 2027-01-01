"""Update a disposable, verified language slice after a CSS/JS-only change.

The caller discards the entire extraction and rebuilds on ValueError.  Only
Jekyll's top-level, content-stamped static assets are eligible.  Pagefind is
built after slices are merged and is never read or patched here.
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

if __package__:
    from .stamp_assets import HASH_LEN, ROOT, fingerprint
else:
    from stamp_assets import HASH_LEN, ROOT, fingerprint


# Restrict edits to URL attributes on the two tags the templates emit. Skip
# comments and raw text (including JS strings containing tag-shaped text).
# Keep byte offsets so line endings, quoting and non-ASCII text are unchanged.
_TAGS = re.compile(
    rb"""<!--.*?-->|<(?:link|(?P<raw>script|style|textarea|title))\b"""
    rb"""(?P<attrs>(?:[^"'>]|"[^"]*"|'[^']*')*)>(?(raw).*?</(?P=raw)\s*>)""",
    re.I | re.S,
)
_ATTR = re.compile(rb"""([^\s"'=<>/]+)(?:\s*=\s*("[^"]*"|'[^']*'|[^\s>]+))?""")
_NAME = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*\.(?:css|js)")
_STAMP = re.compile(rf"[0-9a-f]{{{HASH_LEN}}}")


def _patch_html(data: bytes, versions: dict[bytes, tuple[bytes, bytes]]) -> bytes:
    out = bytearray()
    cursor = 0
    for tag in _TAGS.finditer(data):
        attrs = tag["attrs"]
        if not attrs or b"/assets/" not in attrs:
            continue
        block = tag["raw"]
        if block and block.lower() != b"script":
            continue
        targets = (b"src", b"data-src") if block else (b"href",)
        for attr in _ATTR.finditer(attrs):
            value = attr[2]
            if not value or attr[1].lower() not in targets:
                continue
            quoted = value.startswith((b'"', b"'"))
            url = value[1:-1] if quoted else value
            path, _, query = url.partition(b"?")
            if path not in versions:
                continue
            old, new = versions[path]
            if query != b"v=" + old or re.search(rb"\bintegrity\s*=", attrs, re.I):
                raise ValueError(f"unexpected asset URL or integrity attribute: {url!r}")
            end = tag.start("attrs") + attr.end(2) - int(quoted)
            out.extend(data[cursor:end - len(old)])
            out.extend(new)
            cursor = end
    if not cursor:
        return data
    out.extend(data[cursor:])
    return bytes(out)


def _check_file(path: Path) -> None:
    if path.is_symlink() or not path.is_file() or path.stat().st_nlink != 1:
        raise ValueError(f"expected a private copy of a cached file: {path}")


def patch_assets(site_dir: Path, old: dict[str, str], new: dict[str, str],
                 assets_dir: Path, *, root: bool) -> int:
    """Return the number of updated pages, or raise ValueError to request a rebuild."""
    if not isinstance(old, dict) or not isinstance(new, dict) or not old or old.keys() != new.keys():
        raise ValueError("changed or missing asset inventory")
    if not site_dir.is_dir() or site_dir.is_symlink() or (site_dir / "assets").is_symlink():
        raise ValueError("invalid extracted slice")
    base = yaml.safe_load((ROOT / "_config.yml").read_text(encoding="utf-8"))["base_url"]
    versions = {}
    copies = {}
    for name, version in new.items():
        if not isinstance(name, str) or not _NAME.fullmatch(name) or not all(
            isinstance(v, str) and _STAMP.fullmatch(v) for v in (old[name], version)
        ):
            raise ValueError("invalid asset name or fingerprint")
        if old[name] != version:
            # The generated discrepancy dashboards still use site.time for this script.
            if name == "name-issues.js":
                raise ValueError("timestamped asset requires a full render")
            for prefix in ("", base.rstrip("/")):
                versions[f"{prefix}/assets/{name}".encode()] = old[name].encode(), version.encode()
        source = assets_dir / name
        dest = site_dir / "assets" / name
        if not root and dest.exists():
            raise ValueError("unexpected shared asset in a secondary slice")
        if not root and old[name] == version:
            continue
        if source.is_symlink() or not source.is_file() or fingerprint(source) != version:
            raise ValueError(f"source fingerprint mismatch: {name}")
        content = source.read_bytes()
        if content.startswith(b"---"):
            raise ValueError(f"asset may require Liquid rendering: {name}")
        if root:
            _check_file(dest)
            if fingerprint(dest) != old[name]:
                raise ValueError(f"cached fingerprint mismatch: {name}")
            if dest.read_bytes() != content:  # Includes CRLF-only changes.
                copies[dest] = content

    count = 0
    if versions:
        needles = [path for path in versions if path.startswith(b"/")]
        for page in site_dir.rglob("*.html"):
            _check_file(page)
            data = page.read_bytes()
            if not any(needle in data for needle in needles):
                continue
            updated = _patch_html(data, versions)
            if updated is not data:
                page.write_bytes(updated)
                count += 1
    for dest, content in copies.items():
        dest.write_bytes(content)
    return count
