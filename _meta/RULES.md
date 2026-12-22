# Extended Hard Rules (load only when editing templates, data, or generated outputs)

- **Generated / derived (never hand-edit)**: `list.md`, `en|es/list*.md`, `family|subfamily|genus/*.md`, `en|es/` taxon & species pages, `photos/**`, `stats.md`, `en|es/stats.md`, `isoptera-data.json`, `data/*.json`, `search-index.json`, `sitemap*`, `changelog.md|.atom`, `name-issues.md`, `api/v1/`, `dataset/data/*`, `dataset/datapackage.json`, `dataset/datacite-metadata.xml`, `dataset/CHECKSUMS.sha256`, `downloads/*.zip`, derived `_data/*.json`.
- **Auto blocks (never hand-edit inside)**: `<!-- AUTO:BEGIN -->`..`<!-- AUTO:END -->` (`_species/*.md`, `dataset/README.md`), `<!-- AUTO:INDEX:BEGIN -->`..`<!-- AUTO:INDEX:END -->` (`SITE-INDEX.md`).
- **Templates**: keep `zh-CN`/`en`/`es` isomorphic; no new `site.pages`/`site.documents` loops; no assigning whole large `_data` hashes.
- **Public copy**: facts & terms only; no meta-guide sentences ("本文/本页讲的是", "想确认…从这里查", "值得注意", "不难看出", "换句话说").
- **External cache**: refreshing `_data/authority_links/` requires re-running `.github/workflows/build_name_issues.py --write`.
- **Full regen**: `bash _tools/regen_all.sh` when source data changed.
