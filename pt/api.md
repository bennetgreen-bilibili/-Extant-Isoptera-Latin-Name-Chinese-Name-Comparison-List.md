---
layout: default
title: "API v1"
description: "JSON estático com CORS e sem chave de API"
lang: pt
author: 班奈特格林 (Bennet Green)
permalink: /pt/api/
---

# API v1

A API v1 serve arquivos JSON estáticos com CORS e **sem chave de API**:

<table class="stats-table">
<thead><tr><th>Endpoint</th><th>Conteúdo</th></tr></thead>
<tbody>
<tr><td><a href="{{ site.base_url }}/api/v1/meta.json"><code>/api/v1/meta.json</code></a></td><td>version &amp; counts</td></tr>
<tr><td><a href="{{ site.base_url }}/api/v1/tree.json"><code>/api/v1/tree.json</code></a></td><td>taxonomy tree</td></tr>
<tr><td><a href="{{ site.base_url }}/api/v1/names.json"><code>/api/v1/names.json</code></a></td><td>name lookup table</td></tr>
<tr><td><code>/api/v1/species/&lt;slug&gt;.json</code></td><td>3,089 species records</td></tr>
</tbody>
</table>

[API v1 (EN)](/en/api/)
