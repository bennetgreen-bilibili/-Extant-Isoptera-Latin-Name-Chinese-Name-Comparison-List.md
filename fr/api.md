---
layout: default
title: "API v1 : JSON statique pour l'inventaire"
description: "Interrogez l'inventaire des Isoptera actuels en JSON statique, avec CORS et sans clé API."
lang: fr
author: 班奈特格林 (Bennet Green)
permalink: /fr/api/
---

# API v1 (JSON statique)

L'API v1 expose directement des fichiers JSON statiques avec CORS activé et **sans clé API** :

<table class="stats-table">
<thead><tr><th>Point de terminaison</th><th>Contenu</th></tr></thead>
<tbody>
<tr><td><a href="{{ site.base_url }}/api/v1/meta.json"><code>/api/v1/meta.json</code></a></td><td>Métadonnées de version et effectifs</td></tr>
<tr><td><a href="{{ site.base_url }}/api/v1/tree.json"><code>/api/v1/tree.json</code></a></td><td>Arbre taxonomique complet</td></tr>
<tr><td><a href="{{ site.base_url }}/api/v1/names.json"><code>/api/v1/names.json</code></a></td><td>Table de correspondance des noms latins, chinois et synonymes</td></tr>
<tr><td><code>/api/v1/species/&lt;slug&gt;.json</code></td><td>Fiche individuelle de chaque espèce (3 089 entrées)</td></tr>
</tbody>
</table>

Documentation complète et exemples de requêtes : [API v1 (EN)](/en/api/).
