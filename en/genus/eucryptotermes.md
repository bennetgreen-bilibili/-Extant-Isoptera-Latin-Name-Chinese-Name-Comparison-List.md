---
layout: default
title: "Eucryptotermes (真砂白蚁属): 2 species"
description: "Eucryptotermes (真砂白蚁属, Kalotermitidae): 2 species. Type species: Eucryptotermes hagenii. Species entries carry type localities, synonyms and citation formats."
lang: en
single_lang: true
author: 班奈特格林
family_id: kalotermitidae
genus_id: eucryptotermes
last_modified_at: 2026-12-11
permalink: /en/genus/eucryptotermes/
sitemap: true
has_map: true
taxon_search: true
image: "/assets/images/kalotermitidae.jpg"
breadcrumb:
  - name: "Checklist"
    url: "/en/list/"
  - name: "Kalotermitidae 木白蚁科"
    url: "/en/family/kalotermitidae/"
  - name: "Eucryptotermes 真砂白蚁属"
    url: "/en/genus/eucryptotermes/"
---
<article class="taxon-page">
<nav class="taxon-crumbs" aria-label="Taxonomic position"><a href="{{ site.base_url }}/en/list/">Checklist</a> › <a href="{{ site.base_url }}/en/family/kalotermitidae/">Kalotermitidae 木白蚁科</a> › <a href="{{ site.base_url }}/en/genus/eucryptotermes/"><i>Eucryptotermes</i> 真砂白蚁属</a> › <span>This genus</span></nav>
<header class="taxon-header">
<h1>Genus <i>Eucryptotermes</i> · 真砂白蚁属</h1>
<p class="taxon-meta">Family <i>Kalotermitidae</i> · 2 species</p>
</header>
<div class="taxon-search" data-pagefind-ignore data-lang="en" data-lang-prefix="/en" data-anchors="eucryptotermes" data-index="{{ site.base_url }}/search-index.json" data-search-page="{{ site.base_url }}/en/search/">
<label class="taxon-search-label" for="taxon-search-input">Search the full text within this genus (2 species): names, distribution, type localities, and literature notes</label>
<input type="search" id="taxon-search-input" class="taxon-search-input" placeholder="e.g. termite / Amitermes / Australia" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="false" aria-controls="taxon-search-results" aria-autocomplete="list">
<p class="taxon-search-status" hidden></p>
<ul class="taxon-search-results" hidden></ul>
<p class="taxon-search-hint">Search every page under this genus, including the literature notes; for the whole site use the <a href="{{ site.base_url }}/en/search/">full-text search</a>.</p>
</div>
<section class="taxon-section taxon-distribution" data-pagefind-ignore>
<h2>Distribution map</h2>
{% include distribution-map.html mode="genus" id="eucryptotermes" %}
</section>
<section class="taxon-section taxon-intro" data-pagefind-ignore>
<h2>About the genus</h2>
<p>This genus belongs to the family <a href="{{ site.base_url }}/en/family/kalotermitidae/"><i>Kalotermitidae</i> 木白蚁科</a>; the site records 2 species.</p>
<p>Type species: <i>Eucryptotermes hagenii</i>.</p>
<p>This page includes a distribution map for the genus (GBIF records aggregated on a 1° grid); open a species entry to see its type locality, distribution, and references.</p>
</section>
<section class="taxon-section taxon-etymology" data-pagefind-ignore>
<h2>Etymology</h2>
<p>From Greek eu- (well) + kryptos (hidden) + Latin termes.</p>
<!-- src:S0018 -->
<p class="taxon-src">The etymologies in this section are analytical breakdowns; the roots follow Brown (1956).</p>
</section>
{%- assign fza = site.data.fauna_genera["/genus/eucryptotermes/"].en -%}{%- assign fz = site.data.translations_en.fauna_genera["/genus/eucryptotermes/"] -%}{%- if fz %}
{% include fauna-genus.html fauna=fz abstract=fza %}
{%- endif %}
{% include genus-morphology.html %}
{% include taxon-literature.html %}
<section class="taxon-section">
<h2>Species (2)</h2><div class="table-wrap taxon-species-wrap"><table class="taxon-species-table"><thead><tr><th scope="col" class="col-latin">Scientific name</th><th scope="col" class="col-author">Author &amp; year</th><th scope="col" class="col-zh">Chinese name</th></tr></thead><tbody><tr><td class="col-latin"><a href="{{ site.base_url }}/en/species/eucryptotermes-breviceps/"><i>Eucryptotermes breviceps</i></a></td><td class="col-author">Constantino, 1997</td><td class="col-zh"><a href="{{ site.base_url }}/en/species/eucryptotermes-breviceps/">短头真砂白蚁</a></td></tr><tr><td class="col-latin"><a href="{{ site.base_url }}/en/species/eucryptotermes-hagenii/"><i>Eucryptotermes hagenii</i></a> <span class="taxon-type" title="Type species">★ Type species</span></td><td class="col-author">Müller, 1873</td><td class="col-zh"><a href="{{ site.base_url }}/en/species/eucryptotermes-hagenii/">哈根真砂白蚁</a></td></tr></tbody></table></div>
</section>
<p class="taxon-more">Parent level: <a href="{{ site.base_url }}/en/list/">Checklist index</a> · <a href="{{ site.base_url }}/en/family/kalotermitidae/"><i>Kalotermitidae</i> 木白蚁科</a> · <a href="{{ site.base_url }}/en/data/">Data &amp; downloads</a></p>
<p class="taxon-back"><a href="{{ site.base_url }}/en/list/">← Back to the checklist</a> · <a href="{{ site.base_url }}/en/">Home</a></p>
</article>
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Taxon",
 "@id": "{{ site.base_url }}/en/genus/eucryptotermes/#taxon",
 "name": "Eucryptotermes",
 "alternateName": [
  "真砂白蚁属"
 ],
 "taxonRank": "Genus",
 "url": "{{ site.base_url }}/en/genus/eucryptotermes/",
 "isPartOf": {
  "@id": "{{ site.base_url }}/#dataset"
 },
 "version": "{{ site.dataset.version }}",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "parentTaxon": {
  "@type": "Taxon",
  "name": "Kalotermitidae",
  "alternateName": [
   "木白蚁科"
  ],
  "taxonRank": "Family",
  "url": "{{ site.base_url }}/en/family/kalotermitidae/"
 }
}
</script>