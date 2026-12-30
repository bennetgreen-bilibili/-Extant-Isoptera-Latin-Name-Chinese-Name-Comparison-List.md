---
layout: default
title: سجل الإصدارات
description: "سجل إصدارات القائمة المرجعية: يمثل كل رقم إصدار تاريخ نشره (YYYY.MM.DD)، مع تغييرات البيانات وملفات الأرشيف ومعرفات Zenodo DOI وخلاصة Atom للاشتراك في التحديثات."
lang: ar
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.12.11
permalink: /ar/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>سجل الإصدارات <span class="page-title-alt" lang="zh-CN">版本记录</span></h1>
<p class="cl-lead">يمثل كل رقم إصدار تاريخ نشر القائمة المرجعية (YYYY.MM.DD). ترد هنا جميع التغييرات المؤرشفة. الاشتراك في التحديثات: <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · الملف المصدر: <code>dataset/CHANGELOG.md</code> · معرف DOI لمجموعة البيانات: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>. يُحتفظ بنصوص الإدخالات أدناه بلغتها الأصلية.</p>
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
<p class="cl-note">أُنشئت هذه الصفحة بواسطة <code>_tools/build_changelog.py</code> من <code>dataset/CHANGELOG.md</code>؛ ويظل سجل التغييرات في المستودع وحزمة البيانات المؤرشفة المصدر المعتمد. لا يُعدّ أي إدخال عملاً تسموياً (no nomenclatural act).</p>
