---
layout: default
title: संस्करण रिकॉर्ड — जीवित Isoptera (दीमक) सूची
description: "संस्करण प्रकाशन रिकॉर्ड: प्रत्येक संस्करण संख्या उसकी प्रकाशन तिथि (YYYY.MM.DD) है, जिसमें डेटा परिवर्तन, संग्रह फ़ाइलें और Zenodo DOI सूचीबद्ध हैं; Atom फ़ीड द्वारा अपडेट सब्सक्राइब किए जा सकते हैं। ｜ 2026.12.11 संस्करण में 13 कुल, 18 उपकुल, 326 वंश, 3021 प्रजातियाँ और 68 उपप्रजातियाँ शामिल हैं।"
lang: hi
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.12.11
permalink: /hi/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>संस्करण रिकॉर्ड <span class="page-title-alt" lang="en">Changelog</span></h1>
<p class="cl-lead">संस्करण संख्या ही सूची प्रकाशन तिथि (YYYY.MM.DD) है। प्रत्येक संग्रह के सभी परिवर्तन यहाँ दर्ज हैं। अपडेट सब्सक्राइब करें: <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · रिपॉजिटरी मूल फ़ाइल: <code>dataset/CHANGELOG.md</code> · डेटासेट DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>।</p>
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
<p class="cl-note">यह पृष्ठ <code>_tools/build_changelog.py</code> द्वारा <code>dataset/CHANGELOG.md</code> से निर्मित है; प्रामाणिक स्रोत रिपॉजिटरी का CHANGELOG और डेटासेट संग्रह पैकेज है। परिवर्तन प्रविष्टियाँ किसी भी नामकरण कृत्य (no nomenclatural act) का गठन नहीं करतीं।</p>
