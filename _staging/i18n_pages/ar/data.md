---
layout: default
title: "البيانات المهيكلة: شجرة التصنيف بصيغة JSON وDarwin Core"
description: "بيانات مهيكلة قابلة للقراءة آلياً بصيغة JSON: يقدّم المدخل data/index.json شجرة التصنيف الكاملة، بينما تُقسَّم الملفات الـ 22 المتبقية حسب الفرع التطوري والفصيلة والأسرة، وتضم حقول الاسم العلمي اللاتيني والاسم الصيني واسم الواصف والموطن النموذجي والتوزيع؛ مع أرشيف Darwin Core ومجموعة بيانات مزوّدة بـ DOI. | قائمة النمل الأبيض: 13 فصيلة و326 جنساً و3021 نوعاً و68 تحت نوع من متساوية الأجنحة الحية."
lang: ar
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [النمل الأبيض, متساوية الأجنحة, Isoptera, بيانات مهيكلة, JSON, قائمة, تصنيف, Termitidae]
permalink: /ar/data/
---

# البيانات المهيكلة

<p>قُسّمت البيانات القابلة للقراءة آلياً في هذا الموقع حسب المجموعات التصنيفية، ومدخلها الرئيسي هو <a href="{{ site.base_url }}/ar/data/index.json"><code>data/index.json</code></a> (يتضمن شجرة التصنيف الكاملة لـ 6 أفرع تطورية و13 فصيلة و18 أسرة، وقائمة جميع الملفات). ويمكن الوصول إلى كلٍّ من <strong>ملفات JSON الـ 22</strong> أدناه وتنزيلها بشكل مستقل.</p>

## مجموعة البيانات المؤرشفة وDOI

<p>أُعدّت القائمة الكاملة أيضاً كمجموعة بيانات مؤرشفة قابلة للاستشهاد (<strong>3089 سجلاً</strong>: ملف CSV لكل مصنّف، وملف JSON لشجرة التصنيف، وجدول المرادفات الدنيا الطويل، وجدول المراجع، مرفقةً بالبيانات الوصفية DataCite 4.6 ورخصة CC BY 4.0)، ويمكن تنزيلها مباشرةً:
<a href="{{ site.base_url }}/{{ site.dataset.archive_file }}"><code>{{ site.dataset.archive_file }}</code></a>.</p>

<ul>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-checklist.csv"><code>dataset/data/isoptera-checklist.csv</code></a> — جدول 3089 سطراً للوحدات التصنيفية (بما في ذلك الاسم الصيني الرسمي والموطن النموذجي والتوزيع والمرادفات الدنيا)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-taxonomy.json"><code>dataset/data/isoptera-taxonomy.json</code></a> — شجرة التصنيف الكاملة (الفرع التطوري — الفصيلة — الأسرة — الجنس — النوع/تحت النوع)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-synonyms.csv"><code>dataset/data/isoptera-synonyms.csv</code></a> — الجدول الطويل للمرادفات الدنيا (يتضمن الموطن النموذجي وحالة المحاذاة وعمودَي الإحالة localitySource / localityCounts)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-counts.csv"><code>dataset/data/isoptera-counts.csv</code></a> — الإحصاءات على مستوى الفصيلة/الأسرة</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-references.csv"><code>dataset/data/isoptera-references.csv</code></a> — 77 مرجعاً علمياً (مع إرفاق DOI حيثما توفّر)</li>
  <li><a href="{{ site.base_url }}/dataset/datapackage.json"><code>datapackage.json</code></a> — قاموس الحقول (Frictionless Data Package)</li>
  <li><a href="{{ site.base_url }}/dataset/datacite-metadata.xml"><code>datacite-metadata.xml</code></a> — سجل البيانات الوصفية DataCite</li>
  <li><a href="{{ site.base_url }}/dataset/README.md">دليل مجموعة البيانات README</a> — المصادر والمنهجية والحقول والقيود والاستشهاد</li>
</ul>

{% if site.dataset.checklistbank_url %}<p><strong>الاستضافة على ChecklistBank</strong>: نُشر أرشيف Darwin Core Archive لهذه القائمة أيضاً على ChecklistBank: <a href="{{ site.dataset.checklistbank_url }}">صفحة مجموعة البيانات</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). يشير مُعرّف المفهوم DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> دائماً إلى أحدث إصدار؛ أمّا DOI هذا الإصدار <code>{{ site.dataset.checklistbank_version_doi }}</code> فيوافق لقطة الاستيراد بتاريخ {{ site.dataset.checklistbank_version_date }}. واجهة البيانات الوصفية القابلة للقراءة آلياً: <a href="{{ site.dataset.checklistbank_api }}"><code>api.checklistbank.org/dataset/{{ site.dataset.checklistbank_key }}</code></a>.</p>{% endif %}

{% if site.dataset.doi %}<p><strong>DOI (الإصدار {{ site.dataset.version }})</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% if site.dataset.concept_doi %}　<strong>مُعرّف المفهوم DOI (يشير دائماً إلى أحدث إصدار)</strong>: <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a>{% endif %}</p>

<p><strong>صيغة الاستشهاد (APA)</strong>: 班奈特格林. (2026). قائمة مقارنة الأسماء العلمية اللاتينية والصينية الرسمية لتحت رتبة متساوية الأجنحة الحية (النمل الأبيض) (إصدار {{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. <a href="https://doi.org/{{ site.dataset.doi }}">https://doi.org/{{ site.dataset.doi }}</a></p>{% else %}<p><strong>صيغة الاستشهاد (APA)</strong>: 班奈特格林. (2026). قائمة مقارنة الأسماء العلمية اللاتينية والصينية الرسمية لتحت رتبة متساوية الأجنحة الحية (النمل الأبيض) (إصدار {{ site.dataset.version }}) [Data set]. <a href="{{ site.base_url }}/ar/">{{ site.base_url }}/ar/</a></p>

<p>أُعدّت حزمة الأرشيف وفق متطلبات أرشفة DOI (وتشمل README والبيانات الوصفية DataCite ورخصة CC BY 4.0 وبصمة SHA-256)؛ وسيظهر الـ DOI الدائم فور إصداره في هذا القسم وتذييل الموقع.</p>{% endif %}

{% include citation.html %}


## حسب الفرع التطوري / الفصيلة

<ul>
  <li><a href="{{ site.base_url }}/ar/data/mastotermitidae.json"><strong>فصيلة</strong> Mastotermitidae</a> — 1 جنس · 1 نوع</li>
  <li><a href="{{ site.base_url }}/ar/data/teletisoptera.json"><strong>فرع</strong> Teletisoptera (Archotermopsidae / Hodotermitidae / Hodotermopsidae / Stolotermitidae)</a> — 4 فصائل · 8 أجناس · 37 نوعاً</li>
  <li><a href="{{ site.base_url }}/ar/data/kalotermitidae.json"><strong>فصيلة</strong> Kalotermitidae</a> — 23 جنساً · 480 نوعاً</li>
  <li><a href="{{ site.base_url }}/ar/data/neoisoptera-excl-termitidae.json"><strong>فرع</strong> Neoisoptera excl. Termitidae (Psammotermitidae / Rhinotermitidae / Serritermitidae / Stylotermitidae / Termitogetonidae / Heterotermitidae)</a> — 6 فصائل · 14 جنساً · 359 نوعاً</li>
</ul>

## فصيلة Termitidae (18 أسرة · ملف لكل أسرة)

<ul>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/amitermitinae.json">أسرة Amitermitinae</a> — 14 جنساً · 194 نوعاً</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/apicotermitinae.json">أسرة Apicotermitinae</a> — 68 جنساً · 241 نوعاً</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/crepititermitinae.json">أسرة Crepititermitinae</a> — 1 جنس · 1 نوع</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/cubitermitinae.json">أسرة Cubitermitinae</a> — 28 جنساً · 149 نوعاً</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/cylindrotermitinae.json">أسرة Cylindrotermitinae</a> — 2 جنسان · 9 أنواع</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/engelitermitinae.json">أسرة Engelitermitinae</a> — 1 جنس · 1 نوع</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/foraminitermitinae.json">أسرة Foraminitermitinae</a> — 3 أجناس · 10 أنواع</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/forficulitermitinae.json">أسرة Forficulitermitinae</a> — 1 جنس · 1 نوع</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/macrotermitinae.json">أسرة Macrotermitinae</a> — 12 جنساً · 373 نوعاً</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/microcerotermitinae.json">أسرة Microcerotermitinae</a> — 2 جنسان · 150 نوعاً</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/mirocapritermitinae.json">أسرة Mirocapritermitinae</a> — 14 جنساً · 135 نوعاً</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/nasutitermitinae.json">أسرة Nasutitermitinae</a> — 81 جنساً · 606 أنواع</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/neocapritermitinae.json">أسرة Neocapritermitinae</a> — 3 أجناس · 20 نوعاً</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/promirotermitinae.json">أسرة Promirotermitinae</a> — 2 جنسان · 39 نوعاً</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/protohamitermitinae.json">أسرة Protohamitermitinae</a> — 2 جنسان · 2 نوعان</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/sphaerotermitinae.json">أسرة Sphaerotermitinae</a> — 1 جنس · 1 نوع</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/syntermitinae.json">أسرة Syntermitinae</a> — 22 جنساً · 105 أنواع</li>
  <li><a href="{{ site.base_url }}/ar/data/termitidae/termitinae.json">أسرة Termitinae</a> — 23 جنساً · 107 أنواع</li>
</ul>

## فهارس البحث والوصول البرمجي

<ul>
  <li><a href="{{ site.base_url }}/search-index.json"><code>search-index.json</code></a> — فهرس بحث القائمة (Pinyin / الصينية التقليدية / المرادفات الدنيا مع حقل الفصيلة؛ أُنشئ بواسطة <code>build_search_index.py</code>)</li>
  <li><a href="{{ site.base_url }}/ar/api/"><strong>API v1</strong></a> — واجهة JSON للقراءة فقط: يضم <a href="{{ site.base_url }}/ar/api/v1/names.json"><code>api/v1/names.json</code></a> عدد 11,486 مفتاح اسم (الاسم العلمي والاسم الصيني الرسمي والمرادفات الدنيا والجنس/الفصيلة مع إرجاع <code>match</code> والمرشحين عند الغموض)، ويقدّم <a href="{{ site.base_url }}/ar/api/v1/species/coptotermes-formosanus.json"><code>api/v1/species/&lt;slug&gt;.json</code></a> سجل نوع/تحت نوع واحد؛ راجع <a href="{{ site.base_url }}/ar/api/">توثيق API</a> لنقاط النهاية والحقول، و<a href="{{ site.base_url }}/ar/api/v1/index.json"><code>index.json</code></a> لقائمة نقاط النهاية القابلة للقراءة آلياً.</li>
  <li><a href="{{ site.base_url }}/ar/data/name-issues.json"><code>data/name-issues.json</code></a> — قائمة اختلافات التسمية والعناصر قيد التحقّق (ثلاث فئات من المسائل وروابط السجلات الخارجية ومستوى ثقة المطابقة؛ يعرض <code>synonym_pairs</code> العلاقة بين اسم الموقع والاسم المقبول خارجياً (مرادف / فرق تركيبي) واتجاه الاسم المستقبل (اسم خارجي / اسم الموقع / قيد الحسم) وقرار كل قاعدة وحالة الاستدراك، ويتيح <code>species_authority</code> البحث العكسي من صفحات الأنواع؛ كما يتوفّر المحتوى نفسه بصيغة <a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv">CSV</a> و<a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv">CSV لدمج الأزواج</a>)</li>
  <li><a href="{{ site.base_url }}/sitemap.txt">sitemap.txt</a> — قائمة جميع روابط الموقع (عنوان URL مطلق واحد في كل سطر)</li>
  <li>الاشتراك: <a href="{{ site.base_url }}/feed.xml">feed.xml (Atom)</a> · <a href="{{ site.base_url }}/feed.json">feed.json (JSON Feed)</a> · <a href="{{ site.base_url }}/changelog.atom">changelog.atom (سجل الإصدارات)</a></li>
  <li>اكتشاف البحث: <a href="{{ site.base_url }}/opensearch.xml">opensearch.xml</a> (يمكن للمتصفح إضافة الموقع كمحرّك بحث؛ عنوان الاستعلام <code>/search/?q=…</code>)</li>
</ul>

<h2 id="authority">المقارنة مع قواعد البيانات المرجعية الخارجية</h2>

<p>يُنشأ قسم «قواعد بيانات أخرى» في كل صفحة نوع بواسطة <code>.github/workflows/build_authority_links.py</code> عبر الاستعلام بالاسم العلمي لدى
<a href="https://api.gbif.org/v1/species/match">GBIF Backbone API</a>
و<a href="https://api.checklistbank.org/">Catalogue of Life ChecklistBank API</a>
و<a href="https://query.wikidata.org/">Wikidata SPARQL</a> (الخاصية P225 لاسم الوحدة التصنيفية)، ولا يقدّم إلا الروابط الخارجية وتنبيهات الاتساق دون <strong>تعديل أي بيانات تصنيفية داخل الموقع</strong>.
{%- if site.data.authority_links %}{%- assign A = site.data.authority_links %}{%- assign C = A.meta.counts %}
الذاكرة المؤقتة الحالية (تاريخ الجلب {{ A.meta.generated | slice: 0, 10 }}): من أصل <strong>{{ C.total }}</strong> اسماً علمياً، أمكن الربط بـ GBIF لـ <strong>{{ C.gbif_linked }}</strong> اسماً (اسم مقبول {{ C.gbif_accepted }}، مرادف {{ C.gbif_synonym }})، وبـ Catalogue of Life لـ <strong>{{ C.col_linked }}</strong> اسماً، وتوجد مواد في Wikidata لـ <strong>{{ C.wikidata }}</strong> اسماً؛ وتتوافق <strong>{{ C.consistent }}</strong> أسماء تماماً مع الاسمين المقبولين في القاعدتين، مع وجود تنبيهات لـ <strong>{{ C.flagged }}</strong> اسماً.{%- endif %}</p>

<ul>
  <li><a href="{{ site.base_url }}/downloads/isoptera-authority-crossref.csv"><code>isoptera-authority-crossref.csv</code></a> — جدول التحقّق من الاتساق (يعرض لكل سجل مُعرّف GBIF / Catalogue of Life وحالته والاسم المقبول ومُعرّف Wikidata QID وعلامات الاختلاف) للتنزيل والمقارنة أو المراجعة</li>
  <li>قواعد الربط الخارجي: لا يُضاف رابط GBIF إلا عندما يكون <code>matchType=EXACT</code> (أو FUZZY بدرجة ثقة ≥ 95) وبمرتبة نوع أو تحت نوع لتجنّب اعتبار نتائج مستوى الجنس أو منخفضة الثقة مطابقةً للنوع نفسه؛ أمّا روابط Catalogue of Life فتؤدي إلى صفحة name usage في ChecklistBank.</li>
  <li>مقارنة القائمة العالمية: Blattodea Species File (<a href="https://cockroach.speciesfile.org">cockroach.speciesfile.org</a>، بعد دمجه مع Isoptera Species File السابق والمبني باستخدام TaxonWorks / TaxonPages){% if site.data.bsf_links %}{% assign B = site.data.bsf_links.meta.counts %} — طوبق تلقائياً <strong>{{ B.valid }}</strong> اسماً صالحاً و<strong>{{ B.synonym }}</strong> مرادفاً، وبانتظار المراجعة البشرية أو غير مُدرج <strong>{{ B.ambiguous }}</strong> / <strong>{{ B.missing }}</strong> اسماً؛ تُوسَم السجلات المطابَقة تلقائياً على صفحة النوع بعبارة «مطابقة تلقائية»، ولا توسم بـ «مُراجَع بشرياً» إلا بعد التحقّق اليدوي، وتُوضَّح خطوات المراجعة في المستودع ضمن <code>_tools/bsf对照/操作说明.md</code>{% endif %}</li>
  <li>البيانات المهيكلة: تحتوي صفحات الأنواع أيضاً على schema.org <code>Taxon</code> + <code>BreadcrumbList</code> بصيغة JSON-LD، حيث يشير <code>sameAs</code> إلى سجلات القواعد الخارجية المذكورة أعلاه، وترتبط بكيان Dataset في الموقع عبر <code>isPartOf</code>.</li>
  <li><a href="{{ site.base_url }}/ar/data/references.json"><code>data/references.json</code></a> — البيانات المعزّزة عبر Crossref لـ 77 مرجعاً علمياً (DOI وحقول Crossref الببليوغرافية وصيغ الاستشهاد GB/T 7714 وAPA وVancouver وBibTeX / RIS / CSL-JSON).</li>
</ul>
