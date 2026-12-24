---
layout: default
title: "التنزيلات"
description: "ملفات CSV وأرشيفات ZIP وDarwin Core Archive (CC BY 4.0)"
lang: ar
author: 班奈特格林 (Bennet Green)
permalink: /ar/download/
---

# التنزيلات

<p>جداول القائمة والأرشيفات (CC BY 4.0، مجانية مع ذكر المصدر). الإصدار الحالي: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>الملف</th><th>الصيغة</th><th>التحديث</th></tr></thead>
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
<p>لا توجد ملفات متاحة للتنزيل حاليًا.</p>
{% endif %}
