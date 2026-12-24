---
layout: default
title: "खोज"
description: "ब्राउज़र में स्थानीय पूर्ण-पाठ खोज (Pagefind) और AI चैट"
lang: hi
author: 班奈特格林 (Bennet Green)
date: 2026-12-24
version: 2026.12.11
permalink: /hi/search/
noindex: true
sitemap: false
pagefind: true
---

# खोज

{% include ai-chat-block.html %}

<p>किसी वर्गक को तेज़ी से खोजने के लिए उपयोग करें <a href="{{ site.base_url }}/hi/list/">सूची अनुक्रमणिका</a>.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>Pagefind अनुक्रमणिका आपके ब्राउज़र में स्थानीय रूप से चलती है और खोज शब्द किसी सर्वर पर नहीं भेजे जाते।</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="hi" data-base="{{ site.base_url }}"></div>
