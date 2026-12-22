# 数据集 DOI 与归档发布指南

> 目标：将名录发布为带 DOI、可引用、可回溯的快照数据集，并与站点双向关联。逐步操作单见《Zenodo发布逐步操作手册.md》。

## 1. 路线选择

| 路线 | 费用 | DOI 前缀 | 说明 |
|---|---|---|---|
| **Zenodo**（首选） | 免费 | `10.5281` | CERN / DataCite；支持版本 DOI + 概念 DOI、ORCID；文件 45 天内可改 |
| **GBIF checklist**（暂缓） | 免费 | `10.15468` | 需挂靠已背书机构，个人无法直接注册；本仓库已撤下 DwC-A 发布包 |
| **ScienceDB** | 免费 | 常见 `10.57760` | 国内访问快、中文界面（部分带 CSTR） |
| **Pensoft BDJ 数据论文** | 有 APC | `10.3897` | 正式发表进 Scholar/WoS |
| Figshare / OSF / Dryad | 免费/收费 | — | 镜像备选 |

本仓库当前采用：**Zenodo 主 DOI + 站内回填**。

## 2. Zenodo 标准流程

1. 校验与生成：`python .github/workflows/build_dataset.py --check`（过期则 `--write`），产出 `dataset/` 与 `downloads/isoptera-checklist-v<ver>.zip`。
2. 在 Zenodo（关联 ORCID）上传 zip（新版用 **New version**），点击 **Get a DOI now!** 预留版本 DOI（勿删草稿）。
3. 将预留 DOI 填入 `dataset/metadata.json` 的 `doi.version`，重跑 `--write` 使包内 `README.md`、`CITATION.cff`、`datacite-metadata.xml` 带上真 DOI，删旧 zip 并重传新 zip。
4. 填写元数据（照抄 `metadata.json`）：英文主标题、中英摘要、Creators/ORCID、Resource type=`Dataset`、License=`CC BY 4.0`、Language=`Chinese (zho)`、Related identifiers（站点 `IsDocumentedBy` / 仓库 `IsSupplementedBy`）。
5. **Publish** 后获取概念 DOI，回填 `dataset/metadata.json` 的 `doi.concept`、`_config.yml` 的 `dataset:` 块及 `llms.txt`，重跑 `--write --check` 后提交部署。

## 3. GBIF checklist 备查

通过 `taxon.txt`、`meta.xml`、`eml.xml` 打包 Darwin Core Archive，经 IPT 发布。注意：当前分布为文字描述，不作为精确坐标 occurrence 发布。2026-10 起因机构背书限制暂缓。

## 4. 关键注意点

- 仅打包 `dataset/` 数据文件，勿打包整个网站。
- 必须含 `README.md`、`datapackage.json`、`LICENSE`（CC BY 4.0）与 `no nomenclatural act` 声明。
- 论文引用**版本 DOI**（可复现）；指向最新用**概念 DOI**。
- 唯一数据源为仓库 + `build_dataset.py`，避免多处手工维护。
- 发布后验证：`/data/`、`en/data/`、首页 JSON-LD、页脚、`rel="cite-as"`、DataCite Commons 及 `https://doi.org/<DOI>`。

## 5. 相关文件

| 文件 | 作用 |
|---|---|
| `.github/workflows/build_dataset.py` | 生成与校验（`--write` / `--check` / `--strict`） |
| `dataset/metadata.json` | 元数据唯一来源 |
| `dataset/datacite-metadata.xml` | DataCite 4.6 元数据 |
| `dataset/datapackage.json` | Frictionless 字段字典 |
| `dataset/README.md` / `dataset/CHECKSUMS.sha256` | 说明与校验和 |
| `downloads/isoptera-checklist-v<ver>.zip` | 上传用归档包 |
| `.zenodo.json` / `CITATION.cff` / `_config.yml` | 集成与站点 DOI 配置 |
