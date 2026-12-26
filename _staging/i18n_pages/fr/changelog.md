---
layout: default
title: Journal des modifications
description: "Historique des versions de la liste : chaque numéro de version correspond à sa date de publication (YYYY.MM.DD), avec les modifications de données, les fichiers d'archive et les DOI, ainsi qu'un flux Atom pour suivre les mises à jour."
lang: fr
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.12.11
permalink: /fr/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>Journal des modifications <span class="page-title-alt" lang="zh-CN">版本记录</span></h1>
<p class="cl-lead">Chaque numéro de version correspond à la date de publication de la liste (YYYY.MM.DD). Toutes les modifications archivées sont répertoriées ici. S'abonner : <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · fichier source : <code>dataset/CHANGELOG.md</code> · DOI du jeu de données : <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>. Les entrées ci-dessous sont conservées dans leur langue d'origine.</p>
{%- for v in CH.versions %}
<section class="cl-version" id="v{{ v.version | replace: '.', '-' }}">
<h2 class="cl-title"><span class="cl-ver">{{ v.version }}</span> <span class="cl-name" lang="zh-CN">{{ v.title }}</span></h2>
<ul class="cl-items">
{%- for it in v.items %}
<li class="cl-item{% if it.depth == 1 %} cl-sub{% endif %}" lang="zh-CN">{{ it.html }}</li>
{%- endfor %}
</ul>
</section>
{%- endfor %}
<p class="cl-note">Généré par <code>_tools/build_changelog.py</code> à partir de <code>dataset/CHANGELOG.md</code> ; le journal du dépôt et le jeu de données archivé font foi. Aucune entrée ne constitue un acte nomenclatural.</p>
