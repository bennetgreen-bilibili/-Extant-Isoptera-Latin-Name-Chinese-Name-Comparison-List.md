---
layout: default
title: "Liste des termites — Isoptera actuels : taxonomie et noms"
description: "Liste des termites : 3 021 espèces et 68 sous-espèces actuelles réparties en 13 familles — noms latins, cartes de répartition, clés d'identification et données ouvertes (JSON, DOI)."
lang: fr
author: 班奈特格林 (Bennet Green)
date: 2026-10-17
version: 2026.12.11
keywords: [termites, Isoptera, liste, noms scientifiques, taxonomie, Termitidae]
permalink: /fr/
---

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "@id": "https://termite-extant-isoptera.org/#dataset",
{% if site.dataset.doi %} "identifier": { "@type": "PropertyValue", "propertyID": "DOI", "value": "{{ site.dataset.doi }}" },
 "sameAs": ["https://doi.org/{{ site.dataset.doi }}"{%- if site.dataset.checklistbank_url -%}, "https://doi.org/{{ site.dataset.checklistbank_doi }}", {{ site.dataset.checklistbank_url | jsonify }}{%- endif -%}],
{% endif %} "name": "Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }})",
 "alternateName": "Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List",
 "description": "Liste de correspondance latin–chinois des Isoptera actuels (termites) : 13 familles, 326 genres, 3021 espèces, 68 sous-espèces. Données découpées par clade/famille/sous-famille ; le point d'entrée data/index.json contient l'arbre taxonomique complet.",
 "url": "https://termite-extant-isoptera.org/",
 "creator": {
  "@type": "Person",
  "name": "Bennet Green (班奈特格林)"
 },
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "inLanguage": "fr",
 "version": "{{ site.dataset.version }}",
 "datePublished": "2026-10-13",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "distribution": [
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Arbre taxonomique et manifeste des fichiers (index.json)",
   "contentUrl": "https://termite-extant-isoptera.org/data/index.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Mastotermitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/mastotermitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Teletisoptera",
   "contentUrl": "https://termite-extant-isoptera.org/data/teletisoptera.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Kalotermitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/kalotermitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Neoisoptera excl. Termitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/neoisoptera-excl-termitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Amitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/amitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Apicotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/apicotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Crepititermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/crepititermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Cubitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cubitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Cylindrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cylindrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Engelitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/engelitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Foraminitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/foraminitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Forficulitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/forficulitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Macrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/macrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Microcerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/microcerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Mirocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/mirocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Nasutitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/nasutitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Neocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/neocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Promirotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/promirotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Protohamitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/protohamitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Sphaerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/sphaerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Syntermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/syntermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Termitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/termitinae.json"
  }
 ],
 "citation": [
  "Krishna K, Grimaldi DA, Krishna V, Engel MS. Treatise on the Isoptera of the world. Bull Am Mus Nat Hist. 2013; 377:1-2704. doi: 10.1206/377.1.",
  "Engel MS, Grimaldi DA, Krishna K. Termites (Isoptera): their phylogeny, classification, and rise to ecological dominance. Am Mus Novit. 2009; 3650:1-27. doi: 10.1206/651.1.",
  "Hellemans S, et al. Genomic data provide insights into the classification of extant termites. Nat Commun. 2024; 15:6724. doi: 10.1038/s41467-024-51028-y."
 ]
}
</script>

<section class="count-ledger" aria-label="Effectifs de la liste">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">Familles</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">Sous-familles</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">Genres</span></div>
  <div class="count-item"><span class="count-num">3 021</span><span class="count-label">Espèces</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">Sous-espèces</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/fr/list/">Parcourir la liste</a>
    <a href="{{ site.base_url }}/fr/search/">Rechercher</a>
  </div>
</section>

{% include morphology-coverage.html %}

## Pages

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/list/"><div class="dir-head"><span class="dir-name">Liste</span><span class="dir-meta">/fr/list/</span></div><p class="dir-desc">Index complet de la liste (clade–famille–sous-famille–genre–espèce), avec cartes de répartition GBIF intégrées sur les pages de familles et de genres et références citées sur chaque page concernée.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/search/"><div class="dir-head"><span class="dir-name">Recherche</span><span class="dir-meta">/fr/search/</span></div><p class="dir-desc">Recherche intégrale sur la liste, les 3 089 fiches d'espèces, les statistiques et les données (pinyin et chinois traditionnel pris en charge).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/papers/"><div class="dir-head"><span class="dir-name">Articles</span><span class="dir-meta">/fr/papers/</span></div><p class="dir-desc">Recherche bibliographique via OpenAlex et Crossref par nom scientifique, nom chinois ou mot-clé, fusionnant les synonymes avec export GB/T 7714 / BibTeX / RIS.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/basics/"><div class="dir-head"><span class="dir-name">Bases</span><span class="dir-meta">/fr/basics/</span></div><p class="dir-desc">Index de morphologie : capsule céphalique, fontanelle, mandibules, ailes, tarses, plaques abdominales et organes internes, avec noms latins et français, notes sur les castes et variantes terminologiques.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/stats/"><div class="dir-head"><span class="dir-name">Statistiques</span><span class="dir-meta">/fr/stats/</span></div><p class="dir-desc">Effectifs d'espèces par rang taxonomique (famille, sous-famille, genre).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/data/"><div class="dir-head"><span class="dir-name">Données</span><span class="dir-meta">/fr/data/</span></div><p class="dir-desc">Données structurées lisibles par machine (JSON découpé par taxon) et archive versionnée avec DOI.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/fr/api/</span></div><p class="dir-desc">Points d'accès JSON statiques en lecture seule (recherche par nom, index taxonomique, 3 089 fiches d'espèces ; CORS activé, sans clé).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/download/"><div class="dir-head"><span class="dir-name">Téléchargements</span><span class="dir-meta">/fr/download/</span></div><p class="dir-desc">Téléchargement direct des tableaux CSV, archives ZIP versionnées, archive Darwin Core et tables de correspondance avec les autorités.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/list/name-issues/"><div class="dir-head"><span class="dir-name">Divergences de noms</span><span class="dir-meta">/fr/list/name-issues/</span></div><p class="dir-desc">Entrées nécessitant une vérification manuelle après recoupement avec GBIF / Catalogue of Life / Blattodea Species File, filtrables par type, source et mot-clé.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/changelog/"><div class="dir-head"><span class="dir-name">Journal des modifications</span><span class="dir-meta">/fr/changelog/</span></div><p class="dir-desc">Historique des changements par version (date de publication), avec archives et flux Atom.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/fr/guestbook/"><div class="dir-head"><span class="dir-name">Livre d'or</span><span class="dir-meta">/fr/guestbook/</span></div><p class="dir-desc">Laisser un message (connexion avec GitHub).</p></a></li>
</ul>

<section class="colophon-grid" aria-label="À propos et contact">
  <div class="colophon-col">
    <h2>À propos et citation</h2>
    <p>Compilé par <strong>班奈特格林 (Bennet Green, bilibili)</strong> ; travail personnel, libre d'utilisation avec attribution (équivalent CC BY 4.0 ; les droits des illustrations appartiennent à leurs photographes). Version actuelle : <strong>{{ site.dataset.version }} (officielle)</strong> ; <code>*</code> signale l'espèce type, (N) indique le numéro de référence.</p>
    <p>Sources principales : « Termitology » (白蚁学), « World Termite Chinese-Name List » (世界白蚁中文名录), « Fauna Sinica » (中国动物志), <a href="https://www.termitologia.net/">termitologia.net</a>, <a href="http://organismnames.com/query.htm">organismnames.com</a>, <a href="https://www.gbif.org/">GBIF</a> ; les autres références figurent à la fin de la page Liste.</p>
    <blockquote>{% if site.dataset.doi %}班奈特格林 (Bennet Green). (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》 (Extant Isoptera Latin–Chinese Name Comparison List) (Version {{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}班奈特格林 (Bennet Green). (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》 (Extant Isoptera Latin–Chinese Name Comparison List) ({{ site.dataset.version }}). https://termite-extant-isoptera.org/fr/{% endif %}</blockquote>
    {% if site.dataset.doi %}<p class="doi-line"><strong>DOI du jeu de données</strong> : <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a> (DOI de version){% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a> (DOI de concept, pointe toujours vers la dernière version){% endif %} · <a href="{{ site.base_url }}/fr/data/">Documentation des données et des champs</a> · <a href="{{ site.dataset.checklistbank_url }}">page du jeu de données sur ChecklistBank</a> (<a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>)</p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>Contact et contributions bibliographiques</h2>
    <p>Toute référence permettant d'enrichir la liste est la bienvenue : taxons nouvellement publiés ou manquants, changements de noms et synonymies, localités types, mentions de répartition et anciennes traductions de noms avec leurs sources. Merci d'indiquer les auteurs, l'année, la revue ou l'ouvrage, et si possible le DOI ou la pagination.</p>
    <p><strong>Groupe QQ</strong> : « 班奈特格林的主巢 » (Bennet Green's Main Nest), <code>952218784</code></p>
    <p><strong>Courriel</strong> : <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a></p>
    <p>Vous pouvez aussi laisser un message sur le <a href="{{ site.base_url }}/fr/guestbook/">livre d'or</a> ou vous abonner via <a href="{{ site.base_url }}/changelog.atom">Atom</a>.</p>
    <p><strong>Note sur la traduction</strong> : toutes les langues de ce site comprennent des contenus traduits automatiquement. L'auteur ne peut vérifier manuellement que le chinois et l'anglais. Si vous repérez des erreurs de traduction ou de terminologie, merci de les signaler par courriel ou sur le <a href="{{ site.base_url }}/fr/guestbook/">livre d'or</a>.</p>
  </div>
</section>


<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "WebSite",
 "@id": "{{ site.base_url }}/#website",
 "url": "{{ site.base_url }}/",
 "name": {{ site.title_zh | jsonify }},
 "alternateName": {{ site.title_en | jsonify }},
 "inLanguage": ["zh-CN", "en", "es", "vi", "fr", "pt", "de", "ja", "ar", "hi"],
 "publisher": { "@type": "Person", "name": "班奈特格林" },
 "potentialAction": {
  "@type": "SearchAction",
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/fr/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
