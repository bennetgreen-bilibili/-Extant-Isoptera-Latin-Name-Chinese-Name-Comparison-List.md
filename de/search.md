---
layout: default
title: "Suche"
description: "lokale Volltextsuche (Pagefind) und KI-Chat"
lang: de
author: 班奈特格林 (Bennet Green)
date: 2026-12-24
version: 2026.12.11
permalink: /de/search/
noindex: true
sitemap: false
pagefind: true
---

# Suche

{% include ai-chat-block.html %}

<p>Für die schnelle Suche nach einem Taxon nutzen Sie den <a href="{{ site.base_url }}/de/list/">Listenindex</a>.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p><a href="https://pagefind.app/">Pagefind</a> durchsucht den Index in Ihrem Browser. Die Website übermittelt keine Suchbegriffe an den Dienst für die Besuchsstatistik. Wenn Sie einen Link zu den Suchergebnissen teilen, kann er Ihre Suchbegriffe enthalten.</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="de" data-base="{{ site.base_url }}"></div>
