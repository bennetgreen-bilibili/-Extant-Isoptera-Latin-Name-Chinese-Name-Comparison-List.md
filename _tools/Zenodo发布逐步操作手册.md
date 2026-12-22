# Zenodo 发布逐步操作手册（数据集 DOI）

> 原理与路线见《数据集DOI与归档发布指南.md》；本文件为操作清单。

## 当前发布记录（2026.12.11，已发布）

| 项 | 值 |
|---|---|
| Record | <https://zenodo.org/records/25093898>（API `status: published`，3/3 `is_last`） |
| 版本 DOI / 概念 DOI | `10.5281/zenodo.25093898` / `10.5281/zenodo.23646835` |
| 发布日期 | 2026-12-11（数据截至 2026-11-21；创建 `2026-12-11T15:28:26Z`） |
| 归档包 | `downloads/isoptera-checklist-v2026.12.11.zip`（479,931 B，MD5 `0cf1a116616190a371ebe18ecae155b1`，11 文件） |
| 上一版（2026.10.17） | <https://zenodo.org/records/23646836>，DOI `10.5281/zenodo.23646836`，485,846 B / MD5 `9ab772314d2712b5aad9e6adf9ed2d66` |
| 遗留 | 线上描述英文段误留 `version 2026.11.21` 两处（仓库 `_tools/Zenodo新版描述-2026.12.11.md` 已修，需 record 页 Edit 元数据） |

本版要点：+3 属（*Ekueitermes*、*Spiralitermes*、*Scheffrahnitermes*）、+18 种、+4 亚种（3089 条记录：种 3021、亚种 68、属 326、科 13、亚科 18、支系 6；次异名 704）；异名表新增 `localitySource`/`localityCounts`；移除 `data/isoptera-references.csv` 与主表/计数表 `clade`/`cladeZh` 列。

## 0. 开工前自检

```powershell
[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false); $env:PYTHONIOENCODING='utf-8'
python .github/workflows/build_dataset.py --check
```
过期则先跑 `--write`，确认输出 `ok: 全部 12 个产物与生成结果一致`。

## 1. 账号与上传（新版本）

1. 登录 <https://zenodo.org>（绑定 ORCID `0009-0009-8563-8559`）。
2. 新版在上一版 record 页点 **New version**（勿新建 record，保持概念 DOI `10.5281/zenodo.23646835` 不变）。
3. 仅上传 `downloads/isoptera-checklist-v<ver>.zip`（内含 `CHANGELOG.md`, `CHECKSUMS.sha256`, `CITATION.cff`, `LICENSE`, `README.md`, `data/isoptera-checklist.csv`, `data/isoptera-counts.csv`, `data/isoptera-synonyms.csv`, `data/isoptera-taxonomy.json`, `datacite-metadata.xml`, `datapackage.json`）。勿传整个仓库或 `_tmp/`。

## 2. 元数据要点

| 字段 | 值 |
|---|---|
| Resource type | Dataset |
| Title (en) | `Checklist of extant Isoptera (termites): Latin scientific names with Chinese standard names (version <ver>)` |
| Translated title (zh) | `现存等翅下目（白蚁）拉丁学名—中文正名对照名录（<ver> 正式版）` |
| Creator / Affiliation | `Bennet Green` (ORCID) / `Independent researcher` |
| Description | 复制 `_tools/Zenodo新版描述-<ver>.md`（含 HTML `<p>`，需含 `no nomenclatural act`） |
| License / Language | CC BY 4.0 / Chinese (Simplified) |
| Keywords | en: termites, Isoptera, Blattodea, checklist, taxonomy, species list, Chinese names, scientific names, synonyms, biodiversity informatics；zh: 白蚁, 等翅目, 等翅下目, 拉丁学名, 中文正名, 物种名录, 分类学, 生物多样性, 次异名, 模式种 |
| Related works | ① `Is documented by` / `https://termite-extant-isoptera.org/` / `URL` / `Other`；② `Is supplemented by` / GitHub 仓库 URL / `URL` / `Software` |

## 3. 预留 DOI → 回填 → 重传 → 发布

1. Basic information → **Get a DOI now!** 获取预留版本 DOI（**勿删草稿**，删则 DOI 作废）。
2. 写入 `dataset/metadata.json` 的 `doi.version`（`concept` 保持 `10.5281/zenodo.23646835`）。
3. 重生成并校验三处已带真 DOI：
   ```powershell
   python .github/workflows/build_dataset.py --write
   Select-String -Path dataset/datacite-metadata.xml,dataset/README.md -Pattern "10.5281"
   Select-String -Path dataset/CITATION.cff -Pattern "^doi:"
   python .github/workflows/build_dataset.py --check
   ```
4. Zenodo 草稿删旧 zip，传新 zip（核对字节数），点 **Publish**。

## 4. 站内回填与验收

1. 同步 `_config.yml`（`dataset.doi` / `concept_doi` / `version` / `archive_file`）、`dataset/metadata.json`、`llms.txt`（手动补 DOI 行）。
2. 跑 `python .github/workflows/build_dataset.py --write && --check` → commit → push。
3. Pages 部署后验收：
   ```powershell
   $u = "https://termite-extant-isoptera.org/"
   $data = (Invoke-WebRequest "${u}data/" -UseBasicParsing).Content
   $home = (Invoke-WebRequest "$u" -UseBasicParsing).Content
   $sp   = (Invoke-WebRequest "${u}species/acangaobitermes-krishnai/" -UseBasicParsing).Content
   "data DOI: " + ($data -match '10\.5281/zenodo')
   "cite-as : " + ($data -match 'rel="cite-as"')
   "APA     : " + ($data -match 'doi\.org/10\.5281')
   "JSON-LD : " + ($home -match '"identifier"')
   "sp foot : " + ($sp -match '10\.5281/zenodo')
   ```
   另查 DataCite API：
   ```powershell
   Invoke-RestMethod "https://api.datacite.org/dois/10.5281/zenodo.XXXXXXXX" | ConvertTo-Json -Depth 4
   ```

## 5. 命令速查

```powershell
python .github/workflows/build_dataset.py            # 只统计自检
python .github/workflows/build_dataset.py --write    # 生成产物
python .github/workflows/build_dataset.py --check    # CI 校验
python .github/workflows/build_dataset.py --strict   # 校验 expectedCounts
Select-String -Path _config.yml,dataset/metadata.json,llms.txt -Pattern "10.5281"
(Invoke-RestMethod "https://zenodo.org/api/records/25093898").files | Select-Object key,size,checksum
```

## 6. 常见坑

- 删草稿会导致预留 DOI 作废；重来请直接改草稿。
- 预留 DOI 后务必重跑 `--write` 并重传 zip，否则包内留占位符。
- 发布后 45 天内可换文件，超期文件锁定，仅能改元数据或发 **New version**。
- 保持 `CC BY 4.0` 与 `no nomenclatural act` 声明一致。
- GBIF checklist（`10.15468`）因个人无法挂靠机构暂缓。
