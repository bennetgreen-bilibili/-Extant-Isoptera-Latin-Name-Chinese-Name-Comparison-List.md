---
layout: default
title: Téléchargement
description: "Espace de téléchargement : CSV de l'inventaire, archives ZIP, Darwin Core Archive et tables de correspondance (CC BY 4.0)."
lang: fr
author: 班奈特格林 (Bennet Green)
permalink: /fr/download/
---

# Téléchargement

<p>Tables de l'inventaire et archives versionnées (CC BY 4.0, réutilisation libre avec attribution). Version actuelle : <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI : <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>Fichier</th><th>Format</th><th>Mise à jour</th></tr></thead>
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
<p>Aucun fichier n'est disponible au téléchargement pour le moment.</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## ChecklistBank

<p>L'archive Darwin Core est également publiée sur ChecklistBank : <a href="{{ site.dataset.checklistbank_url }}">page du jeu de données</a> (DOI : <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>).</p>
{% endif %}
