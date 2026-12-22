# AGENTS.md (AI-compact)

Repo: extant Isoptera (termite) trilingual static site (`zh-CN` root, `en/`, `es/`), Jekyll + GitHub Pages, `https://termite-extant-isoptera.org`.

## 0. Lookup First — Do NOT Scan or Read Full Docs
- NEVER glob/grep repo root, `_langsrc/`, `_site*/`, `_tmp/`, `.jekyll-cache/`, or all of `_data/`.
- Do NOT `read_file` whole `_data/i18n.yml`, `_data/taxonomy.json`, `_data/list_index_blocks.json`, or `_species/*.md` when `locate.py` can slice them.
- Start every task with `python _tools/locate.py`:
  - `python _tools/locate.py` (list task keys)
  - `python _tools/locate.py task <key>` (files, run/check cmds, gotchas)
  - `python _tools/locate.py species <kw>` (matching `_species/*.md`, max 20)
  - `python _tools/locate.py taxon <id|kw>` (`taxonomy.json` + `_data/*/` shards)
  - `python _tools/locate.py data <kw>` / `doc <kw>` (lines in `_meta/DATA-MAP.md` / `DOCS.md`)
  - `python _tools/locate.py i18n <kw>` (`_data/i18n.yml` zh/en/es matches, max 25)
  - `python _tools/locate.py fm <slug|path>` (front matter only of `_species/*.md`)
  - `python _tools/locate.py json <rel> [dot_path]` (keys summary or slice, max 4000 chars)
- Only open `_meta/*.md` or `SITE-INDEX.md` if `locate.py` is insufficient.

## 1. Hard Rules
- **Source-only edits**: never hand-edit generated files (`list.md`, `en|es/list*.md`, `family|subfamily|genus/*.md`, `en|es/` taxon & species pages, `photos/**`, `stats.md`, `en|es/stats.md`, `isoptera-data.json`, `data/*.json`, `search-index.json`, `sitemap*`, `changelog.md|.atom`, `name-issues.md`, `api/v1/`, `dataset/data/*`, `dataset/datapackage.json`, `dataset/datacite-metadata.xml`, `dataset/CHECKSUMS.sha256`, `downloads/*.zip`, derived `_data/*.json`).
- **Auto blocks**: never hand-edit inside `<!-- AUTO:BEGIN -->`..`<!-- AUTO:END -->` (`_species/*.md`, `dataset/README.md`) or `<!-- AUTO:INDEX:BEGIN -->`..`<!-- AUTO:INDEX:END -->` (`SITE-INDEX.md`).
- **Shards**: `_data/<dataset>/` is sharded (1 taxon per file); edit only target shard, never rebuild aggregate files.
- **3-lang sync**: keep `zh-CN`/`en`/`es` pages and `_data/i18n.yml` keys identical. Templates: no new `site.pages`/`site.documents` loops, no assigning whole large `_data` hashes.
- **Public copy**: facts & terms only. No meta-guide sentences on live pages (e.g. "本文/本页讲的是", "想确认…从这里查", "值得注意", "不难看出", "换句话说").
- **New artifacts**: adding `_data/` top-level file, `_data/<dir>/`, `build_*.py`, `_tools/*.md`, or `_reports/**/*.md` → register in `_meta/*.md` or `SITE-INDEX.md` (verified by `build_ai_index.py --check`).
- **External cache**: refreshing `_data/authority_links/` requires re-running `.github/workflows/build_name_issues.py --write`.

## 2. Source Archive (Red Lines)
Any factual claim (name/synonym/distribution/year/taxonomy/stats/term/image license) MUST map to a `.sources/` record (`Sxxxx`), inline tag `<!-- src:S0001 -->` (1 id per comment).
- Never fabricate titles/authors/years/DOI/URL/pages/quotes. Excerpts verbatim only.
- Full texts go to `_unpublished/文库/` (gitignored), never commit. Blocked/paywall → mark `access: blocked，仅有摘要`.
- Existing library ids: books `S0001`–`S0005`, papers `S0006`–`S0017` (reuse, don't duplicate).
- Before any `sources.py` / `library-add` / `library_vault.py` operation, read `_meta/SOURCES.md`.

## 3. Checks Before Finishing
- Site edits: `python _tools/check_site.py --ci` and `python _tools/check_liquid.py` (templates/pages: also `python _tools/check_lang_pages.py --ci`).
- Data/script/doc registry: `python _tools/build_ai_index.py --check`.
- Facts/sources: `python _tools/sources.py check --strict`.
- Full regen (when source data changed): `bash _tools/regen_all.sh`.
- Temp files on Windows: use `_tmp/`, never `/tmp`.
