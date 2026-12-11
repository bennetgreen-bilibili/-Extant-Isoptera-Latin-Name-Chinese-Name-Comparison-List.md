# Zenodo 发布逐步操作手册（数据集 DOI）

> 这是"照着做"的操作单：每一步都有可勾选框、可直接复制的值和"怎么判断成功"。
> 讲"为什么这样做、有哪几条路"的是同目录的《数据集DOI与归档发布指南.md》；本文件只讲"手怎么动"。
>
> **2026-12-11 更新**：仓库内数据/站点版本为 **2026.12.11**（数据截至 2026-11-21，2026-12-11 打包），本版相对已发布的 2026.10.17 是「数据升级 + 元数据回填 + 结构精简」：新增 3 属、18 种、4 亚种，异名表加 `localitySource`/`localityCounts` 两列，版本 DOI 已回填为 `10.5281/zenodo.25093898`；归档包精简为 **11 个文件**（去掉 `data/isoptera-references.csv`），主表与计数表去掉 `clade`/`cladeZh` 列（支系框架保留在分类树 JSON 与 DwC-A）。归档包 `downloads/isoptera-checklist-v2026.12.11.zip`，**479,931 字节，MD5 `0cf1a116616190a371ebe18ecae155b1`**。
>
> **本版已发布（2026-12-11）**
> - ✅ **记录已发布**：<https://zenodo.org/records/25093898>（创建 2026-12-11T15:28:26Z，Zenodo API `status: published`，版本序 3/3 `is_last`）
> - 版本 DOI `10.5281/zenodo.25093898`；概念 DOI `10.5281/zenodo.23646835`
> - 线上归档包与仓库同文件逐字节一致：`isoptera-checklist-v2026.12.11.zip`，479,931 B，`md5:0cf1a116616190a371ebe18ecae155b1`
> - 站点版本/DOI 已回填并 push 到 main（`4e8292a61`），Pages 部署后按 7.5 验收
> - 遗留：发布描述英文段误留 `version 2026.11.21` 两处——文件已锁定不能换，需在 record 页 **Edit** 改元数据 Description（仓库内 `_tools/Zenodo新版描述-2026.12.11.md` 已改正）
>
> **更早的已发布版本（2026.10.17，仅作历史参照；其 zip 已不在仓库中）**
> - ✅ **记录已发布**：<https://zenodo.org/records/23646836>（2026-10-25 发布，DataCite 状态 findable）
> - 版本 DOI `10.5281/zenodo.23646836`；概念 DOI `10.5281/zenodo.23646835`
> - 归档包：`downloads/isoptera-checklist-v2026.10.17.zip`，**485,846 字节**，12 个文件（线上已发布的是 485,678 字节，需按 6.1 替换一次）
> - 站点：版本/概念 DOI 当时已回填（该版已完成 7.5 验收）
> - 预计耗时：账号 5 分钟 + 填表 15 分钟 + 回填 10 分钟（第一次做）；以后发新版 20 分钟

## 记录区（边做边填，填完这一版就齐了）

| 项目 | 值 |
|---|---|
| Zenodo record 网址 | <https://zenodo.org/records/25093898> |
| **版本 DOI**（version DOI） | 10.5281/zenodo.25093898 |
| **概念 DOI**（concept DOI，全部版本） | 10.5281/zenodo.23646835 |
| 实际发布日期 | 2026-12-11（publication_date 2026-12-11；record 创建 2026-12-11T15:28:26Z） |
| 归档包字节数 | 479,931 |
| 归档包 MD5 | 0cf1a116616190a371ebe18ecae155b1 |
| 线上文件 | `isoptera-checklist-v2026.12.11.zip`（Zenodo 校验和 `md5:0cf1a116616190a371ebe18ecae155b1`） |

**上一版（2026.10.17，历史参照）**：record <https://zenodo.org/records/23646836>，版本 DOI `10.5281/zenodo.23646836`，归档包 485,846 B / MD5 `9ab772314d2712b5aad9e6adf9ed2d66`。

---

## 0. 开工前自检（2 分钟）

在仓库根目录打开 PowerShell：

```powershell
cd C:\Users\32304\Documents\GitHub\-Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List.md
[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false); $env:PYTHONIOENCODING='utf-8'
python .github/workflows/build_dataset.py --check
```

**成功的标志**是最后四行：

```text
记录 3089 条（种 3021，亚种 68）；属 326；科 13；亚科 18；支系 6
次异名 704 条
数据文件合计 2970075 字节；归档包 downloads/isoptera-checklist-v2026.12.11.zip 479931 字节；产物 12 个
ok: 全部 12 个产物与生成结果一致
```

如果报 `error: 以下产物已过期`，先运行 `--write` 再继续——**不要拿过期的 zip 去上传**。

---

## 1. 账号与 ORCID（5 分钟）

- [ ] 打开 <https://zenodo.org>，右上角 **Sign up**（或直接用 GitHub 账号登录，最省事）
- [ ] 注册 <https://orcid.org>（免费，3 分钟），记下你的 ORCID iD（形如 0000-0002-1825-0097）
- [ ] 回 Zenodo：头像 → **Settings → Linked accounts → Connect ORCID**（入口名可能略有差异，在账号设置里找 ORCID 授权即可）

**为什么要 ORCID**：Zenodo 会把这条 record 自动推进你的 ORCID 作品列表，别人在 ORCID 搜到你就能看到这个数据集；这也是 DataCite 元数据里 `nameIdentifier` 的来源。

**可选但推荐**：先去沙盒 <https://sandbox.zenodo.org> 用另一个邮箱完整练一遍（sandbox 分配的 DOI 不是真的，只是流程演练）。流程不熟时这样最不心疼。

---

## 2. 第 1 遍上传（先不发布）

- [ ] 右上角 **＋** → **New upload**
- [ ] **Upload files** → 选 `downloads/isoptera-checklist-v2026.12.11.zip`（479,931 字节）
- [ ] 等进度条走完（485 KB，很快）

**只传这一个文件就够了。** 它是"一键下载"的完整包，里面是：

```text
isoptera-checklist-2026.12.11/
  CHANGELOG.md                     31,316 B
  CHECKSUMS.sha256                    622 B
  CITATION.cff                      1,662 B  机器可读引用（含 doi: 一行）
  LICENSE                           1,900 B  CC BY 4.0
  README.md                        15,965 B  归档说明（来源/方法/字段/限制/引用）
  data/isoptera-checklist.csv   1,289,621 B  3089 行 × 20 列
  data/isoptera-counts.csv          1,826 B  科/亚科/属/种计数
  data/isoptera-synonyms.csv      148,261 B  次异名长表
  data/isoptera-taxonomy.json   1,530,367 B  完整分类树
  datacite-metadata.xml             6,210 B  DataCite 4.6 元数据（第 3 行就是 DOI）
  datapackage.json                  9,963 B  字段字典（Frictionless 格式）
```

**不要**上传：整个仓库、`_tmp/`、任何临时文件。数据集 DOI 只对"数据"负责；站点是它的文档，在 Related works 里指向站点就够了。

---

## 3. 填元数据（15 分钟，照抄即可）

Zenodo 表单分 **Basic information**（带红星必填）与 **Recommended information** 两块。按下面顺序填：

### 3.1 Resource type

搜 `dataset` → 选 **Dataset**。

> 这是主表单的 Resource type，意思是"你上传的东西是数据集"。Related works 里那个同名字段问的是"链接过去的对象是什么"，见 3.9，两者别混。

### 3.2 Title（主标题用英文，中文放"翻译标题"）

主标题：

```text
Checklist of extant Isoptera (termites): Latin scientific names with Chinese standard names (version 2026.10.17)
```

- [ ] 点 **Add titles** → Title type 选 **Translated title** → Language 选 **Chinese** → 填：

```text
现存等翅下目（白蚁）拉丁学名—中文正名对照名录（2026.10.17 正式版）
```

**为什么**：Zenodo 的检索与引用串都以主标题为准，英文标题能进 DataCite/OpenAIRE 的英文检索；中文标题作为翻译标题保留，中文用户搜得到。

### 3.3 Publication date

填 `2026-10-17`（与版本号 2026.10.17 同日，保持全站一致）。

若你今天才发布、想反映真实发布日，也可填当天——但注意**这个日期会成为引用年份**（APA 里显示的年），一旦发布只能改元数据、影响已发出的引用。

### 3.4 Creators

- [ ] 点 **Add creator** → 输入 `Bennet Green` 或你的 ORCID → 选中你自己
- [ ] Affiliation 填：`Independent researcher`

**说明**：绑了 ORCID 后 Zenodo 会带出 ORCID 上的英文姓名，引用串就是英文名（`Green, B.` 之类）——这对英文检索是好事，别纠结中文笔名。中文署名"班奈特格林"在 Description 与站点里都有，读者不会搞错。

### 3.5 Description（整段复制，含 HTML）

Zenodo 描述支持 HTML，下面的 `<p>` 会正常渲染。把下面代码块**整段**粘进去：

```html
<p>现存等翅下目（Isoptera，白蚁）全部现生类群的拉丁学名—中文正名对照名录，2026.12.11 版。收录 6 支系 · 13 科 · 18 亚科 · 326 属 · 3021 种 · 68 亚种，共 3089 条分类单元记录，另附 704 条次异名。每条记录含：拉丁学名（属名 + 种加词 [+ 亚种加词]）及命名人与年份；<strong>中文正名</strong>；分类等级与母种（亚种）；完整分类位置（科—亚科—属，中拉双语）；模式种标记、模式产地、分布（中/英）；次异名及其模式产地；以及项目网站上对应物种页的永久链接。数据以逐条 CSV（Darwin Core 风格，20 列）、完整分类树 JSON、次异名长表、科/亚科计数表、Frictionless Data Package 描述（含字段字典）与 DataCite 4.6 元数据提供，并附全部文件的 SHA-256 校验和。</p>
<p><strong>本版更新（相对已发布的 2026.10.17 版）</strong>：新增 3 个属（<em>Ekueitermes</em> 肠棘白蚁属、<em>Spiralitermes</em> 螺旋白蚁属、<em>Scheffrahnitermes</em> 谢弗拉恩白蚁属，均隶尖白蚁亚科）、18 个新种与 4 个新亚种；<em>Isognathotermes</em> 属整合修订，<em>Amitermes californicus</em> 恢复为有效种，<em>Xiaitermes tiantaiensis</em> 降为 <em>X. yinxianensis</em> 次异名，3 对异名正式并入接受名；分类单元记录 3071 → 3089（种 3008 → 3021、亚种 63 → 68、属 323 → 326）；次异名表新增 <code>localitySource</code> 与 <code>localityCounts</code> 两列。归档包不再附参考文献清单（书目仍见站点 <a href="https://termite-extant-isoptera.org/list/">/list/</a> 页末），主表与计数表不再单列支系（支系框架见分类树 JSON 与 DwC-A 的 higherClassification）。</p>
<p><strong>数据来源与方法</strong>：分类框架以 Krishna 等《Treatise on the Isoptera of the world》(2013) 与 Hellemans 等 (2024, <em>Nature Communications</em> 15:6724) 为主；属、种、异名与分布信息参考 termitologia.net、GBIF、Catalogue of Life、Blattodea Species File 以及《中国动物志》《白蚁学》等资料。中文正名由编者拟定或沿用既有译名，正式使用前建议核对原始文献。全部文件由仓库内生成脚本 <code>build_dataset.py</code> 生成（仅用 Python 标准库、确定性输出、支持 <code>--check</code> 校验），可由仓库源码完全重建。</p>
<p>本数据集为分类学名录汇编，供检索、对照、翻译与生物多样性信息学使用；<strong>不构成任何命名行为（no nomenclatural act）</strong>，新分类单元与命名修订请以正式发表文献为准。</p>
<p>A checklist of all extant lineages of Isoptera (termites): Latin scientific names paired with Chinese standard names, version 2026.12.11. It covers 6 clades, 13 families, 18 subfamilies, 326 genera, 3021 species and 68 subspecies (3089 taxon records), together with 704 synonyms. Each record gives the scientific name with authorship and year; the Chinese standard name; rank and parent species (for subspecies); the full classification (family–subfamily–genus, in Latin and Chinese); type-species flag; type locality; distribution (Chinese/English); synonyms with their type localities; and a permanent link to the corresponding species page on the project website. Data are provided as a flat one-row-per-taxon CSV (Darwin Core-style, 20 columns), a complete taxonomy tree in JSON, a long-format synonym table, family/subfamily counts, a Frictionless Data Package descriptor and DataCite 4.6 metadata, plus SHA-256 checksums for all files.</p>
<p><strong>Changes in this version (since the published 2026.10.17 release)</strong>: 3 new genera (<em>Ekueitermes</em>, <em>Spiralitermes</em>, <em>Scheffrahnitermes</em>, all Apicotermitinae), 18 new species and 4 new subspecies; <em>Isognathotermes</em> revised; <em>Amitermes californicus</em> restored as valid; <em>Xiaitermes tiantaiensis</em> placed as a synonym of <em>X. yinxianensis</em>; 3 synonym pairs formally merged; taxon records 3071 → 3089 (species 3008 → 3021, subspecies 63 → 68, genera 323 → 326); the synonym table gained <code>localitySource</code> and <code>localityCounts</code> columns. The archive no longer carries a reference list (the bibliography remains at the end of the site's <a href="https://termite-extant-isoptera.org/list/">/list/</a> page), and the flat tables no longer carry a separate clade column (the clade framework is in the taxonomy-tree JSON and the DwC-A higherClassification).</p>
<p><strong>Provenance and methods</strong>: the classification follows Krishna et al. (2013, <em>Treatise on the Isoptera of the world</em>) and Hellemans et al. (2024, <em>Nature Communications</em> 15:6724); genera, species, synonyms and distributions were cross-checked against termitologia.net, GBIF, Catalogue of Life and the Blattodea Species File. Chinese names are compiled or adapted by the author; check the original literature before formal use. All files are generated deterministically from the repository by <code>build_dataset.py</code> (standard library only; <code>--check</code> verifies reproducibility).</p>
<p>The dataset is a taxonomic compilation for look-up, cross-checking, translation and biodiversity informatics; it makes <strong>no nomenclatural act</strong>; new taxa and nomenclatural changes must be cited from the original publications.</p>
<p><strong>License</strong>: CC BY 4.0. <strong>Cite as</strong>: Bennet Green (2026). Checklist of extant Isoptera (termites): Latin scientific names with Chinese standard names (version 2026.12.11) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25093898 (concept DOI for all versions: https://doi.org/10.5281/zenodo.23646835)</p>
<p><strong>项目网站 / Project website:</strong> <a href="https://termite-extant-isoptera.org/">https://termite-extant-isoptera.org/</a>　<strong>源码仓库 / Source repository:</strong> <a href="https://github.com/bennetgreen-bilibili/-Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List.md">https://github.com/bennetgreen-bilibili/-Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List.md</a></p>
```

**为什么这么写**：第一段是数据集内容与字段清单（检索命中靠它），第二段是中文（中文库检索与中文读者），第三、四段把站点与仓库挂上（形成"数据集 ↔ 站点"双向关联）。

### 3.6 License

- [ ] 选 **Creative Commons Attribution 4.0 International**（`CC BY 4.0`）

必填。与你仓库里 `dataset/LICENSE`、`_config.yml` 的 `license_name` 一致；不一致会被 DataCite 收录成另一种许可，别人引用时会困惑。

### 3.7 Keywords（逐个回车，不要一行逗号粘贴）

英文：

- termites
- Isoptera
- Blattodea
- checklist
- taxonomy
- species list
- Chinese names
- scientific names
- synonyms
- biodiversity informatics

中文：

- 白蚁
- 等翅目
- 等翅下目
- 拉丁学名
- 中文正名
- 物种名录
- 分类学
- 生物多样性
- 次异名
- 模式种

### 3.8 Version / Language

- [ ] **Version**：`2026.10.17`
- [ ] **Language**：Chinese（有 Chinese (Simplified) 就选它）

### 3.9 Related works（两个链接，四个小字段怎么填）

弹窗里一排要填 4 个东西：**Relation type / Identifier / Scheme / Resource type**。两条都按这张表填：

| # | Relation type（关系） | Identifier（地址） | Scheme（标识类型） | Resource type（对方是什么） |
|---|---|---|---|---|
| 1 | **Is documented by**（本数据集被此对象记录/说明） | `https://termite-extant-isoptera.org/` | **URL** | **Other**（没有 Other 就选 Text） |
| 2 | **Is supplemented by**（本数据集由此对象补充/附带） | `https://github.com/bennetgreen-bilibili/-Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List.md` | **URL** | **Software** |

三个容易犹豫的点：

- **Scheme 两条都选 `URL`**：两者都是网址，没有 DOI/ISBN/ISSN 这类号。选错（例如选 DOI）Zenodo 会校验失败或生成死链。列表里常见的有 ARK / arXiv / DOI / Handle / ISBN / ISSN / PMID / PURL / URL / URN，选 URL。
- **Resource type 指的是"对方那一边是什么"**，不是本记录（本记录是 Dataset）：站点选 Other（没有就 Text），GitHub 仓库选 Software。若你的界面这一栏可以留空，留空也不影响发布。
- **Relation type 没有一模一样的词就选语义最近的**，方向是"**本记录 → 对方**"：站点 "Is documented by"、仓库 "Is supplemented by"；实在没有就用 "Is referenced by"。别选成 "Documents"（那是"本记录记录了对方"，方向反了）。

**为什么重要**：这是"站点 ↔ 数据集"的机器可读双向链接。聚合器和搜索引擎据此知道"这个 DOI 对应的内容在这个网站上"，你站内 `<link rel="cite-as">` 是反方向。漏了不影响发布，但会损失一部分可发现性。

> 和脚本保持一致：`dataset/metadata.json` 的 `relatedIdentifiers` 用的正是 `IsDocumentedBy`（站点）与 `IsSupplementedBy`（仓库），生成的 `datacite-metadata.xml` 里也是这两条；表单照抄，页面与 XML 就一致。

### 3.10 不用填的字段

Contributors、Funding、Publisher（自动 Zenodo）、Notes（除非你想加"不是命名行为"的补充说明，已经在 Description 里了）。

### 3.11 保存

- [ ] 点 **Save draft**

存草稿后可以关掉页面，之后在 **My uploads** 里找回来继续。⚠️ **不要点 Delete 删草稿**——删了预留的 DOI 就没了（见第 4 步）。

---

## 4. 预留 DOI（关键，顺序别搞反）

- [ ] 在 **Basic information** 顶部找到 DOI 那一栏，问题大概是 *"Do you already have a DOI for this upload?"*
- [ ] 选 **No / I don't have a DOI**
- [ ] 点 **Get a DOI now!** → 立即出现一个 `10.5281/zenodo.XXXXXXXX`

**这是"预留"，不是"注册"**：此刻 doi.org 还解析不了，这是正常的，不要以为失败。它只在你点 Publish 后才真正生效。

- [ ] 把预留 DOI 抄进本文件顶部的"记录区"

⚠️ 三个必须记住的点：
1. **删草稿 = 预留 DOI 作废**，要重新预留一个新号；
2. 预留 DOI 一旦写进文件、而你后来又换了新号，文件里的 DOI 就是错的——所以第 5 步要在**预留之后**做；
3. 概念 DOI（全部版本的那个号）要**发布之后**才出现在右侧 **Versions** 面板，现在只有版本 DOI。

---

## 5. 把 DOI 写回仓库、重新打包、重传文件（最容易漏的一步）

> ✅ **2026-10-26 已完成**：`dataset/metadata.json` 已填 `10.5281/zenodo.23646836`，`--write` 已重跑，归档包 485,678 字节 / 12 个文件已全部带真 DOI，`--check` 通过。**现在只差把新 zip 重传给 Zenodo 草稿**（先删旧包）。

**为什么必须做**：归档包里 `README.md`、`CITATION.cff`、`datacite-metadata.xml` 三处都要写 DOI。现在包里是占位符 `10.5281/zenodo.XXXXXXX`。别人下载压缩包、离线打开 README 时看到的应该是真 DOI —— 这正是"先预留 DOI 再上传文件"这个顺序存在的意义。写完要重新生成 zip，所以**必须重传一次文件**。

### 5.1 改元数据

编辑 `dataset/metadata.json`，把

```json
  "version": "",
```

改成（版本 DOI；`concept` 先留空）：

```json
  "version": "10.5281/zenodo.XXXXXXXX",
```

### 5.2 重新生成全部产物

```powershell
python .github/workflows/build_dataset.py --write
```

### 5.3 确认 DOI 真的进了文件（三处）

```powershell
Select-String -Path dataset/datacite-metadata.xml -Pattern "10.5281"
Select-String -Path dataset/CITATION.cff -Pattern "^doi:"
Select-String -Path dataset/README.md -Pattern "10.5281"
```

期望：
- `datacite-metadata.xml` 第 3 行变成 `<identifier identifierType="DOI">10.5281/zenodo.XXXXXXXX</identifier>`
- `CITATION.cff` 多出一行 `doi: "10.5281/zenodo.XXXXXXXX"`（根目录 `CITATION.cff` 同步）
- `dataset/README.md` 的 DOI 区块从"待铸造"变成 DOI 链接 + APA 引用 + BibTeX

### 5.4 再校验一次

```powershell
python .github/workflows/build_dataset.py --check
Get-Item downloads/isoptera-checklist-v2026.12.11.zip | Select-Object Length,LastWriteTime
```

`--check` 必须通过；zip 字节数会变，**以 `LastWriteTime` 是刚才为准**（2026.12.11 精简版为 479,931 字节，MD5 `0cf1a116616190a371ebe18ecae155b1`）。

### 5.5 在 Zenodo 草稿里替换文件

- [ ] 文件区删掉旧 zip（垃圾桶图标）
- [ ] **Upload files** → 传新生成的同一个 zip
- [ ] 确认字节数与 `Get-Item` 报的一致

### 5.6 这一步的 git 改动先别急着提交

留着和第 7 步一起提交（一次 commit 说清"数据集 DOI 回填"）。想现在提交也没问题。

---

## 6. 发布（Publish）✅ 2026-10-25 已完成

- [x] 点 **Preview** 看一眼：标题、作者、描述渲染是否正常，DOI 是否已显示
- [x] 确认 Visibility = **Public**（文件公开，元数据本来就公开）
- [x] 点 **Publish** → 弹窗确认

**发布结果（Zenodo / DataCite API 实测）**

| 项 | 值 |
|---|---|
| record | <https://zenodo.org/records/23646836> |
| 版本 DOI | `10.5281/zenodo.23646836`（DataCite state: findable） |
| 概念 DOI | `10.5281/zenodo.23646835` |
| 作者 | Green, Bennet（ORCID 0009-0009-8563-8559，Independent researcher） |
| 类型 / 许可 | Dataset / CC BY 4.0 |
| 线上文件 | `isoptera-checklist-v2026.10.17.zip`，485,678 B，MD5 `f1c7d5b56a9968a04c0e90ebacfc5a20` |

### 发布后立刻做三件事

1. **记下两个 DOI**
   - 版本 DOI：页面 DOI 徽章上的号 = 你预留的那个
   - 概念 DOI：右侧 **Versions** 面板 → *"Cite all versions?"* 那段里的号。它代表"全部版本"，永远指向最新版
2. **验证解析**
   - 浏览器打开 `https://doi.org/10.5281/zenodo.XXXXXXXX` → 应跳回 record 页
   - 跑一句 API（返回 JSON 就说明 DataCite 已收到元数据）：
     ```powershell
     Invoke-RestMethod "https://api.datacite.org/dois/10.5281/zenodo.XXXXXXXX" | ConvertTo-Json -Depth 4 | Select-String "relatedIdentifiers|license|titles|types"
     ```
   - 打开 <https://commons.datacite.org> 用 DOI 搜，能看到 record 即被收录
3. **补记录区**：把版本 DOI、概念 DOI、发布日期、字节数填进本文件顶部的表（已填好）

### 6.1 还要做一次文件替换（推荐，5 分钟）

发布时上传的是 485,678 字节那版（README 里只有版本 DOI）。之后补了概念 DOI 与 CHANGELOG 归档记录，重新打包为 **485,846 字节 / MD5 `9ab772314d2712b5aad9e6adf9ed2d66`**。替换一次，才能让「DOI 指向的包」与「站点下载的包」逐字节一致（也才能互相校验 MD5）。

- [ ] record 页点 **Edit**（发布后 45 天内可改文件，超期只能改元数据、不能换文件）
- [ ] 文件区删掉现有 zip → **Upload files** 传 `downloads/isoptera-checklist-v2026.10.17.zip`
- [ ] **Publish** 保存（DOI 不变，不产生新版本号）
- [ ] 核对字节数与 MD5：

```powershell
(Invoke-RestMethod "https://zenodo.org/api/records/23646836").files | Select-Object key,size,checksum
```

### 6.2 三处可选元数据修正（同一个 Edit 里顺手改）

1. **中文翻译标题被截短**：DataCite 里是「现存等翅下目(白蚁)拉丁学名—中文正名对照名录」，漏了「（2026.10.17 正式版）」。改成与 `dataset/metadata.json` 一致的全称。
2. **第二条 related work 选错**：现在是 relation = isDocumentedBy、resource type = computationalnotebook；应为 **isSupplementedBy** + **Software**。
3. **Language 未填**：设成 Chinese（Chinese (Simplified)）。

---

## 7. 回填站点、提交推送、验收（7.1–7.3 ✅ 已完成 2026-10-26）

### 7.1 两处配置

[_config.yml](../_config.yml) 的 `dataset:` 块：

```yaml
dataset:
  doi: "10.5281/zenodo.23646836"        # 版本 DOI
  concept_doi: "10.5281/zenodo.23646835"  # 概念 DOI
```

`dataset/metadata.json` 的 `concept`（顺手补齐，DataCite XML 会生成 `IsVersionOf` 关系）：

```json
  "concept": "10.5281/zenodo.23646835",
```

### 7.2 重新生成并校验

```powershell
python .github/workflows/build_dataset.py --write
python .github/workflows/build_dataset.py --check
```

### 7.3 手工补 llms.txt（脚本不改它）

[llms.txt](../llms.txt) 的「归档数据集（带 DOI）」一节第 3 条现在写的是"版本 DOI、概念 DOI 与 APA 引用格式见上述数据页"。改成把号直接写出来，AI 摘要引擎才好抓：

```text
- 版本 DOI：10.5281/zenodo.XXXXXXXX（该版本）；概念 DOI：10.5281/zenodo.YYYYYYY（全部版本）
```

### 7.4 提交推送

```powershell
git add -A
git commit -m "数据集 DOI 回填：Zenodo 10.5281/zenodo.XXXXXXXX"
git push
```

推送后 GitHub Pages 会自动重建（`.github/workflows/pages.yml` 里已有 `build_dataset.py --write` 步骤，产物与提交内容一致，不会打架）。

### 7.5 部署后验收（5 项，缺一不可）

推送后 Pages 要重建，等 1–3 分钟再跑。下面的脚本逐项打印 True/False：

```powershell
$u    = "https://termite-extant-isoptera.org/"
$data = (Invoke-WebRequest "${u}data/" -UseBasicParsing).Content
$home = (Invoke-WebRequest "$u" -UseBasicParsing).Content
$sp   = (Invoke-WebRequest "${u}species/acangaobitermes-krishnai/" -UseBasicParsing).Content
"data 页有 DOI        : " + ($data -match '10\.5281/zenodo')
"data 页有 cite-as    : " + ($data -match 'rel="cite-as"')
"data 页有 APA 引用   : " + ($data -match 'doi\.org/10\.5281')
"首页 JSON-LD 有 DOI  : " + ($home -match '"identifier"')
"物种页页脚有 DOI     : " + ($sp -match '10\.5281/zenodo')
```

- [x] `/data/` 页出现"归档数据集与 DOI"区块，里面有 DOI 链接与 APA 引用
- [x] 任意物种页页脚出现 DOI 链接（全站页面共用 `_layouts/default.html`）
- [x] 首页源码里有 JSON-LD `"identifier"` 且含 DOI
- [x] `/data/` 的 `<head>` 里有 `<link rel="cite-as" href="https://doi.org/10.5281/zenodo.25093898">`
- [x] 归档包链接能下载，且下载后 `README.md` 里是真 DOI

**2026-12-11 实测（版本 2026.12.11 / DOI 10.5281/zenodo.25093898，部署于 2026-12-11T15:52Z）**

| 项 | 实测 |
|---|---|
| `/data/` 页 | 有 `2026.12.11`、DOI `25093898`、`rel="cite-as"`、APA `doi.org/10.5281`；旧 DOI `23646836` 已不出现 |
| 归档链接 | `/downloads/isoptera-checklist-v2026.12.11.zip` → HTTP 200，`Content-Length: 479931` |
| 旧包 | `/downloads/isoptera-checklist-v2026.11.21.zip` → 404（文件已删） |
| 首页 | 有 JSON-LD `"identifier"` 且含 `25093898` |
| 物种页 | 页脚出现 DOI `10.5281/zenodo.25093898` |
| DOI 解析 | `doi.org/10.5281/zenodo.25093898` 解析到 <https://zenodo.org/records/25093898>（本机 403/Cloudflare 挑战，以 Zenodo API `status: published` + 站点 cite-as 为准） |

> 物种页路径规则是 `/species/<文件名>/`（`_config.yml` 里 `permalink: /species/:name/`），例如上面的 `/species/acangaobitermes-krishnai/`；随便换一个物种页看页脚也一样，不必逐个试。

---

## 8. 发布之后：真正带来曝光的 6 件事

DOI 只是准入证。以下按"性价比"排序：

1. **ORCID 自动同步**（0 成本）：记录里已带 ORCID 0009-0009-8563-8559，通常 24 小时内出现在你的 ORCID Works；没出现就在 ORCID 里 *Add works → Search & link → Zenodo* 手动链。
2. **Google Dataset Search**（0 成本，被动）：无需提交，靠抓取。前提是 record 公开 + `/data/` 页有 schema.org `Dataset` 结构化数据（已有）。收录通常要几周到几个月，去 <https://datasetsearch.research.google.com> 搜 `Isoptera checklist` / `termites` 观察是否出现。
3. **把 DOI 放出去**：B 站视频简介、GitHub 仓库 About 里的 Website、你写的中文文章/图鉴、相关微信群与论坛。**没有链接的 DOI 等于没有。**
4. **让别人能一行引用**：record 页 *Cite as* 里有 APA / BibTeX / DataCite JSON，直接复制；站点页脚与 /data/ 页已指向 DOI，形成闭环。
5. ~~**GBIF checklist（第二 DOI，10.15468）**~~：**2026-10 暂缓**——GBIF 要求发布者挂靠已背书的机构，个人无法直接注册数据集；本仓库已撤下 DwC-A 发布包，暂不推进（备查见《数据集DOI与归档发布指南》§3）。
6. **发新版而不是发新 record**：每年更新名录时在 record 页点 **New version**，概念 DOI 不变，引用与引用计数都累积在同一条目上。这条对长期曝光比任何单次推广都重要。

---

## 9. 命令速查

```powershell
$env:PYTHONIOENCODING='utf-8'

# 只统计与自检（不写文件）
python .github/workflows/build_dataset.py

# 生成/覆盖全部产物
python .github/workflows/build_dataset.py --write

# 校验仓库内产物是否与生成结果一致（CI 用这个）
python .github/workflows/build_dataset.py --check

# 计数与 metadata.json 的 expectedCounts 不符就失败
python .github/workflows/build_dataset.py --strict

# 看归档包里有什么
python -c "import zipfile;[print(i.filename, i.file_size) for i in zipfile.ZipFile(r'downloads/isoptera-checklist-v2026.10.17.zip').infolist()]"

# 站点里所有 DOI 出现位置
Select-String -Path _config.yml,dataset/metadata.json,llms.txt -Pattern "10.5281"

# 查 DataCite 已收录的元数据
Invoke-RestMethod "https://api.datacite.org/dois/10.5281/zenodo.XXXXXXXX" | ConvertTo-Json -Depth 4
```

---

## 10. 下一版（例如 2027 版）怎么发

1. 更新数据源（物种页 / 长文件名录）→ `build_dataset.py --write`
2. 改版本号：`dataset/metadata.json` 的 `version` 与 `dates`；`_config.yml` 的 `dataset.version` 与 `dataset.archive_file`
3. Zenodo 打开上一版 record → **New version** → **Import files**（可先导入再替换）→ 上传新 zip
4. 新版本有**自己的版本 DOI**；概念 DOI 不变
5. 回填：`_config.yml` 的 `dataset.doi` 改成新版 DOI，`concept_doi` 保持不变；`dataset/metadata.json` 的 `doi.version` 改新版、`doi.concept` 不变
6. 重跑 `--write --check` → commit → push → 验收

> 站点 `dataset.doi` 指向"最新版本 DOI"、`concept_doi` 指向"全部版本"，页面上两者都会显示（`render_doi_block` 会写"（概念 DOI / 全部版本：…）"）。这样引用具体版本和引用整个数据集都有落点。

---

## 11. 常见坑（按踩中概率排序）

| # | 坑 | 后果 | 避免方法 |
|---|---|---|---|
| 1 | 删掉草稿（想重来） | 预留 DOI 作废，文件里写的 DOI 失效 | 重来就**改草稿**，别删；非要删就重新预留并重跑第 5 步 |
| 2 | 预留 DOI 后没重传文件 | 归档包里是 `zenodo.XXXXXXX` 占位符 | 第 5 步必须做，`Select-String` 验三处 |
| 3 | 拿过期 zip 上传 | 数据与站点/CHANGELOG 不一致 | 上传前 `--check` 通过 + 看 `LastWriteTime` |
| 4 | 发布后改文件超过 45 天 | 只能改元数据，文件锁死 | 小错改元数据；大改走 **New version** |
| 5 | 描述里写"正式命名"之类的话 | 与"不构成命名行为"声明冲突，学术上不严谨 | 已按"taxonomic compilation / no nomenclatural act"写好，别改 |
| 6 | License 与仓库不一致 | DataCite 元数据自相矛盾 | 统一 CC BY 4.0 |
| 7 | 每次更新都新建 record | 引用分散，曝光被摊薄 | 用 **New version**，概念 DOI 累积引用 |
| 8 | 只发 DOI 不宣传 | 零曝光 | 第 8 节 1–4 项至少做掉 |

---

## 12. 我（AI）能替你做的部分

已做：数据集包、元数据、生成脚本、站内 DOI 位、CI、本手册。
需要你本人做：注册账号、点上传/发布（涉及你的身份与授权，必须你点）。
**拿到预留 DOI 后把号发我**，我可以帮你改 `dataset/metadata.json`、重跑 `--write --check`、把改动 commit 好，你只需要在 Zenodo 重传一次文件并点 Publish。
