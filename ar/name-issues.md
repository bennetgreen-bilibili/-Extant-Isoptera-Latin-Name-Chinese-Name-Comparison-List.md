---
layout: default
title: تباينات التسمية وقائمة المراجعة
description: "مقارنة على مستوى الأسماء مع GBIF Backbone وCatalogue of Life وBlattodea Species File: المرادفات والمطابقات الملتبسة وفجوات التغطية مع تصدير CSV."
lang: ar
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.11.21
keywords: [النمل الأبيض, Isoptera, القائمة المرجعية, تباينات التسمية, مراجعة تصنيفية, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /ar/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="مسار التنقل"><a href="{{ site.base_url }}/ar/">الرئيسية</a> › <a href="{{ site.base_url }}/ar/list/">القائمة</a> › تباينات التسمية</nav>
<h1 class="ni-title">تباينات التسمية وقائمة المراجعة<span class="ni-title-alt" lang="zh-CN">命名差异与待核对</span></h1>
<p class="ni-lead">تحوّل هذه الصفحة نتائج مطابقة الأسماء المخزنة مؤقتاً بين هذه القائمة المرجعية وثلاث قواعد بيانات خارجية — GBIF Backbone وCatalogue of Life (ChecklistBank) وBlattodea Species File (BSF) — إلى قائمة قابلة للتصفية. لا تُعرض إلا الإدخالات التي تحتاج مراجعة بشرية: <b>{{ C.total }}</b> صفاً تشمل <b>{{ C.species_with_issue }}</b> نوعاً/تحت نوع من أصل {{ C.species_total }} سجلاً في القائمة. كما يُلخَّص كل <em>تعارض اسمي</em> في زوج واحد يحدد <strong>العلاقة</strong> و<strong>الاتجاه</strong> (<a href="#synonyms">الأزواج مع العلاقة والاتجاه</a>): {{ C.pairs_relation_synonym }} زوج مرادفات مقابل {{ C.pairs_relation_combination }} فروق تركيب؛ والاسم المستقبِل هو الاسم الخارجي في {{ C.pairs_direction_external }} زوجاً، واسم موقعنا في {{ C.pairs_direction_site }} زوجاً، وغير محسوم في {{ C.pairs_direction_disputed }} زوجاً. وقد سُجِّل {{ C.pairs_recorded }} زوج/أزواج بالفعل في <a href="#synonyms">قسم المرادفات الأحدث</a> بصفحة النوع للاسم المقبول. <strong>لا يغيّر أي شيء هنا بيانات القائمة المرجعية</strong>؛ وقواعد المطابقة موثّقة في <a href="{{ site.base_url }}/ar/data/">صفحة البيانات</a>.</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">تعارض اسمي</span>تعامل قاعدة البيانات الخارجية اسمنا بوصفه مرادفاً وتقدّم اسماً مقبولاً آخر — يلزم القرار بإعادة التسمية أو التعليق أو الإبقاء على اسمنا.</span><span><span class="ni-badge is-match">مطابقة غير مؤكدة</span>مطابقة ضبابية أو اشتراك عدة وحدات تصنيفية مرشحة في الاسم نفسه، فلا يستطيع النص البرمجي الحسم تلقائياً.</span><span><span class="ni-badge is-gap">فجوة تغطية</span>طابقت رتبة أعلى فقط أو غاب الاسم أو لم يُعثر عليه في BSF — ويؤثر ذلك على الروابط المتقاطعة.</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> صفاً للمراجعة</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> تعارضات اسمية → {{ C.conflict_pairs }} أزواج</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> فروق تركيب</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> أزواج غير محسومة الاتجاه</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> أزواج مسجّلة</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> مطابقات غير مؤكدة</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> فجوات تغطية</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> وحدات تصنيفية معنية</span><span class="ni-stat">تم التحقق يدوياً: <b>{{ C.manually_reviewed }}</b> (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="الصفوف {a}–{b} من {t}" data-text-page="صفحة {p} / {pages}" data-text-empty="لا توجد صفوف مطابقة — جرّب مسح المرشحات.">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="تصفية حسب نوع المشكلة">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">الكل {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">تعارضات اسمية {{ C.by_group.conflict }} ({{ C.conflict_pairs }} أزواج)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">غير مؤكدة {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">فجوات {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">المصدر <select id="ni-source"><option value="all">الكل</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">بحث <input type="search" id="ni-q" placeholder="الاسم العلمي / الاسم الصيني / الاسم الخارجي / الفصيلة" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">مسح المرشحات</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">الصفوف 1–50 من {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">الاسم</th><th scope="col">الفصيلة</th><th scope="col">المصدر</th><th scope="col">النوع</th><th scope="col">السجل الخارجي</th><th scope="col">المطابقة</th><th scope="col">ملاحظات</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/ar/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_latin }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">تركيب</span>{%- else -%}<span class="ni-badge is-conflict">مرادف</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">اسمنا هو المستقبِل</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">اتجاه غير محسوم</span>{%- elsif it.disputed -%} <span class="ni-badge">تباين بين القواعد</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">مسجّل</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}رتبة أعلى فقط{%- elsif it.kind == 'missing' -%}غير موجود{%- elsif it.kind == 'fuzzy' -%}مطابقة ضبابية{%- else -%}ملتبس{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">الاسم المقبول{%- if it.accepted_slug %} <a href="{{ site.base_url }}/ar/species/{{ it.accepted_slug }}/" title="مدرج أيضاً في هذه القائمة"><i>{{ it.accepted }}</i></a><span class="ni-insite">مدرج هنا أيضاً</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">تم التحقق</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">مطابقة تلقائية</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}<span lang="zh-CN">{{ it.note }}</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>لا توجد صفوف مطابقة — جرّب مسح المرشحات.</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ السابق</button><span id="ni-pageinfo" aria-current="true">صفحة 1 / {{ ni_pages }}</span><button type="button" id="ni-next">التالي ›</button></div>
</div>
<noscript><p class="ni-noscript">من دون JavaScript تعرض هذه الصفحة جميع الصفوف البالغ عددها {{ C.total }} دفعة واحدة دون تصفية أو ترقيم.</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">كل تباين في زوج واحد: العلاقة والاتجاه <span class="ni-syn-title-alt" lang="zh-CN">名称差异逐对归并：关系与方向</span></h2>
<p class="ni-syn-lead">تتحول صفوف التعارض الاسمي البالغة {{ C.by_group.conflict }} إلى <b>{{ C.conflict_pairs }}</b> زوجاً بصيغة «اسمنا ↔ الاسم المقبول الذي تدّعيه القاعدة الخارجية» (يُحسب الزوج المكرر في عدة قواعد مرة واحدة). يُحسم أمران لكل زوج: <strong>العلاقة</strong> — اختلاف النعت النوعي يعني <em>مرادفاً</em> (<b>{{ C.pairs_relation_synonym }}</b> زوجاً)، بينما النوع نفسه تحت جنس آخر يعني <em>فرق تركيب</em> (<b>{{ C.pairs_relation_combination }}</b> زوجاً) — و<strong>الاتجاه</strong> — الاسم المستقبِل هو الاسم الخارجي في <b>{{ C.pairs_direction_external }}</b> زوجاً، واسمنا في <b>{{ C.pairs_direction_site }}</b> زوجاً، وغير محسوم في <b>{{ C.pairs_direction_disputed }}</b> زوجاً. يعرض عمود «أحكام القواعد» حكم كل قاعدة بيانات على مستوى النوع بشأن اسمنا (لا تصوّت نتائج الرتب الأعلى أو الضبابية أو غير الموجودة).</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">اسمنا</th><th scope="col">الاسم المقبول خارجياً</th><th scope="col">العلاقة</th><th scope="col">الاتجاه (الاسم المستقبِل)</th><th scope="col">أحكام القواعد</th><th scope="col">التسجيل</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/ar/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="هذا السجل في قاعدة البيانات الخارجية">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/ar/species/{{ p.receiving.slug }}/">مدرج هنا أيضاً</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">تركيب</span>{%- else -%}<span class="ni-badge is-conflict">مرادف</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">تباين بين القواعد</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}الاسم الخارجي هو المستقبِل{%- elsif p.direction == 'site' -%}اسمنا هو المستقبِل{%- else -%}غير محسوم{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF مرادف</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF مقبول</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL مرادف</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL مقبول</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF مرادف</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF صالح</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">مسجّل</span>{%- elsif p.recordable -%}<span class="ni-badge">قابل للتسجيل</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">القواعد: لا تصوّت إلا الأحكام على <strong>مستوى النوع</strong> (تُستبعد مطابقات الجنس/الفصيلة والضبابية و«غير موجود»). يعني <strong>المرادف</strong> نعتاً نوعياً مختلفاً — أي اسماً مختلفاً فعلاً؛ ويعني <strong>فرق التركيب</strong> النوع نفسه تحت جنس آخر وليس مرادفاً. في الحالة الأخيرة كثيراً ما يدمج GBIF الجنس المستخدم هنا في جنس أقدم ويعرض اسمنا بوصفه «اسمه المقبول»، مما يعكس الاتجاه بسهولة — لذا يُحسم الاتجاه بأصوات القواعد. لا تكون قابلة للتسجيل إلا الأزواج التي تجمع «مرادفاً حقيقياً + اسماً مستقبِلاً خارجياً + توافق قاعدتي بيانات تصنيفيتين على الأقل» (يظهر حكم GBIF المخالف بوسم «تباين بين القواعد» ولا يملك حق النقض): سُجِّل <b>{{ C.pairs_recorded }}</b> زوج/أزواج في صفحة النوع للاسم المقبول تحت «مرادفات مسجلة من مراجع خارجية» في قسم المرادفات الأحدث (حقول front-matter <code>authority_synonym_*</code> القابلة للبحث). أما البقية — بما في ذلك فروق التركيب والاتجاهات غير المحسومة — فتبقى ملاحظة مراجعة؛ لا يُحذف أي اسم هنا، ويظل الدمج الرسمي خاضعاً للأدبيات الأصلية والتصنيف المعتمد في الموقع.</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>تنزيل القائمة الكاملة بصيغة CSV ({{ C.total }} صفاً)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>جدول العلاقة/الاتجاه لكل زوج ({{ C.conflict_pairs }} صفاً)</a> · نسخة مقروءة آلياً: <code>{{ site.base_url }}/data/name-issues.json</code></p>
<p class="ni-note-foot">تواريخ التخزين المؤقت: GBIF / Catalogue of Life {{ D.meta.cache_dates.authority | slice: 0, 10 }}؛ Blattodea Species File {{ D.meta.cache_dates.bsf | slice: 0, 10 }}. الصفوف الموسومة بمطابقة تلقائية لم تُراجع بشرياً (تم التحقق من {{ C.bsf_verified }} من أصل {{ C.species_total }}). تُولَّد هذه الصفحة، بما فيها جدول العلاقة/الاتجاه وحالة التسجيل، من ذاكرة التخزين المؤقت للمستودع عبر <code>.github/workflows/build_name_issues.py</code> ويُعاد بناؤها عند كل تحديث للقائمة المرجعية؛ وتعكس السجلات الخارجية ما تورده تلك القواعد حالياً.</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
