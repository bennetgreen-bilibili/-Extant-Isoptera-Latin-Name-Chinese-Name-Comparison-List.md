---
layout: default
title: "Downloads"
description: "CSV, arquivos ZIP e Darwin Core Archive (CC BY 4.0)"
lang: pt
author: 班奈特格林 (Bennet Green)
permalink: /pt/download/
---

# Downloads

<p>Tabelas da lista e arquivos versionados (CC BY 4.0, uso livre com atribuição). Versão atual: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>Arquivo</th><th>Formato</th><th>Atualizado</th></tr></thead>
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
<p>Nenhum arquivo disponível para download no momento.</p>
{% endif %}
