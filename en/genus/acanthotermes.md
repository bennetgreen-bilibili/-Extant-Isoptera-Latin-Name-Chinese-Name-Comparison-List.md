---
layout: default
title: "Acanthotermes (刺白蚁属): 1 species"
description: "Acanthotermes (刺白蚁属, Termitidae): 1 species. Type species: Acanthotermes acanthothorax. Species entries carry type localities, synonyms and citation formats."
lang: en
single_lang: true
author: 班奈特格林
family_id: termitidae
subfamily_id: macrotermitinae
genus_id: acanthotermes
last_modified_at: 2026-12-11
permalink: /en/genus/acanthotermes/
sitemap: true
has_map: true
taxon_search: true
has_photos: true
breadcrumb:
  - name: "Checklist"
    url: "/en/list/"
  - name: "Termitidae 白蚁科"
    url: "/en/family/termitidae/"
  - name: "Macrotermitinae 大白蚁亚科"
    url: "/en/subfamily/macrotermitinae/"
  - name: "Acanthotermes 刺白蚁属"
    url: "/en/genus/acanthotermes/"
---
<article class="taxon-page">
<nav class="taxon-crumbs" aria-label="Taxonomic position"><a href="{{ site.base_url }}/en/list/">Checklist</a> › <a href="{{ site.base_url }}/en/family/termitidae/">Termitidae 白蚁科</a> › <a href="{{ site.base_url }}/en/subfamily/macrotermitinae/">Macrotermitinae 大白蚁亚科</a> › <a href="{{ site.base_url }}/en/genus/acanthotermes/"><i>Acanthotermes</i> 刺白蚁属</a> › <span>This genus</span></nav>
<header class="taxon-header">
<h1>Genus <i>Acanthotermes</i> · 刺白蚁属</h1>
<p class="taxon-meta">Family <i>Termitidae</i> · 1 species</p>
</header>
<div class="taxon-search" data-pagefind-ignore data-lang="en" data-lang-prefix="/en" data-anchors="acanthotermes" data-index="{{ site.base_url }}/search-index.json" data-search-page="{{ site.base_url }}/en/search/">
<label class="taxon-search-label" for="taxon-search-input">Search the full text within this genus (1 species): names, distribution, type localities, and literature notes</label>
<input type="search" id="taxon-search-input" class="taxon-search-input" placeholder="e.g. termite / Amitermes / Australia" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="false" aria-controls="taxon-search-results" aria-autocomplete="list">
<p class="taxon-search-status" hidden></p>
<ul class="taxon-search-results" hidden></ul>
<p class="taxon-search-hint">Search every page under this genus, including the literature notes; for the whole site use the <a href="{{ site.base_url }}/en/search/">full-text search</a>.</p>
</div>
<section class="taxon-section taxon-distribution" data-pagefind-ignore>
<h2>Distribution map</h2>
{% include distribution-map.html mode="genus" id="acanthotermes" %}
</section>
<section class="taxon-section taxon-photos-section" data-pagefind-ignore>
{% include taxon-photos.html kind="genus" id="acanthotermes" limit=6 more="1" %}
</section>
<section class="taxon-section taxon-intro" data-pagefind-ignore>
<h2>About the genus</h2>
<p>This genus belongs to the family <a href="{{ site.base_url }}/en/family/termitidae/"><i>Termitidae</i> 白蚁科</a>, in the subfamily <a href="{{ site.base_url }}/en/subfamily/macrotermitinae/"><i>Macrotermitinae</i> 大白蚁亚科</a>; the site records 1 species.</p>
<p>Type species: <i>Acanthotermes acanthothorax</i>.</p>
<p>This page includes a distribution map for the genus (GBIF records aggregated on a 1° grid); open a species entry to see its type locality, distribution, and references.</p>
</section>
<section class="taxon-section taxon-etymology" data-pagefind-ignore>
<h2>Etymology</h2>
<p>From Greek akantha (thorn) + Latin termes.</p>
<!-- src:S0018 -->
<p class="taxon-src">The etymologies in this section are analytical breakdowns; the roots follow Brown (1956).</p>
</section>
{%- assign fza = site.data.fauna_genera["/genus/acanthotermes/"].en -%}{%- assign fz = site.data.translations_en.fauna_genera["/genus/acanthotermes/"] -%}{%- if fz %}
{% include fauna-genus.html fauna=fz abstract=fza %}
{%- endif %}
{% include genus-morphology.html %}
{% include taxon-literature.html %}
<section class="taxon-section">
<h2>Species (1)</h2><div class="table-wrap taxon-species-wrap"><table class="taxon-species-table"><thead><tr><th scope="col" class="col-latin">Scientific name</th><th scope="col" class="col-author">Author &amp; year</th><th scope="col" class="col-zh">Chinese name</th></tr></thead><tbody><tr><td class="col-latin"><a href="{{ site.base_url }}/en/species/acanthotermes-acanthothorax/"><i>Acanthotermes acanthothorax</i></a> <span class="taxon-type" title="Type species">★ Type species</span></td><td class="col-author">Sjöstedt, 1898</td><td class="col-zh"><a href="{{ site.base_url }}/en/species/acanthotermes-acanthothorax/">刺胸刺白蚁</a></td></tr></tbody></table></div>
</section>
<p class="taxon-more">Parent level: <a href="{{ site.base_url }}/en/list/">Checklist index</a> · <a href="{{ site.base_url }}/en/subfamily/macrotermitinae/"><i>Macrotermitinae</i> 大白蚁亚科</a> · <a href="{{ site.base_url }}/en/data/">Data &amp; downloads</a></p>
<p class="taxon-back"><a href="{{ site.base_url }}/en/list/">← Back to the checklist</a> · <a href="{{ site.base_url }}/en/">Home</a></p>
</article>
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Taxon",
 "@id": "{{ site.base_url }}/en/genus/acanthotermes/#taxon",
 "name": "Acanthotermes",
 "alternateName": [
  "刺白蚁属"
 ],
 "taxonRank": "Genus",
 "url": "{{ site.base_url }}/en/genus/acanthotermes/",
 "isPartOf": {
  "@id": "{{ site.base_url }}/#dataset"
 },
 "version": "{{ site.dataset.version }}",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "parentTaxon": {
  "@type": "Taxon",
  "name": "Macrotermitinae",
  "alternateName": [
   "大白蚁亚科"
  ],
  "taxonRank": "Subfamily",
  "url": "{{ site.base_url }}/en/subfamily/macrotermitinae/"
 }
}
</script>