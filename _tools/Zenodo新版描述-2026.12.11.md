**中文**

现存等翅下目（Isoptera，白蚁）全部现生类群的拉丁学名—中文正名对照名录，2026.12.11 版（数据截至 2026-11-21）。收录 6 支系 · 13 科 · 18 亚科 · 326 属 · 3021 种 · 68 亚种，共 **3089 条分类单元记录**，另附 704 条次异名。

每条记录含：拉丁学名（属名 + 种加词 [+ 亚种加词]）及命名人与年份；**中文正名**；分类等级与母种（亚种）；完整分类位置（科—亚科—属，中拉双语）；模式种标记、模式产地、分布（中/英）；次异名及其模式产地；以及项目网站上对应物种页的永久链接。数据以逐条 CSV（Darwin Core 风格，20 列）、完整分类树 JSON、次异名长表、科/亚科计数表、Frictionless Data Package 描述（含字段字典）与 DataCite 4.6 元数据提供，并附全部文件的 SHA-256 校验和。

**本版更新（相对已发布的 2026.10.17 版）**：本版归档此前未上传的 2026.10.30 数据并同步本版元数据。相对 2026.10.17：新增 3 个属（*Ekueitermes* 肠棘白蚁属、*Spiralitermes* 螺旋白蚁属、*Scheffrahnitermes* 谢弗拉恩白蚁属，均隶尖白蚁亚科）、18 个新种与 4 个新亚种；*Isognathotermes* 属整合修订，*Amitermes californicus* 恢复为有效种，*Xiaitermes tiantaiensis* 降为 *X. yinxianensis* 次异名，3 对异名正式并入接受名；分类单元记录 3071 → 3089（种 3008 → 3021、亚种 63 → 68、属 323 → 326）；次异名表新增 `localitySource` 与 `localityCounts` 两列，区分「未逐条对齐」与「原数据缺产地」。README、CHANGELOG、CITATION 与 DataCite 元数据同步为本版版本号与日期；归档包不再附参考文献清单（书目仍见站点 `/list/` 页末）。

**数据来源与方法**：分类框架以 Krishna 等《Treatise on the Isoptera of the world》(2013) 与 Hellemans 等 (2024, *Nature Communications* 15:6724) 为主；属、种、异名与分布信息参考 termitologia.net、GBIF、Catalogue of Life、Blattodea Species File 以及《中国动物志》《白蚁学》等资料。中文正名由编者拟定或沿用既有译名，正式使用前建议核对原始文献。全部文件由仓库内生成脚本 `build_dataset.py` 生成（仅用 Python 标准库、确定性输出、支持 `--check` 校验），可由仓库源码完全重建。

本数据集为分类学名录汇编，供检索、对照、翻译与生物多样性信息学使用；**不构成任何命名行为（no nomenclatural act）**，新分类单元与命名修订请以正式发表文献为准。

**许可**：CC BY 4.0。**引用**：班奈特格林 (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录（2026.12.11 正式版）》[Data set]. Zenodo. https://doi.org/10.5281/zenodo.25093898（概念 DOI / 全部版本：https://doi.org/10.5281/zenodo.23646835）

**链接**：[项目网站](https://termite-extant-isoptera.org/) ｜ [源码仓库](https://github.com/bennetgreen-bilibili/-Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List.md) ｜ [数据集说明](https://github.com/bennetgreen-bilibili/-Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List.md/blob/main/dataset/README.md)

---

**English**

A checklist of all extant lineages of Isoptera (termites): Latin scientific names paired with Chinese standard names, version 2026.12.11. It covers 6 clades, 13 families, 18 subfamilies, 326 genera, 3021 species and 68 subspecies (**3089 taxon records**), together with 704 synonyms.

Each record gives the scientific name with authorship and year; the Chinese standard name; rank and parent species (for subspecies); the full classification (family–subfamily–genus, in Latin and Chinese); type-species flag; type locality; distribution (Chinese/English); synonyms with their type localities; and a permanent link to the corresponding species page on the project website. Data are provided as a flat one-row-per-taxon CSV (Darwin Core-style, 20 columns), a complete taxonomy tree in JSON, a long-format synonym table, family/subfamily counts, a Frictionless Data Package descriptor with a field dictionary, and DataCite 4.6 metadata, plus SHA-256 checksums for all files.

**Changes in this version (since the published 2026.10.17 release)**: this version archives the 2026.10.30 data that was never uploaded, with metadata refreshed for this release. Against 2026.10.17: 3 new genera (*Ekueitermes*, *Spiralitermes*, *Scheffrahnitermes*, all Apicotermitinae), 18 new species and 4 new subspecies; *Isognathotermes* revised; *Amitermes californicus* restored as valid; *Xiaitermes tiantaiensis* placed as a synonym of *X. yinxianensis*; 3 synonym pairs formally merged; taxon records 3071 → 3089 (species 3008 → 3021, subspecies 63 → 68, genera 323 → 326); the synonym table gained `localitySource` and `localityCounts` columns separating 'not aligned row by row' from 'no type locality in the source data'. README, CHANGELOG, CITATION and DataCite metadata carry the 2026.12.11 version and dates; the archive no longer carries a reference list (the bibliography remains on the site's `/list/` page).

**Provenance and methods**: the classification follows Krishna et al. (2013, *Treatise on the Isoptera of the world*) and Hellemans et al. (2024, *Nature Communications* 15:6724); genera, species, synonyms and distributions were cross-checked against termitologia.net, GBIF, Catalogue of Life and the Blattodea Species File. Chinese names are compiled or adapted by the author; check the original literature before formal use. All files are generated deterministically from the repository by `build_dataset.py` (standard library only; `--check` verifies reproducibility).

The dataset is a taxonomic compilation for look-up, cross-checking, translation and biodiversity informatics. It makes **no nomenclatural act**; new taxa and nomenclatural changes must be cited from the original publications.

**License**: CC BY 4.0. **Cite as**: Bennet Green (2026). Checklist of extant Isoptera (termites): Latin scientific names with Chinese standard names (version 2026.12.11) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25093898 (concept DOI for all versions: https://doi.org/10.5281/zenodo.23646835)

**Links**: [Project website](https://termite-extant-isoptera.org/) | [Source repository](https://github.com/bennetgreen-bilibili/-Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List.md) | [Dataset documentation](https://github.com/bennetgreen-bilibili/-Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List.md/blob/main/dataset/README.md)
