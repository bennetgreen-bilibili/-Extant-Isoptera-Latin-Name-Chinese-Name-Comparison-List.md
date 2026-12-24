# SITE-INDEX (AI-compact)

> **Use `python _tools/locate.py` instead of reading this file or scanning the repo.**
> Details live in `_meta/` (open only when needed):
> `DATA-MAP.md` (`_data/` roles & shards) · `LAYOUT.md` (dir map & page→src) · `PIPELINE.md` (20-step regen & build) · `DOCS.md` (docs registry) · `SOURCES.md` (source archive protocol).
> Companion: `AGENTS.md` · `CONTRIBUTING.md` · `README.md` · `llms.txt`.

Site: `https://termite-extant-isoptera.org` · Jekyll + GitHub Pages · `zh-CN` root / `en/` / `es/` · CC BY 4.0 · DOI `10.5281/zenodo.25093898` (concept `10.5281/zenodo.23646835`).

Never scan: `_langsrc/`, `_site*/`, `_tmp/`, `.jekyll-cache/`.
Never hand-edit derived files or inside `<!-- AUTO:BEGIN -->..<!-- AUTO:END -->`.
Registry check: `python _tools/build_ai_index.py --check` (`SITE-INDEX.md` + `_meta/*.md`).

<!-- AUTO:INDEX:BEGIN -->
| 项目 | 数量 |
| --- | --- |
| 支系 / 科 / 亚科 / 属 | 6 / 13 / 18 / 326 |
| 种 / 亚种 / 记录合计 | 3021 / 68 / 3089 |
| 物种页 `_species/*.md` | 3089 |
| 科页 / 亚科页 / 属页（中文） | 13 / 18 / 326 |
| `_data/` 顶层文件 | 38 |
| `_data/` 分片目录（数据集 / 分片文件） | 16 / 14816 |
| `build_*.py` 脚本（`_tools/` + `.github/workflows/`） | 29 |
| 说明文档（`_tools/*.md` / `_reports/**/*.md`） | 13 / 16 |

> 数字由 `_tools/build_ai_index.py --write` 从 `_data/taxonomy.json`、`_species/`、各页面目录与文件系统直接统计，改完数据请重跑 `_tools/regen_all.sh`。
<!-- AUTO:INDEX:END -->
