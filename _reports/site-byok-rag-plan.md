# 站内 BYOK 问答（RAG）升级方案

> 目标：把本地 RAG PoC 上验证过的检索/答题能力，搬到站点现有「访客自带 Key」问答层（`assets/ai-byok.js`），
> 不新增服务端、不托管密钥、不改发布形态（GitHub Pages 静态托管）。
> 本文只写方案与改动清单，**不含代码改动**；落码前需先定 §6 的两个取舍。

## 1. 现状盘点（结论：不是从零部署）

站点已经有一套完整的前端 RAG，跑在访客浏览器里：

| 能力 | 现实现（`assets/ai-byok.js`） | 说明 |
| --- | --- | --- |
| 全站检索 | `retrieve()` L648：`pagefind.search()` → 取前 8 页 → `pickPassages()`（L612）按段落打分挑片段 | 检索索引由 Pagefind 在构建时生成，已随站发布 |
| 上下文预算 | `CONTEXT_CHARS = 8000`、`MAX_PASSAGES = 10`、`MAX_RESULTS = 8`（L30–32） | 片段合计约 8000 字符，按段落切分 |
| 实体路由 | `namesMap()` L971（`api/v1/names.json`，11,486 条）+ `resolveName()` L1082（规范化后最长匹配）+ `dataQuery()` L1075（先判断是不是数据题） | 学名/中文名/异名/属名都能直连 |
| 事实直答 | `speciesAnswer` L1182、`genusAnswer` L1195、`familyAnswer` L1225、`globalAnswer` L1261、`synonymAnswer` L1276、`ambiguousAnswer` L1288，由 `directAnswer` L1302 分发 | 直答**不调模型**，直接由 `api/v1` 渲染 HTML，天然无幻觉 |
| 模型问答 | `ask()` L875：直答未命中 → `retrieve()` → 片段编号 → 调所选服务商 | 支持 OpenAI / Anthropic / Gemini / DeepSeek / OpenRouter / 任意 OpenAI 兼容端点（`PROVIDERS` L120） |
| 提示词 | `SYSTEM_PROMPT` L112，5 条英文规则：只用片段、片段里没有就直说、`[n]` 标注、同语言作答、250 词以内 | 缺「部分应答」「计数只信 API」「列表必须列全或注明截断」 |
| 引用展示 | `attachSources()` L508，模型答案后附来源列表 | 只展示，不校验 |
| 三语 | `STRINGS`（界面）+ `DATA_STRINGS`（直答，L975 起） | zh-CN / en / es 三套 key 必须同步 |

发布形态：无服务端、无中转；访客 Key 存 `sessionStorage`（勾「记住」才进 `localStorage`），提问时由浏览器直连所选服务商。
CORS 实际约束：OpenAI / DeepSeek / OpenRouter 允许浏览器直连；Anthropic / Gemini 走各自官方 API（现实现已按此处理）。

## 2. 本地 PoC（`Documents/rag-termite/rag.py`）与站上对照

| 能力 | 本地 PoC | 站上 | 可否移植 |
| --- | --- | --- | --- |
| 属级列表 | 30 条 + 大洲/国名过滤（`CONTINENTS` 展开 + `dist_tokens` 整词匹配） | 20 条、**无分布过滤**、仅按拉丁前缀筛 | ✅ 需补数据（见 §4 P1） |
| 计数纪律 | `stats_block()` 注入【名录数据库计数】+ 规则「数量题只按它答」 | `globalAnswer()` 只在无实体命中时触发，且模型路径可能自算 | ✅ 提示词 + 路由两处都要改 |
| 答案校验 | `validate()`：抓 `[slug]`、`*斜体*` 学名回别名表，输出中拉错配/编造 | 只有 `attachSources` 列表 | ✅ 纯前端可做（见 §4 P2） |
| 提示词规则 | 6 条（部分应答、表格列全、学名照抄、不编造、无客套） | 5 条（缺前三条中的「部分应答」「表格列全」） | ✅ 改 `SYSTEM_PROMPT` |
| 全文检索 | SQLite FTS5 + 中文二元组 | Pagefind（浏览器内等价能力） | ❌ 无需移植 |
| 文库语料 | `_unpublished/文库/` 1155 卷、63.8M 字符 | 未上线、也不应上线 | ❌ 版权 + 体积（505 MB 索引 / 63.8M 字符） |
| 数据来源 | 本地 `rag.db` | `api/v1`（已发布的 15 MB JSON） | ✅ 沿用站上 |

结论：**唯一上不去的是文库全文**（版权只允许本地使用，且体积让首屏加载不可接受）；其余差距都是 `assets/ai-byok.js` 单文件内的逻辑补强。

## 3. 部署形态（不改托管）

1. 改动全在静态资源：`assets/ai-byok.js`（必要时新增一个 `api/v1/genus/*.json` 聚合目录，见 P1）。
2. 无需服务端、无需代理：访客 Key 依旧只留在浏览器；本站仍不记录提问与回答。
3. 发布即 `git push` → GitHub Pages 构建；回退即 `git revert` 单文件提交，不影响 Pagefind、搜索页与三语内容。
4. 与现有 `_data/ai_chat.yml` 开关兼容：`enabled: false` 仍然整层停用。

## 4. 三步改动清单（建议按序、可独立回退）

### P1 属/科页补「分布过滤 + 全量列表」（纯数据，不调模型）

现状问题：`genusAnswer()` 只按 `entry.latin + ' '` 前缀从 `names.json` 取种，**不读分布**，所以「Amitermes 属在非洲有哪些种」这类问题只能列出全部种，答不准；上限 20 条也会截断。

数据缺口：`api/v1/names.json` 每条只有 `latin/match/page/rank/slug/zh`，**没有分布字段**。三个可选方案：

| 方案 | 做法 | 代价 |
| --- | --- | --- |
| A（推荐） | 构建期新增 `api/v1/genus/<slug>.json`：该属每个种的 `latin / zh / distribution / slug`。326 个属、约 3,089 条记录，总体积估计 1.5–2 MB | 新增一个生成脚本 + 326 个小文件；需登记进 `SITE-INDEX.md` |
| B | 请求时并发拉该属每个种的 `api/v1/species/<slug>.json`（大属 100+ 请求） | 零新增文件，但首屏慢、对 Pages 的请求数不友好 |
| C | 只按拉丁前缀、不加分布 | 不改数据，但答不了「某大洲有哪些种」，等于不做 |

P1 逻辑改动（已按方案 A 实施，2026-12-02）：
- `_tools/build_api.py`：按属聚合生成 `api/v1/genus/<slug>.json`（326 个，2.2 MB），每条成员带 `latin / zh / rank / authorship / distribution / slug / pageUrl`；`index.json` 端点表增加 `genera`。
- `genusAnswer()`：先读 genus JSON，再按大洲/区域词表（`PLACE_GROUPS`，三语约 400 词）过滤 `distribution`，按拉丁名排序后**全量列出，不设上限**（直答是纯数据渲染、不调模型，长列表没有 token 成本）。
- `familyAnswer()`：科内属列表同样去掉 20 条上限。
- `DATA_STRINGS` 三语新增 `genusFilter`（按分布筛选的说明）。

### P2 LLM 答案校验层（纯前端）

- 新增 `validateAnswer(answer, passages, map)`：
  1. 引用编号存在性：解析 `[n]`，超出片段数即标记；
  2. 学名白名单：正则抓 `*属名 种加词*` 与裸二名法，回 `names.json` 查，命不中即「疑似编造」；
  3. 中拉配对：`中文名（学名）` 形态，回别名表核对（本地 PoC 已在 `validate()` 验证这类错配是高发项）。
- 展示：在校验失败时于答案下方加一行提示（`D.checkWarn`），**不阻断答案**；三语各一条。
- 位置：`ask()` L875 在收到完整答案后、`attachSources()` 之前。

### P3 提示词纪律

在 `SYSTEM_PROMPT`（L112）追加三条（三语一致性由系统提示本身维持英文即可，直答文案走 `DATA_STRINGS`）：
1. 片段只覆盖问题的一部分时，答能答的部分并说明缺什么，不要整题回「未收录」；
2. 数量/统计类问题：以 API 计数为准，不要自己数列表；列表题必须逐条列全，列不下要写明「共 N 条，列了 M 条」；
3. 学名照抄片段里的写法（含斜体标记），不要改写、不要翻译。

## 5. 风险与回退

- 单文件为主，`git revert` 可整体回退；P1 若采用方案 A，需连同新增 `api/v1/genus/` 一起回退。
- 属级列表变长：已定不设上限（Amitermes 113 条、Odontotermes 100+ 条一次性列出）；若某属成员过多导致对话窗过长，再在 UI 层加折叠，不改数据与逻辑。
- 三语不同步是最大隐性风险：`STRINGS` / `DATA_STRINGS` 每处新增 key 必须三语齐全，改完跑 `python _tools/check_site.py --ci`。
- 不改 Pagefind 索引与搜索页，检索质量不受影响。

## 6. 已定取舍（2026-12-02）

1. **属级数据**：方案 A。已由 `_tools/build_api.py` 生成 `api/v1/genus/<slug>.json`（326 个文件、2.2 MB），随 `build_api.py --write` 一起提交。
2. **列表上限**：不设上限。属/科直答列出全部成员，不截断、不折叠；用户明确要求「能不能不设上限」。

## 7. 验证清单（落码后）

无 Key、只验数据层：
1. 「乳白蚁属有多少种」→ 计数来自 `names.json` 逐条，数字与 `api/v1/index.json` 的 `counts` 不矛盾；
2. 「Amitermes 属在非洲有哪些种」→ 列表只含非洲种，且注明「共 24 种，列 24 条」；
3. 「台湾乳白蚁 Coptotermes formosanus 分布在哪些地方」→ 直答卡片分布字段非空；
4. 异名查询（如某个次异名）→ 走 `synonymAnswer` 并标注现用名；
5. 重名（同名多物种）→ 走 `ambiguousAnswer` 列出候选。

有 Key、验模型层（任选 OpenAI / DeepSeek / OpenRouter）：
6. 形态题（兵蚁 vs 工蚁）→ 引用编号全部落在片段范围内；
7. 抽查答案里的学名，全部能在 `names.json` 命中；错配触发 `checkWarn`；
8. 三语各问一题，界面与直答文案无缺失 key（显示成 `{xxx}` 即为缺失）。

## 8. 与本地 PoC 的关系

本地 `Documents/rag-termite/` 保留为「离线语料实验室」：题库、回归脚本 `regress.sh`、`check_corpus.py` 的统计口径可以继续复用来给站上定验收标准；
但它依赖的 9B 本地模型、505 MB 索引与文库全文**都不进站点**。站上回答质量由访客自带的模型决定，站点只负责「检索准、片段全、引用可核、数字不编」。
