---
layout: default
title: Téléchargements
description: "Espace de téléchargement : tableau CSV de la liste des termites actuels, archives ZIP versionnées, archive Darwin Core, table de correspondance des autorités et liste des divergences de noms sous licence CC BY 4.0, avec descriptions, formats et dates."
lang: fr
author: 班奈特格林 (Bennet Green)
permalink: /fr/download/
---

# Téléchargements

<p>Tableaux de la liste et archives versionnées (licence CC BY 4.0, libre d'utilisation avec attribution). Version actuelle du jeu de données : <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI : <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>Fichier</th><th>Contenu</th><th>Format</th><th>Mise à jour</th></tr></thead>
<tbody>
{% for f in downloads %}
  {%- assign note = '' -%}
  {%- if f.name contains '-dwca.zip' -%}
    {%- assign note = 'Archive Darwin Core (compatible GBIF / portails de biodiversité)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' and f.name contains site.dataset.version -%}
    {%- assign note = 'Archive complète actuelle (CSV, JSON, synonymes, références, métadonnées DataCite)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' -%}
    {%- assign note = 'Archive d\'une version précédente' -%}
  {%- elsif f.name == 'isoptera-authority-crossref.csv' -%}
    {%- assign note = 'Correspondance par taxon avec GBIF, Catalogue of Life, Wikidata et BSF' -%}
  {%- elsif f.name == 'isoptera-name-issues.csv' -%}
    {%- assign note = 'Divergences de noms et liste à vérifier' -%}
  {%- elsif f.name == 'isoptera-synonym-pairs.csv' -%}
    {%- assign note = 'Correspondance par paires entre les noms du site et les noms acceptés externes' -%}
  {%- elsif f.extname == '.csv' -%}
    {%- assign note = 'Tableau complet de correspondance latin–chinois' -%}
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
<p>Aucun fichier n'est actuellement disponible au téléchargement.</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## Hébergé sur ChecklistBank

<p>L'archive Darwin Core est également publiée sur ChecklistBank : <a href="{{ site.dataset.checklistbank_url }}">page du jeu de données</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). Le DOI de concept <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> pointe toujours vers la dernière version ; le DOI de cette version, <code>{{ site.dataset.checklistbank_version_doi }}</code>, correspond à l'instantané importé le {{ site.dataset.checklistbank_version_date }}. Point d'accès API standard des métadonnées ChecklistBank : <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>.</p>
{% endif %}
