---
layout: default
title: Recherche intégrale sur le site
description: "Recherche en texte intégral dans la liste, les 3 089 fiches d'espèces, les statistiques et les données : noms latins, chinois (simplifié et traditionnel) et pinyin. Les requêtes locales restent dans votre navigateur ; le chat IA facultatif utilise votre propre clé API, recherche d'abord sur ce site et transmet les extraits, les fiches du site et votre question directement au fournisseur de votre choix (ce site ne sert pas de relais)."
lang: fr
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [termites, Isoptera, recherche, texte intégral, Pagefind, chat IA, clé API personnelle]
permalink: /fr/search/
noindex: true
sitemap: false
pagefind: true
---

# Recherche intégrale sur le site

{% include ai-chat-block.html %}

<p>Pour rechercher un <strong>taxon</strong> (famille / sous-famille / genre / espèce / sous-espèce), le <a href="{{ site.base_url }}/fr/list/">champ de recherche de la liste</a> est plus rapide et mène directement à la page correspondante ; la recherche ci-dessous couvre l'ensemble du texte du site.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>Recherchez sur tout le site : texte de la liste, ensemble des 3 089 fiches d'espèces, pages de statistiques et de données. L'index est généré lors de la compilation avec l'outil open source <a href="https://pagefind.app/">Pagefind</a> ; les requêtes sont exécutées localement dans votre navigateur et les termes recherchés ne sont envoyés à aucun serveur, pas même celui de ce site.</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="fr" data-base="{{ site.base_url }}"></div>

<noscript><p>La recherche en texte intégral nécessite JavaScript. Vous pouvez toujours utiliser la <a href="{{ site.base_url }}/fr/list/">recherche dans la liste</a>.</p></noscript>
