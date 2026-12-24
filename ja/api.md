---
layout: default
title: "API v1"
description: "CORS 対応・キー不要の静的 JSON"
lang: ja
author: 班奈特格林 (Bennet Green)
permalink: /ja/api/
---

# API v1

API v1 は CORS 対応・**API キー不要**の静的 JSON を提供します：

<table class="stats-table">
<thead><tr><th>エンドポイント</th><th>内容</th></tr></thead>
<tbody>
<tr><td><a href="{{ site.base_url }}/api/v1/meta.json"><code>/api/v1/meta.json</code></a></td><td>version &amp; counts</td></tr>
<tr><td><a href="{{ site.base_url }}/api/v1/tree.json"><code>/api/v1/tree.json</code></a></td><td>taxonomy tree</td></tr>
<tr><td><a href="{{ site.base_url }}/api/v1/names.json"><code>/api/v1/names.json</code></a></td><td>name lookup table</td></tr>
<tr><td><code>/api/v1/species/&lt;slug&gt;.json</code></td><td>3,089 species records</td></tr>
</tbody>
</table>

[API v1 (EN)](/en/api/)
