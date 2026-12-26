---
layout: default
title: "संरचित डेटा: JSON वर्गीकरण वृक्ष और Darwin Core"
description: "मशीन-पठनीय JSON संरचित डेटा: प्रवेश फ़ाइल data/index.json संपूर्ण वर्गीकरण वृक्ष प्रदान करती है; शेष 22 फ़ाइलें शाखा, कुल और उपकुल के अनुसार विभाजित हैं, जिनमें वैज्ञानिक नाम, चीनी नाम, लेखक, प्रारूप स्थान व वितरण शामिल हैं; साथ में Darwin Core संग्रह और DOI युक्त डेटासेट। ｜ दीमक सूची: जीवित Isoptera 13 कुल, 326 वंश, 3021 प्रजातियाँ, 68 उपप्रजातियाँ।"
lang: hi
author: 班奈特格林 (Bennet Green)
date: 2026-10-17
version: 2026.12.11
keywords: [दीमक, Isoptera, संरचित डेटा, JSON, सूची, वर्गीकरण, Termitidae]
permalink: /hi/data/
---

# संरचित डेटा

<p>इस वेबसाइट का मशीन-पठनीय डेटा वर्गक के अनुसार विभाजित है, जिसका प्रवेश बिंदु <a href="{{ site.base_url }}/hi/data/index.json"><code>data/index.json</code></a> है (जिसमें 6 शाखाओं, 13 कुलों और 18 उपकुलों का पूर्ण वर्गीकरण वृक्ष व सभी फ़ाइलों की सूची है)। नीचे दी गई सभी <strong>22 JSON फ़ाइलें</strong> स्वतंत्र रूप से एक्सेस और डाउनलोड की जा सकती हैं।</p>

## संग्रहीत डेटासेट और DOI

<p>संपूर्ण सूची को एक उद्धरण-योग्य संग्रह डेटासेट (<strong>3089 रिकॉर्ड</strong>: पंक्ति-वार CSV, वर्गीकरण वृक्ष JSON, कनिष्ठ पर्याय तालिका, संदर्भ तालिका; DataCite 4.6 मेटाडेटा और CC BY 4.0 लाइसेंस सहित) के रूप में भी व्यवस्थित किया गया है, जिसे सीधे डाउनलोड किया जा सकता है:
<a href="{{ site.base_url }}/{{ site.dataset.archive_file }}"><code>{{ site.dataset.archive_file }}</code></a>।</p>

<ul>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-checklist.csv"><code>dataset/data/isoptera-checklist.csv</code></a> — 3089 पंक्तियों की वर्गक तालिका (चीनी नाम, प्रारूप स्थान, वितरण और कनिष्ठ पर्याय सहित)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-taxonomy.json"><code>dataset/data/isoptera-taxonomy.json</code></a> — पूर्ण वर्गीकरण वृक्ष (शाखा–कुल–उपकुल–वंश–प्रजाति/उपप्रजाति)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-synonyms.csv"><code>dataset/data/isoptera-synonyms.csv</code></a> — कनिष्ठ पर्याय तालिका (प्रारूप स्थान, संरेखण स्थिति और संदर्भ कॉलम localitySource / localityCounts सहित)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-counts.csv"><code>dataset/data/isoptera-counts.csv</code></a> — कुल / उपकुल स्तरीय गणनाएँ</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-references.csv"><code>dataset/data/isoptera-references.csv</code></a> — 77 संदर्भ (जहाँ उपलब्ध हो वहाँ DOI सहित)</li>
  <li><a href="{{ site.base_url }}/dataset/datapackage.json"><code>datapackage.json</code></a> — फ़ील्ड शब्दकोश (Frictionless Data Package)</li>
  <li><a href="{{ site.base_url }}/dataset/datacite-metadata.xml"><code>datacite-metadata.xml</code></a> — DataCite मेटाडेटा रिकॉर्ड</li>
  <li><a href="{{ site.base_url }}/dataset/README.md">डेटासेट विवरण README</a> — स्रोत, पद्धति, फ़ील्ड, सीमाएँ और उद्धरण</li>
</ul>

{% if site.dataset.checklistbank_url %}<p><strong>ChecklistBank होस्टिंग</strong>: इस सूची का Darwin Core Archive ChecklistBank पर भी प्रकाशित किया गया है, <a href="{{ site.dataset.checklistbank_url }}">डेटासेट पृष्ठ</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>)। अवधारणा DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> सदैव नवीनतम संस्करण की ओर इंगित करता है; इस संस्करण का DOI <code>{{ site.dataset.checklistbank_version_doi }}</code>, {{ site.dataset.checklistbank_version_date }} के आयात स्नैपशॉट से मेल खाता है। मशीन-पठनीय मेटाडेटा API: <a href="{{ site.dataset.checklistbank_api }}"><code>api.checklistbank.org/dataset/{{ site.dataset.checklistbank_key }}</code></a>।</p>{% endif %}

{% if site.dataset.doi %}<p><strong>DOI (संस्करण {{ site.dataset.version }})</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% if site.dataset.concept_doi %}　<strong>अवधारणा DOI (सदैव नवीनतम संस्करण)</strong>: <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a>{% endif %}</p>

<p><strong>उद्धरण प्रारूप (APA)</strong>: 班奈特格林. (2026). Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. <a href="https://doi.org/{{ site.dataset.doi }}">https://doi.org/{{ site.dataset.doi }}</a></p>{% else %}<p><strong>उद्धरण प्रारूप (APA)</strong>: 班奈特格林. (2026). Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }}) [Data set]. <a href="{{ site.base_url }}/">{{ site.base_url }}/</a></p>

<p>यह संग्रह पैकेज DOI संग्रह प्रारूप के अनुरूप तैयार किया गया है (README, DataCite मेटाडेटा, CC BY 4.0 लाइसेंस और SHA-256 चेकसम सहित); स्थायी DOI जारी होने पर वह इस अनुभाग और संपूर्ण साइट के फ़ुटर में प्रदर्शित होगा।</p>{% endif %}

{% include citation.html %}


## शाखा / कुल के अनुसार

<ul>
  <li><a href="{{ site.base_url }}/hi/data/mastotermitidae.json"><strong>Mastotermitidae</strong></a> — 1 वंश · 1 प्रजाति</li>
  <li><a href="{{ site.base_url }}/hi/data/teletisoptera.json"><strong>Teletisoptera</strong> (Archotermopsidae / Hodotermitidae / Hodotermopsidae / Stolotermitidae)</a> — 4 कुल · 8 वंश · 37 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/kalotermitidae.json"><strong>Kalotermitidae</strong></a> — 23 वंश · 480 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/neoisoptera-excl-termitidae.json"><strong>Neoisoptera excl. Termitidae</strong> (Psammotermitidae / Rhinotermitidae / Serritermitidae / Stylotermitidae / Termitogetonidae / Heterotermitidae)</a> — 6 कुल · 14 वंश · 359 प्रजातियाँ</li>
</ul>

## Termitidae (18 उपकुल · उपकुल-वार फ़ाइलें)

<ul>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/amitermitinae.json">Amitermitinae</a> — 14 वंश · 194 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/apicotermitinae.json">Apicotermitinae</a> — 68 वंश · 241 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/crepititermitinae.json">Crepititermitinae</a> — 1 वंश · 1 प्रजाति</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/cubitermitinae.json">Cubitermitinae</a> — 28 वंश · 149 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/cylindrotermitinae.json">Cylindrotermitinae</a> — 2 वंश · 9 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/engelitermitinae.json">Engelitermitinae</a> — 1 वंश · 1 प्रजाति</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/foraminitermitinae.json">Foraminitermitinae</a> — 3 वंश · 10 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/forficulitermitinae.json">Forficulitermitinae</a> — 1 वंश · 1 प्रजाति</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/macrotermitinae.json">Macrotermitinae</a> — 12 वंश · 373 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/microcerotermitinae.json">Microcerotermitinae</a> — 2 वंश · 150 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/mirocapritermitinae.json">Mirocapritermitinae</a> — 14 वंश · 135 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/nasutitermitinae.json">Nasutitermitinae</a> — 81 वंश · 606 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/neocapritermitinae.json">Neocapritermitinae</a> — 3 वंश · 20 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/promirotermitinae.json">Promirotermitinae</a> — 2 वंश · 39 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/protohamitermitinae.json">Protohamitermitinae</a> — 2 वंश · 2 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/sphaerotermitinae.json">Sphaerotermitinae</a> — 1 वंश · 1 प्रजाति</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/syntermitinae.json">Syntermitinae</a> — 22 वंश · 105 प्रजातियाँ</li>
  <li><a href="{{ site.base_url }}/hi/data/termitidae/termitinae.json">Termitinae</a> — 23 वंश · 107 प्रजातियाँ</li>
</ul>

## खोज अनुक्रमणिका और प्रोग्रामेटिक पहुँच

<ul>
  <li><a href="{{ site.base_url }}/search-index.json"><code>search-index.json</code></a> — सूची खोज अनुक्रमणिका (पिनयिन / पारंपरिक चीनी / कनिष्ठ पर्याय, संबंधित कुल फ़ील्ड सहित; <code>build_search_index.py</code> द्वारा निर्मित)</li>
  <li><a href="{{ site.base_url }}/hi/api/"><strong>API v1</strong></a> — केवल-पठनीय JSON इंटरफ़ेस: <a href="{{ site.base_url }}/hi/api/v1/names.json"><code>api/v1/names.json</code></a> में 11,486 नाम कुंजियाँ (वैज्ञानिक नाम, चीनी नाम, कनिष्ठ पर्याय, वंश/कुल; <code>match</code> और संदिग्ध विकल्प लौटाता है), और <a href="{{ site.base_url }}/hi/api/v1/species/coptotermes-formosanus.json"><code>api/v1/species/&lt;slug&gt;.json</code></a> एकल प्रजाति/उपप्रजाति रिकॉर्ड देता है; एंडपॉइंट व फ़ील्ड के लिए <a href="{{ site.base_url }}/hi/api/">API दस्तावेज़</a> देखें और मशीन-पठनीय सूची के लिए <a href="{{ site.base_url }}/hi/api/v1/index.json"><code>index.json</code></a>।</li>
  <li><a href="{{ site.base_url }}/hi/data/name-issues.json"><code>data/name-issues.json</code></a> — नामकरण अंतर व समीक्षा सूची (तीन प्रकार की समस्याएँ, बाहरी रिकॉर्ड लिंक, मिलान विश्वास स्तर; <code>synonym_pairs</code> युग्म-वार संबंध व स्वीकृत नाम की दिशा दिखाता है, <code>species_authority</code> प्रजाति पृष्ठों पर क्रॉस-लुकअप हेतु; समान सामग्री <a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv">CSV</a> और <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv">युग्म-वार CSV</a> में)</li>
  <li><a href="{{ site.base_url }}/sitemap.txt">sitemap.txt</a> — संपूर्ण वेबसाइट URL सूची (प्रति पंक्ति एक पूर्ण URL)</li>
  <li>फ़ीड: <a href="{{ site.base_url }}/feed.xml">feed.xml (Atom)</a> · <a href="{{ site.base_url }}/feed.json">feed.json (JSON Feed)</a> · <a href="{{ site.base_url }}/changelog.atom">changelog.atom (संस्करण रिकॉर्ड)</a></li>
  <li>खोज खोजनीयता: <a href="{{ site.base_url }}/opensearch.xml">opensearch.xml</a> (ब्राउज़र इस साइट को खोज इंजन के रूप में जोड़ सकता है; खोज पता <code>/search/?q=…</code>)</li>
</ul>

<h2 id="authority">बाहरी प्रामाणिक डेटाबेस क्रॉस-चेक</h2>

<p>प्रत्येक प्रजाति पृष्ठ का 'अन्य डेटाबेस' अनुभाग <code>.github/workflows/build_authority_links.py</code> द्वारा वैज्ञानिक नाम से
<a href="https://api.gbif.org/v1/species/match">GBIF Backbone API</a>,
<a href="https://api.checklistbank.org/">Catalogue of Life ChecklistBank API</a> और
<a href="https://query.wikidata.org/">Wikidata SPARQL</a> (P225 टैक्सा नाम) को पूछकर बनाया जाता है; यह केवल बाहरी लिंक और संगति संकेत देता है, <strong>इस साइट के किसी भी वर्गीकरण डेटा को नहीं बदलता</strong>।
{%- if site.data.authority_links %}{%- assign A = site.data.authority_links %}{%- assign C = A.meta.counts %}
वर्तमान कैश (प्राप्ति तिथि {{ A.meta.generated | slice: 0, 10 }}): <strong>{{ C.total }}</strong> वैज्ञानिक नामों में से GBIF लिंक योग्य <strong>{{ C.gbif_linked }}</strong> (स्वीकृत नाम {{ C.gbif_accepted }}, पर्याय {{ C.gbif_synonym }}), Catalogue of Life लिंक योग्य <strong>{{ C.col_linked }}</strong>, Wikidata प्रविष्टियाँ <strong>{{ C.wikidata }}</strong>; दोनों डेटाबेस के स्वीकृत नाम से पूर्णतः मेल <strong>{{ C.consistent }}</strong> और संकेतित <strong>{{ C.flagged }}</strong>।{%- endif %}</p>

<ul>
  <li><a href="{{ site.base_url }}/downloads/isoptera-authority-crossref.csv"><code>isoptera-authority-crossref.csv</code></a> — संगति सत्यापन तालिका (प्रत्येक पंक्ति में GBIF / Catalogue of Life की ID, स्थिति, स्वीकृत नाम, Wikidata QID और अंतर चिह्न), स्वतंत्र तुलना या संशोधन हेतु डाउनलोड योग्य</li>
  <li>बाहरी लिंक नियम: GBIF लिंक केवल तभी दिया जाता है जब <code>matchType=EXACT</code> (या FUZZY तथा confidence ≥ 95) हो और स्तरक्रम प्रजाति/उपप्रजाति हो, ताकि वंश-स्तरीय या कम विश्वास वाले परिणाम को गलत ढंग से प्रजाति से न जोड़ा जाए; Catalogue of Life लिंक ChecklistBank के name usage पृष्ठ की ओर इंगित करता है।</li>
  <li>विश्व सूची क्रॉस-चेक: Blattodea Species File (<a href="https://cockroach.speciesfile.org">cockroach.speciesfile.org</a>, जिसमें पूर्व Isoptera Species File विलय हो चुकी है, TaxonWorks / TaxonPages द्वारा निर्मित){% if site.data.bsf_links %}{% assign B = site.data.bsf_links.meta.counts %} — स्वतः मिलान किए गए <strong>{{ B.valid }}</strong> वैध नाम और <strong>{{ B.synonym }}</strong> पर्याय; मानवीय जाँच लंबित या असूचीबद्ध <strong>{{ B.ambiguous }}</strong> / <strong>{{ B.missing }}</strong>; प्रजाति पृष्ठों पर स्वतः मिलान की प्रविष्टियों पर 'स्वतः मिलान' अंकित है और मानवीय जाँच के बाद ही 'मानवीय सत्यापित' अंकित किया जाता है{% endif %}</li>
  <li>संरचित डेटा: प्रजाति पृष्ठों पर schema.org <code>Taxon</code> + <code>BreadcrumbList</code> JSON-LD भी है, जहाँ <code>sameAs</code> उपर्युक्त बाहरी डेटाबेस प्रविष्टियों की ओर संकेत करता है और <code>isPartOf</code> इस साइट की Dataset इकाई से जुड़ता है।</li>
  <li><a href="{{ site.base_url }}/hi/data/references.json"><code>data/references.json</code></a> — 77 संदर्भों का Crossref संवर्धित डेटा (DOI, Crossref ग्रंथसूची फ़ील्ड, GB/T 7714 / APA / Vancouver उद्धरण, BibTeX / RIS / CSL-JSON)।</li>
</ul>
