---
layout: default
title: "Lista de termitas — Isópteros actuales: taxonomía y nombres"
description: "Lista de termitas: 3.021 especies y 68 subespecies actuales de isópteros en 13 familias — nombres latinos y chinos, mapas, claves y datos abiertos (JSON, DOI)."
lang: es
author: 班奈特格林 (Bennet Green)
date: 2026-10-17
version: 2026.12.11
keywords: [termitas, Isoptera, listado, nombres científicos, nombres chinos, taxonomía, Termitidae]
permalink: /es/
---

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "@id": "https://termite-extant-isoptera.org/#dataset",
{% if site.dataset.doi %} "identifier": { "@type": "PropertyValue", "propertyID": "DOI", "value": "{{ site.dataset.doi }}" },
 "sameAs": ["https://doi.org/{{ site.dataset.doi }}"{%- if site.dataset.checklistbank_url -%}, "https://doi.org/{{ site.dataset.checklistbank_doi }}", {{ site.dataset.checklistbank_url | jsonify }}{%- endif -%}],
{% endif %} "name": "Isópteros actuales (termitas): lista comparativa de nombres latinos y chinos ({{ site.dataset.version }})",
 "alternateName": "Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List",
 "description": "Lista comparativa de nombres latinos y chinos de los isópteros (termitas) actuales: 13 familias, 326 géneros, 3021 especies y 68 subespecies. Datos divididos por clado/familia/subfamilia; el punto de entrada data/index.json contiene el árbol taxonómico completo.",
 "url": "https://termite-extant-isoptera.org/es/",
 "creator": {
  "@type": "Person",
  "name": "Bennet Green (班奈特格林)"
 },
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "inLanguage": "es",
 "version": "{{ site.dataset.version }}",
 "datePublished": "2026-10-13",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "distribution": [
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Árbol taxonómico y manifiesto de archivos (index.json)",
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

<section class="count-ledger" aria-label="Alcance del listado">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">Familias</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">Subfamilias</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">Géneros</span></div>
  <div class="count-item"><span class="count-num">3,021</span><span class="count-label">Especies</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">Subespecies</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/es/list/">Ver listado</a>
    <a href="{{ site.base_url }}/es/search/">Buscar</a>
  </div>
</section>

{% include morphology-coverage.html %}

## Páginas

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/list/"><div class="dir-head"><span class="dir-name">Listado</span><span class="dir-meta">/es/list/</span></div><p class="dir-desc">El índice completo del listado (clado–familia–subfamilia–género–especie), con mapas de distribución de GBIF en las páginas de familia y género y las referencias citadas en cada página donde se utilizan.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/search/"><div class="dir-head"><span class="dir-name">Búsqueda</span><span class="dir-meta">/es/search/</span></div><p class="dir-desc">Búsqueda en todo el sitio: listado, las 3089 páginas de especies, estadísticas y datos.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/papers/"><div class="dir-head"><span class="dir-name">Bibliografía</span><span class="dir-meta">/es/papers/</span></div><p class="dir-desc">Búsqueda bibliográfica en OpenAlex y Crossref por nombre científico, nombre chino o palabra clave, integrando sinónimos y exportación a GB/T 7714 / BibTeX / RIS.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/basics/"><div class="dir-head"><span class="dir-name">Fundamentos</span><span class="dir-meta">/es/basics/</span></div><p class="dir-desc">Índice de morfología: cápsula cefálica, fontanela, mandíbulas, alas, tarsos, placas abdominales y órganos internos, con nombres latinos y una nota sobre nombres alternativos.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/stats/"><div class="dir-head"><span class="dir-name">Estadísticas</span><span class="dir-meta">/es/stats/</span></div><p class="dir-desc">Número de especies por rango taxonómico (familia, subfamilia, género).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/data/"><div class="dir-head"><span class="dir-name">Datos</span><span class="dir-meta">/es/data/</span></div><p class="dir-desc">Datos estructurados legibles por máquina (JSON, divididos por taxón) y conjunto de datos archivado con DOI.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/es/api/</span></div><p class="dir-desc">Puntos finales JSON estáticos de solo lectura (búsqueda de nombres, índice taxonómico, 3089 registros de especies; CORS habilitado, sin clave).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/download/"><div class="dir-head"><span class="dir-name">Descargas</span><span class="dir-meta">/es/download/</span></div><p class="dir-desc">Descarga directa de tablas CSV, paquetes archivados ZIP, Darwin Core Archive y cotejos externos.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/list/name-issues/"><div class="dir-head"><span class="dir-name">Discrepancias de nombres</span><span class="dir-meta">/es/list/name-issues/</span></div><p class="dir-desc">Filas que requieren revisión tras el cotejo con GBIF / Catalogue of Life / Blattodea Species File, filtrables por tipo, fuente y palabra clave.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/changelog/"><div class="dir-head"><span class="dir-name">Historial de versiones</span><span class="dir-meta">/es/changelog/</span></div><p class="dir-desc">Cambios de cada versión (fecha de publicación), archivos y suscripción Atom.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/es/guestbook/"><div class="dir-head"><span class="dir-name">Libro de visitas</span><span class="dir-meta">/es/guestbook/</span></div><p class="dir-desc">Deja un mensaje (con tu cuenta de GitHub).</p></a></li>
</ul>

<section class="colophon-grid" aria-label="Acerca de y contacto">
  <div class="colophon-col">
    <h2>Acerca de y citación</h2>
    <p>Compilada por <strong>班奈特格林 (Bennet Green, bilibili)</strong>; obra personal, de uso libre citando al autor (equivalente a CC BY 4.0; los derechos de las ilustraciones pertenecen a sus fotógrafos). Versión actual: <strong>{{ site.dataset.version }} (definitiva)</strong>; <code>*</code> marca la especie tipo, (N) es el número de referencia.</p>
    <p>Fuentes principales: 《白蚁学》 (Termitology), 《世界白蚁中文名录》 (World Termite Chinese-Name List), 《中国动物志》 (Fauna Sinica), <a href="https://www.termitologia.net/">termitologia.net</a>, <a href="http://organismnames.com/query.htm">organismnames.com</a>, <a href="https://www.gbif.org/">GBIF</a>; el resto de las referencias se lista al final del listado.</p>
    <blockquote>{% if site.dataset.doi %}班奈特格林 (Bennet Green). (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》 (Extant Isoptera Latin–Chinese Name Comparison List) (Versión {{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}班奈特格林 (Bennet Green). (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》 (Extant Isoptera Latin–Chinese Name Comparison List) ({{ site.dataset.version }}). https://termite-extant-isoptera.org/es/{% endif %}</blockquote>
    {% if site.dataset.doi %}<p class="doi-line"><strong>DOI del conjunto de datos</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a> (DOI de versión){% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a> (DOI de concepto, apunta siempre a la última versión){% endif %} · <a href="{{ site.base_url }}/es/data/">Datos y documentación de campos</a> · <a href="{{ site.dataset.checklistbank_url }}">página del conjunto de datos en ChecklistBank</a> (<a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>)</p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>Contacto y aportes bibliográficos</h2>
    <p>Se agradece bibliografía que amplíe la lista: taxones nuevos o que falten, cambios de nombre y sinonimias, localidades tipo, registros de distribución y traducciones antiguas del nombre chino con su procedencia. Indica autores, año, revista o libro y DOI o páginas cuando los tengas.</p>
    <p><strong>Grupo de QQ</strong>: «班奈特格林的主巢» (el nido principal de Bennet Green), <code>952218784</code></p>
    <p><strong>Correo</strong>: <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a></p>
    <p>También puedes dejar un mensaje en el <a href="{{ site.base_url }}/es/guestbook/">libro de visitas</a> o suscribirte por <a href="{{ site.base_url }}/changelog.atom">Atom</a>.</p>
    <p><strong>Nota sobre las traducciones</strong>: Todos los idiomas del sitio incluyen contenido traducido automáticamente. El autor solo puede revisar manualmente el chino y el inglés. Si encuentras algún error de traducción o terminología, por favor indícalo por correo o en el <a href="{{ site.base_url }}/es/guestbook/">libro de visitas</a>.</p>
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
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/es/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
