# Directory & Page Map
> Entry routing: `SITE-INDEX.md` §0. Data roles: `_meta/DATA-MAP.md`. Build: `_meta/PIPELINE.md`.

## 1. Directories
| path | role | edit |
| --- | --- | --- |
| `_data/` | SSOT data: 26 top-level files + 14 shard dirs (`_meta/DATA-MAP.md`) | S=Y, D/C=N |
| `_species/` | 3,089 sp/ssp pages; FM=SSOT, `<!-- AUTO:BEGIN/END -->`=gen body | FM=Y, AUTO=N |
| `_layouts/`,`_includes/` | 4 layouts (`default`/`species`/`post`/`photos`) + 30 includes | Y |
| `_includes/lang-path.html` | strips lang prefix → `path_no_lang` (don't use `remove_first: '/en'`) | Y |
| `assets/` | CSS/JS/img/`geo/`/`vendor/` (Leaflet); run `stamp_assets.py` after edit | Y |
| `family/`,`subfamily/`,`genus/`,`photos/` | 13+18+326 zh taxon pages + photo galleries | GEN |
| `en/`,`es/` | 11 root pages + `basics/` + taxon/sp/photo pages | root=Y, taxon/sp=GEN |
| `basics/`,`_posts/` | `index.md`/`morphology.md` (src `_unpublished`); blog template `_tools/新文章模板.md` (blog archived 2026-11-26, README only) | Y |
| `data/`,`downloads/`,`dataset/` | public JSON / downloads / DOI archive (`metadata.json`/`CHANGELOG.md`/`README.md`/`LICENSE`=Y) | rest GEN |
| `list.md`,`stats.md`,`changelog.md`,`name-issues.md`,`isoptera-data.json`,`search-index.json`,`sitemap.txt`,`papers-index.json` | zh core pages + tree/search/sitemap/lit caches | GEN |
| `feed.xml`,`feed.json`,`opensearch.xml`,`robots.txt`,`favicon.ico` | feeds & site meta | Y |
| `_tools/`,`.github/workflows/` | scripts/docs; CI (`pages.yml`/`validate.yml`/`publish-termite-names.yml`) | `*.py`=Y, wf=careful |
| `packages/termite-names/` | PyPI pkg + MCP from `api/v1/names.json` (`_tools/sync_termite_names_pkg.py`) | code=Y, `data/*.json`=N |
| `.sources/` | evidence ledger (`Sxxxx`, unpublished) | via `sources.py add` |
| `.library-vault/`,`_unpublished/` | fulltext vault (gitignored) + AES backup | `library-add`/`library_vault.py pack` |
| `未发布内容/`,`_pending_pages/`,`_drafts/`,`_inbox/`,`_reports/` | unpublished drafts/archived pages/worklists/reports | Y (unpub) |
| `_tmp/`,`_langsrc/`,`_site-zh\|en\|es/`,`_site/`,`.jekyll-cache/` | gitignored temp/build outputs (`_meta/PIPELINE.md` §5) | NO/ignore |
| `_meta/` | DATA-MAP / PIPELINE / LAYOUT / DOCS / SOURCES | Y (unpub) |
| `README.md`,`CONTRIBUTING.md`,`AGENTS.md`,`SITE-INDEX.md`,`llms.txt` | repo docs (`AGENTS.md`/`SITE-INDEX.md` excluded from sitemap) | Y |
| `现存等翅下目 …Comparison List.md` | 2026-10 legacy list (323g/3,004sp; site=326/3,021); scripts read `## 参考文献` only | refs only (`sitemap: false`) |

## 2. Page → Source
| page | zh | en | es | gen / deps |
| --- | --- | --- | --- | --- |
| `/` | `index.md` | `en/index.md` | `es/index.md` | manual; JSON-LD `_includes/dataset-jsonld.html` |
| `/list/` | `list.md` | `en/list.md` | `es/list.md` | `build_list_index.py` (`taxonomy.json`+`list_index_blocks.json`+`taxon_prose/`) |
| `/{en,es}/list/sections/` | — | `en/list/sections.md` | `es/list/sections.md` | same |
| `/list/name-issues/` | `name-issues.md` | `en/name-issues.md` | `es/name-issues.md` | `build_name_issues.py`→`_data/name_issues.json`; `assets/name-issues.js` |
| `/search/` | `search.md` | `en/search.md` | `es/search.md` | `assets/search-page.js`+Pagefind+`search-index.json` |
| `/papers/` | `papers.md` | `en/papers.md` | `es/papers.md` | `assets/papers.js`+`_data/papers/`+`papers-index.json` |
| `/identify/` | `identify.md` | `en/identify.md` | `es/identify.md` | `build_id_index.py` (`_data/id_key/`+`fauna_keys.json`+`fauna_measurements/`)→`data/id-*.json`; `assets/identify.js` |
| `/stats/` | `stats.md` | `en/stats.md` | `es/stats.md` | `build_taxonomy_data.py` |
| `/data/` | `data.md` | `en/data.md` | `es/data.md` | manual + `build_taxonomy_data.py`→`data/*.json` |
| `/download/` | `download.md` | `en/download.md` | `es/download.md` | manual; lists `downloads/` |
| `/blog/` (archived 2026-11-26) | — | — | — | moved to `_pending_pages/blog/` |
| `/changelog/` | `changelog.md` | `en/changelog.md` | `es/changelog.md` | `build_changelog.py` (`dataset/CHANGELOG.md`) |
| `/guestbook/` | `guestbook.md` | `en/guestbook.md` | `es/guestbook.md` | Giscus |
| `/basics/` | `basics/index.md` | `en/basics/index.md` | `es/basics/index.md` | manual |
| `/basics/morphology/` | `basics/morphology.md` | `en/basics/morphology.md` | `es/basics/morphology.md` | manual (draft in `未发布内容/`) |
| `/family/<id>/` | `family/<id>.md` | `en/family/<id>.md` | `es/family/<id>.md` | `build_taxonomy_pages.py` |
| `/subfamily/<id>/` | `subfamily/<id>.md` | `en/subfamily/<id>.md` | `es/subfamily/<id>.md` | `build_taxonomy_pages.py` |
| `/genus/<id>/` | `genus/<id>.md` | `en/genus/<id>.md` | `es/genus/<id>.md` | `build_taxonomy_pages.py` |
| `/species/<slug>/` | `_species/<slug>.md` | `en/species/<slug>.md` | `es/species/<slug>.md` | FM manual; body `build_species_body.py` |
| `/photos/…/` | `photos/{family,subfamily,genus,species}/<id>.md` | `en/photos/…` | `es/photos/…` | `build_photo_pages.py` |

URL/anchor rule: taxon/sp paths from `_data/taxonomy.json` `id` / `_species/<slug>.md` `slug`; non-taxonomic anchors registered in `_tools/checklist_headings.py`.
