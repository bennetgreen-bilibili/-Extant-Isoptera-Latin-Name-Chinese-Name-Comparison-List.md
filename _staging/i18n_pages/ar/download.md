---
layout: default
title: "التنزيل: ملفات CSV وJSON وقائمة المراجع"
description: "قسم التنزيل: جدول قائمة النمل الأبيض الحية بصيغة CSV، وحزم البيانات المؤرشفة ZIP، وأرشيف Darwin Core Archive، وجداول المقارنة مع قواعد البيانات المرجعية، وجدول اختلافات التسمية مع بيان الغرض والصيغة وتاريخ التحديث، بموجب رخصة CC BY 4.0. | قائمة النمل الأبيض: 13 فصيلة و326 جنساً و3021 نوعاً و68 تحت نوع من متساوية الأجنحة الحية."
lang: ar
author: 班奈特格林
permalink: /ar/download/
---

# التنزيل

<p>بيانات القائمة وحزم الأرشيف (بموجب رخصة CC BY 4.0، متاحة للاستخدام المجاني مع ذكر المصدر). الإصدار الحالي من مجموعة البيانات: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>الملف</th><th>وصف المحتوى</th><th>الصيغة</th><th>تاريخ التحديث</th></tr></thead>
<tbody>
{% for f in downloads %}
  {%- assign note = '' -%}
  {%- if f.name contains '-dwca.zip' -%}
    {%- assign note = 'أرشيف Darwin Core Archive (متوافق مع GBIF ومنصّات التنوع الحيوي)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' and f.name contains site.dataset.version -%}
    {%- assign note = 'الأرشيف الكامل للإصدار الحالي (CSV وJSON والمرادفات الدنيا والمراجع والبيانات الوصفية DataCite)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' -%}
    {%- assign note = 'أرشيف إصدار سابق' -%}
  {%- elsif f.name == 'isoptera-authority-crossref.csv' -%}
    {%- assign note = 'جدول المقارنة لكل مصنّف مع GBIF وCatalogue of Life وWikidata وBSF' -%}
  {%- elsif f.name == 'isoptera-name-issues.csv' -%}
    {%- assign note = 'قائمة اختلافات التسمية والعناصر قيد المراجعة' -%}
  {%- elsif f.name == 'isoptera-synonym-pairs.csv' -%}
    {%- assign note = 'جدول مطابقة الأزواج بين أسماء الموقع والأسماء المقبولة خارجياً' -%}
  {%- elsif f.extname == '.csv' -%}
    {%- assign note = 'جدول المقارنة الكامل بين الأسماء العلمية اللاتينية والصينية الرسمية' -%}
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
<p>لا توجد ملفات متاحة للتنزيل حالياً.</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## الاستضافة على ChecklistBank

<p>نُشر أرشيف Darwin Core Archive المؤرشف أيضاً بالتزامن على ChecklistBank: <a href="{{ site.dataset.checklistbank_url }}">صفحة مجموعة البيانات</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). يشير مُعرّف المفهوم DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> دائماً إلى أحدث إصدار؛ أمّا DOI هذا الإصدار <code>{{ site.dataset.checklistbank_version_doi }}</code> فيوافق لقطة الاستيراد بتاريخ {{ site.dataset.checklistbank_version_date }}. نقطة نهاية البيانات الوصفية القياسية لواجهة ChecklistBank API: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>.</p>
{% endif %}
