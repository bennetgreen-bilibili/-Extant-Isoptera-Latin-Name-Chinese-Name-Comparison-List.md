---
layout: default
title: "डाउनलोड"
description: "CSV, ZIP अभिलेखागार और Darwin Core Archive (CC BY 4.0)"
lang: hi
author: 班奈特格林 (Bennet Green)
permalink: /hi/download/
---

# डाउनलोड

<p>सूची तालिकाएँ और संस्करण अभिलेखागार (CC BY 4.0, श्रेय सहित निःशुल्क उपयोग)। वर्तमान संस्करण: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>फ़ाइल</th><th>प्रारूप</th><th>अद्यतन</th></tr></thead>
<tbody>
{% for f in downloads %}
  <tr>
    <td><a href="{{ site.base_url }}{{ f.path }}" download>{{ f.name }}</a></td>
    <td class="num">{{ f.extname | remove_first: '.' | upcase }}</td>
    <td class="num">{{ f.modified_time | date: "%Y-%m-%d" }}</td>
  </tr>
{% endfor %}
</tbody>
</table>
{% else %}
<p>अभी डाउनलोड के लिए कोई फ़ाइल उपलब्ध नहीं है।</p>
{% endif %}
