---
layout: default
title: "Longicaputermes (头长白蚁属): 1 especie"
description: "El género Longicaputermes (头长白蚁属) pertenece a la familia Kalotermitidae (木白蚁科); el sitio registra 1 especie. La morfología y la etimología se resumen arriba."
lang: es
single_lang: true
author: 班奈特格林
family_id: kalotermitidae
genus_id: longicaputermes
last_modified_at: 2026-12-11
permalink: /es/genus/longicaputermes/
sitemap: true
has_map: true
taxon_search: true
has_photos: true
image: "/assets/images/kalotermitidae.jpg"
breadcrumb:
  - name: "Listado"
    url: "/es/list/"
  - name: "Kalotermitidae 木白蚁科"
    url: "/es/family/kalotermitidae/"
  - name: "Longicaputermes 头长白蚁属"
    url: "/es/genus/longicaputermes/"
---
<article class="taxon-page">
<nav class="taxon-crumbs" aria-label="Posición taxonómica"><a href="{{ site.base_url }}/es/list/">Listado</a> › <a href="{{ site.base_url }}/es/family/kalotermitidae/">Kalotermitidae 木白蚁科</a> › <a href="{{ site.base_url }}/es/genus/longicaputermes/"><i>Longicaputermes</i> 头长白蚁属</a> › <span>Este género</span></nav>
<header class="taxon-header">
<h1>Género <i>Longicaputermes</i> · 头长白蚁属</h1>
<p class="taxon-meta">Familia <i>Kalotermitidae</i> · 1 especie</p>
</header>
<div class="taxon-search" data-pagefind-ignore data-lang="es" data-lang-prefix="/es" data-anchors="longicaputermes" data-index="{{ site.base_url }}/search-index.json" data-search-page="{{ site.base_url }}/es/search/">
<label class="taxon-search-label" for="taxon-search-input">Buscar en el texto completo de este género (1 especie): nombres, distribución, localidad tipo y notas bibliográficas</label>
<input type="search" id="taxon-search-input" class="taxon-search-input" placeholder="p. ej. termita / Amitermes / Australia" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="false" aria-controls="taxon-search-results" aria-autocomplete="list">
<p class="taxon-search-status" hidden></p>
<ul class="taxon-search-results" hidden></ul>
<p class="taxon-search-hint">Busca en todas las páginas de este género, incluidas las notas bibliográficas; para todo el sitio use la <a href="{{ site.base_url }}/es/search/">búsqueda de texto completo</a>.</p>
</div>
<section class="taxon-section taxon-distribution" data-pagefind-ignore>
<h2>Mapa de distribución</h2>
{% include distribution-map.html mode="genus" id="longicaputermes" %}
</section>
<section class="taxon-section taxon-photos-section" data-pagefind-ignore>
{% include taxon-photos.html kind="genus" id="longicaputermes" limit=6 more="1" %}
</section>
<section class="taxon-section taxon-intro" data-pagefind-ignore>
<h2>Acerca del género</h2>
<p>Este género pertenece a la familia <a href="{{ site.base_url }}/es/family/kalotermitidae/"><i>Kalotermitidae</i> 木白蚁科</a>; el sitio registra 1 especie.</p>
<p>Especie tipo: <i>Longicaputermes sinaicus</i>.</p>
<p>Esta página incluye un mapa de distribución del género (registros de GBIF agregados en una cuadrícula de 1°); abra una entrada de especie para ver su localidad tipo, distribución y referencias.</p>
</section>
<section class="taxon-section taxon-etymology" data-pagefind-ignore>
<h2>Etimología</h2>
<p>Del latín longus (largo) + caput (cabeza) + termes.</p>
<!-- src:S0018 -->
<p class="taxon-src">Las etimologías de esta sección son descomposiciones analíticas; las raíces siguen a Brown (1956).</p>
</section>
{%- assign fz = site.data.translations_es.fauna_genera["/genus/longicaputermes/"] -%}{%- if fz %}
{% include fauna-genus.html fauna=fz %}
{%- endif %}
{% include genus-morphology.html %}
{% include taxon-literature.html %}
<section class="taxon-section">
<h2>Especies (1)</h2><div class="table-wrap taxon-species-wrap"><table class="taxon-species-table"><thead><tr><th scope="col" class="col-latin">Nombre científico</th><th scope="col" class="col-author">Autor y año</th><th scope="col" class="col-zh">Nombre en chino</th></tr></thead><tbody><tr><td class="col-latin"><a href="{{ site.base_url }}/es/species/longicaputermes-sinaicus/"><i>Longicaputermes sinaicus</i></a> <span class="taxon-type" title="Especie tipo">★ Especie tipo</span></td><td class="col-author">Kemner, 1932</td><td class="col-zh"><a href="{{ site.base_url }}/es/species/longicaputermes-sinaicus/">西奈头长白蚁</a></td></tr></tbody></table></div>
</section>
<p class="taxon-more">Nivel superior: <a href="{{ site.base_url }}/es/list/">Índice del listado</a> · <a href="{{ site.base_url }}/es/family/kalotermitidae/"><i>Kalotermitidae</i> 木白蚁科</a> · <a href="{{ site.base_url }}/es/data/">Datos y descargas</a></p>
<p class="taxon-back"><a href="{{ site.base_url }}/es/list/">← Volver al listado</a> · <a href="{{ site.base_url }}/es/">Inicio</a></p>
</article>
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Taxon",
 "@id": "{{ site.base_url }}/es/genus/longicaputermes/#taxon",
 "name": "Longicaputermes",
 "alternateName": [
  "头长白蚁属"
 ],
 "taxonRank": "Genus",
 "url": "{{ site.base_url }}/es/genus/longicaputermes/",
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
  "url": "{{ site.base_url }}/es/family/kalotermitidae/"
 }
}
</script>