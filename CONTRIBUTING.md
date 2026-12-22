# 贡献指南（Contributing）

本仓库为「白蚁名录 — 现生等翅下目」三语（中文 / English / Español）Jekyll 静态站源码。完整维护约束、工具查表与红线规则见 [`AGENTS.md`](AGENTS.md)，文件与脚本索引见 [`SITE-INDEX.md`](SITE-INDEX.md) 和 `_meta/`。

## 只改源文件

不要手改派生产物（`list.md`、`en|es/list*.md`、`family|subfamily|genus/*.md`、`en|es/` 物种与分类页、`stats.md`、`api/v1/`、`data/*.json`、`isoptera-data.json`、`search-index.json`、`sitemap*`、`changelog.*`、`name-issues.md`、`dataset/data/*`、`downloads/*.zip`），也不要改 `_species/*.md` 中 `<!-- AUTO:BEGIN -->`..`<!-- AUTO:END -->` 之间的内容。

| 内容 | 源文件 |
| --- | --- |
| 分类层级 | `_data/taxonomy.json` |
| 科／亚科正文（三语） | `_data/taxon_prose/` |
| 名录索引导语、按科浏览、参考文献 | `_data/list_index_blocks.json` |
| 物种 front matter（学名、中文名、分布、异名等） | `_species/*.md` |
| 界面文案（三语 key 须一致） | `_data/i18n.yml` |
| 数据集元数据 / 许可 | `dataset/metadata.json`、`dataset/LICENSE` |

## 来源存档（`.sources/`）

所有事实性论断均须对应 `.sources/` 记录（正文用 `<!-- src:S0001 -->` 标注）。操作前先读 `_meta/SOURCES.md`。

```bash
python _tools/sources.py list
python _tools/sources.py add --json _tmp/sources.json
python _tools/sources.py check --strict
```

## 生成与校验

改完源文件后运行全量重建（幂等，顺序与 CI 一致）：

```bash
bash _tools/regen_all.sh
```

提交前必跑：

```bash
python _tools/check_site.py --ci       # 结构、三语同构、计数、sitemap、i18n
python _tools/check_liquid.py          # Liquid 语法（含 comment 块内部）
python _tools/check_lang_pages.py --ci # 改模板/语言页时必跑
```

- 外部缓存脚本（`build_authority_links.py`、`build_bsf_links.py`、`build_species_photos.py`、`build_references.py`、`build_occurrence_geojson.py`）仅在需要刷新时手动运行；刷新 `authority_links` / `bsf_links` 后必须重跑 `.github/workflows/build_name_issues.py --write` 并一并提交。
- 改动 `dataset/CHANGELOG.md` 或 `dataset/LICENSE` 也会使 `downloads/*.zip` 过期，需重跑 `build_dataset.py --write`。
- `main` 推送会自动重建并提交过期产物；PR 保持严格闸门，须自行提交最新产物。
- 模板中勿新增 `site.pages` / `site.documents` / `site.species` 遍历，也勿整体 `assign` 大型 `_data` 哈希（三语切片与渲染性能约束，详见 `_meta/`）。

## Issue 与 PR

- 命名 / 分布 / 异名 / 拼写纠错：使用 Issue 模板「命名与分布纠错」，附原始文献 DOI 或 GBIF / CoL / BSF 链接。
- 数据引用与使用问题：使用模板「数据使用提问」。
- PR 请勾选模板自检项，数据改动请附文献依据；公共页面文案只写事实与术语，不写面向读者的元导读。

## 许可

- **数据**：CC BY 4.0（全文见 [`dataset/LICENSE`](dataset/LICENSE)）。
- **插图**：各自遵循原始许可（部分含 NC 限制），引用前核对署名与来源。
- **代码与模板**：未单独声明许可；复用样式或脚本前请先开 Issue 说明。
