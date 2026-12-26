---
layout: default
title: "Downloads: lista CSV, JSON e referências"
description: "Área de downloads: lista de térmitas viventes em CSV, pacotes arquivados do conjunto de dados em ZIP, Darwin Core Archive, tabela de referência cruzada com bases autoritativas e lista de divergências nomenclaturais, com descrição, formato e data de atualização sob licença CC BY 4.0.｜Lista de térmitas: Isoptera viventes com 13 famílias, 326 gêneros, 3021 espécies e 68 subespécies."
lang: pt
author: 班奈特格林 (Bennet Green)
permalink: /pt/download/
---

# Downloads

<p>Dados da lista e pacotes arquivados (CC BY 4.0, uso gratuito mediante atribuição de autoria). Versão atual do conjunto de dados: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>Arquivo</th><th>Descrição do conteúdo</th><th>Formato</th><th>Atualizado em</th></tr></thead>
<tbody>
{% for f in downloads %}
  {%- assign note = '' -%}
  {%- if f.name contains '-dwca.zip' -%}
    {%- assign note = 'Darwin Core Archive (compatível com GBIF / plataformas de biodiversidade)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' and f.name contains site.dataset.version -%}
    {%- assign note = 'Arquivo completo da versão atual (CSV, JSON, sinônimos juniores, referências e metadados DataCite)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' -%}
    {%- assign note = 'Arquivo de versão anterior' -%}
  {%- elsif f.name == 'isoptera-authority-crossref.csv' -%}
    {%- assign note = 'Referência cruzada por táxon com GBIF / Catalogue of Life / Wikidata / BSF' -%}
  {%- elsif f.name == 'isoptera-name-issues.csv' -%}
    {%- assign note = 'Divergências nomenclaturais e pendências para revisão' -%}
  {%- elsif f.name == 'isoptera-synonym-pairs.csv' -%}
    {%- assign note = 'Mapeamento em pares entre nomes deste site e nomes aceitos externos' -%}
  {%- elsif f.extname == '.csv' -%}
    {%- assign note = 'Tabela completa de correspondência latim–chinês' -%}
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
<p>Nenhum arquivo disponível para download no momento.</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## Hospedado no ChecklistBank

<p>O Darwin Core Archive arquivado também foi publicado no ChecklistBank: <a href="{{ site.dataset.checklistbank_url }}">página do conjunto de dados</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). O DOI de conceito <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> aponta sempre para a versão mais recente; o DOI desta versão, <code>{{ site.dataset.checklistbank_version_doi }}</code>, corresponde ao instantâneo importado em {{ site.dataset.checklistbank_version_date }}. Endpoint padrão de metadados da API do ChecklistBank: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>.</p>
{% endif %}
