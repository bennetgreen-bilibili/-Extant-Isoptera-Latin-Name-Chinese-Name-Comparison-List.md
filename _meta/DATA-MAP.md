# _data/ Map
> roles: `S`=source(edit) `D`=derived(script) `C`=cache(manual net refresh) `CFG`=config. `_data/`: 31 top-level files + 16 shard dirs (no aggregate JSON). Ref: `_tools/data_shards.md`.

## 1. Sources (S / CFG)
| path | content | target |
| --- | --- | --- |
| `taxonomy.json` | clade→family→subfamily→genus (`id`/zh/la/parent) | taxon pages,`/list/`,`data/`,`stats`,`sitemap` |
| `taxon_prose/` | family/subfamily prose+figs (3-lang, by lang/rank/id) | family/subfamily pages,`/list/sections/` |
| `list_index_blocks.json` | `/list/` H1/intro/browse/refs (3-lang) | `list.md` (3-lang) |
| `i18n.yml` | UI strings (`zh-CN`/`en`/`es`, 95 keys ea) | all templates |
| `translation_glossary.yml` | abstract translation glossary | `/papers/` |
| `translations_en/`,`translations_es/`,`translations_vi/`,`translations_fr/`,`translations_pt/`,`translations_de/`,`translations_ja/`,`translations_ar/`,`translations_hi/` | 9-lang morphology+fauna (`meta.json`+mirrored shards) | taxon/species pages |
| `etymology/` | genus+epithet etymology (`meta.json`+`genera/`+`epithets/`) | genus/species pages |
| `genus_sources/` | per-genus morphology sources (lit/pages) | genus footnotes, worklist |
| `taxon_literature/` | per-taxon lit entries (by rank) | genus/family lit blocks |
| `morphology_genera/` | genus morphology (245, 1/genus) | genus pages |
| `morphology_species/` | species morphology (400, 1/sp) | species pages |
| `fauna_families.json`,`fauna_genera.json`,`fauna_keys.json` | *Fauna Sinica* family/genus desc+keys (unsharded) | taxon pages |
| `fauna_species/` | *Fauna Sinica* sp desc (genus dir/sp file) | species pages |
| `fauna_measure_terms.json`,`fauna_measurements/` | measurement terms (single) + values (by genus) | species measure table |
| `taxonomy_images.json` | family/subfamily own figs | taxon hero imgs |
| `phylogeny.json` | tree data (page deferred) | `_includes/phylogeny.html` |
| `name_issue_reviews.json` | manual review flags | name-issues board |
| `fulltext_hosts.json` | OA fulltext host allowlist | `fetch_fulltext.py` |
| `ai_chat.yml` | BYOK AI toggle `enabled` | bubble,`/search/`,`assets/ai-byok.js` |
| `name_aliases.json` | zh common→accepted slug (seed; full via `_tools/build_name_aliases.py` Wikidata) | AI alias,`api/v1/name_aliases.json` |
| `place_names_es.yml` | EN→ES place names (exact segment) | `build_distribution_es.py`,es sp,`distribution.es` |
| `place_names_vi.yml` | EN→VI place names (exact segment) | `build_distribution.py` (CI-only `distribution_vi.json`) |
| `place_names_fr.yml` | EN→FR place names (exact segment) | `build_distribution.py` (CI-only `distribution_fr.json`) |
| `place_names_pt.yml` | EN→PT place names (exact segment) | `build_distribution.py` (CI-only `distribution_pt.json`) |
| `place_names_de.yml` | EN→DE place names (exact segment) | `build_distribution.py` (CI-only `distribution_de.json`) |
| `place_names_ja.yml` | EN→JA place names (exact segment) | `build_distribution.py` (CI-only `distribution_ja.json`) |
| `place_names_ar.yml` | EN→AR place names (exact segment) | `build_distribution.py` (CI-only `distribution_ar.json`) |
| `place_names_hi.yml` | EN→HI place names (exact segment) | `build_distribution.py` (CI-only `distribution_hi.json`) |
| `occurrence_exclusions.json` | bad GBIF occs (key+evid+reason; sp `slug`/genus `genus_id`) | `build_occurrence_geojson.py`,`_tools/apply_geo_exclusions.py` |
| `analytics.yml` | GoatCounter (`count_url` empty=off) | footer |
| `id_key/` | ID key (`characters/`,`geo_adjacency.json`,`genera/`) | `build_id_index.py`→`data/id-*.json`,3-lang `/identify/` |

## 2. Derived (D, do not edit)
| file | gen | out/use |
| --- | --- | --- |
| `species_by_genus.json`,`species_by_family.json`,`species_by_subfamily.json` | `build_genus_index.py` | taxon sp lists |
| `name_issues.json` | `build_name_issues.py` | board (= `data/name-issues.json`) |
| `changelog.json` | `build_changelog.py` | `/changelog/` (3-lang) |
| `photo_taxa.json` | `build_photo_pages.py` | taxa with photo pages |
| `subfamily_maps.json` | `build_occurrence_geojson.py` | subfamily map index |
| `distribution_es.json` | `build_distribution_es.py` | `slug`→ES dist (page+meta) |
| `morphology_traits/` | `_tools/morphology/build_traits.py` | `slug`→caste×trait verbatim; API `morphology` & `api/v1/morphology/<trait>.json` |
| `morphology_coverage.json` | `_tools/build_morphology_coverage.py` | home coverage (`data/morphology-coverage.json`=full gap list) |
| `occurrence_summary.json` | `build_occurrence_geojson.py` | family/genus/sp map index+counts |
| `build.json` | `stamp_assets.py` | CSS/JS `?v=` hash |
| `taxonomy_crosswalk.json` | `_tools/build_taxonomy_crosswalk.py` (manual) | taxonomy crosswalk (genus from `name_issues.json`) |
| `fulltext_manual.json` | `_tools/fetch_fulltext.py` | manual fulltext list |

## 3. Cache (C)
| path | gen | required follow-up |
| --- | --- | --- |
| `authority_links/` | `.github/workflows/build_authority_links.py` | `build_name_issues.py --write`, commit `data/name-issues.json` |
| `bsf_links/` | `.github/workflows/build_bsf_links.py` | same |
| `papers/` | `.github/workflows/build_papers.py` (`papers_refresh.yml`) | `build_papers.py --write`→`papers-index.json` |
| `species_photos/` | `.github/workflows/build_species_photos.py` | `build_photo_pages.py` (in regen) |
| `references.json` | `build_references.py` (src: root list `## 参考文献`) | `build_dataset.py --write` |

## 4. Outside `_data/`
| path | gen | content |
| --- | --- | --- |
| `isoptera-data.json` | `build_taxonomy_data.py` | full tree JSON (type sp/dist/ssp/links) |
| `data/index.json`,`data/*.json` | `build_taxonomy_data.py` | public JSON by clade/family/subfamily |
| `search-index.json` | `build_search_index.py` | search index (+pinyin/trad in CI) |
| `papers-index.json` | `build_papers.py` | 326 genera paper cache (offline fallback) |
| `sitemap.txt` | `build_sitemap_txt.py` | plain URL list (`sitemap.xml` via jekyll-sitemap) |
| `downloads/*.zip`,`downloads/*.csv` | `build_dataset.py`,`build_dwca.py`,`build_name_issues.py` | downloads |
| `CITATION.cff`,`.zenodo.json`,`dataset/*` | `build_dataset.py` | archive+citation metadata |

## 5. Shards (`_data/<dataset>/`)
- Status: `python _tools/data_shards.py --status`. Verify: `data_shards.py --verify-all` (needs untracked `_tmp/shard_orig/`; CI checks dir+count only).
- Python API: `_tools/shard_io.py` → `load(name)`, `save(name, root)`, `exists(name)`, `buckets(name, root)`. Never hand-build paths.
- Edit target shard only; never rebuild aggregates. New `_data/` top-level dir must register in `_meta/*.md` or `SITE-INDEX.md` (`python _tools/build_ai_index.py --check`).

| dataset | shard path | unit | n |
| --- | --- | --- | --- |
| `morphology_species` | `_data/morphology_species/<genus>/<slug>.json` | 1 sp morph | 401 |
| `fauna_species` | `_data/fauna_species/<genus>/<slug>.json` | 1 sp fauna | 435 |
| `fauna_measurements` | `_data/fauna_measurements/<genus>/<slug>.json` | 1 sp meas | 255 |
| `morphology_genera` | `_data/morphology_genera/<genus>.json` | 1 genus morph | 245 |
| `genus_sources` | `_data/genus_sources/<genus>.json` | 1 genus src | 326 |
| `taxon_literature` | `_data/taxon_literature/<rank>/<id>.json`+`meta.json` (`rank`:`family`/`subfamily`/`genus`/`species`) | 1 taxon lit | 287 |
| `etymology` | `_data/etymology/meta.json`,`genera/<genus>.json`,`epithets/<init>.json` | genus/epithet | 353 |
| `taxon_prose` | `_data/taxon_prose/<lang>/<families\|subfamilies>/<id>.json` | 1 fam/subfam | 94 |
| `translations_en`/`translations_es`/`translations_vi`/`translations_fr`/`translations_pt`/`translations_de`/`translations_ja`/`translations_ar`/`translations_hi` | see `_tools/data_shards.md` §2 | mirror src shard | 2634 ea |
| `papers` | `_data/papers/meta.json`+`genera/<genus>.json` | 1 genus papers | 327 |
| `species_photos` | `_data/species_photos/meta.json`+`species/<genus>.json` | `{la:…}`/genus | 79 |
| `authority_links` | `_data/authority_links/meta.json`+`taxa/<genus>.json` | 1 genus auth | 327 |
| `bsf_links` | `_data/bsf_links/meta.json`+`name_map/<genus>.json` | 1 genus BSF | 327 |

Locate (`<genus>`=lowercase `taxonomy.json` id; `<slug>`=last URL seg):
- sp `/species/<slug>/`: `genus_id` from `_species/<slug>.md` → `_data/<ds>/<genus_id>/<slug>.json` (`morphology_species`/`fauna_species`/`fauna_measurements`)
- genus `/genus/<id>/`: `_data/morphology_genera/<id>.json`,`_data/genus_sources/<id>.json`; subdirs `genera/`(`papers`),`species/`(`species_photos`),`taxa/`(`authority_links`),`name_map/`(`bsf_links`)
- fam/subfam: `_data/taxon_prose/<lang>/<families|subfamilies>/<id>.json`; lit `_data/taxon_literature/<family|subfamily|genus|species>/<id>.json`
- etymology: `_data/etymology/genera/<id>.json`; `_data/etymology/epithets/<init>/<epithet>.json`
