---
layout: default
title: Données structurées
description: "Données JSON lisibles par machine : data/index.json contient l'arbre taxonomique complet et 22 autres fichiers le découpent par clade, famille et sous-famille."
lang: fr
author: 班奈特格林 (Bennet Green)
date: 2026-10-17
version: 2026.12.11
keywords: [termites, Isoptera, données structurées, JSON, liste, taxonomie, Termitidae]
permalink: /fr/data/
---

# Données structurées

<p>Les données lisibles par machine sont découpées par taxon ; le point d'entrée est <a href="{{ site.base_url }}/fr/data/index.json"><code>data/index.json</code></a> (arbre taxonomique complet comprenant 6 clades, 13 familles, 18 sous-familles, ainsi que le manifeste complet des fichiers). Les <strong>22 fichiers JSON</strong> ci-dessous sont tous accessibles et téléchargeables indépendamment.</p>

## Jeu de données archivé et DOI

<p>Toutes les entrées de la liste sont également regroupées sous forme de jeu de données archivé et citable (<strong>3 089 entrées</strong> : CSV à une ligne par taxon, JSON taxonomique, table des synonymes, liste des références, fiche DataCite 4.6 et licence CC BY 4.0). Téléchargement :
<a href="{{ site.base_url }}/{{ site.dataset.archive_file }}"><code>{{ site.dataset.archive_file }}</code></a>.</p>

<ul>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-checklist.csv"><code>dataset/data/isoptera-checklist.csv</code></a> — 3 089 fiches taxonomiques (nom chinois, localité type, répartition, synonymes)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-taxonomy.json"><code>dataset/data/isoptera-taxonomy.json</code></a> — arbre taxonomique complet (clade–famille–sous-famille–genre–espèce/sous-espèce)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-synonyms.csv"><code>dataset/data/isoptera-synonyms.csv</code></a> — table des synonymes avec localités types et statut d'alignement</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-counts.csv"><code>dataset/data/isoptera-counts.csv</code></a> — effectifs par famille/sous-famille</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-references.csv"><code>dataset/data/isoptera-references.csv</code></a> — 77 références (avec DOI lorsqu'ils sont disponibles)</li>
  <li><a href="{{ site.base_url }}/dataset/datapackage.json"><code>datapackage.json</code></a> — dictionnaire des champs (Frictionless Data Package)</li>
  <li><a href="{{ site.base_url }}/dataset/datacite-metadata.xml"><code>datacite-metadata.xml</code></a> — fiche de métadonnées DataCite</li>
  <li><a href="{{ site.base_url }}/dataset/README.md">README du jeu de données</a> — provenance, méthodes, champs, limites et citation</li>
</ul>

{% if site.dataset.checklistbank_url %}<p><strong>ChecklistBank</strong> : l'archive Darwin Core est également publiée sur ChecklistBank — <a href="{{ site.dataset.checklistbank_url }}">page du jeu de données</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). Le DOI de concept <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> pointe toujours vers la dernière version ; le DOI de cette version, <code>{{ site.dataset.checklistbank_version_doi }}</code>, correspond à l'instantané importé le {{ site.dataset.checklistbank_version_date }}. API de métadonnées lisibles par machine : <a href="{{ site.dataset.checklistbank_api }}"><code>api.checklistbank.org/dataset/{{ site.dataset.checklistbank_key }}</code></a>.</p>{% endif %}

{% if site.dataset.doi %}<p><strong>DOI (version {{ site.dataset.version }})</strong> : <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% if site.dataset.concept_doi %}　<strong>DOI de concept (toujours la dernière version)</strong> : <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a>{% endif %}</p>

<p><strong>Citation (APA)</strong> : Bennet Green. (2026). <i>Checklist of extant Isoptera (termites): Latin scientific names with Chinese standard names</i> (Version {{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. <a href="https://doi.org/{{ site.dataset.doi }}">https://doi.org/{{ site.dataset.doi }}</a></p>{% else %}<p><strong>Citation (APA)</strong> : Bennet Green. (2026). <i>Checklist of extant Isoptera (termites): Latin scientific names with Chinese standard names</i> (Version {{ site.dataset.version }}) [Data set]. <a href="{{ site.base_url }}/">{{ site.base_url }}/</a></p>

<p>L'archive est prête pour le dépôt de DOI (README, métadonnées DataCite, licence CC BY 4.0 et sommes de contrôle SHA-256 incluses) ; le DOI permanent s'affichera dans cette section et dans le pied de page une fois attribué.</p>{% endif %}

{% include citation.html %}


## Par clade / famille

<ul>
  <li><a href="{{ site.base_url }}/fr/data/mastotermitidae.json"><strong>Mastotermitidae</strong></a> — 1 genre · 1 espèce</li>
  <li><a href="{{ site.base_url }}/fr/data/teletisoptera.json"><strong>Teletisoptera</strong> (Archotermopsidae / Hodotermitidae / Hodotermopsidae / Stolotermitidae)</a> — 4 familles · 8 genres · 37 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/kalotermitidae.json"><strong>Kalotermitidae</strong></a> — 23 genres · 480 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/neoisoptera-excl-termitidae.json"><strong>Neoisoptera excl. Termitidae</strong> (Psammotermitidae / Rhinotermitidae / Serritermitidae / Stylotermitidae / Termitogetonidae / Heterotermitidae)</a> — 6 familles · 14 genres · 359 espèces</li>
</ul>

## Termitidae (18 sous-familles, un fichier chacune)

<ul>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/amitermitinae.json">Amitermitinae</a> — 14 genres · 194 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/apicotermitinae.json">Apicotermitinae</a> — 68 genres · 241 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/crepititermitinae.json">Crepititermitinae</a> — 1 genre · 1 espèce</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/cubitermitinae.json">Cubitermitinae</a> — 28 genres · 149 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/cylindrotermitinae.json">Cylindrotermitinae</a> — 2 genres · 9 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/engelitermitinae.json">Engelitermitinae</a> — 1 genre · 1 espèce</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/foraminitermitinae.json">Foraminitermitinae</a> — 3 genres · 10 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/forficulitermitinae.json">Forficulitermitinae</a> — 1 genre · 1 espèce</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/macrotermitinae.json">Macrotermitinae</a> — 12 genres · 373 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/microcerotermitinae.json">Microcerotermitinae</a> — 2 genres · 150 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/mirocapritermitinae.json">Mirocapritermitinae</a> — 14 genres · 135 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/nasutitermitinae.json">Nasutitermitinae</a> — 81 genres · 606 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/neocapritermitinae.json">Neocapritermitinae</a> — 3 genres · 20 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/promirotermitinae.json">Promirotermitinae</a> — 2 genres · 39 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/protohamitermitinae.json">Protohamitermitinae</a> — 2 genres · 2 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/sphaerotermitinae.json">Sphaerotermitinae</a> — 1 genre · 1 espèce</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/syntermitinae.json">Syntermitinae</a> — 22 genres · 105 espèces</li>
  <li><a href="{{ site.base_url }}/fr/data/termitidae/termitinae.json">Termitinae</a> — 23 genres · 107 espèces</li>
</ul>

## Index de recherche et accès programmatique

<ul>
  <li><a href="{{ site.base_url }}/search-index.json"><code>search-index.json</code></a> — index de recherche de la liste (pinyin / chinois traditionnel / synonymes, avec champ famille ; généré par <code>build_search_index.py</code>)</li>
  <li><a href="{{ site.base_url }}/fr/api/"><strong>API v1</strong></a> &mdash; JSON en lecture seule : <a href="{{ site.base_url }}/fr/api/v1/names.json"><code>api/v1/names.json</code></a> contient 11 486 clés de noms (noms scientifiques, noms chinois, synonymes, genres et familles, renvoyant <code>match</code> et candidats ambigus), <a href="{{ site.base_url }}/fr/api/v1/species/coptotermes-formosanus.json"><code>api/v1/species/&lt;slug&gt;.json</code></a> renvoie une fiche d'espèce ou de sous-espèce ; les points d'accès et les champs sont documentés sur <a href="{{ site.base_url }}/fr/api/">/fr/api/</a>, et <a href="{{ site.base_url }}/fr/api/v1/index.json"><code>index.json</code></a> est la liste lisible par machine des points d'accès.</li>
  <li><a href="{{ site.base_url }}/fr/data/name-issues.json"><code>data/name-issues.json</code></a> — divergences de noms et file de vérification (type de problème, liens vers les fiches externes, confiance de correspondance ; <code>synonym_pairs</code> donne paire par paire la relation entre notre nom et le nom accepté revendiqué par une base externe (synonyme / différence de combinaison), le sens du nom retenu (externe / notre nom / indécis), le verdict de chaque base et le statut d'enregistrement ; <code>species_authority</code> alimente la consultation sur les fiches d'espèces ; également en <a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv">CSV</a> et en <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv">table par paires</a>)</li>
  <li><a href="{{ site.base_url }}/sitemap.txt">sitemap.txt</a> — toutes les URL du site, une par ligne</li>
  <li>S'abonner : <a href="{{ site.base_url }}/feed.xml">feed.xml (Atom)</a> · <a href="{{ site.base_url }}/feed.json">feed.json (JSON Feed)</a> · <a href="{{ site.base_url }}/changelog.atom">changelog.atom (journal des modifications)</a></li>
  <li>Découverte de recherche : <a href="{{ site.base_url }}/opensearch.xml">opensearch.xml</a> (ajouter ce site comme moteur de recherche dans le navigateur ; URL de requête <code>/search/?q=…</code>)</li>
</ul>

<h2 id="authority">Recoupement avec les autorités externes</h2>

<p>Le bloc « Autres bases de données » de chaque fiche d'espèce est généré par <code>.github/workflows/build_authority_links.py</code>, qui interroge l'<a href="https://api.gbif.org/v1/species/match">API GBIF Backbone</a>, l'<a href="https://api.checklistbank.org/">API ChecklistBank de Catalogue of Life</a> et <a href="https://query.wikidata.org/">Wikidata SPARQL</a> (propriété P225 taxon name) par nom scientifique. Ce script ajoute uniquement des liens et des indicateurs de cohérence &mdash; <strong>les données de la liste ne sont jamais modifiées</strong>.
{%- if site.data.authority_links %}{%- assign A = site.data.authority_links %}{%- assign C = A.meta.counts %}
Cache actuel (extrait le {{ A.meta.generated | slice: 0, 10 }}) : sur <strong>{{ C.total }}</strong> noms, <strong>{{ C.gbif_linked }}</strong> sont liés à GBIF ({{ C.gbif_accepted }} acceptés, {{ C.gbif_synonym }} synonymes), <strong>{{ C.col_linked }}</strong> à Catalogue of Life, <strong>{{ C.wikidata }}</strong> disposent d'un élément Wikidata ; <strong>{{ C.consistent }}</strong> concordent avec les deux noms acceptés et <strong>{{ C.flagged }}</strong> portent un signalement.{%- endif %}</p>

<ul>
  <li><a href="{{ site.base_url }}/downloads/isoptera-authority-crossref.csv"><code>isoptera-authority-crossref.csv</code></a> &mdash; table de recoupement (identifiants GBIF / Catalogue of Life, statuts, noms acceptés, QID Wikidata et indicateurs) pour téléchargement et vérification manuelle.</li>
  <li>Règle de liaison : les liens GBIF ne sont émis que lorsque <code>matchType=EXACT</code> (ou FUZZY avec un score de confiance &ge; 95) et que le rang est espèce/sous-espèce, afin qu'un rang supérieur ou une correspondance peu fiable ne soit jamais attribué à ce taxon.</li>
  <li>Catalogue mondial : Blattodea Species File (<a href="https://cockroach.speciesfile.org">cockroach.speciesfile.org</a>, qui intègre désormais l'ancien Isoptera Species File, construit avec TaxonWorks / TaxonPages){% if site.data.bsf_links %}{% assign B = site.data.bsf_links.meta.counts %} &mdash; <strong>{{ B.valid }}</strong> noms valides et <strong>{{ B.synonym }}</strong> synonymes appariés automatiquement ; <strong>{{ B.ambiguous }}</strong> entrées ambiguës et <strong>{{ B.missing }}</strong> introuvables restent à vérifier. Les entrées sur les fiches d'espèces portent la mention « apparié automatiquement » jusqu'à confirmation humaine.{% endif %}</li>
  <li>Données structurées : les fiches d'espèces publient également du JSON-LD schema.org <code>Taxon</code> + <code>BreadcrumbList</code> dont le champ <code>sameAs</code> pointe vers ces enregistrements externes et <code>isPartOf</code> vers l'entité Dataset du site.</li>
  <li><a href="{{ site.base_url }}/fr/data/references.json"><code>data/references.json</code></a> &mdash; données enrichies via Crossref pour les 77 références (DOI, champs Crossref, citations de style GB/T 7714 / APA / Vancouver, BibTeX / RIS / CSL-JSON).</li>
</ul>
