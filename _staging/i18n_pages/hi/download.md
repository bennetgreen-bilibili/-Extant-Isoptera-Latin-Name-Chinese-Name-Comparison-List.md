---
layout: default
title: "डाउनलोड: सूची CSV, JSON और संदर्भ सूची"
description: "डाउनलोड अनुभाग: जीवित दीमक सूची CSV, संग्रहीत डेटासेट ZIP, Darwin Core Archive, प्रामाणिक डेटाबेस क्रॉस-रेफ़रेंस तालिका और नामकरण अंतर तालिका; उपयोग विवरण, प्रारूप और अद्यतन तिथि सहित, CC BY 4.0 लाइसेंस के अंतर्गत। ｜ दीमक सूची: जीवित Isoptera 13 कुल, 326 वंश, 3021 प्रजातियाँ, 68 उपप्रजातियाँ।"
lang: hi
author: 班奈特格林 (Bennet Green)
permalink: /hi/download/
---

# डाउनलोड

<p>सूची डेटा और संग्रह पैकेज (CC BY 4.0, लेखक के उल्लेख के साथ निःशुल्क उपयोग)। वर्तमान डेटासेट संस्करण: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}।</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>फ़ाइल</th><th>विवरण</th><th>प्रारूप</th><th>अद्यतन तिथि</th></tr></thead>
<tbody>
{% for f in downloads %}
  {%- assign note = '' -%}
  {%- if f.name contains '-dwca.zip' -%}
    {%- assign note = 'Darwin Core Archive (GBIF / जैव विविधता प्लेटफ़ॉर्म अनुकूल)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' and f.name contains site.dataset.version -%}
    {%- assign note = 'वर्तमान संस्करण का पूर्ण संग्रह (CSV, JSON, कनिष्ठ पर्याय, संदर्भ, DataCite मेटाडेटा)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' -%}
    {%- assign note = 'पुराना संस्करण संग्रह' -%}
  {%- elsif f.name == 'isoptera-authority-crossref.csv' -%}
    {%- assign note = 'GBIF / Catalogue of Life / Wikidata / BSF पंक्ति-वार क्रॉस-रेफ़रेंस तालिका' -%}
  {%- elsif f.name == 'isoptera-name-issues.csv' -%}
    {%- assign note = 'नामकरण अंतर और समीक्षा सूची' -%}
  {%- elsif f.name == 'isoptera-synonym-pairs.csv' -%}
    {%- assign note = 'साइट के नाम और बाहरी स्वीकृत नाम की युग्म-वार मिलान तालिका' -%}
  {%- elsif f.extname == '.csv' -%}
    {%- assign note = 'पूर्ण लैटिन–चीनी नामकरण तुलना तालिका' -%}
  {%- endif -%}
  <tr>
    <td><a href="{{ site.base_url }}{{ f.path }}" download>{{ f.name }}</a></td>
    <td>{{ note }}</td>
    <td class="num">{{ f.extname | remove_first: '.' | upcase }}</td>
    <td class="num">{{ f.modified_time | date: "%Y-%m-%d" }}</td>
  </tr>
{% endfor %}
</tbody>
</table>
{% else %}
<p>वर्तमान में डाउनलोड हेतु कोई फ़ाइल उपलब्ध नहीं है।</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## ChecklistBank होस्टिंग

<p>संग्रहीत Darwin Core Archive को ChecklistBank पर भी प्रकाशित किया गया है: <a href="{{ site.dataset.checklistbank_url }}">डेटासेट पृष्ठ</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>)। अवधारणा DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> सदैव नवीनतम संस्करण की ओर इंगित करता है; इस संस्करण का DOI <code>{{ site.dataset.checklistbank_version_doi }}</code>, {{ site.dataset.checklistbank_version_date }} के आयात स्नैपशॉट से मेल खाता है। मानक ChecklistBank API मेटाडेटा एंडपॉइंट: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>।</p>
{% endif %}
