---
layout: default
title: "दीमक सूची — जीवित Isoptera: वर्गीकरण · वैज्ञानिक नाम · वितरण"
description: "दीमक सूची: इसमें जीवित Isoptera के 13 कुल, 18 उपकुल, 326 वंश, 3021 प्रजातियाँ और 68 उपप्रजातियाँ शामिल हैं। आप वैज्ञानिक नाम, पर्याय, पिनयिन व वितरण के आधार पर खोज सकते हैं, वर्गीकरण स्थिति, प्रारूप स्थान, वितरण मानचित्र, व्युत्पत्ति व संदर्भ देख सकते हैं; साथ ही सांख्यिकी और डाउनलोड योग्य डेटा (JSON, Darwin Core, DOI) तथा बहुभाषी इंटरफ़ेस उपलब्ध है।"
lang: hi
author: 班奈特格林 (Bennet Green)
date: 2026-10-17
version: 2026.12.11
keywords: [दीमक, Isoptera, वैज्ञानिक नाम, सूची, वर्गीकरण, Termitidae]
permalink: /hi/
---

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "@id": "https://termite-extant-isoptera.org/#dataset",
{% if site.dataset.doi %} "identifier": { "@type": "PropertyValue", "propertyID": "DOI", "value": "{{ site.dataset.doi }}" },
 "sameAs": ["https://doi.org/{{ site.dataset.doi }}"{%- if site.dataset.checklistbank_url -%}, "https://doi.org/{{ site.dataset.checklistbank_doi }}", {{ site.dataset.checklistbank_url | jsonify }}{%- endif -%}],
{% endif %}
 "name": "जीवित Isoptera (दीमक) लैटिन–चीनी नामकरण तुलना सूची ({{ site.dataset.version }})",
 "alternateName": "Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List",
 "description": "जीवित Isoptera (दीमक) के वर्गकों की तुलना सूची: 13 कुल, 326 वंश, 3021 प्रजातियाँ, 68 उपप्रजातियाँ। डेटा शाखा/कुल/उपकुल के अनुसार विभाजित है; प्रवेश फ़ाइल data/index.json में संपूर्ण वर्गीकरण वृक्ष शामिल है।",
 "url": "https://termite-extant-isoptera.org/hi/",
 "creator": {
  "@type": "Person",
  "name": "Bennet Green (班奈特格林)"
 },
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "inLanguage": "hi",
 "version": "{{ site.dataset.version }}",
 "datePublished": "2026-10-13",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "distribution": [
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "वर्गीकरण वृक्ष और फ़ाइल सूची index.json",
   "contentUrl": "https://termite-extant-isoptera.org/data/index.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Mastotermitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/mastotermitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Teletisoptera",
   "contentUrl": "https://termite-extant-isoptera.org/data/teletisoptera.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Kalotermitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/kalotermitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Neoisoptera excl. Termitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/neoisoptera-excl-termitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Amitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/amitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Apicotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/apicotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Crepititermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/crepititermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Cubitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cubitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Cylindrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cylindrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Engelitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/engelitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Foraminitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/foraminitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Forficulitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/forficulitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Macrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/macrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Microcerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/microcerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Mirocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/mirocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Nasutitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/nasutitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Neocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/neocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Promirotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/promirotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Protohamitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/protohamitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Sphaerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/sphaerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Syntermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/syntermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Termitinae",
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

<section class="count-ledger" aria-label="सूची का आकार">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">कुल</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">उपकुल</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">वंश</span></div>
  <div class="count-item"><span class="count-num">3,021</span><span class="count-label">प्रजातियाँ</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">उपप्रजातियाँ</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/hi/list/">सूची खोलें</a>
    <a href="{{ site.base_url }}/hi/search/">पूर्ण-पाठ खोज</a>
  </div>
</section>

{% include morphology-coverage.html %}

## पृष्ठ नेविगेशन

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/list/"><div class="dir-head"><span class="dir-name">सूची</span><span class="dir-meta">/list/</span></div><p class="dir-desc">सभी वर्गकों की तुलना सूची अनुक्रमणिका (शाखा–कुल–उपकुल–वंश–प्रजाति); प्रत्येक कुल/वंश पृष्ठ पर GBIF वितरण मानचित्र संलग्न है और प्रयुक्त संदर्भ प्रत्येक कुल/उपकुल विवरण के साथ दिए गए हैं।</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/search/"><div class="dir-head"><span class="dir-name">पूर्ण-पाठ खोज</span><span class="dir-meta">/search/</span></div><p class="dir-desc">संपूर्ण वेबसाइट खोज: सूची, 3089 प्रजाति पृष्ठ, सांख्यिकी और डेटा (पारंपरिक चीनी व पिनयिन समर्थित)।</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/papers/"><div class="dir-head"><span class="dir-name">साहित्य खोज</span><span class="dir-meta">/papers/</span></div><p class="dir-desc">लैटिन वैज्ञानिक नाम, चीनी नाम या कीवर्ड द्वारा OpenAlex और Crossref से शोधपत्र खोजें; कनिष्ठ पर्यायों को स्वतः संयोजित करता है और GB/T 7714 / BibTeX / RIS निर्यात का समर्थन करता है।</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/basics/"><div class="dir-head"><span class="dir-name">आधारभूत जानकारी</span><span class="dir-meta">/basics/</span></div><p class="dir-desc">आकारिकी भाग (सिर आवरण, फॉन्टेनेल, मैन्डिबल, पंख, टार्सस, स्टर्नाइट, पुच्छलूम और आंतरिक अंगों की शब्दावली व पहचान बिंदु, नामकरण और पर्याय तुलना सहित), संपूर्ण साइट की शब्दावली के अनुरूप।</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/stats/"><div class="dir-head"><span class="dir-name">सांख्यिकी</span><span class="dir-meta">/stats/</span></div><p class="dir-desc">प्रत्येक स्तरक्रम (कुल / उपकुल / वंश / प्रजाति) के लिए प्रजाति संख्या तालिकाएँ।</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/data/"><div class="dir-head"><span class="dir-name">डेटा</span><span class="dir-meta">/data/</span></div><p class="dir-desc">मशीन-पठनीय संरचित डेटा (JSON, वर्गक अनुसार विभाजित, प्रत्येक फ़ाइल स्वतंत्र रूप से उपलब्ध) और DOI युक्त संग्रहीत डेटासेट।</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/api/</span></div><p class="dir-desc">केवल-पठनीय स्थैतिक JSON इंटरफ़ेस (नाम खोज, वर्गीकरण अनुक्रमणिका, 3089 प्रजाति रिकॉर्ड, CORS समर्थित, बिना कुंजी)।</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/download/"><div class="dir-head"><span class="dir-name">डाउनलोड</span><span class="dir-meta">/download/</span></div><p class="dir-desc">सूची CSV, संग्रह पैकेज ZIP, Darwin Core Archive और बाहरी प्रामाणिक डेटाबेस क्रॉस-रेफ़रेंस तालिकाओं का सीधा डाउनलोड।</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/list/name-issues/"><div class="dir-head"><span class="dir-name">नामकरण अंतर</span><span class="dir-meta">/list/name-issues/</span></div><p class="dir-desc">GBIF / Catalogue of Life / Blattodea Species File के साथ तुलना में मानवीय जाँच की आवश्यकता वाली प्रविष्टियाँ; प्रकार, स्रोत व कीवर्ड से फ़िल्टर करने योग्य।</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/changelog/"><div class="dir-head"><span class="dir-name">संस्करण रिकॉर्ड</span><span class="dir-meta">/changelog/</span></div><p class="dir-desc">प्रत्येक संस्करण (प्रकाशन तिथि) के परिवर्तनों की सूची, संग्रह पैकेज और Atom फ़ीड सहित।</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/hi/guestbook/"><div class="dir-head"><span class="dir-name">अतिथि पुस्तिका</span><span class="dir-meta">/guestbook/</span></div><p class="dir-desc">अतिथि पुस्तिका (GitHub खाता लॉगिन आवश्यक)।</p></a></li>
</ul>

<section class="colophon-grid" aria-label="परिचय और संपर्क">
  <div class="colophon-col">
    <h2>परिचय और उद्धरण</h2>
    <p>स्रोत: <strong>班奈特格林 (bilibili)</strong> द्वारा संकलित, व्यक्तिगत परियोजना, निःशुल्क प्रकाशित (CC BY 4.0 के समतुल्य; लेखक का उल्लेख करके स्वतंत्र रूप से संदर्भ हेतु उपयोग किया जा सकता है; चित्रों का कॉपीराइट संबंधित फ़ोटोग्राफ़रों के पास है)। वर्तमान संस्करण: <strong>{{ site.dataset.version }} अंतिम संस्करण</strong>; <code>*</code> प्रारूप प्रजाति को दर्शाता है, (N) अंत में दी गई संदर्भ संख्या है।</p>
    <p>प्रमुख संदर्भ: *Termitology*, *World Checklist of Termite Chinese Names*, *Fauna Sinica*, <a href="https://www.termitologia.net/">termitologia.net</a>, <a href="http://organismnames.com/query.htm">organismnames.com</a>, <a href="https://www.gbif.org/">GBIF</a>; अन्य संदर्भ सूची के अंत में देखें।</p>
    <blockquote>{% if site.dataset.doi %}班奈特格林. (2026). Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}班奈特格林. (2026). Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }}). https://termite-extant-isoptera.org/{% endif %}</blockquote>
    {% if site.dataset.doi %}<p class="doi-line"><strong>डेटासेट DOI</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a> (संस्करण DOI){% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a> (अवधारणा DOI, सदैव नवीनतम संस्करण की ओर){% endif %} · <a href="{{ site.base_url }}/hi/data/">डेटा और फ़ील्ड विवरण</a> · <a href="{{ site.dataset.checklistbank_url }}">ChecklistBank डेटासेट पृष्ठ</a> (<a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>)</p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>संपर्क और साहित्य योगदान</h2>
    <p>नए प्रकाशित या छूटे हुए वर्गक, नामकरण परिवर्तन व पर्याय, प्रारूप स्थान, वितरण अभिलेख, और पुराने अनुवाद व स्रोतों को साझा करने हेतु आपका स्वागत है। कृपया लेखक, वर्ष, जर्नल या पुस्तक का नाम, DOI या पृष्ठ संख्या भी साथ भेजें; उपयोगी सुधार सूची और संस्करण रिकॉर्ड में शामिल किए जाएँगे।</p>
    <p><strong>QQ समूह</strong>: '班奈特格林的主巢' <code>952218784</code> (QQ पर समूह संख्या खोजकर जुड़ें)</p>
    <p><strong>ईमेल</strong>: <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a></p>
    <p>आप सीधे <a href="{{ site.base_url }}/hi/guestbook/">अतिथि पुस्तिका</a> पर भी संदेश छोड़ सकते हैं, या <a href="{{ site.base_url }}/changelog.atom">Atom संस्करण रिकॉर्ड</a> की सदस्यता ले सकते हैं।</p>
    <p><strong>बहुभाषी अनुवाद टिप्पणी</strong>: वेबसाइट के विभिन्न भाषा संस्करणों में मशीन-अनुवादित सामग्री शामिल है; लेखक केवल चीनी और अंग्रेज़ी की मानवीय समीक्षा करने में सक्षम हैं। यदि अनुवाद में कोई त्रुटि या अनुचित शब्दावली मिले, तो कृपया ऊपर दिए गए ईमेल या <a href="{{ site.base_url }}/hi/guestbook/">अतिथि पुस्तिका</a> के माध्यम से सूचित करें।</p>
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
 "publisher": { "@type": "Person", "name": "Bennet Green (班奈特格林)" },
 "potentialAction": {
  "@type": "SearchAction",
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/hi/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
