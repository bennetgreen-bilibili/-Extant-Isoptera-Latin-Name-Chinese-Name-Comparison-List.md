# termite-names

白蚁（现存等翅下目）**拉丁学名 ↔ 中文正名**离线查找工具：一行代码把学名转成中文正名，
自动把旧异名归一到接受名，自带命令行、批量 CSV 输出与 MCP 服务器。

数据与 [白蚁名录](https://termite-extant-isoptera.org/) 同源（13 科、18 亚科、326 属、
3021 种、68 亚种），打包进 wheel，**装好即离线可用**。

```python
from termite_names import lookup

lookup("Coptotermes formosanus").zh        # '台湾乳白蚁'
lookup("Coptotermes formosanus Shiraki, 1909").zh   # 带命名人也能查
lookup("C. formosanus").zh                 # 属名缩写也认
lookup("Acanthotermes militaris minor").accepted_zh  # 旧异名 → 接受名的中文正名
```

## 安装

```bash
pip install termite-names            # 首次 PyPI 发布后可用
# 发布前从仓库直接装：
pip install ./packages/termite-names
# 想跑测试：
pip install "./packages/termite-names[dev]" && python -m unittest discover -s packages/termite-names/tests
```

Python ≥ 3.9，无第三方运行依赖。发布由仓库打 `termite-names-v*` 标签触发
`.github/workflows/publish-termite-names.yml`（PyPI Trusted Publishing，仓库里不存 token）。

## 一行批量

```python
from termite_names import convert

names = ["Nasutitermes takasagoensis", "Odontotermes formosanus", "没这个词"]
for m in convert(names):
    print(m.query, "→", m.zh, m.accepted_zh or "", m.matched_via)
```

`convert` 保持输入顺序，单条查不到不会抛异常：`m.found` 为假，`m.suggestions` 给出
近似写法，`m.error` 说明原因（`not found` / `empty query`）。

## 命令行

```bash
termite-names lookup "Coptotermes formosanus"
termite-names search 乳白蚁 --limit 10
termite-names info

# 每行一个学名，批量转 CSV（可直接进 Excel / R / pandas）
termite-names convert names.txt --format csv > zh-names.csv
cat names.txt | termite-names convert - --format tsv
```

`convert` 支持 `--format table|csv|tsv|json`；输入以 `#` 开头的行视为注释。
有查不到的条目时退出码为 1，方便在流水线里判失败。

## MCP 服务器（给 Claude / Cursor / DSH 等 AI 客户端用）

```json
{
  "mcpServers": {
    "termite-names": {
      "command": "termite-names-mcp"
    }
  }
}
```

没装包也可以用 `uvx --from termite-names termite-names-mcp`。提供四个工具：

| 工具 | 作用 |
| --- | --- |
| `lookup_name` | 查单条：中文正名、等级、页面地址；异名自动归一 |
| `convert_names` | 批量转换（≤500 条/次） |
| `search_names` | 按拉丁名或中文名子串检索 |
| `dataset_info` | 数据版本、DOI、许可与条目统计 |

也可以直接 `termite-names mcp`，或 `python -m termite_names.mcp_server`。

## 匹配规则（`matched_via`）

查表前按站点 API 文档的口径归一化：`NFKC` → 合并空白 → 小写。在此基础上依次尝试：

| `matched_via` | 例子 | 说明 |
| --- | --- | --- |
| `exact` | `Coptotermes formosanus` | 归一化后直接命中 |
| `parenthetical-stripped` | `Coptotermes (Polycrinitermes) changtaiensis` 去掉亚属括号后命中 | 亚属括号不参与匹配 |
| `qualifier-stripped` | `Coptotermes formosanus sp.` | 去掉 `sp.` / `spp.` / `cf.` / `aff.` |
| `authority-stripped` | `Coptotermes formosanus Shiraki, 1909` 逐词回退 | 去掉命名人与年份 |
| `genus-abbreviated` | `C. formosanus` | 属名缩写，按「唯一命中」展开；多个属都能对上时返回 `match: "ambiguous"` 与候选 |
| `search` | — | 由 `search()` 子串检索命中 |

`match` 字段说明条目性质：`accepted`（接受名）、`synonym`（次异名，附 `accepted` /
`accepted_zh`）、`zh`（按中文名命中）、`genus` / `subfamily` / `family`（高阶元）、
`ambiguous`（同名冲突，见 `candidates`）。

## 数据来源与更新

- 数据源头：<https://termite-extant-isoptera.org/api/v1/names.json>（站点静态 API，CORS 开放）。
- 包内副本由仓库脚本 `_tools/sync_termite_names_pkg.py` 同步，`--check` 会在 CI 里拦截漂移。
- 包内 `_meta.json` 记录数据版本、DOI、许可、条目统计与源文件 sha256；`termite_names.dataset_info()`
  可读。

站点数据更新后，本包版本号随之提升（`dataset_version` 字段即数据集版本）。

## R 用户

没有单独的 R 包；用 `jsonlite` 两行即可，键同样是小写归一化后的名字：

```r
library(jsonlite)
db <- fromJSON("https://termite-extant-isoptera.org/api/v1/names.json", simplifyVector = FALSE)
db[["coptotermes formosanus"]]$zh          # "台湾乳白蚁"
```

需要批量、且要像 `convert()` 一样把异名归一，加一个小函数（键是小写名，异名条目带
`accepted` 字段，不是 slug）：

```r
zh <- function(x) {
  e <- db[[tolower(trimws(x))]]
  if (is.null(e)) return(NA_character_)
  if (identical(e$match, "synonym")) db[[tolower(e$accepted)]]$zh else e$zh
}
vapply(c("coptotermes formosanus", "odontotermes formosanus"), zh, character(1))
```

亚属括号与命名人不会自动去掉（R 端没做这层容错）：先 `sub("\\([^)]*\\)", "", x)`
去括号，或直接调用命令行 `termite-names convert` 再读回 CSV。

## 引用

> 班奈特格林. 现存等翅下目（白蚁）拉丁学名—中文正名对照名录, 2026.12.11.
> Zenodo. https://doi.org/10.5281/zenodo.25093898 （CC BY 4.0）

```bibtex
@dataset{termite_checklist_2026,
  author    = {班奈特格林},
  title     = {Checklist of extant Isoptera (termites): Latin scientific names with Chinese standard names},
  year      = {2026},
  version   = {2026.12.11},
  doi       = {10.5281/zenodo.25093898},
  url       = {https://termite-extant-isoptera.org/},
  publisher = {Zenodo}
}
```

## 许可

- **代码**：MIT（见 `LICENSE`）。
- **数据**（包内 `names.json`）：CC BY 4.0，使用时保留作者与来源链接。

## 已知限制

- 名录是分类学汇编，**不构成命名行为**；新分类单元与命名修订以正式发表文献为准。
- 同名冲突（`ambiguous`）不自动裁决，只给候选。
- 属名缩写仅在「全库唯一命中」时展开；同缩写跨属一律按冲突返回。
- 中文名按站点正名收录，不含地方名、俗称与商品名。
