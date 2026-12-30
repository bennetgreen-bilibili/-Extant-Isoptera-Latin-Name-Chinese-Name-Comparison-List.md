---
layout: default
title: Versionsprotokoll
description: "Veröffentlichungshistorie der Checkliste: Jede Versionsnummer entspricht dem Erscheinungsdatum (YYYY.MM.DD), einschließlich Datenänderungen, Archivdateien, Zenodo-DOIs und Atom-Feed."
lang: de
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.12.11
permalink: /de/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>Versionsprotokoll <span class="page-title-alt" lang="zh-CN">版本记录</span></h1>
<p class="cl-lead">Jede Versionsnummer entspricht dem Veröffentlichungsdatum der Checkliste (YYYY.MM.DD). Alle archivierten Änderungen sind hier aufgeführt. Abonnieren: <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · Quelldatei: <code>dataset/CHANGELOG.md</code> · Datensatz-DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>. Die folgenden Einträge bleiben in ihrer Originalsprache erhalten.</p>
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
<p class="cl-note">Erstellt durch <code>_tools/build_changelog.py</code> aus <code>dataset/CHANGELOG.md</code>; maßgeblich bleiben die CHANGELOG-Datei im Repository und das archivierte Datenpaket. Kein Eintrag stellt einen nomenklatorischen Akt dar (no nomenclatural act).</p>
