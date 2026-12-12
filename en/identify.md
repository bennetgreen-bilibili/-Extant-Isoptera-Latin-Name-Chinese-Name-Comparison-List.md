---
layout: default
title: Interactive Identification Key — Layered Multi-access Matrix
description: "Specimen-based interactive identification key for extant Isoptera (termites): hierarchical taxon scope picker, collapsible anatomical character groups, information-gain next-step ranking, mismatch tolerance, soft geographic priors, and species-level morphometric drill-down. Covers all 12 non-Termitidae families plus 8 Termitidae subfamilies (126 genera, 1,161 species/subspecies)."
lang: en
author: 班奈特格林
date: 2026-12-12
version: 2026.12.12
keywords: [termites, Isoptera, Kalotermitidae, identification key, multi-access key, polyclave, morphology, taxonomy]
permalink: /en/identify/
---

{%- assign T = site.data.i18n[page.lang] | default: site.data.i18n['en'] -%}

<h1 class="id-page-title">{{ T.identify_heading }}</h1>

<div id="identify-app" class="id-app" data-base="{{ site.base_url }}" data-lang="en" data-pagefind-ignore>
  <div class="id-loading">Loading identification key data…</div>
</div>

<noscript><p>The interactive identification key requires JavaScript.</p></noscript>
