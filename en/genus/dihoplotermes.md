---
layout: default
title: "Dihoplotermes (双戟白蚁属): 2 species"
description: "Dihoplotermes (双戟白蚁属, Termitidae): 2 species. Type species: Dihoplotermes inusitatus. Species entries carry type localities, synonyms and citation formats."
lang: en
single_lang: true
author: 班奈特格林
family_id: termitidae
subfamily_id: termitinae
genus_id: dihoplotermes
last_modified_at: 2026-12-11
permalink: /en/genus/dihoplotermes/
sitemap: true
has_map: true
taxon_search: true
breadcrumb:
  - name: "Checklist"
    url: "/en/list/"
  - name: "Termitidae 白蚁科"
    url: "/en/family/termitidae/"
  - name: "Termitinae 白蚁亚科"
    url: "/en/subfamily/termitinae/"
  - name: "Dihoplotermes 双戟白蚁属"
    url: "/en/genus/dihoplotermes/"
---
<article class="taxon-page">
<nav class="taxon-crumbs" aria-label="Taxonomic position"><a href="{{ site.base_url }}/en/list/">Checklist</a> › <a href="{{ site.base_url }}/en/family/termitidae/">Termitidae 白蚁科</a> › <a href="{{ site.base_url }}/en/subfamily/termitinae/">Termitinae 白蚁亚科</a> › <a href="{{ site.base_url }}/en/genus/dihoplotermes/"><i>Dihoplotermes</i> 双戟白蚁属</a> › <span>This genus</span></nav>
<header class="taxon-header">
<h1>Genus <i>Dihoplotermes</i> · 双戟白蚁属</h1>
<p class="taxon-meta">Family <i>Termitidae</i> · 2 species</p>
</header>
<div class="taxon-search" data-pagefind-ignore data-lang="en" data-lang-prefix="/en" data-anchors="dihoplotermes" data-index="{{ site.base_url }}/search-index.json" data-search-page="{{ site.base_url }}/en/search/">
<label class="taxon-search-label" for="taxon-search-input">Search the full text within this genus (2 species): names, distribution, type localities, and literature notes</label>
<input type="search" id="taxon-search-input" class="taxon-search-input" placeholder="e.g. termite / Amitermes / Australia" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="false" aria-controls="taxon-search-results" aria-autocomplete="list">
<p class="taxon-search-status" hidden></p>
<ul class="taxon-search-results" hidden></ul>
<p class="taxon-search-hint">Search every page under this genus, including the literature notes; for the whole site use the <a href="{{ site.base_url }}/en/search/">full-text search</a>.</p>
</div>
<section class="taxon-section taxon-distribution" data-pagefind-ignore>
<h2>Distribution map</h2>
{% include distribution-map.html mode="genus" id="dihoplotermes" %}
</section>
<section class="taxon-section taxon-intro" data-pagefind-ignore>
<h2>About the genus</h2>
<p>This genus belongs to the family <a href="{{ site.base_url }}/en/family/termitidae/"><i>Termitidae</i> 白蚁科</a>, in the subfamily <a href="{{ site.base_url }}/en/subfamily/termitinae/"><i>Termitinae</i> 白蚁亚科</a>; the site records 2 species.</p>
<p>Type species: <i>Dihoplotermes inusitatus</i>.</p>
<p>This page includes a distribution map for the genus (GBIF records aggregated on a 1° grid); open a species entry to see its type locality, distribution, and references.</p>
</section>
<section class="taxon-section taxon-etymology" data-pagefind-ignore>
<h2>Etymology</h2>
<p>From Greek di- (two) + hoplon (weapon) + Latin termes.</p>
<!-- src:S0018 -->
<p class="taxon-src">The etymologies in this section are analytical breakdowns; the roots follow Brown (1956).</p>
</section>
{%- assign fza = site.data.fauna_genera["/genus/dihoplotermes/"].en -%}{%- assign fz = site.data.translations_en.fauna_genera["/genus/dihoplotermes/"] -%}{%- if fz %}
{% include fauna-genus.html fauna=fz abstract=fza %}
{%- endif %}
{% include genus-morphology.html %}
{% include taxon-literature.html %}
<section class="taxon-section">
<h2>Species (2)</h2><div class="table-wrap taxon-species-wrap"><table class="taxon-species-table"><thead><tr><th scope="col" class="col-latin">Scientific name</th><th scope="col" class="col-author">Author &amp; year</th><th scope="col" class="col-zh">Chinese name</th></tr></thead><tbody><tr><td class="col-latin"><a href="{{ site.base_url }}/en/species/dihoplotermes-inusitatus/"><i>Dihoplotermes inusitatus</i></a> <span class="taxon-type" title="Type species">★ Type species</span></td><td class="col-author">Araujo, 1961</td><td class="col-zh"><a href="{{ site.base_url }}/en/species/dihoplotermes-inusitatus/">非凡双戟白蚁</a></td></tr><tr><td class="col-latin"><a href="{{ site.base_url }}/en/species/dihoplotermes-taurus/"><i>Dihoplotermes taurus</i></a></td><td class="col-author">Azevedo, Dambros & Morais, 2019</td><td class="col-zh"><a href="{{ site.base_url }}/en/species/dihoplotermes-taurus/">公牛双戟白蚁</a></td></tr></tbody></table></div>
</section>
<p class="taxon-more">Parent level: <a href="{{ site.base_url }}/en/list/">Checklist index</a> · <a href="{{ site.base_url }}/en/subfamily/termitinae/"><i>Termitinae</i> 白蚁亚科</a> · <a href="{{ site.base_url }}/en/data/">Data &amp; downloads</a></p>
<p class="taxon-back"><a href="{{ site.base_url }}/en/list/">← Back to the checklist</a> · <a href="{{ site.base_url }}/en/">Home</a></p>
</article>
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Taxon",
 "@id": "{{ site.base_url }}/en/genus/dihoplotermes/#taxon",
 "name": "Dihoplotermes",
 "alternateName": [
  "双戟白蚁属"
 ],
 "taxonRank": "Genus",
 "url": "{{ site.base_url }}/en/genus/dihoplotermes/",
 "isPartOf": {
  "@id": "{{ site.base_url }}/#dataset"
 },
 "version": "{{ site.dataset.version }}",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "parentTaxon": {
  "@type": "Taxon",
  "name": "Termitinae",
  "alternateName": [
   "白蚁亚科"
  ],
  "taxonRank": "Subfamily",
  "url": "{{ site.base_url }}/en/subfamily/termitinae/"
 }
}
</script>