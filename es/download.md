---
layout: default
title: Descargas
description: "Zona de descargas: CSV del listado de termitas actuales, paquetes archivados ZIP, Darwin Core Archive, cotejo con bases externas y tabla de discrepancias bajo CC BY 4.0, con descripción, formato y fecha."
lang: es
author: 班奈特格林 (Bennet Green)
permalink: /es/download/
---

# Descargas

<p>Tablas del listado y paquetes archivados (CC BY 4.0, de uso libre citando al autor). Versión actual del conjunto de datos: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>Archivo</th><th>Contenido</th><th>Formato</th><th>Fecha</th></tr></thead>
<tbody>
{% for f in downloads %}
  {%- assign note = '' -%}
  {%- if f.name contains '-dwca.zip' -%}
    {%- assign note = 'Darwin Core Archive (compatible con GBIF y portales de biodiversidad)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' and f.name contains site.dataset.version -%}
    {%- assign note = 'Archivo completo actual (CSV, JSON, sinónimos, referencias, metadatos DataCite)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' -%}
    {%- assign note = 'Archivo de versión anterior' -%}
  {%- elsif f.name == 'isoptera-authority-crossref.csv' -%}
    {%- assign note = 'Cotejo por taxón con GBIF, Catalogue of Life, Wikidata y BSF' -%}
  {%- elsif f.name == 'isoptera-name-issues.csv' -%}
    {%- assign note = 'Discrepancias de nomenclatura y lista de revisión' -%}
  {%- elsif f.name == 'isoptera-synonym-pairs.csv' -%}
    {%- assign note = 'Correspondencia por pares entre nombres del sitio y nombres aceptados externos' -%}
  {%- elsif f.extname == '.csv' -%}
    {%- assign note = 'Tabla completa de nombres latinos y chinos' -%}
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
<p>Actualmente no hay archivos disponibles para descargar.</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## Alojado en ChecklistBank

<p>El Darwin Core Archive archivado también se publica en ChecklistBank: <a href="{{ site.dataset.checklistbank_url }}">página del conjunto de datos</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). El DOI conceptual <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> siempre apunta a la última versión; el DOI de esta versión, <code>{{ site.dataset.checklistbank_version_doi }}</code>, corresponde a la instantánea importada el {{ site.dataset.checklistbank_version_date }}. Punto de acceso estándar de la API de ChecklistBank para metadatos: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>.</p>
{% endif %}
