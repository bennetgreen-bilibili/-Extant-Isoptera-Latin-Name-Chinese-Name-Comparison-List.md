---
layout: default
title: 下载：名录 CSV、JSON 与文献清单
description: "下载区：现生白蚁名录 CSV、归档数据集 ZIP、Darwin Core Archive、权威库对照表与命名差异表，含用途说明、格式与更新日期，采用 CC BY 4.0 许可。｜白蚁名录：现生等翅下目 13 科、326 属、3021 种、68 亚种。"
lang: zh-CN
author: 班奈特格林
permalink: /download/
---

# 下载

<p>名录数据与归档包（CC BY 4.0，注明作者可免费使用）。当前数据集版本：<strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI：<a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}。</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>文件</th><th>内容说明</th><th>格式</th><th>更新日期</th></tr></thead>
<tbody>
{% for f in downloads %}
  {%- assign note = '' -%}
  {%- if f.name contains '-dwca.zip' -%}
    {%- assign note = 'Darwin Core Archive（GBIF / 生物多样性平台兼容）' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' and f.name contains site.dataset.version -%}
    {%- assign note = '当前版本完整归档（CSV、JSON、次异名、参考文献、DataCite 元数据）' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' -%}
    {%- assign note = '历史版本归档' -%}
  {%- elsif f.name == 'isoptera-authority-crossref.csv' -%}
    {%- assign note = 'GBIF / Catalogue of Life / Wikidata / BSF 逐条对照表' -%}
  {%- elsif f.name == 'isoptera-name-issues.csv' -%}
    {%- assign note = '命名差异与待核对清单' -%}
  {%- elsif f.name == 'isoptera-synonym-pairs.csv' -%}
    {%- assign note = '本站名与外部接受名逐对归并表' -%}
  {%- elsif f.extname == '.csv' -%}
    {%- assign note = '完整拉丁学名—中文正名对照表' -%}
  {%- endif -%}
  <tr>
    <td><a href="{{ site.base_url }}{{ f.path }}" download>{{ f.name }}</a></td>
    <td>{{ note }}</td>
    <td class="num">{{ f.extname | remove_first: '.' | upcase }}</td>
    <td class="num">{{ f.modified_time | date: "%Y-%m-%d" }}</td>
  </tr>
{% endfor %}
</tbody>
</table>
{% else %}
<p>当前暂无可下载文件。</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## ChecklistBank 托管

<p>归档的 Darwin Core Archive 已同步发布于 ChecklistBank：<a href="{{ site.dataset.checklistbank_url }}">数据集页</a>（Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>）。概念 DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> 始终指向最新版；本版 DOI <code>{{ site.dataset.checklistbank_version_doi }}</code> 对应 {{ site.dataset.checklistbank_version_date }} 的导入快照。标准 ChecklistBank API 元数据入口：<a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>。</p>
{% endif %}
