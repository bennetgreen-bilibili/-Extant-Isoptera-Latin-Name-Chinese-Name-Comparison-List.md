# AGENTS.md (AI-core)

Repo: extant Isoptera trilingual Jekyll site (`zh-CN` root, `en/`, `es/`), `https://termite-extant-isoptera.org`.

## Read Discipline (Zero Unrelated Reads)
Use `python _tools/locate.py` BEFORE `read_file` or search. Never scan `_langsrc/`, `_site*/`, `_tmp/`, `.jekyll-cache/`, or whole `_data/`.
- `locate.py` | `task <key>` | `species <kw>` | `taxon <id|kw>` | `bundle <slug>`
- `locate.py i18n <kw>` | `fm <slug>` | `json <rel> [dot.path]` | `src <Sxxxx|kw>`
- `locate.py outline <rel>` | `find <rel> <kw>` (then `read_file` ONLY that line range)
- `locate.py check [site|liquid|lang|index|sources|all]` (quiet; hides unrelated warnings)
- Domain docs (open on demand only): `_meta/{DATA-MAP,LAYOUT,PIPELINE,DOCS,SOURCES,RULES}.md`, `SITE-INDEX.md`.

## Red Lines
1. Edit sources only — never generated pages, `api/v1/`, `dataset/data/*`, `downloads/*.zip`, derived `_data/*.json`, or inside `<!-- AUTO:BEGIN -->..<!-- AUTO:END -->`.
2. `_data/<dir>/` is sharded: edit target shard only. Keep `zh-CN`/`en`/`es` & `_data/i18n.yml` synced. Public copy = facts only (no meta-guide prose).
3. Factual claims require `.sources/` record `Sxxxx` (`<!-- src:S0001 -->`, verbatim excerpts only, never fabricate, never commit full texts). Read `_meta/SOURCES.md` before `sources.py` ops.
4. Temp files on Windows: `_tmp/`, never `/tmp`. New `_data/*`, `build_*.py`, `_tools/*.md`, `_reports/**/*.md` must be registered (`locate.py check index`).
