---
layout: default
title: "Termite Checklist — Extant Isoptera: taxonomy & names"
description: "Termite Checklist: 3,021 extant termite species and 68 subspecies in 13 families — Latin and Chinese names, distribution maps, keys and open data (JSON, DOI)."
lang: en
author: 班奈特格林 (Bennet Green)
date: 2026-10-17
version: 2026.12.11
keywords: [termites, Isoptera, checklist, scientific names, Chinese names, taxonomy, Termitidae]
permalink: /en/
---

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "@id": "https://termite-extant-isoptera.org/#dataset",
{% if site.dataset.doi %} "identifier": { "@type": "PropertyValue", "propertyID": "DOI", "value": "{{ site.dataset.doi }}" },
 "sameAs": "https://doi.org/{{ site.dataset.doi }}",
{% endif %} "name": "Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }})",
 "alternateName": "Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List",
 "description": "Latin–Chinese name comparison list of extant Isoptera (termites): 13 families, 326 genera, 3021 species, 68 subspecies. Data split by clade/family/subfamily; the entry point data/index.json contains the full taxonomic tree.",
 "url": "https://termite-extant-isoptera.org/",
 "creator": {
  "@type": "Person",
  "name": "Bennet Green (班奈特格林)"
 },
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "inLanguage": "en",
 "version": "{{ site.dataset.version }}",
 "datePublished": "2026-10-13",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "distribution": [
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Taxonomy tree & file manifest (index.json)",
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

<p><strong>Termite Checklist</strong> — extant Isoptera: <strong>13 families, 326 genera, 3021 species, 68 subspecies</strong> with Latin and Chinese names, type-species markers, distribution and references. Compiled by Bennet Green (班奈特格林), {{ site.dataset.version | replace: '.', '-' }} final version; free to cite with attribution.</p>

## About

> Source: compiled by 班奈特格林 (Bennet Green, bilibili); personal work, free to use with attribution.
> Covers 13 families, 326 genera, 3021 species, 68 subspecies; `*` marks the type species; (N) is the reference number.
> Main sources: 《白蚁学》 (Termitology), 《世界白蚁中文名录》 (World Termite Chinese-Name List), 《中国动物志》 (Fauna Sinica), [termitologia.net](https://www.termitologia.net/), [organismnames.com](http://organismnames.com/query.htm), [GBIF](https://www.gbif.org/); other references are listed at the end of the List page.

**Author**: 班奈特格林 (Bennet Green, bilibili)　**Version**: {{ site.dataset.version }} (final)　**License**: free to use with attribution (equivalent to CC BY 4.0; illustration copyrights belong to their photographers and follow the attribution and license shown with each figure).

**Suggested citation** (APA):
{% if site.dataset.doi %}> 班奈特格林 (Bennet Green). (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》 (Extant Isoptera Latin–Chinese Name Comparison List) (Version {{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}> 班奈特格林 (Bennet Green). (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》 (Extant Isoptera Latin–Chinese Name Comparison List) ({{ site.dataset.version }}). https://termite-extant-isoptera.org/en/{% endif %}

{% if site.dataset.doi %}<p class="doi-line"><strong>Dataset DOI</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a> (version DOI){% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a> (concept DOI, always points to the latest version){% endif %} · <a href="{{ site.base_url }}/en/data/">Data &amp; field documentation</a></p>{% endif %}

## Contact and literature contributions

**QQ group**: “班奈特格林的主巢” (Bennet Green's Main Nest), <code>952218784</code> — search the number in QQ to join.

**Email**: <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a>

The site would like to collect more literature that can extend the checklist: newly published or missing taxa, name changes and synonymies, type localities, distribution records, older Chinese-name translations and where they come from — all welcome. Just add authors, year, journal or book, and DOI or page numbers where you have them; corrections that fit go into the checklist and the changelog. Drop them in the group, send an email, or leave a note on the [guestbook](https://termite-extant-isoptera.org/en/guestbook/).

## Pages

<ul>
  <li><a href="https://termite-extant-isoptera.org/en/list/"><strong>List</strong></a> — the complete checklist (clade–family–subfamily–genus–species), with an inline GBIF distribution map under every family and genus heading and the enriched 77-reference DOI view at the end.</li>
  <li><a href="https://termite-extant-isoptera.org/en/search/"><strong>Search</strong></a> — full-site search across the checklist, all 3089 species pages, statistics and data (pinyin and traditional Chinese supported).</li>
  <li><a href="{{ site.base_url }}/en/papers/"><strong>Papers</strong></a> — literature search via OpenAlex and Crossref by scientific name, Chinese name or keyword, merging synonyms with GB/T 7714 / BibTeX / RIS export.</li>
  <li><a href="https://termite-extant-isoptera.org/en/stats/"><strong>Statistics</strong></a> — species counts by rank (family/subfamily/genus).</li>
  <li><a href="https://termite-extant-isoptera.org/en/data/"><strong>Data</strong></a> — machine-readable structured data (JSON, split by taxon, each file accessible).</li>
  <li><a href="{{ site.base_url }}/en/api/"><strong>API v1</strong></a> — read-only static JSON endpoints (name lookup, taxonomy index, 3089 species records; CORS-enabled, no key required).</li>
  <li><a href="https://termite-extant-isoptera.org/en/download/"><strong>Download</strong></a> — files in the downloads/ folder, listed automatically.</li>
  <li><a href="https://termite-extant-isoptera.org/en/guestbook/"><strong>Guestbook</strong></a> — leave a message (sign in with GitHub).</li>
  <li><a href="{{ site.base_url }}/en/basics/"><strong>Basics</strong></a> — index: morphology (head capsule, fontanelle, mandibles, wings, tarsi, abdominal plates and internal organs, with Latin/English names, caste notes and a note on competing names).</li>
  <li><a href="{{ site.base_url }}/en/list/name-issues/"><strong>Name discrepancies</strong></a> — rows needing human review after cross-checking against GBIF / Catalogue of Life / Blattodea Species File, filterable by type, source and keyword.</li>
  <li><a href="{{ site.base_url }}/en/changelog/"><strong>Changelog</strong></a> — what changed in each version (publication date); subscribe via <a href="{{ site.base_url }}/changelog.atom">Atom</a>.</li>
</ul>


<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "WebSite",
 "@id": "{{ site.base_url }}/#website",
 "url": "{{ site.base_url }}/",
 "name": {{ site.title_zh | jsonify }},
 "alternateName": {{ site.title_en | jsonify }},
 "inLanguage": ["zh-CN", "en", "es"],
 "publisher": { "@type": "Person", "name": "班奈特格林" },
 "potentialAction": {
  "@type": "SearchAction",
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/en/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
