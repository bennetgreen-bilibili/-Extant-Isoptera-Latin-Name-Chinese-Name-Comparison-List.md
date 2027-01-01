---
layout: default
title: Recherche plein texte
description: "Recherche en plein texte dans l’inventaire, les fiches des espèces et sous-espèces, les statistiques et les données. Pagefind exécute la recherche dans votre navigateur."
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

<p><a href="https://pagefind.app/">Pagefind</a> interroge l’index dans votre navigateur. Le site ne transmet pas vos termes de recherche au service de mesure d’audience. Les liens vers les résultats que vous partagez peuvent contenir ces termes.</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="fr" data-base="{{ site.base_url }}"></div>

<noscript><p>La recherche plein texte nécessite JavaScript. Vous pouvez parcourir l'<a href="{{ site.base_url }}/fr/list/">index de la liste</a>.</p></noscript>
