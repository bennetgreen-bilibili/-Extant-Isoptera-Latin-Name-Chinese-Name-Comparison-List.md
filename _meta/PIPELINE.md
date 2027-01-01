# Pipeline, Checks & Local Build

## 1. Regen Chain (`bash _tools/regen_all.sh`, fixed order, idempotent)
| # | script | in → out |
| --- | --- | --- |
| 1 | `_tools/extract_taxon_data.py --check` | verify `taxonomy.json`/`taxon_prose/`/`list_index_blocks.json` |
| 2 | `_tools/build_list_index.py` | 3 sources → `list.md`,`en/list.md`,`es/list.md`,`*/list/sections.md` |
| 3 | `_tools/build_taxonomy_data.py --write` | `taxonomy.json`+`_species` → `isoptera-data.json`,`data/`,3-lang `stats.md` |
| 4 | `build_genus_index.py` | `_species` → `_data/species_by_{genus,family,subfamily}.json` |
| 5 | `build_species_body.py --write` | `_species` FM → sp body+`en/species/`+`es/species/` |
| 6 | `build_photo_pages.py` | `species_photos/` → `photos/` 3-lang+`photo_taxa.json` |
| 7 | `build_taxonomy_pages.py` | `taxonomy.json`+`taxon_prose/`+`_species` → `family/`,`subfamily/`,`genus/` 3-lang |
| 8 | `build_sitemap_txt.py`+`build_sitemap_core.py`+`build_sitemap_shards.py` | `sitemap.txt`, `sitemap-core.xml` (all home and list pages plus translated taxonomy), `sitemap-species-<lang>.xml`, `sitemap-taxonomy.xml`, `sitemap-pages.xml` |
| 9 | `build_search_index.py --write --no-enrich` | → `search-index.json` (basic; CI enriches) |
| 10 | `build_dataset.py --write` | → `dataset/`,`downloads/*.zip`,`CITATION.cff`,`.zenodo.json` |
| 11 | `_tools/build_dwca.py --write` | `dataset/data/*` → `dataset/dwca/`+DwC-A zip |
| 12 | `_tools/build_changelog.py --write` | `dataset/CHANGELOG.md` → 3-lang `changelog.md`,`changelog.atom`,`_data/changelog.json` |
| 13 | `build_name_issues.py --write` | cache+`_species` → `_data/name_issues.json`,`data/name-issues.json`,CSV |
| 14 | `_tools/build_distribution_es.py` | `_species` `distribution_en`+`_data/place_names_es.yml` → `_data/distribution_es.json` |
| 14b | `_tools/build_distribution.py` | CI-only: `_species` `distribution_en`+`_data/place_names_<lang>.yml` → `_data/distribution_<lang>.json` (gitignored except `es`) |
| 14c | `_tools/build_lang_taxon_pages.py` | CI-only multithreaded: `_species`+`distribution_<lang>.json` → `<lang>/{species,genus,subfamily,family}/*.md` (gitignored, 3,446 pages/lang) |
| 15 | `_tools/morphology/build_traits.py --write` | morph DB → `_data/morphology_traits/` (3089 slugs, verbatim) |
| 15b | `_tools/build_morphology_coverage.py --write` | morph DB → `_data/morphology_coverage.json`,`data/morphology-coverage.json` |
| 16 | `_tools/build_api.py --write` | `dataset/data/*`+`_data/name_issues.json`+`_data/morphology_traits/` → `api/v1/` (names,tax,3089 sp,13 traits) |
| 17 | `_tools/sync_termite_names_pkg.py` | `api/v1/names.json` → `packages/termite-names/` (`--check` for drift; `data/*.json` DO NOT EDIT) |
| 18 | `_tools/stamp_assets.py` | `assets/*.{css,js}` hash → `_data/build.json` |
| 19 | `_tools/check_lang_pages.py --ci` | 3-lang parity/mixed-lang/internal link prefixes |
| 20 | `_tools/build_ai_index.py --write` | refresh `SITE-INDEX.md` counts |

Extra checks: `python _tools/build_distribution_es.py --check`; `python _tools/morphology/build_trait_index.py --check`.

## 2. Manual Scripts (not in regen; network)
| script | use |
| --- | --- |
| `build_authority_links.py`/`build_bsf_links.py` | refresh GBIF/CoL/Wikidata/BSF cache |
| `build_papers.py` | refresh `/papers/` OpenAlex (`papers_refresh.yml`) |
| `build_species_photos.py` | fetch open-license photos |
| `build_references.py` | enrich `## 参考文献` via Crossref/DOI/BHL |
| `build_occurrence_geojson.py` | GBIF 1° grid maps (skips `_data/occurrence_exclusions.json`) |
| `_tools/apply_geo_exclusions.py` | `--check`/`--write`: apply exclusions to 4 map layers+`occurrence_summary.json` (idempotent) |
| `_tools/build_taxonomy_crosswalk.py` | taxonomy crosswalk |
| `_tools/build_id_index.py` | `--write`/`--check`: `_data/id_key/`+`fauna_keys.json`+`fauna_measurements/` → `data/id-core.json`,`data/id-modules/*.json`,`data/id-species/*.json` |
| `_tools/fetch_fulltext.py` | fetch legal OA fulltext |
| `_tools/library_scan.py`/`_tools/library_vault.py` | library scan / encrypted backup |

## 3. Checks
| cmd | checks |
| --- | --- |
| `python _tools/check_site.py --ci` | 18 structural/data checks + shard layout (JSON,3-lang,pages,counts,sitemap,i18n,name-issues,JSON-LD) |
| `python _tools/data_shards.py --status` | 14 shard dirs/counts/no residual aggregates |
| `python _tools/check_liquid.py` | Liquid syntax (pairs,args,comments) |
| `python _tools/check_lang_pages.py --ci` | 3-lang missing pages/mixed lang/link prefixes |
| `python _tools/sources.py check --strict` | source archive (id,quote,`used_in`,`src:` refs) |
| `python _tools/check_publish_surface.py --tracked` | no unpublishable files tracked (pdf/docx/log/`未发布内容/`) |
| `python _tools/translations_merge.py --all --check-only` | translation coverage & numbers |
| `python _tools/tr_pack.py {export,import,status} <lang>` | new-language translation via web Gemini packs (`_tmp/tr/packs/<lang>/`), then `translations_merge.py --all --langs <lang>` |
| `python .github/workflows/build_dataset.py --check` | archive matches source |
| `python _tools/build_api.py --check` | `api/v1/` matches data |
| `python _tools/build_ai_index.py --check` | `SITE-INDEX.md`+`_meta/*.md` counts & registry |

## 4. Local Build (Windows Jekyll 3.10: `cd` first)

Python tools read `_config.yml` with PyYAML. The `langs` list sets the build matrix. Set `taxon_translated` only for languages with their own published taxonomy and species pages. Other full languages use generated fallback pages, excluded from sitemaps and alternate links. The language menu still links to available pages.

The Pages workflow runs `python _tools/sitemap_dates.py --output _tmp/prep/lastmod.json` with Git history and passes `--lastmod-json _tmp/prep/lastmod.json` to both the core generator and the final merge. Dates use the last commit for each clean page source. A shallow clone, missing history or local edits leave affected dates unset. The offline regeneration omits dates to keep output reproducible. The final XML must match the exact URL set in `sitemap.txt`.

```bash
python _tools/make_lang_sources.py
cd _langsrc/zh && jekyll build --destination ../../_site-zh   # en / es same
cd ../.. && python _tools/merge_lang_sites.py
```
Pre-commit gate: `check_site.py --ci` + `check_liquid.py` + `sources.py check --strict` green; generated outputs committed (CI checks `git status --porcelain` empty).

## 5. Build Artifacts (gitignored, regenerable, DO NOT read/search)
`_langsrc/`, `_site-zh|en|es/`, `_site/`, `.jekyll-cache/`, `_tmp/` (rebuild via `make_lang_sources.py`).
Keep inside `_tmp/`: `_tmp/vault.key` (vault key), `_tmp/shard_orig/` (pre-shard JSON for `data_shards.py --verify-all`).
