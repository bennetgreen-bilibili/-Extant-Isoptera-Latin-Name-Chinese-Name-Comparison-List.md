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
 "sameAs": "https://doi.org/{{ site.dataset.doi }}",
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

<p><strong>Lista de termitas</strong> — isópteros actuales: <strong>13 familias, 326 géneros, 3021 especies y 68 subespecies</strong> con nombres latinos y chinos, marcas de especie tipo, distribución y referencias. Compilada por Bennet Green (班奈特格林), versión definitiva del {{ site.dataset.version | replace: '.', '-' }}; de uso libre citando al autor.</p>

## Acerca de

> Fuente: compilada por 班奈特格林 (Bennet Green, bilibili); obra personal, de uso libre citando al autor.
> Abarca 13 familias, 326 géneros, 3021 especies y 68 subespecies; `*` marca la especie tipo; (N) es el número de referencia.
> Fuentes principales: 《白蚁学》 (Termitology), 《世界白蚁中文名录》 (World Termite Chinese-Name List), 《中国动物志》 (Fauna Sinica), [termitologia.net](https://www.termitologia.net/), [organismnames.com](http://organismnames.com/query.htm), [GBIF](https://www.gbif.org/); el resto de las referencias se lista al final del listado.

**Autor**: 班奈特格林 (Bennet Green, bilibili)　**Versión**: {{ site.dataset.version }} (definitiva)　**Licencia**: uso libre citando al autor (equivalente a CC BY 4.0; los derechos de las ilustraciones pertenecen a sus fotógrafos y siguen la atribución y licencia indicadas en cada figura).

**Citación sugerida** (APA):
{% if site.dataset.doi %}> 班奈特格林 (Bennet Green). (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》 (Extant Isoptera Latin–Chinese Name Comparison List) (Versión {{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}> 班奈特格林 (Bennet Green). (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》 (Extant Isoptera Latin–Chinese Name Comparison List) ({{ site.dataset.version }}). https://termite-extant-isoptera.org/es/{% endif %}

{% if site.dataset.doi %}<p class="doi-line"><strong>DOI del conjunto de datos</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a> (DOI de versión){% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a> (DOI de concepto, apunta siempre a la última versión){% endif %} · <a href="{{ site.base_url }}/es/data/">Datos y documentación de campos</a></p>{% endif %}

## Contacto y aportes bibliográficos

**Grupo de QQ**: «班奈特格林的主巢» (el nido principal de Bennet Green), <code>952218784</code>: busca el número en QQ para entrar.

**Correo**: <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a>

Al sitio le gustaría reunir más bibliografía que permita ampliar la lista: taxones nuevos o que falten, cambios de nombre y sinonimias, localidades tipo, registros de distribución y traducciones antiguas del nombre chino con su procedencia, todo sirve. Basta con indicar autores, año, revista o libro y DOI o páginas cuando los tengas; las correcciones que encajen pasan a la lista y al historial de versiones. Cuéntalo en el grupo, mándalo por correo o deja un mensaje en el [libro de visitas](https://termite-extant-isoptera.org/es/guestbook/).

## Páginas

<ul>
  <li><a href="https://termite-extant-isoptera.org/es/list/"><strong>Listado</strong></a> — el listado completo (clado–familia–subfamilia–género–especie), con un mapa de distribución de GBIF bajo cada título de familia y género y la vista enriquecida de las 77 referencias con DOI al final.</li>
  <li><a href="https://termite-extant-isoptera.org/es/search/"><strong>Búsqueda</strong></a> — búsqueda en todo el sitio: listado, las 3089 páginas de especies, estadísticas y datos.</li>
  <li><a href="{{ site.base_url }}/es/papers/"><strong>Bibliografía</strong></a> — búsqueda bibliográfica en OpenAlex y Crossref por nombre científico, nombre chino o palabra clave, integrando sinónimos y exportación a GB/T 7714 / BibTeX / RIS.</li>
  <li><a href="https://termite-extant-isoptera.org/es/stats/"><strong>Estadísticas</strong></a> — número de especies por rango (familia/subfamilia/género).</li>
  <li><a href="https://termite-extant-isoptera.org/es/data/"><strong>Datos</strong></a> — datos estructurados legibles por máquina (JSON, divididos por taxón, cada archivo accesible).</li>
  <li><a href="{{ site.base_url }}/es/api/"><strong>API v1</strong></a> — puntos finales JSON estáticos de solo lectura (búsqueda de nombres, índice taxonómico, 3089 registros de especies; CORS habilitado, sin clave).</li>
  <li><a href="https://termite-extant-isoptera.org/es/download/"><strong>Descargas</strong></a> — archivos de la carpeta downloads/, listados automáticamente.</li>
  <li><a href="https://termite-extant-isoptera.org/es/guestbook/"><strong>Libro de visitas</strong></a> — deja un mensaje (con tu cuenta de GitHub).</li>
  <li><a href="{{ site.base_url }}/es/basics/"><strong>Fundamentos</strong></a> — índice: morfología (cápsula cefálica, fontanela, mandíbulas, alas, tarsos, placas abdominales y órganos internos, con nombres latinos y una nota sobre nombres alternativos).</li>
  <li><a href="{{ site.base_url }}/es/list/name-issues/"><strong>Discrepancias de nombres</strong></a> — filas que requieren revisión tras el cotejo con GBIF / Catalogue of Life / Blattodea Species File, filtrables por tipo, fuente y palabra clave.</li>
  <li><a href="{{ site.base_url }}/es/changelog/"><strong>Historial de versiones</strong></a> — cambios de cada versión (fecha de publicación); suscripción por <a href="{{ site.base_url }}/changelog.atom">Atom</a>.</li>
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
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/es/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
