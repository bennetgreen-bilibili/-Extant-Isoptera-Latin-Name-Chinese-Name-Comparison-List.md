---
layout: default
title: "Termiten-Checkliste — Rezente Isoptera: Taxonomie · Namen · Verbreitung"
description: "Termiten-Checkliste: umfasst alle rezenten Isoptera in 13 Familien, 18 Unterfamilien, 326 Gattungen, 3021 Arten und 68 Unterarten. Suche nach wissenschaftlichem Namen, Synonym, Pinyin und Verbreitung; Taxonomie, Typusfundorte, Verbreitungskarten, Etymologie und Literatur; Statistiken und Downloads (JSON, Darwin Core, DOI) in mehrsprachiger Oberfläche."
lang: de
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [Termiten, Isoptera, wissenschaftlicher Name, chinesischer Name, Checkliste, Taxonomie, Termitidae]
permalink: /de/
---

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "@id": "https://termite-extant-isoptera.org/#dataset",
{% if site.dataset.doi %} "identifier": { "@type": "PropertyValue", "propertyID": "DOI", "value": "{{ site.dataset.doi }}" },
 "sameAs": ["https://doi.org/{{ site.dataset.doi }}"{%- if site.dataset.checklistbank_url -%}, "https://doi.org/{{ site.dataset.checklistbank_doi }}", {{ site.dataset.checklistbank_url | jsonify }}{%- endif -%}],
{% endif %}
 "name": "Vergleichsliste der rezenten Isoptera (Termiten): Lateinisch–Chinesisch ({{ site.dataset.version }})",
 "alternateName": "Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List",
 "description": "Vergleichsliste der rezenten Isoptera (Termiten): 13 Familien, 326 Gattungen, 3021 Arten, 68 Unterarten. Die Daten sind nach Klade/Familie/Unterfamilie aufgeteilt; data/index.json enthält den vollständigen taxonomischen Baum.",
 "url": "https://termite-extant-isoptera.org/",
 "creator": {
  "@type": "Person",
  "name": "班奈特格林"
 },
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "inLanguage": "de",
 "version": "{{ site.dataset.version }}",
 "datePublished": "2026-10-13",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "distribution": [
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Taxonomischer Baum und Dateiliste index.json",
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

<section class="count-ledger" aria-label="Umfang der Checkliste">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">Familien</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">Unterfamilien</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">Gattungen</span></div>
  <div class="count-item"><span class="count-num">3,021</span><span class="count-label">Arten</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">Unterarten</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/de/list/">Zur Checkliste</a>
    <a href="{{ site.base_url }}/de/search/">Volltextsuche</a>
  </div>
</section>

{% include morphology-coverage.html %}

## Navigation

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/list/"><div class="dir-head"><span class="dir-name">Checkliste</span><span class="dir-meta">/list/</span></div><p class="dir-desc">Vollständiger Index aller Taxa (Klade–Familie–Unterfamilie–Gattung–Art), mit eingebetteten GBIF-Verbreitungskarten auf Familien-/Gattungsseiten und Literaturangaben bei den jeweiligen Beschreibungen.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/search/"><div class="dir-head"><span class="dir-name">Volltextsuche</span><span class="dir-meta">/search/</span></div><p class="dir-desc">Suche über die gesamte Website: Checkliste, 3089 Artenseiten, Statistiken und Daten (inkl. Langzeichen und Pinyin).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/papers/"><div class="dir-head"><span class="dir-name">Literatursuche</span><span class="dir-meta">/papers/</span></div><p class="dir-desc">Suche in OpenAlex und Crossref nach wissenschaftlichem Namen, chinesischem Namen oder Stichwörtern, mit automatischer Synonymzusammenführung und Export in GB/T 7714 / BibTeX / RIS.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/basics/"><div class="dir-head"><span class="dir-name">Grundlagen</span><span class="dir-meta">/basics/</span></div><p class="dir-desc">Morphologie (Terminologie und Bestimmungsmerkmale zu Kopfkapsel, Fontanelle, Mandibeln, Flügeln, Tarsen, Sterniten, Cerci und inneren Organen, inkl. Nomenklatur und Synonymie).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/stats/"><div class="dir-head"><span class="dir-name">Statistik</span><span class="dir-meta">/stats/</span></div><p class="dir-desc">Artenzahlen nach taxonomischem Rang (Familie / Unterfamilie / Gattung / Art).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/data/"><div class="dir-head"><span class="dir-name">Daten</span><span class="dir-meta">/data/</span></div><p class="dir-desc">Maschinenlesbare strukturierte Daten (JSON, nach Taxa aufgeteilt, einzeln abrufbar) sowie archivierte Datensätze mit DOI.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/api/</span></div><p class="dir-desc">Schreibgeschützte statische JSON-Schnittstelle (Namenssuche, Taxonomie-Index, 3089 Artendatensätze, CORS-fähig, ohne API-Schlüssel).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/download/"><div class="dir-head"><span class="dir-name">Download</span><span class="dir-meta">/download/</span></div><p class="dir-desc">Direkter Download von Checklisten-CSV, Archiv-ZIPs, Darwin Core Archive und Abgleichstabellen externer Autoritätsdatenbanken.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/list/name-issues/"><div class="dir-head"><span class="dir-name">Namensabweichungen</span><span class="dir-meta">/list/name-issues/</span></div><p class="dir-desc">Einträge aus dem Abgleich mit GBIF / Catalogue of Life / Blattodea Species File, die einer manuellen Prüfung bedürfen – filterbar nach Typ, Quelle und Stichwort.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/changelog/"><div class="dir-head"><span class="dir-name">Änderungsprotokoll</span><span class="dir-meta">/changelog/</span></div><p class="dir-desc">Änderungsliste jeder Version (Veröffentlichungsdatum) inkl. Archivpaketen und Atom-Feed.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/de/guestbook/"><div class="dir-head"><span class="dir-name">Gästebuch</span><span class="dir-meta">/guestbook/</span></div><p class="dir-desc">Gästebuch (GitHub-Anmeldung erforderlich).</p></a></li>
</ul>

<section class="colophon-grid" aria-label="Über diese Website und Kontakt">
  <div class="colophon-col">
    <h2>Über &amp; Zitierweise</h2>
    <p>Erstellt von: <strong>班奈特格林 (bilibili)</strong>, privat zusammengestellt und kostenlos veröffentlicht (entspricht CC BY 4.0, frei nutzbar bei Namensnennung; Bildrechte liegen bei den jeweiligen Fotografen). Aktuelle Version: <strong>{{ site.dataset.version }} Endfassung</strong>; <code>*</code> kennzeichnet Typusarten, (N) verweist auf die Nummern im Literaturverzeichnis.</p>
    <p>Hauptquellen: <em>Termitology</em> (白蚁学), <em>World Termite Chinese Name List</em> (世界白蚁中文名录), <em>Fauna Sinica</em> (中国动物志), <a href="https://www.termitologia.net/">termitologia.net</a>, <a href="http://organismnames.com/query.htm">organismnames.com</a>, <a href="https://www.gbif.org/">GBIF</a>; weitere Quellen am Ende der Checkliste.</p>
    <blockquote>{% if site.dataset.doi %}班奈特格林. (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》({{ site.dataset.version }} 版) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}班奈特格林. (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》({{ site.dataset.version }} 正式版). https://termite-extant-isoptera.org/{% endif %}</blockquote>
    {% if site.dataset.doi %}<p class="doi-line"><strong>Datensatz-DOI</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a> (Versions-DOI){% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a> (Konzept-DOI, verweist stets auf die neueste Version){% endif %} · <a href="{{ site.base_url }}/de/data/">Daten- und Feldbeschreibung</a> · <a href="{{ site.dataset.checklistbank_url }}">ChecklistBank-Datensatzseite</a> (<a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>)</p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>Austausch &amp; Literaturhinweise</h2>
    <p>Ergänzungen sind willkommen: neu beschriebene oder fehlende Taxa, Namensänderungen und Synonyme, Typusfundorte, Verbreitungsangaben sowie ältere chinesische Bezeichnungen und ihre Quellen. Bitte geben Sie Autor, Jahr, Zeitschrift bzw. Buchtitel, DOI oder Seitenzahl an; verwertbare Korrekturen fließen in die Checkliste und das Änderungsprotokoll ein.</p>
    <p><strong>QQ-Gruppe</strong>: „班奈特格林的主巢“ <code>952218784</code> (in QQ über die Gruppennummer suchen)</p>
    <p><strong>E-Mail</strong>: <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a></p>
    <p>Sie können auch direkt im <a href="{{ site.base_url }}/de/guestbook/">Gästebuch</a> schreiben oder den <a href="{{ site.base_url }}/changelog.atom">Atom-Feed des Änderungsprotokolls</a> abonnieren.</p>
    <p><strong>Hinweis zur Mehrsprachigkeit</strong>: Alle Sprachversionen dieser Website enthalten maschinell übersetzte Inhalte; der Autor kann lediglich die chinesische und die englische Fassung manuell prüfen. Bei Übersetzungs- oder Terminologiefehlern freuen wir uns über einen Hinweis per E-Mail oder im <a href="{{ site.base_url }}/de/guestbook/">Gästebuch</a>.</p>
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
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/de/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
