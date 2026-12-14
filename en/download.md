---
layout: default
title: Download
description: "Download area: extant termite checklist CSV, archived dataset ZIPs, Darwin Core Archive, authority cross-reference and name-issues tables under CC BY 4.0, with descriptions, formats and dates."
lang: en
author: 班奈特格林 (Bennet Green)
permalink: /en/download/
---

# Download

<p>Checklist tables and versioned archives (CC BY 4.0, free to use with attribution). Current dataset version: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>File</th><th>Contents</th><th>Format</th><th>Updated</th></tr></thead>
<tbody>
{% for f in downloads %}
  {%- assign note = '' -%}
  {%- if f.name contains '-dwca.zip' -%}
    {%- assign note = 'Darwin Core Archive (GBIF / biodiversity portal compatible)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' and f.name contains site.dataset.version -%}
    {%- assign note = 'Current full archive (CSV, JSON, synonyms, references, DataCite metadata)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' -%}
    {%- assign note = 'Previous version archive' -%}
  {%- elsif f.name == 'isoptera-authority-crossref.csv' -%}
    {%- assign note = 'Per-taxon cross-reference against GBIF, Catalogue of Life, Wikidata and BSF' -%}
  {%- elsif f.name == 'isoptera-name-issues.csv' -%}
    {%- assign note = 'Name discrepancies and review list' -%}
  {%- elsif f.name == 'isoptera-synonym-pairs.csv' -%}
    {%- assign note = 'Pairwise mapping between site names and external accepted names' -%}
  {%- elsif f.extname == '.csv' -%}
    {%- assign note = 'Full Latin–Chinese checklist table' -%}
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
<p>No files are currently available for download.</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## Hosted on ChecklistBank

<p>The archived Darwin Core Archive is also published in ChecklistBank: <a href="{{ site.dataset.checklistbank_url }}">dataset page</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). The concept DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> always resolves to the latest version; the DOI of this version, <code>{{ site.dataset.checklistbank_version_doi }}</code>, corresponds to the {{ site.dataset.checklistbank_version_date }} import snapshot. Standard ChecklistBank API metadata endpoint: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>.</p>
{% endif %}
