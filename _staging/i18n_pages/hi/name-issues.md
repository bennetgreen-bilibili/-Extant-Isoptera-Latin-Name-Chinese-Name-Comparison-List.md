---
layout: default
title: "नामकरण अंतर: GBIF, CoL और BSF के साथ नाम तुलना"
description: "सूची की GBIF Backbone, Catalogue of Life और Blattodea Species File के साथ नाम-स्तरीय तुलना: बाहरी पर्याय, मिलान संदिग्धताएँ (समानार्थी भ्रम, वंश परिवर्तन) और कवरेज अंतराल को पंक्ति-वार सूचीबद्ध करता है; श्रेणी, स्रोत व कीवर्ड से फ़िल्टर करने और CSV डाउनलोड करने योग्य। ｜ दीमक सूची: जीवित Isoptera 13 कुल, 326 वंश, 3021 प्रजातियाँ, 68 उपप्रजातियाँ।"
lang: hi
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.11.21
keywords: [दीमक, Isoptera, सूची, नामकरण अंतर, वर्गीकरण समीक्षा, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /hi/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="ब्रेडक्रंब"><a href="{{ site.base_url }}/hi/">मुख्य पृष्ठ</a> › <a href="{{ site.base_url }}/hi/list/">सूची</a> › नामकरण अंतर व समीक्षा सूची</nav>
<h1 class="ni-title">नामकरण अंतर व समीक्षा सूची<span class="ni-title-alt" lang="en">Name discrepancies and review queue</span></h1>
<p class="ni-lead">यह पृष्ठ रिपॉजिटरी में उपलब्ध 'इस साइट का नाम बनाम बाहरी प्रामाणिक डेटाबेस' तुलना परिणामों को एक फ़िल्टर करने योग्य सूची में व्यवस्थित करता है: GBIF Backbone, Catalogue of Life (ChecklistBank) और Blattodea Species File (BSF)। इसमें केवल वे प्रविष्टियाँ दिखाई गई हैं जिन पर मानवीय ध्यान आवश्यक है — कुल <b>{{ C.total }}</b> प्रविष्टियाँ, जिनमें <b>{{ C.species_with_issue }}</b> प्रजातियाँ/उपप्रजातियाँ शामिल हैं (सूची में कुल {{ C.species_total }} रिकॉर्ड हैं)। 'नाम अंतर' की प्रत्येक जोड़ी के लिए <b>संबंध</b> और <b>स्वीकृत नाम की दिशा</b> निर्धारित की गई है (पर्याय {{ C.pairs_relation_synonym }} युग्म · संयोजन अंतर {{ C.pairs_relation_combination }} युग्म; स्वीकृत नाम बाहरी डेटाबेस की ओर {{ C.pairs_direction_external }} युग्म · इस साइट की ओर {{ C.pairs_direction_site }} युग्म · अनिर्णीत {{ C.pairs_direction_disputed }} युग्म), देखें पृष्ठ के अंत में <a href="#synonyms">नाम अंतरों का युग्म-वार मिलान</a>; इनमें से {{ C.pairs_recorded }} युग्म स्वीकृत नाम वाले प्रजाति पृष्ठ के 'कनिष्ठ पर्याय' अनुभाग में जोड़े जा चुके हैं। <strong>यह पृष्ठ केवल अंतर इंगित करता है और साइट के वर्गीकरण डेटा को नहीं बदलता</strong>; मिलान नियम व मानदंड <a href="{{ site.base_url }}/hi/data/">डेटा पृष्ठ</a> पर देखें, और मानवीय समीक्षा प्रक्रिया <code>_tools/外部权威库与一致性核对.md</code> में देखें।</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">नाम अंतर</span>बाहरी डेटाबेस इस साइट के नाम को पर्याय मानता है और अपना स्वीकृत नाम प्रस्तुत करता है — यह तय करने की आवश्यकता है कि नाम बदलना है, टिप्पणी जोड़नी है या यथास्थिति रखनी है।</span><span><span class="ni-badge is-match">संदिग्ध मिलान</span>फ़ज़ी मिलान, या BSF में एक ही वैज्ञानिक नाम के लिए एकाधिक उम्मीदवार OTU; स्क्रिप्ट स्वतः निर्णय नहीं कर सकती और मानवीय जाँच आवश्यक है।</span><span><span class="ni-badge is-gap">कवरेज अंतराल</span>केवल उच्च स्तरक्रम तक मिलान, बाहरी डेटाबेस में अनुपस्थित, या BSF में नहीं मिला — बाहरी लिंक और क्रॉस-रेफ़रेंस को प्रभावित करता है।</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> समीक्षा लंबित</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> नाम अंतर → {{ C.conflict_pairs }} युग्म</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> संयोजन अंतर युग्म</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> अनिर्णीत दिशा युग्म</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> दर्ज युग्म</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> संदिग्ध मिलान</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> कवरेज अंतराल</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> प्रभावित प्रजातियाँ</span><span class="ni-stat">मानवीय सत्यापित <b>{{ C.manually_reviewed }}</b> (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="प्रविष्टि {a}–{b} / कुल {t}" data-text-page="पृष्ठ {p} / {pages}" data-text-empty="कोई मिलान वाली प्रविष्टि नहीं मिली, फ़िल्टर साफ़ करके पुनः प्रयास करें।">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="प्रकार के अनुसार फ़िल्टर करें">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">सभी {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">नाम अंतर {{ C.by_group.conflict }} ({{ C.conflict_pairs }} युग्म)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">संदिग्ध मिलान {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">कवरेज अंतराल {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">स्रोत <select id="ni-source"><option value="all">सभी</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">खोज <input type="search" id="ni-q" placeholder="लैटिन नाम / चीनी नाम / बाहरी नाम / कुल" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">फ़िल्टर साफ़ करें</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">प्रविष्टि 1–50 / कुल {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">नाम</th><th scope="col">कुल</th><th scope="col">स्रोत</th><th scope="col">प्रकार</th><th scope="col">बाहरी रिकॉर्ड</th><th scope="col">मिलान</th><th scope="col">टिप्पणी</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/hi/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_zh }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">संयोजन अंतर</span>{%- else -%}<span class="ni-badge is-conflict">पर्याय</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">साइट नाम स्वीकृत</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">दिशा अनिर्णीत</span>{%- elsif it.disputed -%} <span class="ni-badge">दिशा में मतभेद</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">दर्ज</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}केवल उच्च स्तरक्रम{%- elsif it.kind == 'missing' -%}अनुपस्थित{%- elsif it.kind == 'fuzzy' -%}फ़ज़ी मिलान{%- else -%}अनिश्चित मिलान{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">स्वीकृत नाम {%- if it.accepted_slug %} <a href="{{ site.base_url }}/hi/species/{{ it.accepted_slug }}/" title="यह नाम इस सूची में भी दर्ज है"><i>{{ it.accepted }}</i></a><span class="ni-insite">साइट पर भी दर्ज</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">मानवीय सत्यापित</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">स्वतः मिलान</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}{{ it.note }}{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>कोई मिलान वाली प्रविष्टि नहीं मिली, फ़िल्टर साफ़ करके पुनः प्रयास करें।</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ पिछला पृष्ठ</button><span id="ni-pageinfo" aria-current="true">पृष्ठ 1 / {{ ni_pages }}</span><button type="button" id="ni-next">अगला पृष्ठ ›</button></div>
</div>
<noscript><p class="ni-noscript">JavaScript अक्षम होने पर यह पृष्ठ बिना फ़िल्टर व पृष्ठ विभाजन के सभी {{ C.total }} प्रविष्टियाँ एक साथ दिखाता है।</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">नाम अंतरों का युग्म-वार मिलान: संबंध और दिशा <span class="ni-syn-title-alt" lang="en">Each discrepancy as one pair, with relation and direction</span></h2>
<p class="ni-syn-lead">नीचे की तालिका {{ C.by_group.conflict }} 'नाम अंतर' प्रविष्टियों को <b>{{ C.conflict_pairs }}</b> 'साइट नाम ↔ बाहरी डेटाबेस द्वारा प्रस्तावित स्वीकृत नाम' युग्मों में समेकित करती है (एकाधिक डेटाबेस में आने वाला एक ही युग्म एक बार गिना जाता है) और दो निर्णय करती है: <strong>संबंध</strong> — भिन्न प्रजाति संकेत होने पर 'पर्याय' <b>{{ C.pairs_relation_synonym }}</b> युग्म, और समान प्रजाति किंतु भिन्न वंश होने पर 'संयोजन अंतर' <b>{{ C.pairs_relation_combination }}</b> युग्म; <strong>दिशा</strong> — बाहरी नाम स्वीकृत <b>{{ C.pairs_direction_external }}</b> युग्म, साइट नाम स्वीकृत <b>{{ C.pairs_direction_site }}</b> युग्म, दिशा अनिर्णीत <b>{{ C.pairs_direction_disputed }}</b> युग्म। 'डेटाबेस निर्णय' कॉलम प्रत्येक बाहरी डेटाबेस का प्रजाति-स्तरीय निष्कर्ष दर्शाता है (उच्च स्तरक्रम, फ़ज़ी मिलान और अनुपस्थित प्रविष्टियाँ मत में शामिल नहीं हैं)।</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">साइट का नाम</th><th scope="col">बाहरी डेटाबेस द्वारा स्वीकृत नाम</th><th scope="col">संबंध</th><th scope="col">दिशा (स्वीकृत नाम)</th><th scope="col">डेटाबेस निर्णय</th><th scope="col">दर्ज स्थिति</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/hi/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="बाहरी डेटाबेस में यह रिकॉर्ड">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/hi/species/{{ p.receiving.slug }}/">साइट पर भी दर्ज</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">संयोजन अंतर</span>{%- else -%}<span class="ni-badge is-conflict">पर्याय</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">दिशा में मतभेद</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}बाहरी नाम स्वीकृत{%- elsif p.direction == 'site' -%}साइट नाम स्वीकृत{%- else -%}दिशा अनिर्णीत{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF पर्याय</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF स्वीकृत</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL पर्याय</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL स्वीकृत</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF पर्याय</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF वैध</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">दर्ज</span>{%- elsif p.recordable -%}<span class="ni-badge">दर्ज योग्य</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">निर्णय नियम: कोई भी बाहरी डेटाबेस केवल <strong>प्रजाति-स्तरीय</strong> निष्कर्ष के आधार पर मत में गिना जाता है (केवल वंश/कुल मिलान, फ़ज़ी मिलान और अनुपस्थित प्रविष्टियाँ शामिल नहीं हैं)। <strong>पर्याय</strong> का अर्थ है भिन्न प्रजाति संकेत व वास्तविक भिन्न नाम; <strong>संयोजन अंतर</strong> एक ही प्रजाति का केवल वंश परिवर्तन है, वास्तविक पर्याय नहीं — इनमें GBIF कभी-कभी इस सूची के वंश को पुराने वंश में मिला देता है, इसलिए स्वीकृत नाम की दिशा डेटाबेस मतों से निर्धारित की जाती है। केवल 'वास्तविक पर्याय + बाहरी नाम स्वीकृत + कम से कम दो वर्गीकरण डेटाबेस की सहमति' वाले युग्म ही दर्ज योग्य हैं: वर्तमान में <b>{{ C.pairs_recorded }}</b> युग्म स्वीकृत नाम के प्रजाति पृष्ठों पर 'कनिष्ठ पर्याय' अनुभाग के <strong>'बाहरी प्रामाणिक डेटाबेस से जोड़े गए पर्याय'</strong> उप-अनुभाग में दर्ज हैं (front matter का <code>authority_synonym_*</code>, खोज में पर्याय के रूप में भी मिलते हैं)। शेष केवल समीक्षा संकेत हैं; यह सूची कोई नाम नहीं हटाती, और औपचारिक विलय मूल साहित्य व साइट की वर्गीकरण प्रणाली पर निर्भर करता है।</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>पूर्ण सूची CSV डाउनलोड करें ({{ C.total }} पंक्तियाँ)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>नाम अंतर युग्म-वार CSV ({{ C.conflict_pairs }} पंक्तियाँ)</a> · प्रोग्रामेटिक पहुँच: <code>{{ site.base_url }}/hi/data/name-issues.json</code></p>
<p class="ni-note-foot">डेटा स्रोत कैश: GBIF / Catalogue of Life निर्मित {{ D.meta.cache_dates.authority | slice: 0, 10 }}, Blattodea Species File निर्मित {{ D.meta.cache_dates.bsf | slice: 0, 10 }}। BSF में {{ C.bsf_verified }} / {{ C.species_total }} प्रविष्टियाँ मानवीय सत्यापित हैं; 'स्वतः मिलान' प्रविष्टियाँ केवल संदर्भ हेतु हैं। यह पृष्ठ <code>.github/workflows/build_name_issues.py</code> द्वारा रिपॉजिटरी कैश से निर्मित है और सूची अपडेट के साथ स्वतः पुनर्निर्मित होता है। प्रामाणिक प्रविष्टियाँ संबंधित वेबसाइटों की वर्तमान स्थिति के अनुसार मानी जाएँ।</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
