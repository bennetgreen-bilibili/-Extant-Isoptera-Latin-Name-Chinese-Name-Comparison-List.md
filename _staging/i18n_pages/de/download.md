---
layout: default
title: Download — Checkliste als CSV, JSON und Literaturliste
description: "Downloadbereich: Checkliste der rezenten Termiten als CSV, archivierte Datensatz-ZIPs, Darwin Core Archive, Abgleichstabellen mit Autoritätsdatenbanken und Liste der Namensabweichungen unter CC BY 4.0, mit Inhaltsbeschreibung, Format und Aktualisierungsdatum."
lang: de
author: 班奈特格林 (Bennet Green)
permalink: /de/download/
---

# Download

<p>Checklistendaten und archivierte Pakete (CC BY 4.0, frei nutzbar bei Namensnennung). Aktuelle Datensatzversion: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>Datei</th><th>Inhalt</th><th>Format</th><th>Aktualisiert</th></tr></thead>
<tbody>
{% for f in downloads %}
  {%- assign note = '' -%}
  {%- if f.name contains '-dwca.zip' -%}
    {%- assign note = 'Darwin Core Archive (kompatibel mit GBIF / Biodiversitätsplattformen)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' and f.name contains site.dataset.version -%}
    {%- assign note = 'Vollständiges Archiv der aktuellen Version (CSV, JSON, jüngere Synonyme, Literatur, DataCite-Metadaten)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' -%}
    {%- assign note = 'Archiv einer früheren Version' -%}
  {%- elsif f.name == 'isoptera-authority-crossref.csv' -%}
    {%- assign note = 'Eintrag-für-Eintrag-Abgleich mit GBIF / Catalogue of Life / Wikidata / BSF' -%}
  {%- elsif f.name == 'isoptera-name-issues.csv' -%}
    {%- assign note = 'Liste der Namensabweichungen und offenen Prüfungen' -%}
  {%- elsif f.name == 'isoptera-synonym-pairs.csv' -%}
    {%- assign note = 'Paarweise Zuordnung zwischen Website-Namen und extern akzeptierten Namen' -%}
  {%- elsif f.extname == '.csv' -%}
    {%- assign note = 'Vollständige lateinisch–chinesische Vergleichstabelle' -%}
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
<p>Derzeit stehen keine Dateien zum Download bereit.</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## Hosting auf ChecklistBank

<p>Das archivierte Darwin Core Archive wird zeitgleich auf ChecklistBank veröffentlicht: <a href="{{ site.dataset.checklistbank_url }}">Datensatzseite</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). Die Konzept-DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> verweist stets auf die neueste Version; die DOI dieser Version <code>{{ site.dataset.checklistbank_version_doi }}</code> entspricht dem Import-Snapshot vom {{ site.dataset.checklistbank_version_date }}. Standard-Endpunkt für ChecklistBank-API-Metadaten: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>.</p>
{% endif %}
