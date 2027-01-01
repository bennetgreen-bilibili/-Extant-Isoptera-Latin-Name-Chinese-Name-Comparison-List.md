#!/usr/bin/env bash
# 离线重建派生产物。仅当构建计划已确认只改动静态资源时使用 --assets-only。
#
# 顺序与 .github/workflows/pages.yml（部署）、.github/workflows/validate.yml（PR 闸门）
# 保持一致：数据文件 → 索引页 → 分类数据 → 页脚正文 → 图片页 → 层级页 → sitemap
# → 检索索引 → 归档数据集 → Darwin Core Archive → 版本记录 → 命名差异看板 → API JSON
# → 静态资源指纹。
#
# 两个调用方：
#   1. 本地提交前收尾：改了 _species / _data / dataset/CHANGELOG.md 等源文件后跑一次，
#      再把改动一起提交（否则 CI 的「生成产物过期」检查会红）。
#   2. validate.yml 与 Pages 手动或定期构建。main 推送的校验产物由发布任务复用。
#
# 幂等：连续跑两次，第二次不应产生任何字节变化。
set -euo pipefail

cd "$(dirname "$0")/.."

generate() {
  local start=$SECONDS rc=0
  python "$@" || rc=$?
  if [[ -n "${GITHUB_STEP_SUMMARY:-}" ]]; then
    printf '| `%s` | %d | %d |\n' "$1" "$((SECONDS - start))" "$rc" >> "$GITHUB_STEP_SUMMARY"
  fi
  return "$rc"
}

refresh_assets() {
  generate _tools/stamp_assets.py
  generate _tools/check_lang_pages.py --ci
}

if [[ -n "${GITHUB_STEP_SUMMARY:-}" ]]; then
  printf '### Offline generation\n\n| Generator | Seconds | Exit code |\n|---|---:|---:|\n' >> "$GITHUB_STEP_SUMMARY"
fi

case "${1:-}" in
  --assets-only) refresh_assets; exit 0 ;;
  "") ;;
  *) echo "Usage: bash _tools/regen_all.sh [--assets-only]" >&2; exit 2 ;;
esac

generate _tools/extract_taxon_data.py --check
generate _tools/build_list_index.py
generate _tools/build_taxonomy_data.py --write
generate .github/workflows/build_genus_index.py
generate .github/workflows/build_species_body.py --write
generate .github/workflows/build_photo_pages.py
generate .github/workflows/build_taxonomy_pages.py
generate .github/workflows/build_sitemap_txt.py
generate .github/workflows/build_sitemap_core.py
generate .github/workflows/build_sitemap_shards.py
generate .github/workflows/build_search_index.py --write --no-enrich
generate .github/workflows/build_dataset.py --write
# DwC-A 依赖上一步产出的 isoptera-taxonomy.json 与 isoptera-synonyms.csv，必须排在它之后
generate _tools/build_dwca.py --write
generate _tools/build_changelog.py --write
generate .github/workflows/build_name_issues.py --write

# 西语地名表：把 _species/*.md 的 distribution_en 逐段地名换成西语，供 es 物种页与
# API 的 distribution.es 共用（未收录片段保留原文；纯确定性替换）。
generate _tools/build_distribution_es.py

# 结构化形态特征：把现有形态描述拆成逐字句子，按 caste × 特性归档（全物种）。
generate _tools/morphology/build_traits.py --write

# 种级形态描述覆盖率与待补物种清单（供首页滚轴读取）。
generate _tools/build_morphology_coverage.py --write
generate _tools/build_id_index.py --write

# API 静态 JSON：依赖上一步的 name_issues.json，以及 build_dataset 产出的
# dataset/data/isoptera-taxonomy.json 与 isoptera-synonyms.csv。
generate _tools/build_api.py --write

# Python 包 packages/termite-names 自带的 names.json 副本：与上一步的 api/v1/names.json
# 保持字节一致（离线安装后可查），CI 用 --check 拦截漂移。
generate _tools/sync_termite_names_pkg.py

# 静态资源缓存戳：按 assets/*.css|js 的内容取指纹写进 _data/build.json。
# 模板里 CSS/JS 的 ?v= 读它，内容不变则 URL 不变（浏览器缓存得以命中）；
# 必须排在最后、且在任何会被模板读取的产物之后，保证与最终提交的 assets 一致。
refresh_assets

# 仓库根目录 SITE-INDEX.md 的现状快照（计数）。必须排在所有计数来源之后：
# 它统计 taxonomy.json、_species/、各页面目录，以及 _data/ 的顶层文件与分片目录（含分片数）。
# 登记检查（--check）把 SITE-INDEX.md 与 _meta/*.md 一起算。
generate _tools/build_ai_index.py --write

echo "OK: 派生产物已全部重建"
