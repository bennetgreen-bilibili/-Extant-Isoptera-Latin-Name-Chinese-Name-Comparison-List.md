---
layout: default
title: "البحث"
description: "بحث محلي بالنص الكامل (Pagefind) ودردشة AI"
lang: ar
author: 班奈特格林 (Bennet Green)
date: 2026-12-24
version: 2026.12.11
permalink: /ar/search/
noindex: true
sitemap: false
pagefind: true
---

# البحث

{% include ai-chat-block.html %}

<p>للبحث السريع عن صنف، استخدم <a href="{{ site.base_url }}/ar/list/">فهرس القائمة</a>.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>يبحث <a href="https://pagefind.app/">Pagefind</a> في الفهرس داخل متصفحك. لا يرسل الموقع عبارات البحث إلى خدمة تحليل الزيارات. قد تتضمن روابط النتائج التي تشاركها عبارات البحث.</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="ar" data-base="{{ site.base_url }}"></div>
