---
layout: default
title: ダウンロード：目録 CSV・JSON・文献リスト
description: "ダウンロードページ：現生シロアリ目録 CSV、アーカイブデータセット ZIP、Darwin Core Archive、主要データベース対照表、命名差異表。用途説明・形式・更新日を掲載（CC BY 4.0）。｜シロアリ目録：現生等翅下目 13 科・326 属・3021 種・68 亜種。"
lang: ja
author: 班奈特格林
permalink: /ja/download/
---

# ダウンロード

<p>目録データおよびアーカイブパッケージ（CC BY 4.0、著者名表示で自由にご利用いただけます）。現在のデータセットバージョン：<strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI：<a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}。</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>ファイル</th><th>内容説明</th><th>形式</th><th>更新日</th></tr></thead>
<tbody>
{% for f in downloads %}
  {%- assign note = '' -%}
  {%- if f.name contains '-dwca.zip' -%}
    {%- assign note = 'Darwin Core Archive（GBIF / 生物多様性プラットフォーム互換）' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' and f.name contains site.dataset.version -%}
    {%- assign note = '現行バージョンの完全アーカイブ（CSV、JSON、シノニム、参考文献、DataCite メタデータ）' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' -%}
    {%- assign note = '過去バージョンのアーカイブ' -%}
  {%- elsif f.name == 'isoptera-authority-crossref.csv' -%}
    {%- assign note = 'GBIF / Catalogue of Life / Wikidata / BSF 個別対照表' -%}
  {%- elsif f.name == 'isoptera-name-issues.csv' -%}
    {%- assign note = '命名の差異と要確認リスト' -%}
  {%- elsif f.name == 'isoptera-synonym-pairs.csv' -%}
    {%- assign note = '本サイト名と外部有効名のペア対応表' -%}
  {%- elsif f.extname == '.csv' -%}
    {%- assign note = '完全版ラテン学名—中国語正名対照表' -%}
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
<p>現在ダウンロード可能なファイルはありません。</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## ChecklistBank での公開

<p>アーカイブされた Darwin Core Archive は ChecklistBank でも公開されています：<a href="{{ site.dataset.checklistbank_url }}">データセットページ</a>（Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>）。コンセプト DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> は常に最新版を指し、本版の DOI <code>{{ site.dataset.checklistbank_version_doi }}</code> は {{ site.dataset.checklistbank_version_date }} のインポートスナップショットに対応します。標準 ChecklistBank API メタデータエンドポイント：<a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>。</p>
{% endif %}
