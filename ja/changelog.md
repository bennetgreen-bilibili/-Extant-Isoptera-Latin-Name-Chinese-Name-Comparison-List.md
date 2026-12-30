---
layout: default
title: 更新履歴
description: "チェックリストのリリース履歴：各バージョン番号は公開日（YYYY.MM.DD）に対応し、データ変更点、アーカイブファイル、Zenodo DOI、および更新購読用Atomフィードを掲載しています。"
lang: ja
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.12.11
permalink: /ja/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>更新履歴 <span class="page-title-alt" lang="zh-CN">版本记录</span></h1>
<p class="cl-lead">バージョン番号はチェックリストの公開日（YYYY.MM.DD）です。アーカイブされたすべての変更をここに記録しています。更新を購読：<a href="{{ site.base_url }}/changelog.atom">changelog.atom（Atom）</a> · リポジトリ内原文：<code>dataset/CHANGELOG.md</code> · データセットDOI：<a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>。以下の各項目本文は原文の言語のまま掲載しています。</p>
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
<p class="cl-note">本ページは <code>_tools/build_changelog.py</code> により <code>dataset/CHANGELOG.md</code> から自動生成されています。正式な典拠はリポジトリ内の CHANGELOG およびアーカイブ版データセットです。記載内容はいかなる命名行為（no nomenclatural act）も構成しません。</p>
