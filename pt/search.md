---
layout: default
title: "Pesquisa"
description: "busca local em texto completo (Pagefind) e chat IA"
lang: pt
author: 班奈特格林 (Bennet Green)
date: 2026-12-24
version: 2026.12.11
permalink: /pt/search/
noindex: true
sitemap: false
pagefind: true
---

# Pesquisa

{% include ai-chat-block.html %}

<p>Para buscar rapidamente um táxon, use o <a href="{{ site.base_url }}/pt/list/">Índice da lista</a>.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>O índice é gerado com a ferramenta aberta Pagefind e roda localmente no navegador; os termos pesquisados não são enviados a nenhum servidor.</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="pt" data-base="{{ site.base_url }}"></div>
