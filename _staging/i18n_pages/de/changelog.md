---
layout: default
title: Änderungsprotokoll — Checkliste der rezenten Isoptera (Termiten)
description: "Versionshistorie der Checkliste: Jede Versionsnummer entspricht dem Veröffentlichungsdatum (YYYY.MM.DD), mit Datenänderungen, Archivdateien und DOIs sowie einem Atom-Feed für Aktualisierungen."
lang: de
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.12.11
permalink: /de/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>Änderungsprotokoll <span class="page-title-alt" lang="en">Changelog</span></h1>
<p class="cl-lead">Jede Versionsnummer entspricht dem Veröffentlichungsdatum der Checkliste (YYYY.MM.DD). Sämtliche archivierten Änderungen sind hier aufgeführt. Abonnieren: <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · Quelldatei im Repository: <code>dataset/CHANGELOG.md</code> · Datensatz-DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>. Die Eintragstexte unten werden in ihrer Originalsprache belassen.</p>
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
<p class="cl-note">Erstellt durch <code>_tools/build_changelog.py</code> aus <code>dataset/CHANGELOG.md</code>; maßgeblich bleiben das Repository-CHANGELOG und das archivierte Datensatzpaket. Kein Eintrag stellt eine nomenklatorische Handlung dar (no nomenclatural act).</p>
