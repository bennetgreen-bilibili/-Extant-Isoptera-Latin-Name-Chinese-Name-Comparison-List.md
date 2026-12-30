---
layout: default
title: संस्करण लॉग
description: "चेकलिस्ट का प्रकाशन इतिहास: प्रत्येक संस्करण संख्या उसकी प्रकाशन तिथि (YYYY.MM.DD) है, जिसमें डेटा परिवर्तन, संग्रह फ़ाइलें, Zenodo DOI और अपडेट के लिए Atom फ़ीड शामिल हैं।"
lang: hi
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.12.11
permalink: /hi/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>संस्करण लॉग <span class="page-title-alt" lang="zh-CN">版本记录</span></h1>
<p class="cl-lead">प्रत्येक संस्करण संख्या चेकलिस्ट की प्रकाशन तिथि (YYYY.MM.DD) है। सभी संग्रहीत परिवर्तन यहाँ सूचीबद्ध हैं। अपडेट की सदस्यता लें: <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · स्रोत फ़ाइल: <code>dataset/CHANGELOG.md</code> · डेटासेट DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>। नीचे दी गई प्रविष्टियाँ उनकी मूल भाषा में रखी गई हैं।</p>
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
<p class="cl-note">यह पृष्ठ <code>_tools/build_changelog.py</code> द्वारा <code>dataset/CHANGELOG.md</code> से निर्मित है; रिपॉजिटरी का CHANGELOG और संग्रहीत डेटासेट ही प्रामाणिक स्रोत हैं। कोई भी प्रविष्टि नामकरण कृत्य (no nomenclatural act) नहीं है।</p>
