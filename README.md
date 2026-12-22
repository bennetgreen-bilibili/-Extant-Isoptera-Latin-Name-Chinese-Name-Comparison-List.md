# 白蚁名录 — 现生等翅下目（Extant Isoptera）

现存等翅下目（白蚁）全部现生类群的三语（中文 / English / Español）静态站点与开放数据集，基于 Jekyll 构建并部署于 GitHub Pages。

- **线上地址**：<https://termite-extant-isoptera.org/>
- **收录范围**（2026.12.11 版）：13 科、18 亚科、326 属、3021 种、68 亚种
- **作者**：班奈特格林（bilibili）
- **Zenodo DOI**：版本 `10.5281/zenodo.25093898`｜概念 `10.5281/zenodo.23646835`
- **ChecklistBank**：Key `317064`｜概念 DOI `10.48580/dh229`｜版本 DOI `10.48580/dh229.v2`｜<https://www.checklistbank.org/dataset/317064>
- **许可**：数据 CC BY 4.0（[`dataset/LICENSE`](dataset/LICENSE)）；站内插图遵循各自原始许可（部分含 NC 限制）；代码与模板未单独声明许可。

## 三语与页面结构

站点以中文为根目录（`/`），English（`/en/`）与 Español（`/es/`）路径同构、共享同一套模板与 `_data/i18n.yml`：

| 页面 | 中文路径 | 内容 |
| --- | --- | --- |
| 首页 | `/` | 简介、版本/DOI、导航与 `Dataset` JSON-LD |
| 名录索引 | `/list/` | 分类框架、按科浏览、名录检索框与 77 条参考文献增强视图（`#references-doi`） |
| 分类与物种页 | `/family/` `/subfamily/` `/genus/` `/species/` | 单语言独立页面；含 GBIF 1° 网格分布图、外部数据库外链、开放许可照片页（`/photos/`） |
| 形态基础 | `/basics/morphology/` | 品级与形态器官的三语术语与识别要点 |
| 全文搜索 | `/search/` | Pagefind 静态全文检索（浏览器本地匹配）+ 可选自带 API Key AI 问答 |
| 文献检索 | `/papers/` | OpenAlex + Crossref 检索、次异名合并、摘要机翻与 GB/T 7714 / BibTeX / RIS 导出 |
| 统计 / 数据 / 下载 | `/stats/` `/data/` `/download/` | 各阶元物种数、按类群拆分的 JSON 文件、`downloads/` 归档包 |
| API v1 | `/api/` | 静态只读 JSON 接口文档与调用示例 |
| 命名差异 | `/list/name-issues/` | 与 GBIF / Catalogue of Life / Blattodea Species File 的对照差异清单 |
| 版本记录 / 留言 | `/changelog/` `/guestbook/` | 归档变更日志（订阅 `changelog.atom`）与 Giscus 留言板 |

> 已暂缓或移除的页面源码保留在 `_pending_pages/`（`basics/`、`blog/`、`phylogeny/`），恢复步骤见各自目录下的 `README.md`。

## 开放数据、API 与 Python 包

- **归档数据集**（[`dataset/README.md`](dataset/README.md)）：提供 `isoptera-checklist.csv`（3089 行）、`isoptera-taxonomy.json`、`isoptera-synonyms.csv`、`isoptera-counts.csv`、DataCite 4.6 元数据与 Zenodo 归档包 `downloads/isoptera-checklist-v2026.12.11.zip`。元数据唯一来源为 `dataset/metadata.json`。
- **结构化 JSON**：`data/index.json`（分类树与清单）、`data/*.json`（按支系/科及白蚁科 18 亚科拆分）、`isoptera-data.json`（单文件版）、`search-index.json`、`papers-index.json`、`data/name-issues.json`。
- **只读 API v1**（[`api.md`](api.md)）：`/api/v1/index.json`、`names.json`、`taxonomy.json`、`species/<slug>.json`、`genus/<slug>.json`、`morphology/<trait>.json`，静态托管、支持 CORS、无需密钥。
- **Python 包与 MCP 服务器**（[`packages/termite-names/README.md`](packages/termite-names/README.md)）：零依赖、离线可用的名称查询库 `pip install termite-names`（代码 MIT、数据 CC BY 4.0），附 CLI（`termite-names`）与 stdio MCP 服务器（`termite-names-mcp`）。

## 外部数据与核心特性

- **外部权威库对照**：物种页自动链接 GBIF Backbone、Catalogue of Life、Wikidata（P225）与 Blattodea Species File，只做接受名差异提示，不改写本站名录。
- **分布图与照片**：科／亚科／属页及物种页内嵌本地 Leaflet 渲染的 GBIF 1° 网格分布图（剔除化石记录）；iNaturalist 与 Wikimedia Commons 开放许可照片（CC0 / CC BY / CC BY-SA / PD）热链原站并逐张署名。
- **检索与 AI 问答**：支持拉丁名、中文名、次异名、拼音与繁体检索；Ctrl/⌘+K 唤起 Pagefind 全局浮层（本地执行）。可选的自带 API Key AI 问答直连访客选定的服务商（OpenAI / Anthropic / Gemini / DeepSeek / OpenRouter），本站不中转、不保存 Key。
- **SEO 与推送**：提供 `robots.txt`、`sitemap-core.xml`、分语言/类型 sitemap 分片、`sitemap.xml`、`sitemap.txt`、`llms.txt`、`feed.xml`、`feed.json`、`changelog.atom`、`opensearch.xml` 与 IndexNow 推送（根目录 `e2e5803b0bdbaf2841439d61209ca404.txt` 为 key 文件，勿删改）。

## 维护与快速入口

- **贡献指南**：[`CONTRIBUTING.md`](CONTRIBUTING.md)
- **AI / 维护者必读规则**：[`AGENTS.md`](AGENTS.md)
- **文件与脚本总索引**：[`SITE-INDEX.md`](SITE-INDEX.md)（另见 `_meta/`）
- **生成与校验**：
  ```bash
  bash _tools/regen_all.sh               # 按顺序重建全部派生产物
  python _tools/check_site.py --ci       # 结构、三语同构、计数与 sitemap 校验
  python _tools/check_liquid.py          # Liquid 模板语法检查
  python _tools/check_lang_pages.py --ci # 单语言页面契约检查
  python _tools/sources.py check --strict # 来源存档校验
  ```
- **CI 工作流**（`.github/workflows/`）：`validate.yml`（结构与产物一致性）、`pages.yml`（三语并行 Jekyll 构建、Pagefind 索引、部署与 IndexNow 推送）、`linkcheck.yml`（每周链接巡检，配置见 `lychee.toml`）、`a11y.yml`、`species_photos_crawl.yml`、`papers_refresh.yml`、`publish-termite-names.yml`。

## 引用格式

> 班奈特格林. (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》(2026.12.11 版) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25093898

分类框架参考 Krishna 等《Treatise on the Isoptera of the world》(2013) 与 Hellemans 等 (2024)；机器可读引用见 [`CITATION.cff`](CITATION.cff) 与 [`.zenodo.json`](.zenodo.json)。
