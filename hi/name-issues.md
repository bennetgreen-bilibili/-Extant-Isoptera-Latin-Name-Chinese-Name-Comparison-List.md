---
layout: default
title: नाम विसंगतियाँ और समीक्षा कतार
description: "GBIF Backbone, Catalogue of Life और Blattodea Species File के साथ नाम-स्तरीय तुलना: पर्यायवाची, संदिग्ध मिलान, कवरेज अंतराल और CSV निर्यात।"
lang: hi
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.11.21
keywords: [दीमक, Isoptera, चेकलिस्ट, नाम विसंगतियाँ, वर्गीकरण समीक्षा, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /hi/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="ब्रेडक्रंब नेविगेशन"><a href="{{ site.base_url }}/hi/">मुख्य पृष्ठ</a> › <a href="{{ site.base_url }}/hi/list/">सूची</a> › नाम विसंगतियाँ</nav>
<h1 class="ni-title">नाम विसंगतियाँ और समीक्षा कतार<span class="ni-title-alt" lang="zh-CN">命名差异与待核对</span></h1>
<p class="ni-lead">यह पृष्ठ इस चेकलिस्ट और तीन बाहरी प्रामाणिक डेटाबेसों — GBIF Backbone, Catalogue of Life (ChecklistBank) और Blattodea Species File (BSF) — के बीच कैश्ड नाम-मिलान परिणामों को एक फ़िल्टर करने योग्य सूची में बदलता है। केवल वे प्रविष्टियाँ दिखाई गई हैं जिन पर मानवीय समीक्षा आवश्यक है: कुल {{ C.species_total }} चेकलिस्ट अभिलेखों में से <b>{{ C.species_with_issue }}</b> प्रजातियों/उपप्रजातियों को कवर करने वाली <b>{{ C.total }}</b> पंक्तियाँ। प्रत्येक <em>नाम विवाद</em> को <strong>संबंध</strong> और <strong>दिशा</strong> के साथ एक युग्म में भी हल किया गया है (<a href="#synonyms">संबंध और दिशा सहित युग्म</a>): {{ C.pairs_relation_synonym }} पर्यायवाची युग्म बनाम {{ C.pairs_relation_combination }} संयोजन अंतर; स्वीकार करने वाला नाम {{ C.pairs_direction_external }} युग्मों में बाहरी नाम है, {{ C.pairs_direction_site }} युग्मों में हमारा नाम है, और {{ C.pairs_direction_disputed }} युग्मों में अनिर्णीत है। {{ C.pairs_recorded }} युग्म पहले ही स्वीकृत नाम के प्रजाति पृष्ठ के <a href="#synonyms">कनिष्ठ-पर्यायवाची अनुभाग</a> में दर्ज किए जा चुके हैं। <strong>यहाँ कुछ भी चेकलिस्ट डेटा को नहीं बदलता</strong>; मिलान नियम <a href="{{ site.base_url }}/hi/data/">डेटा पृष्ठ</a> पर प्रलेखित हैं।</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">नाम विवाद</span>बाहरी डेटाबेस हमारे नाम को पर्यायवाची मानता है और अपना स्वीकृत नाम देता है — तय करें कि नाम बदलें, टिप्पणी जोड़ें या हमारा नाम रखें।</span><span><span class="ni-badge is-match">अनिश्चित मिलान</span>धुंधला मिलान, या कई संभावित OTU एक ही नाम साझा करते हैं, इसलिए स्क्रिप्ट स्वतः निर्णय नहीं ले सकती।</span><span><span class="ni-badge is-gap">कवरेज अंतराल</span>केवल उच्चतर वर्गक (taxon) मिला, नाम अनुपस्थित है, या BSF में नहीं मिला — यह क्रॉस-लिंक को प्रभावित करता है।</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> समीक्षा हेतु पंक्तियाँ</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> नाम विवाद → {{ C.conflict_pairs }} युग्म</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> संयोजन अंतर</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> अनिर्णीत दिशा वाले युग्म</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> दर्ज युग्म</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> अनिश्चित मिलान</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> कवरेज अंतराल</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> शामिल वर्गक</span><span class="ni-stat">मैनुअल सत्यापित: <b>{{ C.manually_reviewed }}</b> (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="{t} में से पंक्तियाँ {a}–{b}" data-text-page="पृष्ठ {p} / {pages}" data-text-empty="कोई मेल खाती पंक्ति नहीं — फ़िल्टर हटाकर देखें।">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="समस्या प्रकार के अनुसार फ़िल्टर करें">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">सभी {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">नाम विवाद {{ C.by_group.conflict }} ({{ C.conflict_pairs }} युग्म)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">अनिश्चित {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">अंतराल {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">स्रोत <select id="ni-source"><option value="all">सभी</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">खोजें <input type="search" id="ni-q" placeholder="वैज्ञानिक नाम / चीनी नाम / बाहरी नाम / कुल" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">फ़िल्टर हटाएँ</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">{{ C.total }} में से पंक्तियाँ 1–50</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">नाम</th><th scope="col">कुल</th><th scope="col">स्रोत</th><th scope="col">प्रकार</th><th scope="col">बाहरी अभिलेख</th><th scope="col">मिलान</th><th scope="col">टिप्पणियाँ</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/hi/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_latin }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">संयोजन</span>{%- else -%}<span class="ni-badge is-conflict">पर्यायवाची</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">हमारा नाम स्वीकारक है</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">दिशा अनिर्णीत</span>{%- elsif it.disputed -%} <span class="ni-badge">डेटाबेस असहमत</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">दर्ज</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}केवल उच्चतर श्रेणी{%- elsif it.kind == 'missing' -%}नहीं मिला{%- elsif it.kind == 'fuzzy' -%}धुंधला मिलान{%- else -%}संदिग्ध{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">स्वीकृत नाम{%- if it.accepted_slug %} <a href="{{ site.base_url }}/hi/species/{{ it.accepted_slug }}/" title="इस चेकलिस्ट में भी सूचीबद्ध"><i>{{ it.accepted }}</i></a><span class="ni-insite">यहाँ भी सूचीबद्ध</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">सत्यापित</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">स्वतः-मिलान</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}<span lang="zh-CN">{{ it.note }}</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>कोई मेल खाती पंक्ति नहीं — फ़िल्टर हटाकर देखें।</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ पिछला</button><span id="ni-pageinfo" aria-current="true">पृष्ठ 1 / {{ ni_pages }}</span><button type="button" id="ni-next">अगला ›</button></div>
</div>
<noscript><p class="ni-noscript">JavaScript के बिना यह पृष्ठ बिना फ़िल्टर या पेजिनेशन के सभी {{ C.total }} पंक्तियाँ एक साथ दिखाता है।</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">प्रत्येक विसंगति एक युग्म के रूप में: संबंध और दिशा <span class="ni-syn-title-alt" lang="zh-CN">名称差异逐对归并：关系与方向</span></h2>
<p class="ni-syn-lead">{{ C.by_group.conflict }} नाम-विवाद पंक्तियाँ <b>{{ C.conflict_pairs }}</b> “हमारा नाम ↔ बाहरी डेटाबेस द्वारा दावा किया गया स्वीकृत नाम” युग्म बनती हैं (अनेक डेटाबेसों द्वारा रिपोर्ट किया गया समान युग्म एक बार गिना जाता है)। प्रति युग्म दो बातें तय होती हैं: <strong>संबंध</strong> — भिन्न जाति-विशेषण (epithet) एक <em>पर्यायवाची</em> है (<b>{{ C.pairs_relation_synonym }}</b> युग्म), जबकि भिन्न वंश के अंतर्गत वही प्रजाति <em>संयोजन अंतर</em> है (<b>{{ C.pairs_relation_combination }}</b> युग्म) — और <strong>दिशा</strong> — स्वीकार करने वाला नाम <b>{{ C.pairs_direction_external }}</b> युग्मों में बाहरी नाम, <b>{{ C.pairs_direction_site }}</b> युग्मों में हमारा नाम और <b>{{ C.pairs_direction_disputed }}</b> युग्मों में अनिर्णीत है। “डेटाबेस निर्णय” स्तंभ हमारे नाम पर प्रत्येक डेटाबेस का प्रजाति-स्तरीय निर्णय दिखाता है (केवल उच्चतर-श्रेणी, धुंधले और न मिले परिणाम मतदान नहीं करते)।</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">हमारा नाम</th><th scope="col">बाहरी रूप से दावा किया गया स्वीकृत नाम</th><th scope="col">संबंध</th><th scope="col">दिशा (स्वीकारक नाम)</th><th scope="col">डेटाबेस निर्णय</th><th scope="col">दर्ज</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/hi/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="बाहरी डेटाबेस में यह अभिलेख">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/hi/species/{{ p.receiving.slug }}/">यहाँ भी सूचीबद्ध</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">संयोजन</span>{%- else -%}<span class="ni-badge is-conflict">पर्यायवाची</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">डेटाबेस असहमत</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}बाहरी नाम स्वीकारक है{%- elsif p.direction == 'site' -%}हमारा नाम स्वीकारक है{%- else -%}अनिर्णीत{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF पर्यायवाची</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF स्वीकृत</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL पर्यायवाची</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL स्वीकृत</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF पर्यायवाची</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF मान्य</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">दर्ज</span>{%- elsif p.recordable -%}<span class="ni-badge">दर्ज योग्य</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">नियम: केवल <strong>प्रजाति-स्तरीय</strong> निर्णय मतदान करते हैं (केवल वंश/कुल मिलान, धुंधले मिलान और “नहीं मिला” शामिल नहीं)। <strong>पर्यायवाची</strong> का अर्थ है भिन्न जाति-विशेषण — वास्तव में भिन्न नाम; <strong>संयोजन अंतर</strong> का अर्थ है किसी अन्य वंश के अंतर्गत वही प्रजाति, जो पर्यायवाची नहीं है। बाद वाले मामले में GBIF प्रायः यहाँ प्रयुक्त वंश को किसी पुराने वंश में विलीन कर देता है और हमारे नाम को उसका “स्वीकृत नाम” बताता है, जिससे दिशा आसानी से उलट जाती है — अतः दिशा डेटाबेस मतों से तय होती है। केवल वे युग्म जो “सच्चा पर्यायवाची + बाहरी स्वीकारक नाम + कम से कम दो वर्गीकरण डेटाबेसों की सहमति” हों, दर्ज योग्य हैं (विपरीत GBIF निर्णय “डेटाबेस असहमत” के रूप में दिखता है और वीटो नहीं करता): <b>{{ C.pairs_recorded }}</b> युग्म स्वीकृत नाम के प्रजाति पृष्ठ पर कनिष्ठ-पर्यायवाची अनुभाग में “बाहरी प्राधिकरणों से दर्ज पर्यायवाची” के अंतर्गत लिखे गए हैं (front-matter फ़ील्ड <code>authority_synonym_*</code>, खोज योग्य भी)। शेष सब कुछ — संयोजन अंतर और अनिर्णीत दिशाओं सहित — समीक्षा टिप्पणी के रूप में रहता है; यहाँ कोई नाम हटाया नहीं जाता, और औपचारिक विलय मूल साहित्य व यहाँ प्रयुक्त वर्गीकरण के अनुसार ही होता है।</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>पूरी सूची CSV के रूप में डाउनलोड करें ({{ C.total }} पंक्तियाँ)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>प्रति-युग्म संबंध/दिशा तालिका ({{ C.conflict_pairs }} पंक्तियाँ)</a> · मशीन-पठनीय प्रति: <code>{{ site.base_url }}/data/name-issues.json</code></p>
<p class="ni-note-foot">कैश तिथियाँ: GBIF / Catalogue of Life {{ D.meta.cache_dates.authority | slice: 0, 10 }}; Blattodea Species File {{ D.meta.cache_dates.bsf | slice: 0, 10 }}। स्वतः-मिलान चिह्नित पंक्तियों की मानवीय जाँच नहीं हुई है ({{ C.species_total }} में से {{ C.bsf_verified }} सत्यापित)। यह पृष्ठ, संबंध/दिशा तालिका और रिकॉर्डिंग स्थिति सहित, रिपॉजिटरी कैश से <code>.github/workflows/build_name_issues.py</code> द्वारा निर्मित है और चेकलिस्ट अद्यतन होने पर पुनः बनता है; दिखाए गए बाहरी अभिलेख उन डेटाबेसों की वर्तमान रिपोर्ट के अनुसार हैं।</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
