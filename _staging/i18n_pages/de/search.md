---
layout: default
title: Volltextsuche
description: "Suche über die gesamte Website: Checkliste, 3089 Artenseiten, Statistik- und Datenseiten auf einmal durchsuchen – unterstützt Chinesisch (inkl. Langzeichen), lateinische Namen und Pinyin. Die lokale Volltextsuche läuft im Browser ohne Übertragung von Suchbegriffen; optional steht ein KI-Chat mit eigenem API-Schlüssel bereit (sucht zuerst lokal und sendet Treffer sowie Frage direkt an den gewählten Anbieter, ohne Weiterleitung über diese Website)."
lang: de
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [Termiten, Isoptera, Suche, Volltextsuche, Pagefind, KI-Chat, eigener API-Schlüssel]
permalink: /de/search/
noindex: true
sitemap: false
pagefind: true
---

# Volltextsuche

{% include ai-chat-block.html %}

<p>Wenn Sie gezielt nach einem <strong>Taxon</strong> (Familie / Unterfamilie / Gattung / Art / Unterart) suchen, ist das <a href="{{ site.base_url }}/de/list/">Suchfeld auf der Checklisten-Indexseite</a> schneller und führt direkt zur jeweiligen Taxonseite; die Suche unten durchsucht den gesamten Text der Website.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>Durchsuchen Sie den gesamten Inhalt der Website: Checklistentext, alle 3089 Artenseiten, Statistiktabellen und strukturierte Datenseiten. Der Index wird beim Build mit dem Open-Source-Tool <a href="https://pagefind.app/">Pagefind</a> erzeugt; Abfragen werden lokal im Browser abgeglichen und die Suchbegriffe werden an keinen Server gesendet (auch nicht an diese Website).</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="de" data-base="{{ site.base_url }}"></div>

<noscript><p>Die Volltextsuche auf dieser Seite erfordert JavaScript. Alternativ können Sie die <a href="{{ site.base_url }}/de/list/">Checklisten-Suche</a> verwenden.</p></noscript>
