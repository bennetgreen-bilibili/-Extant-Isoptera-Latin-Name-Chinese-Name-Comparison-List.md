---
layout: default
title: 更新履歴 — 現生等翅下目（シロアリ）目録
description: "バージョン公開記録：各バージョン番号は公開日（YYYY.MM.DD）を表し、その版のデータ変更点・アーカイブファイル・Zenodo DOI を掲載。Atom フィードで更新を購読できます。｜本サイト『現生等翅下目（シロアリ）ラテン学名—中国語正名対照目録』（2026.12.11 版）は、全サイトで現生 13 科・18 亜科・326 属・3021 種・68 亜種を収録しています。"
lang: ja
author: 班奈特格林
date: 2026-10-29
version: 2026.12.11
permalink: /ja/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>更新履歴 <span class="page-title-alt" lang="en">Changelog</span></h1>
<p class="cl-lead">バージョン番号は目録の公開日（YYYY.MM.DD）です。各アーカイブの変更点はここに記録されます。更新購読：<a href="{{ site.base_url }}/changelog.atom">changelog.atom（Atom）</a> · リポジトリ内原文：<code>dataset/CHANGELOG.md</code> · データセット DOI：<a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>。</p>
{%- for v in CH.versions %}
<section class="cl-version" id="v{{ v.version | replace: '.', '-' }}">
<h2 class="cl-title"><span class="cl-ver">{{ v.version }}</span> <span class="cl-name">{{ v.title }}</span></h2>
<ul class="cl-items">
{%- for it in v.items %}
<li class="cl-item{% if it.depth == 1 %} cl-sub{% endif %}">{{ it.html }}</li>
{%- endfor %}
</ul>
</section>
{%- endfor %}
<p class="cl-note">本ページは <code>_tools/build_changelog.py</code> によって <code>dataset/CHANGELOG.md</code> から生成されています。一次ソースはリポジトリ内の CHANGELOG およびデータセットアーカイブです。変更項目はいかなる命名行為（no nomenclatural act）も構成しません。</p>
