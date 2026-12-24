---
layout: default
title: "ダウンロード"
description: "CSV・ZIP アーカイブ・Darwin Core Archive（CC BY 4.0）"
lang: ja
author: 班奈特格林 (Bennet Green)
permalink: /ja/download/
---

# ダウンロード

<p>目録表と版別アーカイブ（CC BY 4.0、出典表記で自由利用可）。現行版： <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>ファイル</th><th>形式</th><th>更新日</th></tr></thead>
<tbody>
{% for f in downloads %}
  <tr>
    <td><a href="{{ site.base_url }}{{ f.path }}" download>{{ f.name }}</a></td>
    <td class="num">{{ f.extname | remove_first: '.' | upcase }}</td>
    <td class="num">{{ f.modified_time | date: "%Y-%m-%d" }}</td>
  </tr>
{% endfor %}
</tbody>
</table>
{% else %}
<p>現在ダウンロード可能なファイルはありません。</p>
{% endif %}
