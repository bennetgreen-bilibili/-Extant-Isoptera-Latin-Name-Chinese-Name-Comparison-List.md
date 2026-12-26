---
layout: default
title: سجل الإصدارات — قائمة متساوية الأجنحة الحية (النمل الأبيض)
description: "سجل نشر الإصدارات: يمثّل كل رقم إصدار تاريخ نشره (YYYY.MM.DD)، ويعرض تعديلات البيانات وملفات الأرشيف ومُعرّف Zenodo DOI لذلك الإصدار مع إمكانية الاشتراك عبر خلاصة Atom. | استناداً إلى إصدار 2026.12.11 الذي يضم 13 فصيلة و18 أسرة و326 جنساً و3021 نوعاً و68 تحت نوع من المجموعات الحية."
lang: ar
author: 班奈特格林
date: 2026-10-29
version: 2026.12.11
permalink: /ar/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>سجل الإصدارات <span class="page-title-alt" lang="en">Changelog</span></h1>
<p class="cl-lead">يمثّل رقم الإصدار تاريخ نشر القائمة (YYYY.MM.DD). تُدرج هنا تغييرات كل أرشيف. للاشتراك في التحديثات: <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · النص الأصلي داخل المستودع: <code>dataset/CHANGELOG.md</code> · DOI مجموعة البيانات: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>.</p>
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
<p class="cl-note">أُنشئت هذه الصفحة بواسطة <code>_tools/build_changelog.py</code> انطلاقاً من <code>dataset/CHANGELOG.md</code>؛ ويظلّ سجل التغييرات في المستودع وحزمة أرشيف البيانات المصدر المرجعي المعتمد. ولا يشكّل أي بند من بنود التغيير عملاً تسموياً (no nomenclatural act).</p>
