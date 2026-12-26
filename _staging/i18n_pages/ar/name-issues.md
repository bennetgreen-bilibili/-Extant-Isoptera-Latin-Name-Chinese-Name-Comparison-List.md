---
layout: default
title: "اختلافات التسمية: مقارنة الأسماء مع GBIF وCoL وBSF"
description: "مقارنة القائمة المرجعية على مستوى الأسماء مع GBIF Backbone وCatalogue of Life وBlattodea Species File: تعرض المرادفات الخارجية وحالات المطابقة غير المؤكّدة (تشابه الأسماء والنقل بين الأجناس) وفجوات التغطية، مع إمكانية التصفية حسب الفئة والمصدر والكلمات المفتاحية والتصدير إلى CSV. | قائمة النمل الأبيض: 13 فصيلة و326 جنساً و3021 نوعاً و68 تحت نوع من متساوية الأجنحة الحية."
lang: ar
author: 班奈特格林
date: 2026-10-29
version: 2026.11.21
keywords: [النمل الأبيض, متساوية الأجنحة, قائمة, اختلافات التسمية, مراجعة تصنيفية, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /ar/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="مسار التنقّل"><a href="{{ site.base_url }}/ar/">الرئيسية</a> › <a href="{{ site.base_url }}/ar/list/">القائمة</a> › اختلافات التسمية والعناصر قيد التحقّق</nav>
<h1 class="ni-title">اختلافات التسمية والعناصر قيد التحقّق<span class="ni-title-alt" lang="en">Name discrepancies and review queue</span></h1>
<p class="ni-lead">تنظّم هذه الصفحة نتائج المقارنة المتوفّرة في المستودع بين «اسم الموقع مقابل القواعد المرجعية الخارجية» في قائمة قابلة للتصفية: GBIF Backbone وCatalogue of Life (ChecklistBank) وBlattodea Species File (BSF). ولا تعرض إلا البنود التي تتطلّب مراجعة بشرية — بإجمالي <b>{{ C.total }}</b> بنداً تمسّ <b>{{ C.species_with_issue }}</b> نوعاً/تحت نوع (إجمالي القائمة {{ C.species_total }} سجلاً). وقد حُدّد لكل زوج في «اختلافات التسمية» <b>العلاقة</b> و<b>اتجاه الاسم المستقبل</b> (مرادفات {{ C.pairs_relation_synonym }} زوجاً · فروق تركيب اسمي {{ C.pairs_relation_combination }} زوجاً؛ الاسم المستقبل في جهة القاعدة الخارجية {{ C.pairs_direction_external }} زوجاً · في جهة الموقع {{ C.pairs_direction_site }} زوجاً · قيد الحسم {{ C.pairs_direction_disputed }} زوجاً)، انظر أسفل الصفحة <a href="#synonyms">دمج اختلافات التسمية زوجاً بزوج</a>؛ وقد أُدرج {{ C.pairs_recorded }} زوجاً منها في قسم «المرادفات الدنيا» ضمن صفحات الأنواع المقبولة. <strong>تكتفي هذه الصفحة بالإشارة إلى الاختلافات ولا تعدّل أي بيانات تصنيفية داخل الموقع</strong>؛ راجع قواعد المطابقة ومنهجية الحكم في <a href="{{ site.base_url }}/ar/data/">صفحة البيانات</a>، وخطوات المراجعة البشرية في <code>_tools/外部权威库与一致性核对.md</code>.</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">اختلاف اسمي</span>تعدّ القاعدة الخارجية اسم الموقع مرادفاً وتقدّم الاسم الذي تعتمده — ويحتاج الأمر إلى قرار بشأن التعديل أو إضافة ملاحظة أو الإبقاء عليه.</span><span><span class="ni-badge is-match">مطابقة غير مؤكّدة</span>مطابقة تقريبية أو وجود عدة مرشّحات OTU في BSF للاسم العلمي نفسه بحيث لا يستطيع السكربت الحسم تلقائياً وتلزم مراجعة بشرية.</span><span><span class="ni-badge is-gap">فجوة تغطية</span>تطابق مع مرتبة تصنيفية أعلى فقط، أو عدم إدراج الاسم في القاعدة الخارجية أو عدم العثور عليه في BSF — مما يؤثّر في الروابط الخارجية والإحالات المتبادلة.</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> بنداً قيد المراجعة</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> اختلافاً اسمياً ← {{ C.conflict_pairs }} زوجاً</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> زوجاً بفروق تركيبية</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> زوجاً باتجاه غير محسوم</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> زوجاً مستدركاً</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> مطابقة غير مؤكّدة</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> فجوة تغطية</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> نوعاً مشمولاً</span><span class="ni-stat">مُراجَع بشرياً <b>{{ C.manually_reviewed }}</b> بنداً (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="البنود {a}–{b} / إجمالي {t}" data-text-page="صفحة {p} / {pages}" data-text-empty="لا توجد بنود مطابقة؛ جرّب مسح المرشّحات.">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="تصفية حسب الفئة">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">الكل {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">اختلاف اسمي {{ C.by_group.conflict }} ({{ C.conflict_pairs }} زوجاً)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">مطابقة غير مؤكّدة {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">فجوة تغطية {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">المصدر <select id="ni-source"><option value="all">الكل</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">بحث <input type="search" id="ni-q" placeholder="اسم لاتيني / اسم صيني / اسم خارجي / فصيلة" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">مسح المرشّحات</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">البنود 1–50 / إجمالي {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">الاسم</th><th scope="col">الفصيلة</th><th scope="col">المصدر</th><th scope="col">الفئة</th><th scope="col">السجل الخارجي</th><th scope="col">المطابقة</th><th scope="col">ملاحظات</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/ar/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_zh }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">فرق تركيبي</span>{%- else -%}<span class="ni-badge is-conflict">مرادف</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">اسم الموقع هو المستقبل</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">اتجاه قيد الحسم</span>{%- elsif it.disputed -%} <span class="ni-badge">تباين في الاتجاه</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">مستدرك</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}مرتبة أعلى فقط{%- elsif it.kind == 'missing' -%}غير مُدرج{%- elsif it.kind == 'fuzzy' -%}مطابقة تقريبية{%- else -%}مطابقة غير مؤكّدة{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">الاسم المقبول {%- if it.accepted_slug %} <a href="{{ site.base_url }}/ar/species/{{ it.accepted_slug }}/" title="هذا الاسم مُدرج أيضاً في القائمة"><i>{{ it.accepted }}</i></a><span class="ni-insite">مُدرج أيضاً بالموقع</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">مُراجَع بشرياً</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">مطابقة تلقائية</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}{{ it.note }}{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>لا توجد بنود مطابقة؛ جرّب مسح المرشّحات.</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ السابق</button><span id="ni-pageinfo" aria-current="true">صفحة 1 / {{ ni_pages }}</span><button type="button" id="ni-next">التالي ›</button></div>
</div>
<noscript><p class="ni-noscript">عند تعطيل JavaScript تعرض هذه الصفحة جميع البنود ({{ C.total }}) دفعةً واحدة دون تصفية أو تقسيم صفحات.</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">دمج اختلافات التسمية زوجاً بزوج: العلاقة والاتجاه <span class="ni-syn-title-alt" lang="en">Each discrepancy as one pair, with relation and direction</span></h2>
<p class="ni-syn-lead">ينظّم الجدول أدناه {{ C.by_group.conflict }} بنداً من «اختلافات التسمية» في <b>{{ C.conflict_pairs }}</b> زوجاً من «اسم الموقع ↔ الاسم المقبول في القاعدة الخارجية» (يُحسب الزوج المكرّر في أكثر من قاعدة مرةً واحدة فقط)، ويحكم في أمرين: <strong>العلاقة</strong> — اختلاف الصفة النوعية يُسجَّل كـ «مرادف» <b>{{ C.pairs_relation_synonym }}</b> زوجاً، ونقل النوع نفسه إلى جنس آخر يُسجَّل كـ «فرق تركيبي» <b>{{ C.pairs_relation_combination }}</b> زوجاً؛ و<strong>الاتجاه</strong> — الاسم المستقبل في جهة القاعدة الخارجية <b>{{ C.pairs_direction_external }}</b> زوجاً، وفي جهة الموقع <b>{{ C.pairs_direction_site }}</b> زوجاً، وغير محسوم <b>{{ C.pairs_direction_disputed }}</b> زوجاً. ويعرض عمود «قرار كل قاعدة» الحكم على مستوى النوع من كل قاعدة خارجية (لا تُحتسب المراتب العليا أو المطابقات التقريبية أو غير المدرجة).</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">اسم الموقع</th><th scope="col">الاسم المقبول في القاعدة الخارجية</th><th scope="col">العلاقة</th><th scope="col">الاتجاه (الاسم المستقبل)</th><th scope="col">قرار كل قاعدة</th><th scope="col">الاستدراك</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/ar/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="السجل المقابل في القاعدة الخارجية">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/ar/species/{{ p.receiving.slug }}/">مُدرج أيضاً بالموقع</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">فرق تركيبي</span>{%- else -%}<span class="ni-badge is-conflict">مرادف</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">تباين في الاتجاه</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}الاسم الخارجي هو المستقبل{%- elsif p.direction == 'site' -%}اسم الموقع هو المستقبل{%- else -%}اتجاه قيد الحسم{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF مرادف</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF مقبول</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL مرادف</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL مقبول</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF مرادف</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF صالح</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">مستدرك</span>{%- elsif p.recordable -%}<span class="ni-badge">قابل للاستدراك</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">قواعد الحسم: يُحتسب تصويت أي قاعدة خارجية وفق حكمها على <strong>مستوى النوع</strong> فقط (لا تُحتسب المطابقة مع الجنس/الفصيلة أو المطابقة التقريبية أو عدم الإدراج). يُقصد بـ <strong>المرادف</strong> اختلاف الصفة النوعية بما يؤكّد أنهما اسمان مختلفان؛ أمّا <strong>الفرق التركيبي</strong> فهو النوع نفسه منقولاً إلى جنس آخر ولا يُعدّ مرادفاً — وفي هذه الحالات كثيراً ما تدمج GBIF الجنس الحالي في الجنس القديم فتكتب اسم الموقع كاسم «مقبول» فيسهل انعكاس الاتجاه، ولذلك يُحسم الاسم المستقبل بأصوات القواعد. ولا يُسمح بالاستدراك إلا للأزواج التي تجمع «مرادفاً حقيقياً + الاسم الخارجي هو المستقبل + إجماع قاعدتين تصنيفيتين على الأقل» (وإذا استمرّت GBIF على وسمه كمقبول يُشار فقط إلى «تباين في الاتجاه» دون رفضه): حالياً أُدرج <b>{{ C.pairs_recorded }}</b> زوجاً في قسم <strong>«مرادفات مستدركة وفق القواعد المرجعية الخارجية»</strong> ضمن «المرادفات الدنيا» في صفحات الأنواع المقبولة (الحقول <code>authority_synonym_*</code> في front matter، ويمكن العثور عليها أيضاً بالبحث عن المرادف). وتبقى بقية الحالات (بما فيها الفروق التركيبية والاتجاهات غير المحسومة) لمجرّد التنبيه والمراجعة؛ ولا تحذف هذه القائمة أي اسم، ويبقى الاعتماد النهائي رهناً بالأدبيات الأصلية والنظام التصنيفي للموقع.</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>تنزيل القائمة الكاملة CSV ({{ C.total }} بنداً)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>دمج اختلافات التسمية زوجاً بزوج CSV ({{ C.conflict_pairs }} صفاً)</a> · الوصول البرمجي: <code>{{ site.base_url }}/ar/data/name-issues.json</code></p>
<p class="ni-note-foot">تواريخ الذاكرة المؤقتة لمصادر البيانات: GBIF / Catalogue of Life بتاريخ {{ D.meta.cache_dates.authority | slice: 0, 10 }}، وBlattodea Species File بتاريخ {{ D.meta.cache_dates.bsf | slice: 0, 10 }}. تمّت المراجعة البشرية لـ BSF لـ {{ C.bsf_verified }} / {{ C.species_total }} بنداً، والبنود الموسومة بـ «مطابقة تلقائية» للاستئناس فقط؛ وتُنشأ هذه الصفحة بواسطة <code>.github/workflows/build_name_issues.py</code> من ذاكرة المستودع المؤقتة (شاملةً حسم العلاقة/الاتجاه وحالة الاستدراك) وتُعاد بناؤها تلقائياً مع كل تحديث للقائمة. ويُعتدّ بما يعرضه الموقع الرسمي لكل قاعدة مرجعية حالياً.</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
