---
layout: default
title: Búsqueda en todo el sitio
description: "Busque en el listado, las páginas de especies y subespecies, las estadísticas y los datos desde su navegador en chino, con nombres latinos o en pinyin. El chat con IA opcional usa su propia clave de API y envía los fragmentos y registros pertinentes y su pregunta directamente al proveedor que elija."
lang: es
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [termitas, Isoptera, búsqueda, texto completo, Pagefind, chat con IA, clave propia]
permalink: /es/search/
noindex: true
sitemap: false
pagefind: true
---

# Búsqueda en todo el sitio

{% include ai-chat-block.html %}

<p>Para buscar un <strong>taxón</strong> (familia / subfamilia / género / especie / subespecie), el <a href="{{ site.base_url }}/es/list/">buscador del índice</a> es más rápido y lleva directamente a la página correspondiente; la búsqueda de abajo cubre el texto de todo el sitio.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>La búsqueda abarca el listado, las páginas de especies y subespecies, las estadísticas y los datos. <a href="https://pagefind.app/">Pagefind</a> consulta el índice en su navegador. Este sitio no envía los términos de búsqueda al servicio de estadísticas de visitas. Los enlaces a resultados que comparta pueden incluir esos términos.</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="es" data-base="{{ site.base_url }}"></div>

<noscript><p>La búsqueda de texto completo requiere JavaScript. Puede usar el <a href="{{ site.base_url }}/es/list/">buscador del listado</a>.</p></noscript>
