---
layout: default
title: Recherche plein texte
description: "Recherche plein texte dans l'inventaire, 3089 fiches espèces, statistiques et données. Exécution locale via Pagefind."
lang: fr
author: 班奈特格林 (Bennet Green)
date: 2026-12-24
version: 2026.12.11
permalink: /fr/search/
noindex: true
sitemap: false
pagefind: true
---

# Recherche plein texte

{% include ai-chat-block.html %}

<p>Pour rechercher rapidement un taxon (famille / sous-famille / genre / espèce), utilisez l'<a href="{{ site.base_url }}/fr/list/">index de la liste</a>.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>L'index est généré à la compilation avec l'outil open source <a href="https://pagefind.app/">Pagefind</a> ; les requêtes sont exécutées localement dans votre navigateur sans être envoyées à un serveur.</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="fr" data-base="{{ site.base_url }}"></div>

<noscript><p>La recherche plein texte nécessite JavaScript. Vous pouvez parcourir l'<a href="{{ site.base_url }}/fr/list/">index de la liste</a>.</p></noscript>
