---
layout: default
title: Full-site search
description: "Search the checklist, species and subspecies pages, statistics and data in your browser using Chinese, Latin names or pinyin. Optional AI chat uses your own API key and sends relevant passages, records and your question directly to the provider you choose."
lang: en
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [termites, Isoptera, search, full-text, Pagefind, AI chat, bring your own key]
permalink: /en/search/
noindex: true
sitemap: false
pagefind: true
---

# Full-site search

{% include ai-chat-block.html %}

<p>To look up a <strong>taxon</strong> (family / subfamily / genus / species / subspecies), the <a href="{{ site.base_url }}/en/list/">index search box</a> is faster and jumps straight to the matching family / subfamily / genus / species page; the search below covers the whole site's text.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>Search the checklist, species and subspecies pages, statistics and data. <a href="https://pagefind.app/">Pagefind</a> searches the index in your browser. This site does not send search terms to its analytics service. Links you share to search results may include your search terms.</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="en" data-base="{{ site.base_url }}"></div>

<noscript><p>Full-text search requires JavaScript. You can still use the <a href="{{ site.base_url }}/en/list/">checklist search</a>.</p></noscript>
