# 现存等翅下目（白蚁）拉丁学名—中文正名对照名录（站点）

多页结构化的 GitHub Pages 站点，线上地址 <https://termite-extant-isoptera.org/>（自定义域名，DNS 托管在 Cloudflare）。将本目录内全部文件放入仓库根目录即可。

## 页面
| 文件 | 页面 |
|---|---|
| `index.md` | 首页：简介（作者/版本/引用格式）+ 页面导航 + JSON-LD |
| `list.md` | 名录索引（`/list/`）：搜索框（中文/拉丁名/次异名/拼音/繁体检索）+ 分类框架说明 + 按科浏览 + 支系—科两层索引 + 页末参考文献；逐条名录已下沉到科／亚科／属页面 |
| `basics/index.md` | 白蚁基础知识索引（`/basics/`）：入口页，只列形态篇，附用法与分类口径说明；三语（`en/basics/index.md`、`es/basics/index.md`） |
| `basics/morphology.md` | 形态篇（`/basics/morphology/`）：形态学器官与部位的中文名、拉丁/英文名与识别要点，按品级、头、胸、腹、兵蚁、内部器官分组，附命名与异名对照及文献出处；三语（`en/basics/morphology.md`、`es/basics/morphology.md`） |
| `_pending_pages/basics/biology.md` | 生物学篇（`/basics/biology/`）：品级发育、筑巢、食性与消化共生、生活史、社会行为、防御、生态功能，附文献；三语（`_pending_pages/basics/en/biology.md`、`_pending_pages/basics/es/biology.md`）；**2026-11-15 起从站点移除**，恢复步骤见 `_pending_pages/basics/README.md` |
| `search.md` | 全文搜索：全站全文检索页（Pagefind 静态索引，含名录、物种页、统计与数据；支持 `?q=` 预填） |
| `papers.md` | 文献检索：按拉丁名/中文名/多个关键词检索 OpenAlex + Crossref，默认限定白蚁（等翅目）文献，自动合并次异名，显示摘要，摘要可机器翻译成中文 / English / Español，导出 GB/T 7714 / BibTeX / RIS；三语 |
| `stats.md` | 统计：科/亚科/属级物种数统计表 |
| `name-issues.md` | 命名差异：名录索引页下一级（`/list/name-issues/`），把本站名与 GBIF / Catalogue of Life / BSF 的对照结果整理成可筛选清单（名称差异 / 匹配存疑 / 覆盖缺口），支持按类型、来源、关键词筛选与每页 50 条分页，附 CSV 与公开 JSON |
| `data.md` | 数据：机器可读结构化数据（JSON）清单，按支系/科/亚科列出全部 22 个文件并逐文件链接 |
| `api.md` | API v1（`/api/`）：只读静态 JSON 接口，按学名、中文名、异名、属名或 slug 读取；含匹配语义、字段表与 Python / R / Excel / curl 示例；三语 |
| `download.md` | 下载：自动列出 `downloads/` 文件夹内的全部文件，供直接下载 |
| `guestbook.md` | 留言：Giscus 留言板（GitHub 账号登录） |
| `changelog.md` | 版本记录（`/changelog/`）：从 `dataset/CHANGELOG.md` 生成，逐版本列出变更；可订阅 `changelog.atom` |
| `en/*.md` | 英文版：与上表一一对应的 13 个页面（`en/index.md` … `en/papers.md`、`en/api.md`、`en/changelog.md`，permalink `/en/…/`） |
| `es/*.md` | 西班牙语版：与上表一一对应的 13 个页面（`es/index.md` … `es/papers.md`、`es/api.md`、`es/changelog.md`，permalink `/es/…/`） |

> 生物学篇（原 `/basics/biology/`、`/en/basics/biology/`、`/es/basics/biology/`）自 2026-11-15 起从站点移除：三个页面已移到 `_pending_pages/basics/`，基础知识索引页与形态篇不再链接它；需要恢复时按 `_pending_pages/basics/README.md` 操作。

> 系统发育树页面（原 `/phylogeny/`、`/en/phylogeny/`、`/es/phylogeny/`）自 2026-11-02 起暂缓发布：三个页面已移到 `_pending_pages/phylogeny/`，`_data/phylogeny.json`、`assets/phylogeny.js`、`assets/phylogeny.css`、`_includes/phylogeny.html` 与三语文案（i18n 的 phylogeny 段）仍保留；等新论文发表后按 `_pending_pages/phylogeny/README.md` 恢复即可。

> 博客页面（原 `/blog/`、`/en/blog/`、`/es/blog/`）自 2026-11-26 起从站点移除：三语博客页与 `_posts/` 下唯一一篇文章已移到 `_pending_pages/blog/`，导航栏、首页卡片、搜索页与检索提示里的博客入口一并撤下；文章布局 `_layouts/post.html`、`_config.yml` 的 `_posts` defaults、`feed.xml` 与 `feed.json` 仍保留。需要恢复时按 `_pending_pages/blog/README.md` 操作。

> 分布图与文献不再是独立页面：**分布图**内嵌在每个科页、亚科页与属页的标题下方（每个物种页另有该种自己的种级地图）；**77 条参考文献的 Crossref / DOI 增强视图**内嵌在名录索引页底部（`#references-doi`）。原来的 `/distribution/`、`/references/` 三语页面已移除。

## 多语言（中文 / English / Español）
- 三种语言一套模板：`_layouts/default.html` 读页面 front matter 的 `lang`（`zh-CN` / `en` / `es`）决定语言前缀、导航、页脚与语言切换；页面路径去掉 `/en`、`/es` 前缀后同构，`hreflang` 与语言切换链接都由它推导。
- 界面文案唯一来源：`_data/i18n.yml`（导航、页脚、页头副标题、语言切换名、回到顶部、页头品牌）。**新增一门语言**只需：① 这里加一个语言键；② `_config.yml` 加 `title_xx`（页头主标题）；③ 建 `xx/` 目录下与根目录一一对应的页面（`lang: xx` + `permalink: /xx/…/`）。模板、hreflang、语言切换、sitemap 脚本都不用改（`build_sitemap_txt.py` 会自动收录新目录）。
- 页面标题：标签页 `<title>` 只显示本页语言（各页 front matter 的 `title`）；页头显示双语标题——主行＝本页语言（`title_zh` / `title_en` / `title_es`），副行＝另一语言（中文页→英文，英文页→中文，西语页→英文），副行只出现在页头。
- 物种页 `_species/`、`en/species/`、`es/species/` 三语各一页（见下文「物种页」），每页只放本语言内容；文章目录 `_posts/` 随博客封存（2026-11-26 起没有文章，见 `_pending_pages/blog/README.md`）；恢复后文章只有中文，不显示语言切换（English/Español 切到 `/en/blog/`、`/es/blog/`），标题为中文标题。
- 名录索引与译文页：三语 `/list/`（`list.md` 563 行、`en/list.md` 与 `es/list.md` 各 565 行，锚点集合三语同构）只承担索引职能；科／亚科正文的英译、西译同时写进各语言的科页（`/en/family/…`、`/es/family/…`），并在 `/en/list/sections/`、`/es/list/sections/` 保留合订本（各 466 行）。这 5 个页面全部由 `_tools/build_list_index.py` 从 `_data/taxonomy.json`、`_data/list_index_blocks.json`、`_data/taxon_prose/` 确定性生成，**不要手改**；改分类层级改前者，改索引页导语／按科浏览／参考文献改中者，改科亚科正文改后者。描述性段落为机器翻译初稿，建议母语者校对后再定稿。
- 分类页与物种页按语言拆成独立页面（2026-11-12 起）：科／亚科／属／物种四类都是「一语言一页」——中文 `/family/<id>/`、英文 `/en/family/<id>/`、西文 `/es/family/<id>/`（subfamily / genus / species，以及各单元的 `…/photos/` 图片页同构）。页内只有本语言正文，不再出现 `.fact-en` / `.fact-es` 小字或 `EN —` / `ES —` 段；front matter 带 `single_lang: true`（物种页另带 `layout: species` + `species_page: true`）。生成器 `.github/workflows/build_taxonomy_pages.py`、`build_species_body.py`、`build_photo_pages.py` 一次写三份；页内译文取自 `_data/translations_en/` / `_data/translations_es/`（顶层键 meta / morphology_genera / morphology_species / fauna_families / fauna_genera / fauna_species / fauna_keys，键与原数据文件一致），某条译文缺失时该小节整块省略、页首挂 `<aside class="lang-note">` 单语提示（`page.translation_pending`），**不回退中文**。译文覆盖率与数字对账：`python _tools/translations_merge.py --all --check-only`；页面契约（三语齐备 / permalink / 无三语残留 / 外文页无中文句子 / 站内链带语言前缀）：`python _tools/check_lang_pages.py --ci`。

## 结构化数据（按类群拆分）
- 页面：`data.md`（/data/，列出全部文件及白蚁科 18 亚科的逐文件链接）
- 入口：`data/index.json`（分类树 + 全部文件清单）
- `data/mastotermitidae.json`、`data/teletisoptera.json`、`data/kalotermitidae.json`、`data/neoisoptera-excl-termitidae.json`
- `data/termitidae/*.json`（白蚁科 18 亚科，逐亚科文件）
- `isoptera-data.json`（整棵分类树的单文件版，含模式种、分布、亚种）与 `stats.md` / `en/stats.md` / `es/stats.md`（三语统计页）：由 `_tools/build_taxonomy_data.py` 从 `_data/taxonomy.json` + `_species/` 确定性生成，可 `--check` 校验；`data/index.json` 的计数与文件字节数也由同一脚本维护
- `search-index.json`（检索索引，供名录索引页与科 / 亚科 / 属页的检索框使用，含名字与产地字段；由 `.github/workflows/build_search_index.py` 从 `_data/taxonomy.json` 与 `_species/` front matter 生成，见下文「站内检索与开源组件」）
- API：`api/v1/index.json`（版本/许可/端点）、`api/v1/names.json`（名称 → 分类单元查找表，含接受名、异名、中文名、属/科/亚科）、`api/v1/taxonomy.json`（分类层级与计数）、`api/v1/species/<slug>.json`（3089 条物种记录）、`api/v1/genus/<slug>.json`（326 个属的成员明细，含每条分布）；由 `_tools/build_api.py` 确定性生成，文档见 `api.md` 三语版

## 归档数据集与 DOI（dataset/）
- 生成脚本：`.github/workflows/build_dataset.py`（只用标准库，确定性输出，可 `--check`）。产物：
  - `dataset/data/isoptera-checklist.csv`：3089 行逐条表，20 列（Darwin Core 风格列名，含中文正名、模式产地、分布中英、次异名；支系不单列，见分类树 JSON）
  - `dataset/data/isoptera-taxonomy.json`：完整分类树（支系—科—亚科—属—种/亚种，含各级计数与页面链接）
  - `dataset/data/isoptera-synonyms.csv`、`isoptera-counts.csv`（归档包不含参考文献清单，书目见站点 `/list/` 页末）
  - `dataset/datapackage.json`（字段字典）、`dataset/datacite-metadata.xml`（DataCite 4.6 记录）
  - `dataset/README.md`（其中 AUTO / DOI 两个标记区块由脚本自动填充，标记外手写内容不受影响）、`dataset/LICENSE`、`dataset/CHANGELOG.md`、`dataset/CHECKSUMS.sha256`
  - `downloads/isoptera-checklist-v<版本>.zip`：可直接上传 Zenodo 的归档包（downloads 页自动列出）
  - 仓库根 `CITATION.cff`（GitHub 仓库页「Cite this repository」按钮）与 `.zenodo.json`（Zenodo GitHub 集成）
- 元数据唯一来源：`dataset/metadata.json`（标题、描述、作者、关键词、许可、DOI、相关标识符、来源）。
- ChecklistBank 发布副本：Dataset Key `317064`，数据集页 <https://www.checklistbank.org/dataset/317064>；概念 DOI `10.48580/dh229`（始终指向最新版），版本 DOI `10.48580/dh229.v2`（对应 2026-12-11 导入的 DwC-A 快照）；机器可读元数据 <https://api.checklistbank.org/dataset/317064>。`dataset/metadata.json` 的 `checklistbank` 区块与 `relatedIdentifiers` 登记这两类 DOI 与链接，`.github/workflows/build_dwca.py` 据此生成 `dataset/dwca/eml.xml` 的 `alternateIdentifier`。
- 命令：`python .github/workflows/build_dataset.py`（自检）、`--write`（写入）、`--check`（校验仓库内产物是否最新）。
- **铸造成 DOI 后**：把 DOI 填进 `dataset/metadata.json` 的 `doi.version` / `doi.concept` 和 `_config.yml` 的 `dataset.doi` / `dataset.concept_doi`，再跑 `--write`。站内「引用与 DOI」区块、页脚 DOI 链接、`<link rel="cite-as">`、首页 JSON-LD 的 `identifier` 会自动出现，不需要改页面。
- 完整操作流程（Zenodo 预留 DOI 的先后顺序、GBIF checklist 二次发布、ScienceDB 国内路线、Google Dataset Search 收录、常见坑）：见 `_tools/数据集DOI与归档发布指南.md`。
- 逐步操作单（照抄的字段值、可复制命令、发布后验收脚本）：见 `_tools/Zenodo发布逐步操作手册.md`。

## 名称查询库：Python 包与 MCP 服务器（`packages/termite-names/`）
站点提供的静态名称查找表 `/api/v1/names.json` 另有一个自带数据的 Python 包，供脚本与 AI 客户端离线使用（零第三方依赖，Python ≥ 3.9）：

```bash
pip install ./packages/termite-names      # 发布后可直接 pip install termite-names
```

```python
from termite_names import lookup

m = lookup("Coptotermes formosanus")      # 拉丁学名 → 中文正名
m.found, m.zh, m.accepted_zh, m.page       # 台湾乳白蚁 / 台湾乳白蚁 / 物种页 URL
```

- `convert(...)` 批量转换（异名自动归一到接受名，未收录的行保留 `found: False`，不抛异常）；`search()` 按三语名或学名片段模糊查。
- 命令行：`termite-names lookup`、`termite-names convert names.txt --format csv|tsv|json`、`termite-names search`、`termite-names info`。
- MCP 服务器 `termite-names-mcp`（stdio、零依赖）：暴露 `lookup_name` / `convert_names` / `search_names` / `dataset_info` 四个工具，可在 Claude Desktop、Cursor 等客户端里直接查名。
- 包内 `names.json` 由 `_tools/sync_termite_names_pkg.py` 从 `api/v1/names.json` 字节复制（已接进 `_tools/regen_all.sh`，CI 用 `--check` 守住漂移）；单元测试 `python -m unittest discover -s packages/termite-names/tests`。
- 发布：打 `termite-names-v*` 标签触发 `.github/workflows/publish-termite-names.yml`（PyPI Trusted Publishing，仓库里不存 token）。用法、R 读法、许可与引用格式见 `packages/termite-names/README.md`。

## 站内检索与开源组件

站点用到的开源检索 / 统计 / 分发组件都不需要数据库或后端服务：

### 1. 名录检索：拼音 + 繁体（`.github/workflows/build_search_index.py` + `assets/search.js`）
- 索引 `search-index.json` 由脚本从 `_data/taxonomy.json`（支系—科—亚科—属的层级与顺序）与 `_species/` front matter（种、亚种、中文名、次异名）生成，**确定性输出**，可用 `--check` 校验。条目按版面顺序排列：支系 → 科 → 该科的亚科 → 亚科下属 → 该科直属属 → 属内种 → 种后紧跟其亚种。
- 字段：`l` 拉丁名、`z` 中文名、`r` 阶元、`h` 锚点、`f` 所属科中文名（结果里显示「哪个科」）、`s` 次异名、`p` 物种页 slug，以及四个产地字段：`dz`（分布中文）、`de`（分布英文）、`t`（模式产地）、`sl`（异名模式产地），再加上三个可选增强字段：`py`（拼音连写，如 `daerwenaobaiyi`）、`pi`（拼音首字母）、`zt`（繁体写法）。产地字段取自 `_species/` front matter 的 `distribution_zh` / `distribution_en` / `type_locality` / `synonym_localities`，只写进种与亚种条目（属 / 亚科 / 科条目没有自己的产地）。
- 增强字段由 CI 安装 **pypinyin**（拼音）与 **OpenCC**（简→繁）后在构建时补上：`pip install pypinyin opencc-python-reimplemented`。本地未装依赖时脚本自动跳过增强字段照常生成基础索引（不报错），所以仓库内的 `search-index.json` 是基础版；部署版由 CI 重新生成。
- 前端 `assets/search.js` 依次匹配：拉丁名 / 中文名 / 次异名 / 繁体 / 拼音全拼 / 拼音首字母；无结果时给出「在全站全文搜索中查找」的跳转入口。命令：`python .github/workflows/build_search_index.py [--write|--check|--no-enrich]`。

### 1.1 中转页局部检索：科 / 亚科 / 属页（`assets/taxon-search.js`）
- 科、亚科、属页顶部各有一个检索框，只在本页登记的分类单元里过滤同一份 `search-index.json`：读 `.taxon-search` 的 `data-anchors`，与条目的 `h`（种 / 亚种的 `h` 是所属属的锚点 id）求交，得到本页范围。
- 检索字段：拉丁名 / 中文名 / 次异名，加上 `dz` 分布中文、`de` 分布英文、`t` 模式产地、`sl` 异名模式产地。空格分隔的多个词按 **AND** 处理（如「澳大利亚 引入」）；结果里显示命中的字段名并高亮命中片段，最多列 40 条。名字命中排在产地命中之前，紧凑拉丁匹配（`amitermesabruptus`）仍然有效。
- 框的 HTML 由 `.github/workflows/build_taxonomy_pages.py` 的 `search_box()` 生成，页面里的这一段不要手改；`_layouts/default.html` 在 `page.taxon_search` 为真时加载该脚本。
- 索引体积：加入四个产地字段后由约 470 KB 增至约 875 KB（gzip 后约 70 KB → 172 KB），浏览器只在首次输入时取一次，故仍用单文件、不分片。

### 2. 全文搜索：Pagefind（`.github/workflows/pages.yml` + `assets/search-page.js`）
- [Pagefind](https://pagefind.app/) 在 Jekyll 构建**之后**扫描 `_site` 生成静态索引 `_site/pagefind/`（CI 步骤：`pip install "pagefind[extended]==1.5.2"` → `python -m pagefind --site _site`）。
- 必须用 **extended** 版：普通版不带中文/日文分词，中文检索效果差。
- 页面 `search.md` / `en/search.md` / `es/search.md` 的 front matter 里有 `pagefind: true`，`_layouts/default.html` 据此加载 `/pagefind/pagefind-ui.css`、`pagefind-ui.js` 与 `assets/search-page.js`；`bundlePath` 与 `baseUrl` 都带上站点 `baseurl`，因此站点部署在子路径下也能用。
- 本地预览（`jekyll serve`）没有跑 Pagefind，搜索页会显示「索引尚未生成」的回退提示，其余功能不受影响；不生成索引时代码不会报错。
- 索引产物不进仓库（由 CI 生成、随 artifact 部署），因此仓库不变大。
- 物种页的「同属其他种」内链区块带 `data-pagefind-ignore`：它只用于站内抓取路径，**不进全文索引**。该区块每页最多列 40 个同属学名 / 中文名，一旦进索引，每个物种页都「含有」整属的种名，搜一个种名就会带出同属一大片无关页面。`_tools/check_site.py` 第 15 项会在该属性被误删时拦下。

### 3. 访问统计：GoatCounter（已启用，站点代码 `bennetgreen`）
- 开源、无 Cookie、可自托管的访问统计，面板：<https://bennetgreen.goatcounter.com>。
- 配置在 `_data/analytics.yml`，两个字段对应 goatcounter.com 给出的官方片段：`count_url` → `data-goatcounter="https://bennetgreen.goatcounter.com/count"`，`script_src` → `src="https://gc.zgo.at/count.js"`。**把 `count_url` 置空即停用**，页面完全不输出统计脚本。
- `count_local: true` 时才统计本地预览（默认 `false`，线上不受影响）。自托管时把两个字段改成自己的域名即可。
- 统计脚本只上报页面路径、不写 Cookie；如需向访客明示，可在页脚或独立页面加一句声明。

### 4. 引用与导出（`_includes/citation.html` + `assets/site.js`）
- 三个数据页（`data.md` / `en/data.md` / `es/data.md`）通过 `{% include citation.html %}` 插入「引用与导出」区块：GB/T 7714 风格与 BibTeX 各一段，带「复制」按钮（`setupCitations()`，含 `document.execCommand` 回退）；另有 CITATION.cff、DataCite XML、数据集 README 的导入入口。
- 文案与 DOI/版本号全部取自 `_config.yml` 的 `site.dataset`，铸造新 DOI 或改版本后无需改该文件。

### 5. 全局搜索浮层：Ctrl/⌘+K（`assets/search-widget.js`）
- 任何页面按 Ctrl/⌘+K（或点导航右侧搜索按钮）打开浮层，直接调 Pagefind 的 JS API（`/pagefind/pagefind.js`）异步搜索，Enter 打开第一条结果，Esc 关闭，另有「查看全部结果 → /search/?q=」。
- 索引不存在（本地 `jekyll serve`）时自动回退：不报错，浮层里只保留跳转入口。
- 浮层文案来自 `_data/i18n.yml` 的 `search_overlay_*` 三语 key，由 `_layouts/default.html` 以 data 属性传给脚本。
- 物种页的 `<main>` 与 `<h1>` 带 `data-pagefind-filter`（科 / 阶元）与 `data-pagefind-meta`（拉丁名 / 中文名），索引里可据此过滤与展示。

### 5.1 AI 问答：访客自带 API Key（可选层，`assets/ai-byok.js`）
- 配置在 `_data/ai_chat.yml`：只有一个开关 `enabled`。**`enabled: false` 即整层停用**——`_layouts/default.html` 不输出气泡按钮与对话窗、不加载脚本，`_includes/ai-chat-block.html` 也不输出 `/search/` 页的入口块，页面不留死按钮。
- 全站常驻：右下角气泡按钮（`_includes/ai-chat.html`）+ 原生 `<dialog>`；`/search/` 三语页面顶部另有一个入口块（`data-pagefind-ignore`，避免三语同文页面重复进索引）。两处按钮都由 `assets/ai-byok.js` 接管，打开同一个站内对话窗。
- 运行方式：访客在「设置」里选服务商并填**自己的** API Key。提问时浏览器先调 Pagefind 全站索引取相关页面（`import(base + '/pagefind/pagefind.js')`，与搜索页同一份索引），再按查询词把页面切成段落打分挑选（默认上限 10000 字符 / 12 段），把片段、站内记录连同问题直接发往所选服务商，流式显示回答，并在回答下按 `[n]` 列出出处。提示词要求只依据这些材料作答、材料里没有就直说；确需补充时只能加一段明确标注「（常识补充，非本站记录）」的简短常识，且不带引用编号。
- 站内数据直答（`api/v1`）：名称、属/科清单、统计与物种详情这类问题先走 `directAnswer()`——`names.json`（约 2.9 MB）只在疑似名称/统计问题时懒加载并在内存缓存，命中就按 `index.json` / `taxonomy.json` / `species/<slug>.json` / `genus/<slug>.json` 取记录（没有 Key 时直接拼回答，零 token、不经过模型），附页面与 API 来源；属级问句按大洲/区域词表过滤分布，列出全部成员并链到属页；物种问题支持「介绍一下 X」「X 长什么样」「X 属于哪个科」「X 有多大」「谁命名的」等自然语言问法，直接下发详情（含形态与量度，问大小时只列量度）；问题里带形态、图、习性等未识别限定词时不下发全属清单，转回检索流程；未命中的才回退上面的 Pagefind + 模型流程；填了 Key 时，直答查到的记录不直接显示，而是作为「权威片段」交给模型综合成自然语言回答（流式、附来源）；没有 Key 或模型调用失败时才显示直答模板，所以没 Key 也能查记录。名称解析支持中文正名、学名、异名（提示现用名）与歧义条目（列候选）。西语界面的 `distribution` 取站点生成的 `_data/distribution_es.json`（地名西语化，未收录片段保留英文；API 字段 `distribution.es` 同一来源）。
- 先拆解再检索：回退到模型流程时，先用同一把 Key 让模型把问题规划成 3–5 条检索式（中文名、拉丁名、英文术语混排）并判断需要哪类站内数据，并行跑 Pagefind 后按 URL 合并去重；命中片段少于 2 条时带着“哪些检索式没找到东西”再问一轮，最多重试一次；规划失败或没配 Key 时自动回退到本地同义词扩展（名称解析 + 去掉疑问词），不额外消耗额度。规划这一步是一次短的非流式请求，最终回答仍是流式。
- 形态特征直答：全物种的结构化形态记录在 `_data/morphology_traits/`（按兵蚁 / 工蚁 / 有翅成虫 / 若虫 × 13 类特性归档，句子逐字取自现有形态描述；没有来源的物种留空，不生成、不翻译）。它同时进入 API 物种记录的 `morphology` 字段与 `api/v1/morphology/<trait>.json`；问「哪些…前胸背板…」这类问题时先查特性索引，问句带限定语（如「前缘凹陷」）时按物种形态全文逐条匹配，命中就列原文句，不命中直接说明该范围内没有该描述；无限定语时列出全部符合条目，并逐条标注「种级 / 属征」——属征只说明该属，不能当作该种的自有特征。
- 服务商适配（`assets/ai-byok.js` 的 `PROVIDERS`）：OpenAI / DeepSeek / OpenRouter / 自建接口走 OpenAI 兼容的 `/chat/completions`；Anthropic 走 `/v1/messages`（带 `anthropic-dangerous-direct-browser-access: true`，浏览器直连的必需头）；Gemini 走 `:streamGenerateContent?alt=sse`（Key 放 `x-goog-api-key` 头）。模型 ID 是自由输入 + 常见值下拉，默认值只作示例；服务商对浏览器直连的 CORS 支持不完整时，状态行会给出可读提示。
- Key 存储：默认 `sessionStorage`（关标签页失效）；勾选「记住」才写 `localStorage`，可一键清除。Key 不写进 URL，也不上报本站；请求由浏览器直连服务商，本站不中转。
- 界面文案：`/search/` 入口块与对话窗标题/占位符/加载/失败提示走 `_data/i18n.yml` 的 `ai_chat_*` 六个三语键；对话窗内的设置、消息、来源等细粒度文案内置在 `assets/ai-byok.js` 的 `STRINGS`（三语，按页面 `data-lang` 取用）。
- 隐私边界：本地 Pagefind 查询全程在浏览器内；AI 层只把**检索到的站点片段、直答命中的站内记录 + 问题**发往访客自己选择的服务商，不经过本站服务器，也不发送全站内容。`search.md` / `en/search.md` / `es/search.md` 与 `llms.txt` 的措辞已按这条边界改写，改动时三语加 `llms.txt` 要一起改。
- 对话记录存在浏览器 `localStorage`（最近 60 条，含回答中的来源与引用；密钥不在此列），刷新后自动恢复，头部「清空对话记录」可删除；发给模型的是最近 6 条上下文。没有服务端存储。

### 6. 搜索词回流（GoatCounter 事件，无 Cookie）
- 名录检索框（`assets/search.js`）与全文搜索页（`assets/search-page.js`）在用户停手 1.5 秒、词长 ≥ 2 时上报一次 GoatCounter 事件（`path=/list?q=…` / `/search?q=…`, `event: true`），同词每次会话只报一次。
- 用途：知道读者实际在找什么（缺哪些中文名 / 异名），指导数据补全；不需要新服务、不写 Cookie。

### 7. 文献检索器：`/papers/`（三语，`assets/papers.js` + `.github/workflows/build_papers.py`）
- 页面：`papers.md` / `en/papers.md` / `es/papers.md`，permalink `/papers/`、`/en/papers/`、`/es/papers/`；导航「文献 / Papers / Artículos」进入。
- 检索：输入拉丁学名、中文名或**多个关键词**（空格分隔，全部匹配；短语加引号），浏览器直接查 **OpenAlex**（主）与 **Crossref**（辅，按 DOI/标题去重合并）。默认追加白蚁（等翅目 + 常见属名）范围过滤，避免关键词检索跑出无关文献；可取消「仅白蚁文献」，或勾选「全文检索」把关键词匹配扩大到全文。常见中英术语会自动互扩（分子↔molecular、系统发育↔phylogeny、肠道↔gut 等）。自动合并 `search-index.json` 里的次异名；可筛「仅中文文献 / 只看有摘要」，按相关度 / 最新 / 被引排序。
- 摘要：OpenAlex `abstract_inverted_index` 按词位置还原；Crossref JATS 摘要去标签补缺；单条缺摘要时可点「尝试获取摘要」再查 Crossref / Semantic Scholar。**只使用开放元数据，不抓出版社页面 / PDF，也不抓知网**；摘要版权归原作者 / 出版方，页面注明来源。
- 摘要翻译：结果卡带「目标语言（中文 / English / Español）+ 翻译摘要」控件，**纯前端直连 MyMemory**（CORS 开放、无密钥、单次 500 字符、按访客 IP 约 5000 字符/天）；按 420 字节分块翻译。**中英互译时用「名录 + 术语表」干预**：3428 条拉丁名⇄中文正名（含 905 个次异名）把学名遮蔽后还原，中文译文首现写成「中文名（拉丁名）」；`_data/translation_glossary.yml` 提供遮蔽术语（**含 90 条昆虫形态/解剖词**：head capsule→头壳、pronotum→前胸背板、antenna→触角、tarsus→跗节、gizzard armature→砂囊结构…；以及 fungus comb→菌圃 等）与中文错译纠正（工人→工蚁、殖民地→巢群、头舱→头壳，带原文守卫）。译文按「原文 + 方向 + 术语表版本」写入 `localStorage` 缓存。额度用尽依次回退站点邮箱额度与 Google 非官方接口，都失败时给 Google / Bing 外部翻译链接。可在 `#papers-app` 配 `data-translate-url`（+ `data-translate-key`）改用自建 LibreTranslate 兼容服务。
- 引用导出：每条结果可复制 GB/T 7714、BibTeX、RIS；外链预填 Google Scholar / CNKI / 万方 / 百度学术 / BHL / OpenAlex / Crossref。
- 缓存：`build_papers.py` 按 326 个属查询 OpenAlex（每属 12 条）并补 Crossref 摘要，生成 `_data/papers/`（物种页静态渲染）与公开副本 `papers-index.json`（`/papers/` 断网兜底）；两者字节一致，`--check` 离线校验。物种页「相关文献」显示本属 top 3 与完整摘要。
- 覆盖率：本次缓存 1540 条中 1053 条有摘要（68.4%），页面会明确显示「暂无摘要」并给出 DOI / OpenAlex / 外部平台链接；不保证 100%。
- 额度与回退：OpenAlex 无 API key 时按出口 IP 共享每日免费额度；额度用尽会 429，`build_papers.py` 自动回退 Crossref（摘要覆盖率会降低）。设置 `OPENALEX_API_KEY` 可走自己的额度；也可用 `--crossref-only` 直接只用 Crossref。
- 刷新：`python .github/workflows/build_papers.py --write`（只补缺失 / 过期）、`--force`（全部重查）、`--refresh --stale-days 180 --time-budget 300`；断点缓存在 `_tmp/papers-cache.json`（不提交）。方法、许可与限制见 `_tools/文献检索器说明.md`。
- 定时刷新：`.github/workflows/papers_refresh.yml` 每天 03:47 UTC 用 GitHub Secret `OPENALEX_API_KEY` 增量刷新（默认 30 天 / 300 秒预算），自动提交 `_data/papers/` 与 `papers-index.json` 并触发 Pages；手动触发可勾选 `force` 全量重查。**没有 key 时不要开启每日定时**（只会走 Crossref 回退，且 runner 共享 IP 仍可能 429）。

### 8. 系统发育树：`/phylogeny/`（暂缓发布）（三语，`assets/phylogeny.js` + `_data/phylogeny.json`）

> 状态：2026-11-02 起暂缓发布——页面未进入构建与 sitemap，源码在 `_pending_pages/phylogeny/`，数据与渲染代码保留，随时可恢复。
- 页面：`phylogeny.md` / `en/phylogeny.md` / `es/phylogeny.md`，permalink `/phylogeny/`、`/en/phylogeny/`、`/es/phylogeny/`；导航「系统发育树 / Phylogeny / Filogenia」进入；文案在 `_data/i18n.yml` 的 `phylogeny` 段。
- **拓扑与名称全部在 `_data/phylogeny.json`**：改数据即可改图（节点字段 `id/latin/zh/counts/note/uncertain/edgeUncertain/children`），页面与脚本不含硬编码分类信息；JS 注入 `window.PHYLOGENY`，`Phylo.buildLayout()` 计算布局，`Phylo.render()` 输出内联 SVG。
- 来源：Hellemans, S. et al. 2024, *Nature Communications* 15: 6724, Fig. 3（UCE 串联矩阵 + 多物种溯祖分析的总结分支图）；虚线对应文中「异常区」（拓扑不稳定）。
- 外群：树顶部加入 Cryptocercidae（Cryptocercus）作为外群——两篇论文均以 Cryptocercus 为外群（Song 2026 取 7 种），这样 Mastotermitidae 作为「其余白蚁的姐妹群」的位置一目了然，不会与树根混淆。
- 论文对照：节点可带 song 字段（ufb / status / note / note_en，status 取 agree / conflict / partial），记录 Song, Ji & Su 2026（*Genes* 17: 1310）三套线粒体矩阵（PCG_AA / PCG_NT123 / PCG_rRNA）的 UFBoot 与判读；工具栏「论文对照」视图按节点列出「Hellemans 2024 / Song 2026 / 判读」，树下方还有一行自动汇总（一致 / 冲突 / 部分）；悬停节点也会显示 Song 2026 的对应结论。
- 交互：支系名点击折叠/展开（含「折叠白蚁科」按钮）、名称「中文 + 拉丁 / 仅拉丁 / 仅中文」切换、**两种布局**（「按支序」= 逐节点展开的支序图；「按层级」= 支系/科/亚科三列对齐 + 阶元参考线）、**支持值显示开关**、树状/表格视图切换、打印（`@page` A4 横向）；类群名链接到对应页面——科 → `/family/<id>/`、亚科 → `/subfamily/<id>/`、属 → `/genus/<id>/`、支系 → `/list/#<id>`。无 JS 时给出前往名录索引的提示。
- 支持值：节点字段 `support`（`{ufb, lpp, scf}`）显示为「UFB 100 · sCF 64–64.9」等；无实测数值的节点用 `supportText: {zh, en}` 标注定性结论（如「单系 / monophyletic」），鼠标悬停与表格「支持值」列给出 `UFB / LPP / sCF` 全量文本。数值仅限 Hellemans et al. 2024 正文明确报告的节点。
- 备注双语：`note`（中文）与 `note_en`（英文）；中文页显示 `note`，英文/西语页显示 `note_en`（悬停提示与表格「备注」列同步本地化）。
- 校验：`assets/phylogeny.js` 同时以 CommonJS 导出（`buildLayout` 可在 Node 中单独测试）；布局断言（叶序单调、父节点 y 落在子节点范围内、名称不越界）见开发时的临时脚本；`sitemap.txt` 由 `build_sitemap_txt.py` 自动收录三语页面。


## 外部数据与增强视图（GBIF / Catalogue of Life / Wikidata / BSF / iNaturalist / Crossref）

在原有名录之外，站点把「外部数据」接进来：物种页增加外链与一致性提示，科／亚科／属页面内嵌分布图，名录索引页页末整合参考文献增强视图，每个物种页另有种级分布图，并输出更完整的结构化数据。所有外部数据都由 `.github/workflows/` 下的脚本抓取、缓存进仓库并随构建部署；**外部信息只用于外链、对照与展示，绝不写回 `_species/` 或站内分类数据**。

| 功能 | 生成脚本 | 数据缓存 | 页面/模板 |
|---|---|---|---|
| 其它数据库外链 + 一致性提示 | `.github/workflows/build_authority_links.py` | `_data/authority_links/` | `_includes/species-authority.html`、物种页、`/data/#authority` |
| 世界名录对照（Blattodea Species File） | `.github/workflows/build_bsf_links.py` | `_data/bsf_links/` + `_tools/bsf对照/工作表.csv` | 物种页「其他数据库」区块 |
| 开放图片图集与「全部图片页」（CC0 / CC BY / CC BY-SA / 公有领域） | `.github/workflows/build_species_photos.py` + `.github/workflows/crawl_species_photos_loop.py`（循环爬取，`.github/workflows/species_photos_crawl.yml` 每天自动跑）→ `.github/workflows/build_photo_pages.py` 派生 `/photos/` 页面 | `_data/species_photos/`、`_data/photo_taxa.json` | `_includes/species-gallery.html`、`_includes/taxon-photos.html`、`_layouts/photos.html`、PhotoSwipe 灯箱 |
| 分布图（GBIF occurrence → GeoJSON） | `.github/workflows/build_occurrence_geojson.py` | `assets/geo/{family,genus,species}/**` + `_data/occurrence_summary.json` | 科／亚科／属页面标题下方、物种页种级地图（`_includes/distribution-map.html`） |
| 文献增强（Crossref，可选 BHL） | `.github/workflows/build_references.py` | `_data/references.json`（+ 公开副本 `data/references.json`） | 名录索引页底部 `#references-doi`（`_includes/references.html`） |
| schema.org 实体图 | 模板内生成（无需脚本） | `_data/authority_links/`、`_data/bsf_links/` | `_includes/species-jsonld.html`、首页 Dataset JSON-LD |
| 分类树结构化数据 + 三语统计页 | `_tools/build_taxonomy_data.py` | 无（直接读 `_data/taxonomy.json` + `_species/` front matter） | `isoptera-data.json`、`data/index.json`、`data/*.json`、`stats.md` / `en/stats.md` / `es/stats.md` |
| API v1 静态 JSON | `_tools/build_api.py` | 无（读 `dataset/data/`、`_data/name_issues.json`、`dataset/metadata.json`） | `api/v1/`、`api.md` / `en/api.md` / `es/api.md` |
| 命名差异看板（名称差异 / 匹配存疑 / 覆盖缺口 + 逐对关系/方向/补录） | `.github/workflows/build_name_issues.py` | `_data/name_issues.json` + 公开副本 `data/name-issues.json`；人工核对备注 `_data/name_issue_reviews.json` | `/list/name-issues/` 及英/西语版、`downloads/isoptera-name-issues.csv`、`downloads/isoptera-synonym-pairs.csv`、物种页「其他数据库」区块（incoming / outgoing） |

| 覆盖情况（截至最近一次抓取） | 数量 |
|---|---|
| GBIF 可外链 / 共 3089 | 2963（95.9%；接受名 2955、异名 8、仅上级阶元 126） |
| Catalogue of Life 可外链 | 3008（97.4%%；接受名 3007、仅上级阶元 64、未收录 17） |
| Wikidata 条目（P225） | 2873（93.0%%） |
| 与两库接受名完全一致 / 带提示 | 2898（93.8%%） / 191 |
| Blattodea Species File 对照 | 有效名 2981、异名 1、待核对 61、未检索到 46（共 3089；抽查 20/20 页可通过） |
| 开放许可照片 | 206 个物种、3830 张（iNaturalist 3540 + Wikimedia Commons 290），物种页显示前 6 张、其余见 `/photos/` 图片页 |
| 参考文献（Crossref） | 47/77 条带 DOI，其中 47 条已按 DOI 取回 Crossref 记录；12 条有候选待人工核对 |
| 分布图 | 13 个科级 + 254 个属级 + 1,180 个种级 GeoJSON（`assets/geo/{family,genus,species}/`），87,075 条 GBIF 带坐标记录（访问日期 2026-10-28）；仅名录现生类群，化石种与 `FOSSIL_SPECIMEN` / `MATERIAL_CITATION` 记录已剔除 |

### 1. 其它数据库外链与「本站名 vs 外部接受名」一致性提示
- 每个物种页的「其他数据库」区块给出 GBIF Backbone、Catalogue of Life（ChecklistBank）、Wikidata、Blattodea Species File 的链接、状态（接受名/异名/存疑/未收录）与匹配置信度。
- **只提示、不改数据**：外部库把本站名视为异名时显示接受名与对方记录链接，并注明本站数据保持原样；与两库接受名一致时显示 ✔；仅模糊匹配或未收录时给黄色提示。
- GBIF 外链有门槛（`matchType=EXACT`，或 `FUZZY` 且 `confidence ≥ 95`，且阶元为种/亚种），避免把属级近似当成本种。
- 逐条对照表：`downloads/isoptera-authority-crossref.csv`（GBIF/COL ID、状态、接受名、Wikidata QID、差异标记），`/data/#authority` 有说明与下载入口。
- 方法与判定规则见 `_tools/外部权威库与一致性核对.md`。

### 2. 世界名录对照（Blattodea Species File）
- BSF（<https://cockroach.speciesfile.org>，已并入原 Isoptera Species File）覆盖蜚蠊与白蚁，含命名、文献、模式标本、分布与图片；站点由 TaxonWorks / TaxonPages（MIT）构建，可深链到 OTU：`/otus/<OTU>/overview`。
- 它没有稳定公开 API，因此采用**半自动**流程：脚本按学名自动匹配 OTU 并给出「自动匹配」徽章；人工核对工作表（`_tools/bsf对照/工作表.csv`）复核后 `--import` 回来才显示「已人工核对」。未检索到/不确定的条目也如实标注。
- 复核流程见 `_tools/bsf对照/操作说明.md`。

### 3. 开放图片图集（iNaturalist + Wikimedia Commons）
- 只收 **CC0 / CC BY / CC BY-SA / 公有领域（Public domain、PD-… 模板）**，逐张生成「作者 · 许可（链接） · 来源」署名；瀑布流版式、图注常显，PhotoSwipe 5（MIT，本地托管）灯箱，无 JS 时可点开原图。
- 图片热链回原站、不复制入库；没有符合许可的照片的物种不显示该区块。
- **有多少抓多少**：抓取侧已取消「每物种最多 6 张」的旧上限（现仅保留 `MAX_PHOTOS = 120` 作为单物种病态膨胀的安全阀），两个源都翻页取全。
- **三层呈现**：物种页只放前 6 张 + 「查看全部 N 张 →」；科／亚科／属页放跨种扁平预览 6 张 + 「查看全部 N 张 →」；`/species/<slug>/photos/`、`/genus/<id>/photos/`、`/subfamily/<id>/photos/`、`/family/<id>/photos/` 是完整图集——分类单元图片页按种分组、每种 6 张再链到该种图片页，避免白蚁科（1918 张 / 106 种）一次性铺满。
- **循环爬取**：`python .github/workflows/crawl_species_photos_loop.py --round-budget 900` 会一轮接一轮地补，每轮限时、轮间休息，连续几轮没进度就自动停；`_data/species_photos/` 本身就是断点缓存，随时可以中断。GitHub Actions 工作流 `.github/workflows/species_photos_crawl.yml` 每天 03:17 UTC 自动跑一次，也可以手动触发（可选只抓某个源、或忽略缓存重扫许可）。
- 公有领域文件常常没有作者信息，本站如实写「author not stated」而**不猜测作者**；细节与刷新方式见 `_tools/图片授权与署名说明.md`。

### 4. 分布图（GBIF occurrence → GeoJSON + Leaflet，内嵌在名录与物种页）
- 预生成 **科级 13 个、属级每个属、种级每个种** 的 1° 网格 GeoJSON（`assets/geo/{family,genus,species}/*.geojson`），科／亚科／属页面每个标题下方与每个物种页用**本地托管**的 Leaflet（BSD-2）渲染；地图只在滚动进视口时创建，不预取瓦片。
- 只统计本名录收录的现生类群：GBIF 中不属于本名录的物种（含全部化石种、琥珀化石）被排除，`basisOfRecord` 为 `FOSSIL_SPECIMEN` / `MATERIAL_CITATION` 的记录也被剔除——地图上不会再混入化石产地。
- 数据是「仅有记录」的 occurrence 聚合，不代表实际分布边界；每个属都取全 GBIF 中的带坐标记录（上限 30000 条作为安全阈值），采样偏差在名录索引页顶部「分布图怎么读」与 `_tools/分布图与瓦片使用政策.md` 中说明。
- 种级地图在种页面按需创建（不预取瓦片），因此即使 3000 多个种页也不会把公共瓦片当免费 CDN。

### 5. 文献增强（Crossref + 可选 BHL，已整合进名录索引页底部）
- 把名录文末 77 条参考文献按 DOI 补全为 Crossref 书目记录，生成 GB/T 7714 式、APA、Vancouver 三种引用与 BibTeX / RIS / CSL-JSON；原文没有 DOI 的条目**不臆造 DOI**，只给候选供人工核对。
- 增强视图直接内嵌在名录索引页底部（`#references-doi`），三语 `list.md` 各用 `{% include references.html %}` 引入，支持一键复制、导出 CSL-JSON；BHL 原始描述扫描为可选增强（需免费 `BHL_API_KEY`，见 `_tools/参考文献与DOI补全说明.md`）。
- 权威条目仍是名录索引页文末的编号列表（正文上标的 (1)…(77) 都指向它），增强视图只是它的展开。

### 6. 结构化数据（JSON-LD 实体图）
- 物种页输出 schema.org `Taxon`（含 `scientificName`、`taxonRank`、中文 `alternateName`、`parentTaxon`、`identifier`）与 `BreadcrumbList`；`sameAs` 指向 GBIF / Catalogue of Life / Wikidata / BSF 条目，`isPartOf` 指向首页的 Dataset 实体。
- 首页三语 `Dataset` JSON-LD 增加了固定 `@id`，因此 `Dataset ← isPartOf ← Taxon` 构成同一实体图，便于搜索引擎与学术聚合器识别。字段缺失（如没有 Wikidata 条目）时自动省略，不输出空数组。

### 7. 命名差异与待核对看板（/list/name-issues/）

- 位置：名录索引页（`/list/`）下一级，三语各一页；从名录索引页搜索框下方与每个物种页「其他数据库」区块底部进入。
- 内容：把 `_data/authority_links/` 与 `_data/bsf_links/` 里需要人工注意的对照结果整理成清单，按三类分组：**名称差异**（外部库把本站名当异名，给出接受名）、**匹配存疑**（模糊匹配 / BSF 多重候选）、**覆盖缺口**（仅上级阶元 / 未收录 / 未检索到）；当前 289 条，涉及 194 个种/亚种。
- 逐对归并（「把异名记录到对应的接收名下面」）：7 条名称差异整理成 **7 对「本站名 ↔ 外部库主张的接受名」**（同一对多库只算一次），逐对判定两件事：
  - **关系**：加词不同 = 「异名」0 对；同种异属（只是换了属）= 「组合差异」7 对——组合差异不算异名。GBIF 常把本站采用的属并入旧属、把本站名写成它认为的「接受名」，方向容易写反，所以不能一律按外部接受名归并。
  - **方向（接收名）**：逐库按**物种级**结论投票（仅上级阶元 / 模糊匹配 / 未收录都不计票）。真异名：没有任何库说本站名是接受名 → 外部接受名为接收名；组合差异：多数库采用本站名 → **本站名为接收名**，否则「方向待定」。当前 7 对里：外部名为接收名 0 对、本站名为接收名 6 对、方向待定 1 对（6 对存在库间分歧）。
  - 页末「名称差异逐对归并」表与 `downloads/isoptera-synonym-pairs.csv`（15 列）给出每对的关系、方向、各库判定与补录状态；物种页「其他数据库」区块按 incoming / outgoing 两侧列出（本种接收了哪些异名 / 外部库把本名放在哪个名字下）。数字随缓存刷新而变，页面与 `meta.counts` 为准。
- **补录规则与现状（当前 0 对）**：只有「真异名 + 方向明确为外部库名为接收名 + 至少两个分类数据库一致认定」（`recordable`）才允许补录；GBIF Backbone 对滞后组合仍标 ACCEPTED 时只作「方向有分歧」提示，不否决。此前看板标「已补录」的 3 对已在 2026.10.30 版**正式合并**（异名物种页删除，名录与各数据文件不再单列，命名人与模式产地并入接受名的次异名列表，`synonym_count` 各加 1），因此当前既无「可补录」也无「已补录」条目：
  - *Amitermes californicus* → *Amitermes wheeleri*（GBIF / CoL / BSF 一致）
  - *Coptotermes guizhouensis* → *Coptotermes formosanus*（CoL / BSF 一致；GBIF 仍标接受名）
  - *Nasutitermes dasyopsis* → *Nasutitermes nigriceps*（CoL / BSF 一致；GBIF 仍标接受名）
  「依外部权威库补录的异名」机制仍在（接受名 front matter 的 `authority_synonym_count` / `authority_synonyms` / `authority_synonym_localities` / `authority_synonym_sources`，来源代码 gbif/col/bsf），用于「异名另有独立记录、是否合并待定」的情形；正式合并后，异名只写进接受名的 `synonyms` / `synonym_localities`，`search-index.json` 仍可按异名命中接受名。原留待人工核对的 *Pericapritermes metatus* → *P. appellans metata* 已在同日按 CoL 的接受名改为亚种；另有 3 对组合差异（*Velocitermes aporeticus* → *Diversitermes aporeticus*、*Parvitermes mexicanus* → *Nasutitermes mexicanus*、*Parvitermes bacchanalis* → *Obtusitermes bacchanalis*）以及 *Megagnathotermes katangensis* → *Polyspathotermes katangensis*（CoL / BSF 接受该组合，GBIF Backbone 尚未收录）也按外部接受名改正，详见 `dataset/CHANGELOG.md`。
- **拼写变体与人工核对（当前 5 条）**：看板里的模糊匹配不一定是本站拼错——外部库可能少一个字母（*Cortaritermes silvestrii* → *silvestri*、*Niuginitermes variratae* → *variatae*、*Euhamitermes chhotanii* → *chhotannii*），或者 GBIF Backbone 尚未收录新名而把它模糊匹配到另一个有效种（*Incisitermes mariae* → *I. marianus*）；还有一条是外部库仍用旧组合（*Ruptitermes franciscoi* 被 GBIF 归为 *Anoplotermes franciscoi* 的同物异名，但后者只是 2015 年新组合的基础异名，并非独立物种）。这 5 条经与原始描述逐条核对，本站名正确、**不改名**；核对结论写进 `_data/name_issue_reviews.json`（`verified` / `note`），`build_name_issues.py` 生成看板时套用（页面与 CSV 标「已人工核对」并给出依据），不改站内分类数据，也不写回外部库缓存。详见 `_tools/外部权威库与一致性核对.md` 第 4.3 节。
- 交互：按类型与来源筛选、关键词检索（拉丁名 / 中文名 / 外部名 / 科名）、每页 50 条分页，状态写进 URL（`?group=&source=&q=&page=`）可分享；无 JS 时展示全部条目。
- 产物：`_data/name_issues.json`（页面用；`synonym_pairs` = 逐对关系/方向/票数，`species_authority` = 物种页 incoming/outgoing 索引，`synonym_of_slug` = 已补录异名的反查）、`data/name-issues.json`（公开副本，程序化访问）、`downloads/isoptera-name-issues.csv`（17 列，含外部记录 URL 与人工核对状态）、`downloads/isoptera-synonym-pairs.csv`（15 列，一行一对）。
- 生成：`python .github/workflows/build_name_issues.py [--write|--check]`，确定性输出，CI 在 Jekyll 构建前执行；脚本只整理缓存并**读取** `_species` 的 `authority_synonym_*` 判断哪些异名已补录，不改动任何站内分类数据（补录本身是直接编辑接受名的 front matter）。外链基址读 `_config.yml` 的 `external.*` 并去掉 YAML 行尾注释（否则「# + /<GBIF usageKey>」会被拼进 URL，页面上异名/接受名的链接会变成坏地址甚至破坏 HTML），`_tools/check_site.py` 也会校验产物里没有这类脏 URL。

### 外部数据的刷新与 CI
- 全部缓存已提交进仓库，构建时不需要现场抓 3000+ 次 API。CI 在 Jekyll 构建前：① 离线校验各缓存（`--check` / `--verify`，坏 JSON 会立刻暴露但不阻断部署）；② 对权威库外链做一次 ≤120 秒的「过期条目」增量刷新（失败不阻断部署，部署版可能比仓库缓存新）。
- 手动全量刷新（建议每月或换 Catalogue of Life 年度版本后执行）：
```bash
python .github/workflows/build_authority_links.py --write --refresh-all   # GBIF / COL / Wikidata
python .github/workflows/build_bsf_links.py --write --refresh            # Blattodea Species File（≈2 req/s）
python .github/workflows/build_species_photos.py --write --refresh       # iNaturalist + Commons
python .github/workflows/build_references.py --write                    # Crossref（可加 --bhl）
python .github/workflows/build_occurrence_geojson.py --write --refresh   # GBIF 分布图
```
- 各脚本都支持 `--check`（离线校验）与断点续跑；缓存文件变大是正常的（`_data/` 下最大的是权威库与图片缓存）。

## 订阅与分发（Atom / JSON Feed / OpenSearch / 版本记录）
- `feed.xml`（Atom，博客文章）与 `feed.json`（JSON Feed 1.1）由 Jekyll 页面模板直接输出（`permalink: /feed.xml`、`/feed.json`，`sitemap: false`），不依赖插件。博客封存后 `_posts` 为空，两个订阅源仍照常生成、只是条目为空；`_layouts/default.html` 的 `<head>` 不再写 `<link rel="alternate">`（恢复时按 `_pending_pages/blog/README.md` 加回）。
- `changelog.atom`：由 `_tools/build_changelog.py` 从 `dataset/CHANGELOG.md` 生成（确定性输出，`--check` 校验），逐版本列出归档变更；人读版在 `/changelog/`（三语，`_data/changelog.json` 驱动）。
- `opensearch.xml`：OpenSearch 描述文档，浏览器可把本站加为搜索引擎（检索地址 `/search/?q=…`）。
- `index.md`（三语）输出 `WebSite` + `SearchAction` JSON-LD（与已有 Dataset 实体并存），便于搜索引擎识别站内搜索框。

## 物种级引用与打印
- 物种页底部有「引用本种 / Cite this species」折叠块（`_layouts/species.html`），提供 GB/T 7714、BibTeX、RIS 三种字符串，一键复制；内容全部由 front matter + `site.dataset` 现场拼出，无需逐页生成。
- `assets/custom.css` 有完整 `@media print`：隐藏导航 / 页脚 / 搜索浮层 / 目录侧栏 / 地图控件 / 灯箱 / 分页控件，白底黑字、表格边框、标题与卡片避免跨页截断、正文外链后附 URL；打印前 `assets/site.js` 会展开引用折叠块。

## 可访性与贡献入口
- 每页首个元素是 `.skip-link`（跳到 `#main-content`），样式在 `assets/custom.css`；地图容器已有 `role` / `aria-label`。
- 每个物种页底部（`_includes/species-authority.html` 末尾，不依赖外部库是否匹配到该种）有「报告错误」入口，预填 GitHub Issue Form（`.github/ISSUE_TEMPLATE/name-correction.yml`）的标题与学名 / 中文名 / 页面 URL。
- `.github/PULL_REQUEST_TEMPLATE.md`、`CONTRIBUTING.md` 明确三语同步、生成脚本顺序与提交前校验。

## 校验与巡检（GitHub Actions）
| 工作流 | 触发 | 内容 |
|---|---|---|
| `validate.yml` | PR + push main | 跑 `_tools/check_site.py` 结构检查，再重跑全部生成脚本并用 `git status --porcelain` 断言「已提交产物与脚本输出一致」 |
| `pages.yml` 内的 `verify` job | deploy 后 | 线上抽查 14 个 URL（状态 200 + 关键内容，含 `/list/name-issues/`、`/changelog/`、`/feed.xml`、`/pagefind/pagefind.js`），失败即红 |
| `linkcheck.yml` | 每周一 cron + 手动 | Jekyll 构建后 lychee 两步：`--offline` 校验站内链接与锚点；在线检查外链（排除 iNat / 维基图床 / doi.org，见 `lychee.toml`）；失败开 issue |
| `a11y.yml` | PR + 每周一 cron | 构建后本地起服务，用 `@axe-core/cli` 扫首页 / 名录 / 物种页 / 搜索页；先 `continue-on-error` 观察 heading-order 基线 |
| `species_photos_crawl.yml` | 每天 | 图片循环抓取（原有） |

## 其它
- `_config.yml`：启用 jekyll-seo-tag 与 jekyll-sitemap
- **标题规则**：标签页 `<title>` 只显示本页语言，不做双语拼接；双语只出现在页头（主行 + 副行，见上文「多语言」）。因此各页 front matter 只需一个 `title`，不再有 `title_alt`。
- **数据校验闸门**：`_tools/check_site.py`（只读，纯标准库）检查三语索引页同构、层级页面齐备（每个科／亚科／属都有页面、属页列全该属物种）、索引内部锚点、面包屑锚点、批次计数（`_species` 页数 = 检索索引种/亚种条数 = sitemap 物种 URL 数）、sitemap 与 i18n、命名差异产物自洽、站点图标声明、front matter 是否为合法 YAML（解析失败时 Jekyll 会静默丢掉整块 front matter，页面标题退化成「H1 — 站点名」、permalink 丢失），并把「中文重名 / 缺分布」列为提醒。用法：`python _tools/check_site.py`（加 `--ci` 输出 GitHub Actions 注解）。`.github/workflows/validate.yml` 在 PR 与推送到 main 时运行它，并重新生成全部派生产物后用 `git status --porcelain` 断言「已提交的产物与脚本输出一致」；`pages.yml` 在构建前也跑一次结构检查，数据有错就不部署。
- `robots.txt`：允许主流搜索引擎与 AI 爬虫抓取，并声明两条 `Sitemap:`。2026-11-12 起站点用自定义域名 `https://termite-extant-isoptera.org`（Cloudflare 托管 DNS + GitHub Pages 自定义域名），站点位于域名根，`https://termite-extant-isoptera.org/robots.txt` 与其中的 sitemap 声明因此真正生效。仓库里**没有 `CNAME` 文件是正常的**：本站用自定义 GitHub Actions 工作流发布，GitHub 会忽略 CNAME 文件，域名在仓库 Settings → Pages 里填写。<!-- src:S0431 -->
- `sitemap.xml`：站点地图，由 jekyll-sitemap 插件在构建时自动生成（含全部页面、文章与物种页）；工具页（`dataset/`、`dataset/CHANGELOG.html`、`assets/vendor/leaflet/`、Google 验证文件、根目录那份中文长文件名单文件版）已在 `_config.yml` 的 `defaults` 里用 `sitemap: false` 排除，两种格式的 URL 集合因此一致（均为 11295 条）
- `sitemap.txt`：纯文本格式站点地图（每行一个绝对 URL，共 11295 条：三语各 3765 条 = 3295 个物种页（含 206 个 `/species/<slug>/photos/` 照片页）+ 470 个其他页面；Google/Bing 均支持该格式），由 `.github/workflows/build_sitemap_txt.py` 从仓库源文件生成，CI 在 Jekyll 构建前自动重跑（位于 `_inbox` 转换之后，故 `_inbox` 自动转成的文章也会收录进部署版）。增删页面/物种页后本地执行 `python .github/workflows/build_sitemap_txt.py` 同步，`--check` 只校验不写文件
- `llms.txt`：llmstxt.org 规范的站点说明
- `assets/search.js`、`assets/search-page.js`、`assets/ai-byok.js`、`assets/custom.css`：名录搜索框 / 全文搜索页 / AI 问答（自带 API Key）的气泡、对话窗与检索 / 站点样式

## 下载 / 留言
- **下载页**（`download.md` / `en/download.md`）：把要提供下载的文件放进仓库 `downloads/` 文件夹即可，页面用 Jekyll `site.static_files` 自动列出，无需改页面。占位文件 `downloads/.gitkeep` 可删除。
- **留言页**（`guestbook.md` / `en/guestbook.md`）：使用 Giscus（GitHub Discussions 留言）。
  1. 在仓库 Settings → General → Features 勾选 **Discussions** 并保存（仓库需为公开仓库）。
  2. 打开 https://giscus.app/ ，填写仓库 `bennetgreen-bilibili/-Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List.md`。
  3. 在 Discussion Category 里选择一个分类（如 General / Announcements）。
  4. 复制生成的 `data-category` 与 `data-category-id`，替换 `guestbook.md` 和 `en/guestbook.md` 中对应的占位值。

## 物种页（每个物种/亚种一个独立页面）
- `_species/*.md`：Jekyll 集合（collection），共 3089 个文件（3021 种 + 68 亚种），每个物种/亚种一页，URL 为 `/species/<slug>/`（slug 为拉丁学名小写、空格转连字符，如 `mastotermes-darwiniensis`）。
- **物种页三语各一页**：`_species/<slug>.md`（中文）、`en/species/<slug>.md`、`es/species/<slug>.md` 各一页，URL 分别为 `/species/<slug>/`、`/en/species/<slug>/`、`/es/species/<slug>/`（slug 为拉丁学名小写、空格转连字符，如 `mastotermes-darwiniensis`）。每页只放本语言正文，学名与中文正名并列在 H1；en/es 页带 `layout: species` + `species_page: true`、`single_lang: true`，不写 `lang_only`。三语名录页各自链到本语言的物种页。
- `_layouts/species.html`：物种页模板（面包屑 + 学名/中文正名 + 模式产地/分布速览 + 同属内链），全量按 `page.lang` 单语输出；面包屑与页内全部站内链接带本语言前缀（中文无前缀、`/en`、`/es`），页头语言切换器由 `_layouts/default.html` 自动给出。
- 物种条目住在属页：`genus/<属id>.md` 列出该属全部种与亚种，每个名字都链接到本语言对应的物种页；`family/<科id>.md`、`subfamily/<亚科id>.md` 逐级汇总。三语各有一批同构的属页与物种页，所以 `list.md` / `en/list.md` / `es/list.md` 只做索引，不再逐条列名。
- 在 `_config.yml` 中通过 `collections.species` 注册（`output: true`，`permalink: /species/:name/`）。
- 物种页正文由 `.github/workflows/build_species_body.py` 生成（见下文「物种页正文」）。
- 物种页底部有「同属其他种」内链区块：列出同属全部物种（最多 40 个，超出部分链接到 `/genus/<属id>/`），用于增加站内抓取路径；数据来自 `_data/species_by_genus.json`，由 `.github/workflows/build_genus_index.py` 在 CI 构建时自动重新生成。本地新增/改名物种后，先执行 `python .github/workflows/build_genus_index.py` 再构建。
- 如需新增/修改物种页内容，直接编辑对应 `_species/<slug>.md` 的正文（front matter 已含学名、中文正名、分类层级与模式种标记）。

## 物种页正文（自动生成）
- 生成器：`.github/workflows/build_species_body.py`。把 front matter（学名、中文正名、命名人年份、模式产地、分布、异名、依外部权威库补录的异名、亚种）+ `isoptera-data.json`（属内种数、模式属模式种）+ `data/index.json`（科/亚科计数、数据文件路径）写成每个物种页的正文：**摘要 / 分类位置 / 分布 / 次异名 / 亚种**（每页 800–3900 字，3089 条摘要句互不相同）。
- 内容只写在 `<!-- AUTO:BEGIN -->` 与 `<!-- AUTO:END -->` 两个标记之间。标记**外**的文字可以随意手写（生态习性、照片说明、考证），脚本永远不会覆盖。
- 三语版本由同一生成器一次写出：中文 `_species/<slug>.md`、英文 `en/species/<slug>.md`、西文 `es/species/<slug>.md`。三份都由脚本整篇写出，**不要直接手改** `en/species/`、`es/species/`；要补英文/西文内容请改 `_data/fauna_species/`、`_data/morphology_species/` 或 `_data/translations_en/` 与 `_data/translations_es/`（见「多语言」一节）。页内不再写 `class="fact-en"` / `class="fact-es"` 并列段落——那是拆分前的旧做法，`check_lang_pages.py` 会报错。
- 幂等：脚本重复运行零改动，因此更新数据后重新生成时，**只有源数据真正变了的页面才会产生 diff**。
- 用法：`python .github/workflows/build_species_body.py`（只统计、不写文件）、`--write`（写回 `_species/*.md`）、`--sample <slug>...`（打印生成结果）、`--check-idempotent`。
- CI 中位于 `pages.yml` 的「Build species page bodies」步骤，在 Jekyll 构建前执行，保证数据变更后正文同步。
- 生成内容完全来自仓库内已有字段，不做外部事实补全；分布、模式产地等地名沿用原始数据写法。
- 「次异名」一节的结构：原始文献次异名（`synonyms` / `synonym_localities` / `synonym_count`）在前，编号列表；若 front matter 另有 `authority_synonym_count` / `authority_synonyms` / `authority_synonym_localities` / `authority_synonym_sources`，再接一个「依外部权威库补录的异名」小节（项目符号列表，逐条给出模式产地与来源）。补录数据只影响该小节与检索索引，不改 `synonym_count`；2026.10.30 版已把此前 3 对「已补录」异名正式并入 `synonyms`（`synonym_count` 各加 1），当前没有只存在于该小节的条目。

## 搜索引擎收录推送（IndexNow）
- 根目录 `e2e5803b0bdbaf2841439d61209ca404.txt` 是 IndexNow 的 key 验证文件：文件名就是 key，内容也必须恰好是同一串 key。**不要改名、不要删、不要改内容**，否则 IndexNow 会拒收提交。
- `.github/workflows/indexnow.py` 在 `pages.yml` 的 `indexnow` job（`needs: deploy`）里执行：部署完成后读取线上 sitemap，把本次提交改动到的页面 URL 批量 POST 到 `https://api.indexnow.org/indexnow`（Bing / Yandex / Seznam / Naver / Yep 共享端点），让它们分钟级重新抓取。
- 默认只推送**本次改动涉及的 URL**（`--changed`，用 `git diff HEAD^` 映射：`_species/x.md → /species/x/`、`list.md → /list/`、`en/x.md → /en/x/`、`es/x.md → /es/x/`、`_posts/YYYY-MM-DD-标题.md → /blog/YYYY/MM/DD/标题/`…）。若改动涉及模板/配置（`_layouts/`、`_data/`、`assets/`、`_config.yml`），自动退化为提交整个 sitemap。
- 该 step 设了 `continue-on-error: true`：推送失败只会标黄，不会让部署失败。
- 手动执行：`python .github/workflows/indexnow.py --dry-run`（只解析不提交）、`--changed --dry-run`、`--sitemap <本地或线上 sitemap 路径>`。
- Google 不支持 IndexNow（sitemap ping 也已停用），Google 侧依靠 `sitemap.xml` + 站内链接 + 时间；百度/必应中国的站长平台 API 需要 token，暂未接入。
- Google 侧用 Search Console（`googleb89ba243d635e504.html` + meta 验证，已验证）；百度侧用 `baidu_verify_codeva-02OUrzqDJS.html`；**Bing 侧尚未验证**——在 Bing Webmaster Tools 里「从 Search Console 导入」最省事；若要改用元标记验证，把 BWT 给出的 `msvalidate.01` 值填进 `_config.yml` 的 `verification.bing`，`_layouts/default.html` 会自动输出该 meta 行（`verification.yandex` 同理）。导入或验证后补交 `https://termite-extant-isoptera.org/sitemap.xml` 并等待其重新抓取首页以刷新搜索结果里的站点图标（Bing 的 favicon 缓存更新通常要 1–4 周）。站点图标本身的声明与文件由 `_tools/check_site.py` 的 `check_favicon()` 守着。<!-- src:S0831 -->