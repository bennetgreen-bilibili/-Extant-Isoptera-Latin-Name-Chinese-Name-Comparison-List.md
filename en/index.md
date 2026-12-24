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
 "sameAs": ["https://doi.org/{{ site.dataset.doi }}"{%- if site.dataset.checklistbank_url -%}, "https://doi.org/{{ site.dataset.checklistbank_doi }}", {{ site.dataset.checklistbank_url | jsonify }}{%- endif -%}],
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

<section class="count-ledger" aria-label="Checklist scale">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">Families</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">Subfamilies</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">Genera</span></div>
  <div class="count-item"><span class="count-num">3,021</span><span class="count-label">Species</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">Subspecies</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/en/list/">Browse Checklist</a>
    <a href="{{ site.base_url }}/en/search/">Search</a>
  </div>
</section>

{% include morphology-coverage.html %}

## Pages

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/list/"><div class="dir-head"><span class="dir-name">List</span><span class="dir-meta">/en/list/</span></div><p class="dir-desc">The complete checklist index (clade–family–subfamily–genus–species), with inline GBIF distribution maps on the family and genus pages and cited references listed on the pages that use them.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/search/"><div class="dir-head"><span class="dir-name">Search</span><span class="dir-meta">/en/search/</span></div><p class="dir-desc">Full-site search across the checklist, all 3089 species pages, statistics and data (pinyin and traditional Chinese supported).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/papers/"><div class="dir-head"><span class="dir-name">Papers</span><span class="dir-meta">/en/papers/</span></div><p class="dir-desc">Literature search via OpenAlex and Crossref by scientific name, Chinese name or keyword, merging synonyms with GB/T 7714 / BibTeX / RIS export.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/basics/"><div class="dir-head"><span class="dir-name">Basics</span><span class="dir-meta">/en/basics/</span></div><p class="dir-desc">Morphology index: head capsule, fontanelle, mandibles, wings, tarsi, abdominal plates and internal organs, with Latin/English names, caste notes and competing names.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/stats/"><div class="dir-head"><span class="dir-name">Statistics</span><span class="dir-meta">/en/stats/</span></div><p class="dir-desc">Species counts by taxonomic rank (family, subfamily, genus).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/data/"><div class="dir-head"><span class="dir-name">Data</span><span class="dir-meta">/en/data/</span></div><p class="dir-desc">Machine-readable structured data (JSON, split by taxon) and the versioned DOI archive.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/en/api/</span></div><p class="dir-desc">Read-only static JSON endpoints (name lookup, taxonomy index, 3089 species records; CORS-enabled, no key required).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/download/"><div class="dir-head"><span class="dir-name">Download</span><span class="dir-meta">/en/download/</span></div><p class="dir-desc">Direct downloads for checklist CSV, versioned ZIP archives, Darwin Core Archive and authority cross-reference tables.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/list/name-issues/"><div class="dir-head"><span class="dir-name">Name discrepancies</span><span class="dir-meta">/en/list/name-issues/</span></div><p class="dir-desc">Rows needing human review after cross-checking against GBIF / Catalogue of Life / Blattodea Species File, filterable by type, source and keyword.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/changelog/"><div class="dir-head"><span class="dir-name">Changelog</span><span class="dir-meta">/en/changelog/</span></div><p class="dir-desc">What changed in each version (publication date), with archives and Atom feed.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/en/guestbook/"><div class="dir-head"><span class="dir-name">Guestbook</span><span class="dir-meta">/en/guestbook/</span></div><p class="dir-desc">Leave a message (sign in with GitHub).</p></a></li>
</ul>

<section class="colophon-grid" aria-label="About and contact">
  <div class="colophon-col">
    <h2>About &amp; Citation</h2>
    <p>Compiled by <strong>班奈特格林 (Bennet Green, bilibili)</strong>; personal work, free to use with attribution (equivalent to CC BY 4.0; illustration copyrights belong to their photographers). Current version: <strong>{{ site.dataset.version }} (final)</strong>; <code>*</code> marks the type species, (N) is the reference number.</p>
    <p>Main sources: 《白蚁学》 (Termitology), 《世界白蚁中文名录》 (World Termite Chinese-Name List), 《中国动物志》 (Fauna Sinica), <a href="https://www.termitologia.net/">termitologia.net</a>, <a href="http://organismnames.com/query.htm">organismnames.com</a>, <a href="https://www.gbif.org/">GBIF</a>; other references are listed at the end of the List page.</p>
    <blockquote>{% if site.dataset.doi %}班奈特格林 (Bennet Green). (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》 (Extant Isoptera Latin–Chinese Name Comparison List) (Version {{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}班奈特格林 (Bennet Green). (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》 (Extant Isoptera Latin–Chinese Name Comparison List) ({{ site.dataset.version }}). https://termite-extant-isoptera.org/en/{% endif %}</blockquote>
    {% if site.dataset.doi %}<p class="doi-line"><strong>Dataset DOI</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a> (version DOI){% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a> (concept DOI, always points to the latest version){% endif %} · <a href="{{ site.base_url }}/en/data/">Data &amp; field documentation</a> · <a href="{{ site.dataset.checklistbank_url }}">ChecklistBank dataset page</a> (<a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>)</p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>Contact &amp; Literature Contributions</h2>
    <p>Literature that extends the checklist is welcome: newly published or missing taxa, name changes and synonymies, type localities, distribution records, and older Chinese-name translations with their sources. Include authors, year, journal or book, and DOI or page numbers where available.</p>
    <p><strong>QQ group</strong>: “班奈特格林的主巢” (Bennet Green's Main Nest), <code>952218784</code></p>
    <p><strong>Email</strong>: <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a></p>
    <p>You can also leave a note on the <a href="{{ site.base_url }}/en/guestbook/">guestbook</a> or subscribe via <a href="{{ site.base_url }}/changelog.atom">Atom</a>.</p>
    <p><strong>Translation note</strong>: All languages on this site include machine-translated content. The author can only manually verify Chinese and English. If you spot any translation or terminology errors, please report them via email or the <a href="{{ site.base_url }}/en/guestbook/">guestbook</a>.</p>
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
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/en/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
