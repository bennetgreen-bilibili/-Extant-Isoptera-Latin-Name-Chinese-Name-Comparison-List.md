---
layout: default
title: Pesquisa em texto completo
description: "Pesquisa em todo o site: consulte a lista, as 3089 páginas de espécies, estatísticas e dados de uma só vez, com suporte a chinês (inclusive tradicional), nomes em latim e pinyin; as consultas ao índice local ocorrem no navegador sem envio dos termos pesquisados, com opção adicional de chat de IA com sua própria chave de API (pesquisa primeiro no site e envia os trechos/registros e a pergunta diretamente ao provedor escolhido, sem intermediação do site). Os resultados são agrupados por seção com acesso direto às páginas de espécies, gêneros e referências.｜Lista de térmitas: Isoptera viventes com 13 famílias, 326 gêneros, 3021 espécies e 68 subespécies."
lang: pt
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [térmitas, Isoptera, pesquisa, texto completo, Pagefind, chat de IA, chave de API própria]
permalink: /pt/search/
noindex: true
sitemap: false
pagefind: true
---

# Pesquisa em texto completo

{% include ai-chat-block.html %}

<p>Para consultar apenas um <strong>táxon</strong> (família / subfamília / gênero / espécie / subespécie), a <a href="{{ site.base_url }}/pt/list/">caixa de pesquisa da página de índice</a> é mais rápida e leva diretamente à página correspondente; a busca abaixo percorre todo o texto do site.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>Pesquise todo o conteúdo do site: texto da lista, 3089 páginas de espécies, tabelas estatísticas e páginas de dados estruturados. O índice é gerado na compilação pela ferramenta de código aberto <a href="https://pagefind.app/">Pagefind</a>; as consultas são executadas localmente no seu navegador e os termos pesquisados não são enviados a nenhum servidor (incluindo este site).</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="pt" data-base="{{ site.base_url }}"></div>

<noscript><p>A pesquisa em texto completo requer JavaScript. Sem ele, utilize a <a href="{{ site.base_url }}/pt/list/">pesquisa da lista taxonômica</a>.</p></noscript>
