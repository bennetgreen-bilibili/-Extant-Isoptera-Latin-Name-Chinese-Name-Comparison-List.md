---
layout: default
title: "Paraneotermes (近新白蚁属): 1 species"
description: "Paraneotermes (近新白蚁属, Kalotermitidae): 1 species. Type species: Paraneotermes simplicicornis. Covers morphology, distribution, etymology and primary references."
lang: en
single_lang: true
author: 班奈特格林
family_id: kalotermitidae
genus_id: paraneotermes
last_modified_at: 2026-12-11
permalink: /en/genus/paraneotermes/
sitemap: true
has_map: true
taxon_search: true
has_photos: true
image: "/assets/images/kalotermitidae.jpg"
breadcrumb:
  - name: "Checklist"
    url: "/en/list/"
  - name: "Kalotermitidae 木白蚁科"
    url: "/en/family/kalotermitidae/"
  - name: "Paraneotermes 近新白蚁属"
    url: "/en/genus/paraneotermes/"
---
<article class="taxon-page">
<nav class="taxon-crumbs" aria-label="Taxonomic position"><a href="{{ site.base_url }}/en/list/">Checklist</a> › <a href="{{ site.base_url }}/en/family/kalotermitidae/">Kalotermitidae 木白蚁科</a> › <a href="{{ site.base_url }}/en/genus/paraneotermes/"><i>Paraneotermes</i> 近新白蚁属</a> › <span>This genus</span></nav>
<header class="taxon-header">
<h1>Genus <i>Paraneotermes</i> · 近新白蚁属</h1>
<p class="taxon-meta">Family <i>Kalotermitidae</i> · 1 species</p>
</header>
<div class="taxon-search" data-pagefind-ignore data-lang="en" data-lang-prefix="/en" data-anchors="paraneotermes" data-index="{{ site.base_url }}/search-index.json" data-search-page="{{ site.base_url }}/en/search/">
<label class="taxon-search-label" for="taxon-search-input">Search the full text within this genus (1 species): names, distribution, type localities, and literature notes</label>
<input type="search" id="taxon-search-input" class="taxon-search-input" placeholder="e.g. termite / Amitermes / Australia" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="false" aria-controls="taxon-search-results" aria-autocomplete="list">
<p class="taxon-search-status" hidden></p>
<ul class="taxon-search-results" hidden></ul>
<p class="taxon-search-hint">Search every page under this genus, including the literature notes; for the whole site use the <a href="{{ site.base_url }}/en/search/">full-text search</a>.</p>
</div>
<section class="taxon-section taxon-distribution" data-pagefind-ignore>
<h2>Distribution map</h2>
{% include distribution-map.html mode="genus" id="paraneotermes" %}
</section>
<section class="taxon-section taxon-photos-section" data-pagefind-ignore>
{% include taxon-photos.html kind="genus" id="paraneotermes" limit=6 more="1" %}
</section>
<section class="taxon-section taxon-intro" data-pagefind-ignore>
<h2>About the genus</h2>
<p>This genus belongs to the family <a href="{{ site.base_url }}/en/family/kalotermitidae/"><i>Kalotermitidae</i> 木白蚁科</a>; the site records 1 species.</p>
<p>Type species: <i>Paraneotermes simplicicornis</i>.</p>
<p>This page includes a distribution map for the genus (GBIF records aggregated on a 1° grid); open a species entry to see its type locality, distribution, and references.</p>
</section>
<section class="taxon-section taxon-etymology" data-pagefind-ignore>
<h2>Etymology</h2>
<p>From Greek para- (near) + neos (new) + Latin termes.</p>
<!-- src:S0018 -->
<p class="taxon-src">The etymologies in this section are analytical breakdowns; the roots follow Brown (1956).</p>
</section>
{%- assign fza = site.data.fauna_genera["/genus/paraneotermes/"].en -%}{%- assign fz = site.data.translations_en.fauna_genera["/genus/paraneotermes/"] -%}{%- if fz %}
{% include fauna-genus.html fauna=fz abstract=fza %}
{%- endif %}
{% include genus-morphology.html %}
{% include taxon-literature.html %}
<section class="taxon-section">
<h2>Species (1)</h2><div class="table-wrap taxon-species-wrap"><table class="taxon-species-table"><thead><tr><th scope="col" class="col-latin">Scientific name</th><th scope="col" class="col-author">Author &amp; year</th><th scope="col" class="col-zh">Chinese name</th></tr></thead><tbody><tr><td class="col-latin"><a href="{{ site.base_url }}/en/species/paraneotermes-simplicicornis/"><i>Paraneotermes simplicicornis</i></a> <span class="taxon-type" title="Type species">★ Type species</span></td><td class="col-author">Banks, 1920</td><td class="col-zh"><a href="{{ site.base_url }}/en/species/paraneotermes-simplicicornis/">简角近新白蚁</a></td></tr></tbody></table></div>
</section>
<p class="taxon-more">Parent level: <a href="{{ site.base_url }}/en/list/">Checklist index</a> · <a href="{{ site.base_url }}/en/family/kalotermitidae/"><i>Kalotermitidae</i> 木白蚁科</a> · <a href="{{ site.base_url }}/en/data/">Data &amp; downloads</a></p>
<p class="taxon-back"><a href="{{ site.base_url }}/en/list/">← Back to the checklist</a> · <a href="{{ site.base_url }}/en/">Home</a></p>
</article>
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Taxon",
 "@id": "{{ site.base_url }}/en/genus/paraneotermes/#taxon",
 "name": "Paraneotermes",
 "alternateName": [
  "近新白蚁属"
 ],
 "taxonRank": "Genus",
 "url": "{{ site.base_url }}/en/genus/paraneotermes/",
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