---
layout: default
title: "قائمة النمل الأبيض — متساوية الأجنحة الحية: التصنيف والأسماء العلمية والتوزيع"
description: "قائمة النمل الأبيض: تضم 13 فصيلة و18 أسرة و326 جنساً و3021 نوعاً و68 تحت نوع من متساوية الأجنحة الحية. يمكن البحث بالاسم العلمي والمرادف ونظام Pinyin والتوزيع، والاطلاع على الموقع التصنيفي والموطن النموذجي وخريطة التوزيع والتأصيل اللغوي والمراجع؛ مع إحصاءات كل مرتبة تصنيفية وبيانات قابلة للتنزيل (JSON وDarwin Core وDOI) وواجهة متعددة اللغات."
lang: ar
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [النمل الأبيض, متساوية الأجنحة, Isoptera, اسم علمي, اسم صيني, قائمة, تصنيف, Termitidae]
permalink: /ar/
---

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "@id": "https://termite-extant-isoptera.org/#dataset",
{% if site.dataset.doi %} "identifier": { "@type": "PropertyValue", "propertyID": "DOI", "value": "{{ site.dataset.doi }}" },
 "sameAs": ["https://doi.org/{{ site.dataset.doi }}"{%- if site.dataset.checklistbank_url -%}, "https://doi.org/{{ site.dataset.checklistbank_doi }}", {{ site.dataset.checklistbank_url | jsonify }}{%- endif -%}],
{% endif %}
 "name": "قائمة مقارنة الأسماء العلمية اللاتينية والصينية الرسمية لتحت رتبة متساوية الأجنحة الحية (النمل الأبيض) ({{ site.dataset.version }})",
 "alternateName": "Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List",
 "description": "قائمة مقارنة المجموعات الحية من تحت رتبة متساوية الأجنحة (النمل الأبيض): 13 فصيلة و326 جنساً و3021 نوعاً و68 تحت نوع. البيانات مقسّمة حسب الفرع التطوري/الفصيلة/الأسرة، ويضم المدخل data/index.json شجرة التصنيف الكاملة.",
 "url": "https://termite-extant-isoptera.org/ar/",
 "creator": {
  "@type": "Person",
  "name": "班奈特格林"
 },
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "inLanguage": "ar",
 "version": "{{ site.dataset.version }}",
 "datePublished": "2026-10-13",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "distribution": [
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "شجرة التصنيف وقائمة الملفات index.json",
   "contentUrl": "https://termite-extant-isoptera.org/data/index.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "فصيلة Mastotermitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/mastotermitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "فرع Teletisoptera",
   "contentUrl": "https://termite-extant-isoptera.org/data/teletisoptera.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "فصيلة Kalotermitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/kalotermitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "فرع Neoisoptera excl. Termitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/neoisoptera-excl-termitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Amitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/amitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Apicotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/apicotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Crepititermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/crepititermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Cubitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cubitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Cylindrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cylindrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Engelitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/engelitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Foraminitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/foraminitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Forficulitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/forficulitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Macrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/macrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Microcerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/microcerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Mirocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/mirocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Nasutitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/nasutitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Neocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/neocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Promirotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/promirotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Protohamitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/protohamitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Sphaerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/sphaerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Syntermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/syntermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "أسرة Termitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/termitinae.json"
  }
 ],
 "citation": [
  "Krishna K, Grimaldi DA, Krishna V, Engel MS. Treatise on the Isoptera of the world. Bull Am Mus Nat Hist. 2013; 377:1-2704. doi: 10.1206/377.1.",
  "Engel MS, Grimaldi DA, Krishna K. Termites (Isoptera): their phylogeny, classification, and rise to ecological dominance. Am Mus Novit. 2009; 3650:1-27. doi: 10.1206/651.1.",
  "Hellemans S, et al. Genomic data provide insights into the classification of extant termites. Nat Commun. 2024; 15:6724. doi: 10.1038/s41467-024-51028-y."
 ]
}
</script>

<section class="count-ledger" aria-label="حجم القائمة المرجعية">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">فصيلة</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">أسرة</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">جنساً</span></div>
  <div class="count-item"><span class="count-num">3,021</span><span class="count-label">نوعاً</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">تحت نوع</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/ar/list/">دخول القائمة</a>
    <a href="{{ site.base_url }}/ar/search/">البحث الشامل</a>
  </div>
</section>

{% include morphology-coverage.html %}

## دليل الصفحات

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/list/"><div class="dir-head"><span class="dir-name">القائمة</span><span class="dir-meta">/ar/list/</span></div><p class="dir-desc">فهرس المقارنة الكامل لجميع المجموعات التصنيفية (الفرع التطوري — الفصيلة — الأسرة — الجنس — النوع)، مع خرائط توزيع GBIF مضمّنة في صفحات الفصائل والأجناس ومراجع كل فصيلة/أسرة في موضعها.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/search/"><div class="dir-head"><span class="dir-name">البحث الشامل</span><span class="dir-meta">/ar/search/</span></div><p class="dir-desc">البحث في كامل الموقع: القائمة المرجعية و3089 صفحة نوع والإحصاءات والبيانات (بدعم الصينية التقليدية ونظام Pinyin).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/papers/"><div class="dir-head"><span class="dir-name">البحث في الأدبيات</span><span class="dir-meta">/ar/papers/</span></div><p class="dir-desc">البحث في أدبيات OpenAlex وCrossref بالاسم العلمي أو الصيني أو الكلمات المفتاحية، مع دمج المرادفات تلقائياً ودعم تصدير GB/T 7714 / BibTeX / RIS.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/basics/"><div class="dir-head"><span class="dir-name">الأساسيات</span><span class="dir-meta">/ar/basics/</span></div><p class="dir-desc">قسم علم الشكل (مصطلحات ونقاط تمييز محفظة الرأس واليافوخ والفكوك العلوية والأجنحة والرسغ وصفائح البطن والقرون الشرجية والأعضاء الداخلية، مع بيان التسمية والمرادفات)، وفق مصطلحات الموقع الموحّدة.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/stats/"><div class="dir-head"><span class="dir-name">الإحصاءات</span><span class="dir-meta">/ar/stats/</span></div><p class="dir-desc">جداول إحصاء أعداد الأنواع في كل مرتبة تصنيفية (الفصيلة / الأسرة / الجنس / النوع).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/data/"><div class="dir-head"><span class="dir-name">البيانات</span><span class="dir-meta">/ar/data/</span></div><p class="dir-desc">بيانات مهيكلة قابلة للقراءة آلياً (JSON، مقسّمة حسب المجموعة مع إتاحة كل ملف على حدة) ومجموعة بيانات مؤرشفة مزوّدة بـ DOI.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/ar/api/</span></div><p class="dir-desc">واجهة JSON ثابتة للقراءة فقط (البحث عن الأسماء وفهرس التصنيف و3089 سجل نوع، تدعم الطلبات عبر النطاقات دون مفتاح).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/download/"><div class="dir-head"><span class="dir-name">التنزيل</span><span class="dir-meta">/ar/download/</span></div><p class="dir-desc">تنزيل مباشر لملف CSV للقائمة وحزم الأرشيف ZIP وأرشيف Darwin Core Archive وجداول المقارنة مع القواعد المرجعية الخارجية.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/list/name-issues/"><div class="dir-head"><span class="dir-name">اختلافات التسمية</span><span class="dir-meta">/ar/list/name-issues/</span></div><p class="dir-desc">البنود التي تحتاج إلى مراجعة بشرية في المقارنة مع GBIF / Catalogue of Life / Blattodea Species File، مع التصفية حسب الفئة والمصدر والكلمات المفتاحية.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/changelog/"><div class="dir-head"><span class="dir-name">سجل الإصدارات</span><span class="dir-meta">/ar/changelog/</span></div><p class="dir-desc">قائمة تغييرات كل إصدار (بتاريخ نشره)، مع حزمة الأرشيف والاشتراك عبر Atom.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ar/guestbook/"><div class="dir-head"><span class="dir-name">سجل الزوار</span><span class="dir-meta">/ar/guestbook/</span></div><p class="dir-desc">سجل الزوار (يتطلّب تسجيل الدخول بحساب GitHub).</p></a></li>
</ul>

<section class="colophon-grid" aria-label="نبذة وتواصل">
  <div class="colophon-col">
    <h2>نبذة واستشهاد</h2>
    <p>المصدر: إعداد فردي ونشر مجاني بواسطة <strong>班奈特格林 (bilibili)</strong> (مكافئ لرخصة CC BY 4.0، يُسمح بالاستخدام والرجوع إليه مع ذكر المؤلف؛ أمّا حقوق الصور التوضيحية فتعود للمصوّرين). الإصدار الحالي: <strong>الإصدار الرسمي {{ site.dataset.version }}</strong>؛ يشير <code>*</code> إلى النوع النموذجي، و(N) إلى رقم المرجع في نهاية القائمة.</p>
    <p>المراجع الرئيسية: «علم النمل الأبيض» (Termitology) و«قائمة الأسماء الصينية للنمل الأبيض في العالم» و«مجموعة حيوانات الصين» (Fauna Sinica) و<a href="https://www.termitologia.net/">termitologia.net</a> و<a href="http://organismnames.com/query.htm">organismnames.com</a> و<a href="https://www.gbif.org/">GBIF</a>؛ وترد المراجع الأخرى في نهاية القائمة.</p>
    <blockquote>{% if site.dataset.doi %}班奈特格林. (2026). قائمة مقارنة الأسماء العلمية اللاتينية والصينية الرسمية لتحت رتبة متساوية الأجنحة الحية (النمل الأبيض) (إصدار {{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}班奈特格林. (2026). قائمة مقارنة الأسماء العلمية اللاتينية والصينية الرسمية لتحت رتبة متساوية الأجنحة الحية (النمل الأبيض) (الإصدار الرسمي {{ site.dataset.version }}). https://termite-extant-isoptera.org/ar/{% endif %}</blockquote>
    {% if site.dataset.doi %}<p class="doi-line"><strong>DOI مجموعة البيانات</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a> (DOI الإصدار){% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a> (مُعرّف المفهوم DOI، يشير دائماً إلى أحدث إصدار){% endif %} · <a href="{{ site.base_url }}/ar/data/">شرح البيانات والحقول</a> · <a href="{{ site.dataset.checklistbank_url }}">صفحة مجموعة البيانات في ChecklistBank</a> (<a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>)</p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>التواصل وإضافة المراجع</h2>
    <p>نرحّب بإضافة المجموعات التصنيفية المنشورة حديثاً أو الناقصة، وتعديلات الأسماء العلمية والمرادفات، والمواطن النموذجية، وسجلات التوزيع، والترجمات الصينية القديمة ومصادرها. يُرجى إرفاق المؤلف والسنة واسم المجلة أو الكتاب وDOI أو أرقام الصفحات إن توفّرت، وستُدرج التصويبات المعتمدة في القائمة وسجل الإصدارات.</p>
    <p><strong>مجموعة QQ</strong>: <code>952218784</code> (ابحث برقم المجموعة في QQ للانضمام)</p>
    <p><strong>البريد الإلكتروني</strong>: <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a></p>
    <p>يمكنك أيضاً ترك رسالة مباشرةً في <a href="{{ site.base_url }}/ar/guestbook/">سجل الزوار</a>، أو الاشتراك في <a href="{{ site.base_url }}/changelog.atom">خلاصة Atom لسجل الإصدارات</a>.</p>
    <p><strong>ملاحظة حول الترجمة متعددة اللغات</strong>: تتضمّن جميع النسخ اللغوية في الموقع محتوى مترجماً آلياً؛ ولا يملك المؤلف قدرة التحقّق البشري إلا للغتين الصينية والإنجليزية. وفي حال وجود أخطاء في الترجمة أو المصطلحات، يُرجى التنبيه عبر البريد الإلكتروني أعلاه أو <a href="{{ site.base_url }}/ar/guestbook/">سجل الزوار</a>.</p>
  </div>
</section>


<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "WebSite",
 "@id": "{{ site.base_url }}/#website",
 "url": "{{ site.base_url }}/",
 "name": {{ site.title_zh | jsonify }},
 "alternateName": {{ site.title_en | jsonify }},
 "inLanguage": ["zh-CN", "en", "es", "vi", "fr", "pt", "de", "ja", "ar", "hi"],
 "publisher": { "@type": "Person", "name": "班奈特格林" },
 "potentialAction": {
  "@type": "SearchAction",
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/ar/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
