#!/usr/bin/env python3
"""Compact AI lookup CLI for this repository (zero external deps).

Purpose: let AI agents find exact source files, taxon shards, run/check commands,
and doc pointers in <20 lines of output instead of reading SITE-INDEX.md / _meta/*.md
or scanning 200k generated files.

Usage:
  python _tools/locate.py                       # list task keys
  python _tools/locate.py task <key>            # exact files, cmds, gotchas
  python _tools/locate.py species <kw>          # matching _species/*.md (max 20)
  python _tools/locate.py taxon <id|kw>         # taxonomy.json + existing _data/*/<id>.json shards
  python _tools/locate.py data <kw>             # matching lines in _meta/DATA-MAP.md
  python _tools/locate.py doc <kw>              # matching lines in _meta/DOCS.md
  python _tools/locate.py i18n <kw>             # matching _data/i18n.yml keys (zh/en/es, max 25)
  python _tools/locate.py fm <slug_or_path>     # YAML front matter only from _species/*.md
  python _tools/locate.py json <rel> [dot_path] # JSON summary or compact slice (max 4000 chars)
  python _tools/locate.py outline <rel>         # function/class/heading line numbers
  python _tools/locate.py find <rel> <kw>       # matching line numbers + clipped line (max 25)
  python _tools/locate.py src <id|kw>           # .sources/records lookup (max 15, compact)
  python _tools/locate.py bundle <slug>         # species metadata + existing shard paths
  python _tools/locate.py check [target]        # quiet check runner (site|liquid|lang|index|sources|all)
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TASKS: dict[str, tuple[str, str, str, str]] = {
    "species-edit": (
        "_species/<slug>.md (front matter only; never inside AUTO:BEGIN..END)",
        "bash _tools/regen_all.sh",
        "python _tools/check_site.py --ci",
        "renaming latin changes slug+permalink+title+filename (5 places); genus id must exist in _data/taxonomy.json",
    ),
    "species-add": (
        "new _species/<slug>.md",
        "bash _tools/regen_all.sh",
        "python _tools/check_site.py --ci",
        "genus id must already exist in _data/taxonomy.json",
    ),
    "taxonomy": (
        "_data/taxonomy.json",
        "bash _tools/regen_all.sh",
        "python _tools/check_site.py --ci",
        "id == URL slug; changing id breaks old links (404)",
    ),
    "taxon-prose": (
        "_data/taxon_prose/<id>.json (sharded)",
        "bash _tools/regen_all.sh",
        "python _tools/check_site.py --ci",
        "affects /family/, /subfamily/, and /list/sections/",
    ),
    "list-blocks": (
        "_data/list_index_blocks.json",
        "bash _tools/regen_all.sh",
        "python _tools/check_site.py --ci",
        "edit all 3 langs; check_site verifies anchor isomorphism",
    ),
    "i18n": (
        "_data/i18n.yml",
        "none (Jekyll data)",
        "python _tools/check_site.py --ci",
        "zh-CN / en / es keys must match exactly",
    ),
    "ui": (
        "_layouts/, _includes/, assets/*.css, assets/*.js",
        "python _tools/stamp_assets.py (if assets changed)",
        "python _tools/check_liquid.py && python _tools/check_lang_pages.py --ci",
        "3-lang isomorphic; no site.pages loops; no assigning huge _data hashes",
    ),
    "new-page": (
        "root + en/ + es/ (title/description/permalink/lang front matter)",
        "bash _tools/regen_all.sh (for sitemap)",
        "python _tools/check_site.py --ci && python _tools/check_lang_pages.py --ci",
        "quote colons in YAML description; add nav entry",
    ),
    "api": (
        "_tools/build_api.py; docs: api.md, en/api.md, es/api.md",
        "python _tools/build_api.py --write",
        "python _tools/build_api.py --check",
        "api/v1/ is derived, never hand-edit",
    ),
    "pkg": (
        "packages/termite-names/ (do not hand-edit data/*.json)",
        "python _tools/sync_termite_names_pkg.py",
        "python -m unittest discover -s packages/termite-names/tests",
        "publish only via tag termite-names-v*",
    ),
    "refs": (
        "root list source '## 参考文献' section",
        "python .github/workflows/build_references.py --write && python .github/workflows/build_dataset.py --write",
        "python _tools/check_site.py --ci",
        "dataset also parses the 77 refs",
    ),
    "dataset": (
        "dataset/metadata.json + _config.yml (dataset:) + dataset/CHANGELOG.md",
        "python .github/workflows/build_dataset.py --write",
        "python .github/workflows/build_dataset.py --check && python _tools/check_site.py --ci",
        "version/DOI must match in both metadata.json and _config.yml",
    ),
    "sources": (
        ".sources/ (read _meta/SOURCES.md first)",
        "python _tools/sources.py add --json _tmp/sources-task.json",
        "python _tools/sources.py check --strict",
        "use _tmp/ on Windows; never commit full text",
    ),
    "morphology": (
        "_data/morphology_genera/, _data/morphology_species/, _data/fauna_species/, _data/fauna_measurements/",
        "bash _tools/regen_all.sh",
        "python _tools/check_site.py --ci",
        "translations live in _data/translations_en|es/",
    ),
    "traits": (
        "_tools/morphology/build_traits.py",
        "python _tools/morphology/build_traits.py --write && python _tools/build_api.py --write",
        "python _tools/build_api.py --check",
        "sentences must be verbatim from source morphology shards",
    ),
    "name-issues": (
        "_data/name_issue_reviews.json (manual); _data/name_issues.json is derived",
        "python .github/workflows/build_name_issues.py --write",
        "python _tools/check_site.py --ci",
        "rerun after refreshing _data/authority_links/",
    ),
    "dist-es": (
        "_data/place_names_es.yml",
        "python _tools/build_distribution_es.py",
        "python _tools/check_site.py --ci",
        "outputs derived _data/distribution_es.json",
    ),
    "local-build": (
        "_meta/PIPELINE.md §4",
        "see _meta/PIPELINE.md §4",
        "python _tools/check_site.py --ci",
        "on Windows Jekyll must run inside _langsrc/<lang>/",
    ),
    "index": (
        "SITE-INDEX.md + _meta/*.md",
        "python _tools/build_ai_index.py --write",
        "python _tools/build_ai_index.py --check",
        "register new _data/*, build_*.py, _tools/*.md, _reports/**/*.md",
    ),
    "shards": (
        "_data/*/ shards (ref: _tools/data_shards.md)",
        "python _tools/data_shards.py",
        "python _tools/check_site.py --ci",
        "edit only target shard; never rebuild aggregate JSON",
    ),
    "id-key": (
        "_data/id_key/ (characters/, geo_adjacency.json, genera/)",
        "python _tools/id_key_batch.py && python _tools/build_id_index.py",
        "python _tools/audit_id_traits.py",
        "outputs data/id-*.json and 3-lang /identify/",
    ),
    "translations": (
        "_data/translations_en/, _data/translations_es/",
        "python _tools/translations_split.py && python _tools/translations_merge.py",
        "python _tools/check_translations.py",
        "mirrored shards per taxon with meta.json",
    ),
    "lit-audit": (
        "_data/taxon_literature/, _unpublished/文库/",
        "python _tools/library_scan.py && python _tools/audit_taxon_spread.py",
        "python _tools/check_lit_duplicates.py && python _tools/check_taxon_literature.py",
        "never commit full text from _unpublished/文库/",
    ),
    "geo": (
        "_data/occurrence_exclusions.json",
        "python _tools/apply_geo_exclusions.py",
        "python _tools/check_geo.py",
        "syncs with build_occurrence_geojson.py",
    ),
    "dwca": (
        "_tools/build_dwca.py",
        "python _tools/build_dwca.py",
        "python _tools/check_site.py --ci",
        "builds Darwin Core Archive package (GBIF deferred)",
    ),
    "coverage": (
        "_data/morphology_genera/, _data/morphology_species/",
        "python _tools/build_morphology_coverage.py",
        "python _tools/check_site.py --ci",
        "updates morphology coverage reports",
    ),
    "crosswalk": (
        "_data/taxonomy.json, _reports/library-reading/taxonomy-crosswalk.md",
        "python _tools/build_taxonomy_crosswalk.py",
        "python _tools/check_site.py --ci",
        "maps repo taxa to external/literature names",
    ),
    "aliases": (
        "_data/name_aliases.json",
        "python _tools/build_name_aliases.py",
        "python _tools/build_api.py --check",
        "feeds AI alias & api/v1/name_aliases.json",
    ),
    "fulltext": (
        "_data/fulltext_hosts.json, _tools/manual_fulltext.md",
        "python _tools/fetch_fulltext.py",
        "python _tools/sources.py check --strict",
        "legal OA fulltext only; paywall -> blocked",
    ),
    "vault": (
        "_unpublished/文库/ (gitignored)",
        "python _tools/library_vault.py",
        "python _tools/sources.py check --strict",
        "read _meta/SOURCES.md before vault operations",
    ),
}


def cmd_list() -> int:
    print("tasks: " + " ".join(sorted(TASKS)))
    print(
        "cmds: task <key> | species <kw> | taxon <id|kw> | data <kw> | doc <kw> | "
        "i18n <kw> | fm <slug|path> | json <rel> [dot_path]"
    )
    return 0


def cmd_task(key: str) -> int:
    item = TASKS.get(key)
    if not item:
        hits = [k for k in sorted(TASKS) if key.lower() in k]
        print(f"unknown task '{key}'. matches: {', '.join(hits) if hits else 'none'}")
        print("all: " + " ".join(sorted(TASKS)))
        return 1
    edit, run, check, note = item
    print(f"task={key}")
    print(f"edit={edit}")
    print(f"run={run}")
    print(f"check={check}")
    print(f"note={note}")
    return 0


def cmd_species(kw: str, limit: int = 20) -> int:
    needle = kw.lower()
    sp_dir = ROOT / "_species"
    hits = sorted(p.name for p in sp_dir.glob("*.md") if needle in p.name.lower())
    if not hits:
        print(f"no _species filename match for '{kw}'")
        return 1
    for name in hits[:limit]:
        print(f"_species/{name}")
    if len(hits) > limit:
        print(f"... +{len(hits) - limit} more (narrow keyword)")
    print("hint=edit front matter only; never inside AUTO:BEGIN..END")
    return 0


def cmd_taxon(kw: str, limit: int = 12) -> int:
    needle = kw.lower()
    data = json.loads((ROOT / "_data" / "taxonomy.json").read_text(encoding="utf-8"))
    matches: list[tuple[str, dict]] = []
    for kind in ("families", "subfamilies", "genera"):
        for rec in data.get(kind, []):
            hay = " ".join(
                str(rec.get(f, "")) for f in ("id", "name", "latin", "zh", "en", "es")
            ).lower()
            if needle in hay:
                matches.append((kind, rec))
    if not matches:
        print(f"no taxonomy.json match for '{kw}'")
        return 1

    shard_dirs = sorted(p for p in (ROOT / "_data").iterdir() if p.is_dir())
    for kind, rec in matches[:limit]:
        tid = rec.get("id", "")
        label = rec.get("latin") or rec.get("name") or tid
        zh = rec.get("zh") or ""
        parent = rec.get("family_id") or rec.get("clade_id") or ""
        print(f"[{kind}] id={tid} label={label} zh={zh} parent={parent}")
        found = []
        for d in shard_dirs:
            cand = d / f"{tid}.json"
            if cand.exists():
                found.append(f"_data/{d.name}/{tid}.json")
        if found:
            print("  shards=" + " ".join(found))
    if len(matches) > limit:
        print(f"... +{len(matches) - limit} more")
    return 0


def cmd_grep_md(rel: str, kw: str, limit: int = 25) -> int:
    path = ROOT / rel
    if not path.exists():
        print(f"missing {rel}")
        return 1
    needle = kw.lower()
    hits = [
        f"{i}:{line.rstrip()}"
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        if needle in line.lower()
    ]
    if not hits:
        print(f"no match in {rel} for '{kw}'")
        return 1
    for h in hits[:limit]:
        print(h)
    if len(hits) > limit:
        print(f"... +{len(hits) - limit} more")
    return 0


def _unquote_yaml_scalar(val: str) -> str:
    val = val.strip()
    if len(val) >= 2 and val[0] == '"' and val[-1] == '"':
        inner = val[1:-1]
        return (
            inner.replace('\\"', '"')
            .replace("\\\\", "\\")
            .replace("\\n", "\n")
            .replace("\\t", "\t")
        )
    if len(val) >= 2 and val[0] == "'" and val[-1] == "'":
        return val[1:-1].replace("''", "'")
    return val


def _parse_i18n_yaml_simple(text: str) -> dict:
    """Minimal zero-dependency YAML mapping parser for _data/i18n.yml."""
    root: dict = {}
    stack: list[tuple[int, dict]] = [(-1, root)]
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        raw = lines[i]
        i += 1
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        if ":" not in stripped:
            continue
        key, rest = stripped.split(":", 1)
        key = key.strip()
        val = rest.strip()
        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        if val in (">-", ">", "|-", "|"):
            fold = val.startswith(">")
            block_lines: list[str] = []
            block_indent: int | None = None
            while i < len(lines):
                nxt = lines[i]
                nxt_stripped = nxt.strip()
                if not nxt_stripped:
                    block_lines.append("")
                    i += 1
                    continue
                nxt_indent = len(nxt) - len(nxt.lstrip(" "))
                if nxt_indent <= indent:
                    break
                if block_indent is None:
                    block_indent = nxt_indent
                block_lines.append(nxt[block_indent:] if len(nxt) >= block_indent else nxt_stripped)
                i += 1
            while block_lines and block_lines[-1] == "":
                block_lines.pop()
            parent[key] = (" ".join(p.strip() for p in block_lines if p.strip()) if fold else "\n".join(block_lines))
        elif val == "":
            child: dict = {}
            parent[key] = child
            stack.append((indent, child))
        else:
            parent[key] = _unquote_yaml_scalar(val)
    return root


def _load_i18n() -> dict:
    text = (ROOT / "_data" / "i18n.yml").read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore[import-untyped]

        data = yaml.safe_load(text)
        if isinstance(data, dict):
            return data
    except Exception:
        pass
    return _parse_i18n_yaml_simple(text)


def _flatten_dict(d: dict, prefix: str = "") -> dict[str, str]:
    out: dict[str, str] = {}
    for k, v in d.items():
        fk = f"{prefix}.{k}" if prefix else str(k)
        if isinstance(v, dict):
            out.update(_flatten_dict(v, fk))
        else:
            out[fk] = " ".join(str(v).split())
    return out


def cmd_i18n(kw: str, limit: int = 25) -> int:
    data = _load_i18n()
    langs = {
        lang: _flatten_dict(data[lang])
        for lang in ("zh-CN", "en", "es")
        if isinstance(data.get(lang), dict)
    }
    keys: list[str] = []
    seen: set[str] = set()
    for lang in ("zh-CN", "en", "es"):
        for k in langs.get(lang, {}):
            if k not in seen:
                seen.add(k)
                keys.append(k)
    needle = kw.lower()
    hits: list[str] = []
    for k in keys:
        zh = langs.get("zh-CN", {}).get(k, "")
        en = langs.get("en", {}).get(k, "")
        es = langs.get("es", {}).get(k, "")
        if needle in k.lower() or needle in zh.lower() or needle in en.lower() or needle in es.lower():
            hits.append(f"{k} | zh={zh} | en={en} | es={es}")
    if not hits:
        print(f"no i18n match for '{kw}'")
        return 1
    for h in hits[:limit]:
        print(h)
    if len(hits) > limit:
        print(f"... +{len(hits) - limit} more (narrow keyword)")
    return 0


def cmd_fm(spec: str) -> int:
    norm = spec.strip().replace("\\", "/")
    if norm.startswith("_species/"):
        path = ROOT / norm
    elif norm.endswith(".md") and "/" not in norm:
        path = ROOT / "_species" / norm
    elif "/" not in norm:
        path = ROOT / "_species" / f"{norm}.md"
    else:
        path = ROOT / norm
    if not path.is_file():
        print(f"missing species file: {spec}")
        return 1
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        print(f"no YAML front matter in {path.relative_to(ROOT).as_posix()}")
        return 1
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        print(f"unclosed YAML front matter in {path.relative_to(ROOT).as_posix()}")
        return 1
    for line in lines[1:end_idx]:
        print(line)
    return 0


def _type_tag(val: object) -> str:
    if isinstance(val, dict):
        return f"dict[{len(val)}]"
    if isinstance(val, list):
        return f"list[{len(val)}]"
    if val is None:
        return "null"
    return type(val).__name__


def cmd_json(rel: str, dot_path: str | None = None, max_chars: int = 4000) -> int:
    path = (ROOT / rel).resolve()
    try:
        path.relative_to(ROOT)
    except ValueError:
        print(f"path outside repo: {rel}")
        return 1
    if not path.is_file():
        print(f"missing json file: {rel}")
        return 1
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"invalid json in {rel}: {exc}")
        return 1
    if not dot_path:
        if isinstance(data, dict):
            summary = " ".join(f"{k}:{_type_tag(v)}" for k, v in data.items())
            print(summary)
        elif isinstance(data, list):
            item_t = f" item={_type_tag(data[0])}" if data else ""
            print(f"list[{len(data)}]{item_t}")
        else:
            print(f"{_type_tag(data)}: {json.dumps(data, ensure_ascii=False)}")
        return 0
    cur = data
    for seg in dot_path.split("."):
        if isinstance(cur, dict):
            if seg not in cur:
                keys = ",".join(list(cur.keys())[:20])
                print(f"key '{seg}' not found in '{dot_path}' (keys: {keys})")
                return 1
            cur = cur[seg]
        elif isinstance(cur, list):
            try:
                idx = int(seg)
            except ValueError:
                print(f"expected integer index, got '{seg}' for list[{len(cur)}]")
                return 1
            if idx < -len(cur) or idx >= len(cur):
                print(f"index {idx} out of range for list[{len(cur)}]")
                return 1
            cur = cur[idx]
        else:
            print(f"cannot traverse '{seg}' into {_type_tag(cur)}")
            return 1
    out = json.dumps(cur, separators=(",", ":"), ensure_ascii=False)
    if len(out) > max_chars:
        print(out[:max_chars])
        print(f"... truncated ({len(out)} chars total); narrow dot_path")
    else:
        print(out)
    return 0


def _safe_repo_path(rel: str) -> Path | None:
    path = (ROOT / rel).resolve()
    try:
        path.relative_to(ROOT)
    except ValueError:
        print(f"path outside repo: {rel}")
        return None
    if not path.is_file():
        print(f"missing file: {rel}")
        return None
    return path


def cmd_outline(rel: str, limit: int = 80) -> int:
    path = _safe_repo_path(rel)
    if not path:
        return 1
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    ext = path.suffix.lower()
    hits: list[str] = []
    if ext == ".py":
        pat = re.compile(r"^(\s*)(def|class)\s+([A-Za-z_][A-Za-z0-9_]*)\s*[\(:]")
        for i, line in enumerate(lines, 1):
            m = pat.match(line)
            if m and len(m.group(1)) <= 4:
                hits.append(f"{i}:{m.group(1)}{m.group(2)} {m.group(3)}")
    elif ext in (".js", ".mjs", ".ts"):
        pat = re.compile(
            r"^\s*(?:export\s+)?(?:async\s+)?(?:function\s+([A-Za-z_$][\w$]*)|class\s+([A-Za-z_$][\w$]*)|(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:function|\([^)]*\)\s*=>))"
        )
        for i, line in enumerate(lines, 1):
            m = pat.match(line)
            if m:
                name = m.group(1) or m.group(2) or m.group(3)
                hits.append(f"{i}:{name}")
    elif ext == ".css":
        for i, line in enumerate(lines, 1):
            s = line.strip()
            if s.endswith("{") and not s.startswith("@keyframes") and len(s) <= 80:
                hits.append(f"{i}:{s[:-1].strip()}")
    elif ext == ".md":
        for i, line in enumerate(lines, 1):
            if line.startswith("#"):
                hits.append(f"{i}:{line.strip()[:80]}")
    else:
        pat = re.compile(r"<(section|header|main|footer|nav|article|script)\b[^>]*>|{%\s*if\b")
        for i, line in enumerate(lines, 1):
            if pat.search(line):
                hits.append(f"{i}:{line.strip()[:80]}")
    if not hits:
        print(f"no outline symbols in {rel} ({len(lines)} lines)")
        return 0
    for h in hits[:limit]:
        print(h)
    if len(hits) > limit:
        print(f"... +{len(hits) - limit} more")
    print(f"total_lines={len(lines)}")
    return 0


def cmd_find(rel: str, kw: str, limit: int = 25) -> int:
    path = _safe_repo_path(rel)
    if not path:
        return 1
    needle = kw.lower()
    hits: list[str] = []
    for i, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if needle in line.lower():
            hits.append(f"{i}:{line.strip()[:140]}")
    if not hits:
        print(f"no match in {rel} for '{kw}'")
        return 1
    for h in hits[:limit]:
        print(h)
    if len(hits) > limit:
        print(f"... +{len(hits) - limit} more (narrow keyword)")
    return 0


def _parse_src_header(path: Path) -> tuple[str, str, str, int]:
    head = path.read_text(encoding="utf-8", errors="replace")[:4000]
    sid = path.stem
    title = stype = ""
    used_n = 0
    m = re.search(r"^id:\s*(\S+)", head, re.M)
    if m:
        sid = m.group(1)
    m = re.search(r'^title:\s*"?([^"\n]+)"?', head, re.M)
    if m:
        title = m.group(1).strip()[:90]
    m = re.search(r"^source_type:\s*(\S+)", head, re.M)
    if m:
        stype = m.group(1)
    m = re.search(r"^used_in:\s*\[([^\n]*)", head, re.M)
    if m:
        used_n = m.group(1).count('"') // 2
    return sid, stype, title, used_n


def cmd_src(kw: str, limit: int = 15) -> int:
    rec_dir = ROOT / ".sources" / "records"
    if not rec_dir.is_dir():
        print("missing .sources/records")
        return 1
    q = kw.strip()
    if re.fullmatch(r"S\d{4}", q, re.I):
        p = rec_dir / f"{q.upper()}.md"
        if not p.is_file():
            print(f"not found: {q.upper()}")
            return 1
        sid, stype, title, used_n = _parse_src_header(p)
        print(f"{sid} | {stype} | {title} | used_in={used_n} | .sources/records/{p.name}")
        return 0
    needle = q.lower()
    hits: list[str] = []
    for p in sorted(rec_dir.glob("S*.md")):
        head = p.read_text(encoding="utf-8", errors="replace")[:1500]
        if needle in head.lower() or needle in p.name.lower():
            sid, stype, title, used_n = _parse_src_header(p)
            hits.append(f"{sid} | {stype} | {title} | used_in={used_n}")
            if len(hits) >= limit:
                break
    if not hits:
        print(f"no .sources match for '{kw}'")
        return 1
    for h in hits:
        print(h)
    if len(hits) == limit:
        print("... capped at 15 (narrow keyword)")
    return 0


def cmd_bundle(spec: str) -> int:
    norm = spec.strip().replace("\\", "/").removeprefix("_species/").removesuffix(".md")
    sp = ROOT / "_species" / f"{norm}.md"
    if not sp.is_file():
        print(f"missing _species/{norm}.md")
        return 1
    lines = sp.read_text(encoding="utf-8").splitlines()
    keep = ("latin", "zh", "genus_id", "family_id", "subfamily_id", "rank", "type", "authority")
    meta: list[str] = []
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            if line.strip() == "---":
                break
            for k in keep:
                if line.startswith(f"{k}:"):
                    meta.append(line.strip())
                    break
    genus = norm.split("-", 1)[0]
    print(f"species=_species/{norm}.md")
    if meta:
        print("fm: " + " | ".join(meta))
    found: list[str] = []
    for d in sorted(p for p in (ROOT / "_data").iterdir() if p.is_dir()):
        for rel in (
            f"{norm}.json",
            f"species/{norm}.json",
            f"{genus}/{norm}.json",
            f"{genus}.json",
            f"genus/{genus}.json",
        ):
            cand = d / rel
            if cand.is_file():
                found.append(f"_data/{d.name}/{rel}")
    if found:
        print("shards: " + " ".join(found))
    return 0


def cmd_check(target: str) -> int:
    checks: dict[str, list[str]] = {
        "index": [sys.executable, "_tools/build_ai_index.py", "--check"],
        "site": [sys.executable, "_tools/check_site.py", "--ci"],
        "liquid": [sys.executable, "_tools/check_liquid.py"],
        "lang": [sys.executable, "_tools/check_lang_pages.py", "--ci"],
        "sources": [sys.executable, "_tools/sources.py", "check", "--strict"],
    }
    names = list(checks) if target in ("", "all") else [target]
    rc = 0
    for name in names:
        cmd = checks.get(name)
        if not cmd:
            print(f"unknown check '{name}' (choices: {', '.join(checks)}, all)")
            return 2
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if proc.returncode == 0:
            print(f"OK {name}")
        else:
            rc = proc.returncode
            print(f"FAIL {name} (exit {proc.returncode})")
            out = (proc.stdout + "\n" + proc.stderr).splitlines()
            errs = [ln for ln in out if ln.strip() and not ln.startswith("::warning") and "[W001]" not in ln]
            for ln in errs[:30]:
                print("  " + ln)
    return rc


def main(argv: list[str]) -> int:
    if not argv:
        return cmd_list()
    cmd = argv[0]
    arg = " ".join(argv[1:]).strip()
    if cmd == "task" and arg:
        return cmd_task(arg)
    if cmd == "species" and arg:
        return cmd_species(arg)
    if cmd == "taxon" and arg:
        return cmd_taxon(arg)
    if cmd == "data" and arg:
        return cmd_grep_md("_meta/DATA-MAP.md", arg)
    if cmd == "doc" and arg:
        return cmd_grep_md("_meta/DOCS.md", arg)
    if cmd == "i18n" and arg:
        return cmd_i18n(arg)
    if cmd == "fm" and arg:
        return cmd_fm(arg)
    if cmd == "json" and len(argv) >= 2:
        dot = argv[2] if len(argv) >= 3 else None
        return cmd_json(argv[1], dot)
    if cmd == "outline" and len(argv) >= 2:
        return cmd_outline(argv[1])
    if cmd == "find" and len(argv) >= 3:
        return cmd_find(argv[1], " ".join(argv[2:]))
    if cmd == "src" and arg:
        return cmd_src(arg)
    if cmd == "bundle" and arg:
        return cmd_bundle(arg)
    if cmd == "check":
        return cmd_check(arg)
    return cmd_list()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
