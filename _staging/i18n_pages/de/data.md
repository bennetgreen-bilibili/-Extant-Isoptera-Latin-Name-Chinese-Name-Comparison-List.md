---
layout: default
title: Strukturierte Daten — JSON-Taxonomiebaum und Darwin Core
description: "Maschinenlesbare strukturierte JSON-Daten: data/index.json liefert den vollständigen taxonomischen Baum, die weiteren 22 Dateien sind nach Klade, Familie und Unterfamilie aufgeteilt (wissenschaftlicher Name, chinesischer Name, Autor, Typusfundort, Verbreitung); ergänzt durch Darwin Core Archive und DOI-archivierten Datensatz."
lang: de
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [Termiten, Isoptera, strukturierte Daten, JSON, Checkliste, Taxonomie, Termitidae]
permalink: /de/data/
---

# Strukturierte Daten

<p>Die maschinenlesbaren Daten dieser Website sind nach Taxa aufgeteilt; Einstiegspunkt ist <a href="{{ site.base_url }}/de/data/index.json"><code>data/index.json</code></a> (vollständiger taxonomischer Baum mit 6 Kladen, 13 Familien und 18 Unterfamilien sowie Dateiliste). Die folgenden <strong>22 JSON-Dateien</strong> können jeweils einzeln abgerufen und heruntergeladen werden.</p>

## Archivierter Datensatz und DOI

<p>Die gesamte Checkliste ist zusätzlich als zitierfähiges Archivpaket aufbereitet (<strong>3089 Einträge</strong>: CSV, Taxonomie-JSON, Synonym-Langtabelle, Literaturtabelle mit DataCite-4.6-Metadaten und CC BY 4.0-Lizenz):
<a href="{{ site.base_url }}/{{ site.dataset.archive_file }}"><code>{{ site.dataset.archive_file }}</code></a>.</p>

<ul>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-checklist.csv"><code>dataset/data/isoptera-checklist.csv</code></a> — 3089 Zeilen mit allen Taxa (inkl. chinesischem Namen, Typusfundort, Verbreitung und jüngeren Synonymen)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-taxonomy.json"><code>dataset/data/isoptera-taxonomy.json</code></a> — vollständiger taxonomischer Baum (Klade–Familie–Unterfamilie–Gattung–Art/Unterart)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-synonyms.csv"><code>dataset/data/isoptera-synonyms.csv</code></a> — Langtabelle der jüngeren Synonyme (inkl. Typusfundort, Abgleichstatus und Verweisspalten <code>localitySource</code> / <code>localityCounts</code>)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-counts.csv"><code>dataset/data/isoptera-counts.csv</code></a> — Anzahlen auf Familien- und Unterfamilienebene</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-references.csv"><code>dataset/data/isoptera-references.csv</code></a> — 77 Literaturangaben (sofern vorhanden mit DOI)</li>
  <li><a href="{{ site.base_url }}/dataset/datapackage.json"><code>datapackage.json</code></a> — Feldverzeichnis (Frictionless Data Package)</li>
  <li><a href="{{ site.base_url }}/dataset/datacite-metadata.xml"><code>datacite-metadata.xml</code></a> — DataCite-Metadatensatz</li>
  <li><a href="{{ site.base_url }}/dataset/README.md">Datensatzbeschreibung README</a> — Quellen, Methodik, Felder, Einschränkungen und Zitierweise</li>
</ul>

{% if site.dataset.checklistbank_url %}<p><strong>Hosting auf ChecklistBank</strong>: Das Darwin Core Archive dieser Checkliste wird zeitgleich auf ChecklistBank veröffentlicht, <a href="{{ site.dataset.checklistbank_url }}">Datensatzseite</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). Die Konzept-DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> verweist stets auf die neueste Version; die Versions-DOI <code>{{ site.dataset.checklistbank_version_doi }}</code> entspricht dem Import-Snapshot vom {{ site.dataset.checklistbank_version_date }}. Maschinenlesbare Metadaten-API: <a href="{{ site.dataset.checklistbank_api }}"><code>api.checklistbank.org/dataset/{{ site.dataset.checklistbank_key }}</code></a>.</p>{% endif %}

{% if site.dataset.doi %}<p><strong>DOI (Version {{ site.dataset.version }})</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% if site.dataset.concept_doi %}　<strong>Konzept-DOI (verweist stets auf die neueste Version)</strong>: <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a>{% endif %}</p>

<p><strong>Zitierformat (APA)</strong>: 班奈特格林. (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》({{ site.dataset.version }} 版) [Data set]. {{ site.dataset.publisher }}. <a href="https://doi.org/{{ site.dataset.doi }}">https://doi.org/{{ site.dataset.doi }}</a></p>{% else %}<p><strong>Zitierformat (APA)</strong>: 班奈特格林. (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》({{ site.dataset.version }} 版) [Data set]. <a href="{{ site.base_url }}/">{{ site.base_url }}/</a></p>

<p>Das Archivpaket ist bereits für die DOI-Archivierung vorbereitet (README, DataCite-Metadaten, CC BY 4.0-Lizenz und SHA-256-Prüfsummen); nach der Vergabe einer dauerhaften DOI wird diese hier und im Seitenfuß angezeigt.</p>{% endif %}

{% include citation.html %}


## Nach Klade / Familie

<ul>
  <li><a href="{{ site.base_url }}/de/data/mastotermitidae.json"><strong>Mastotermitidae</strong></a> — 1 Gattung · 1 Art</li>
  <li><a href="{{ site.base_url }}/de/data/teletisoptera.json"><strong>Teletisoptera</strong> (Archotermopsidae / Hodotermitidae / Hodotermopsidae / Stolotermitidae)</a> — 4 Familien · 8 Gattungen · 37 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/kalotermitidae.json"><strong>Kalotermitidae</strong></a> — 23 Gattungen · 480 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/neoisoptera-excl-termitidae.json"><strong>Neoisoptera excl. Termitidae</strong> (Psammotermitidae / Rhinotermitidae / Serritermitidae / Stylotermitidae / Termitogetonidae / Heterotermitidae)</a> — 6 Familien · 14 Gattungen · 359 Arten</li>
</ul>

## Termitidae (18 Unterfamilien · einzelne Dateien)

<ul>
  <li><a href="{{ site.base_url }}/de/data/termitidae/amitermitinae.json">Amitermitinae</a> — 14 Gattungen · 194 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/apicotermitinae.json">Apicotermitinae</a> — 68 Gattungen · 241 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/crepititermitinae.json">Crepititermitinae</a> — 1 Gattung · 1 Art</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/cubitermitinae.json">Cubitermitinae</a> — 28 Gattungen · 149 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/cylindrotermitinae.json">Cylindrotermitinae</a> — 2 Gattungen · 9 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/engelitermitinae.json">Engelitermitinae</a> — 1 Gattung · 1 Art</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/foraminitermitinae.json">Foraminitermitinae</a> — 3 Gattungen · 10 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/forficulitermitinae.json">Forficulitermitinae</a> — 1 Gattung · 1 Art</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/macrotermitinae.json">Macrotermitinae</a> — 12 Gattungen · 373 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/microcerotermitinae.json">Microcerotermitinae</a> — 2 Gattungen · 150 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/mirocapritermitinae.json">Mirocapritermitinae</a> — 14 Gattungen · 135 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/nasutitermitinae.json">Nasutitermitinae</a> — 81 Gattungen · 606 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/neocapritermitinae.json">Neocapritermitinae</a> — 3 Gattungen · 20 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/promirotermitinae.json">Promirotermitinae</a> — 2 Gattungen · 39 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/protohamitermitinae.json">Protohamitermitinae</a> — 2 Gattungen · 2 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/sphaerotermitinae.json">Sphaerotermitinae</a> — 1 Gattung · 1 Art</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/syntermitinae.json">Syntermitinae</a> — 22 Gattungen · 105 Arten</li>
  <li><a href="{{ site.base_url }}/de/data/termitidae/termitinae.json">Termitinae</a> — 23 Gattungen · 107 Arten</li>
</ul>

## Suchindizes und programmatischer Zugriff

<ul>
  <li><a href="{{ site.base_url }}/search-index.json"><code>search-index.json</code></a> — Checklisten-Suchindex (Pinyin / Langzeichen / jüngere Synonyme, inkl. Familienfeld; erzeugt durch <code>build_search_index.py</code>)</li>
  <li><a href="{{ site.base_url }}/de/api/"><strong>API v1</strong></a> — schreibgeschützte JSON-Schnittstelle: <a href="{{ site.base_url }}/de/api/v1/names.json"><code>api/v1/names.json</code></a> enthält 11.486 Namensschlüssel (wissenschaftliche Namen, chinesische Namen, jüngere Synonyme, Gattungen/Familien, liefert <code>match</code> und Mehrdeutigkeitskandidaten), <a href="{{ site.base_url }}/de/api/v1/species/coptotermes-formosanus.json"><code>api/v1/species/&lt;slug&gt;.json</code></a> liefert den Datensatz einer einzelnen Art/Unterart; Details siehe <a href="{{ site.base_url }}/de/api/">API-Dokumentation</a>, maschinenlesbare Endpunktliste unter <a href="{{ site.base_url }}/de/api/v1/index.json"><code>index.json</code></a>.</li>
  <li><a href="{{ site.base_url }}/de/data/name-issues.json"><code>data/name-issues.json</code></a> — Liste der Namensabweichungen und offenen Prüfungen (drei Problemkategorien, Links zu externen Einträgen, Zuordnungssicherheit; <code>synonym_pairs</code> führt paarweise die Beziehung zwischen Website-Name und extern akzeptiertem Namen auf, <code>species_authority</code> dient zur Rückwärtssuche auf Artenseiten; identischer Inhalt als <a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv">CSV</a> und <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv">paarweise CSV</a>)</li>
  <li><a href="{{ site.base_url }}/sitemap.txt">sitemap.txt</a> — URL-Liste der gesamten Website (eine absolute URL pro Zeile)</li>
  <li>Feeds: <a href="{{ site.base_url }}/feed.xml">feed.xml (Atom)</a> · <a href="{{ site.base_url }}/feed.json">feed.json (JSON Feed)</a> · <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Änderungsprotokoll)</a></li>
  <li>Suchintegration: <a href="{{ site.base_url }}/opensearch.xml">opensearch.xml</a> (ermöglicht das Hinzufügen dieser Website als Suchmaschine im Browser; Such-URL <code>/de/search/?q=…</code>)</li>
</ul>

<h2 id="authority">Abgleich mit externen Autoritätsdatenbanken</h2>

<p>Der Abschnitt „Weitere Datenbanken“ auf jeder Artenseite wird durch <code>.github/workflows/build_authority_links.py</code> über Abfragen an die
<a href="https://api.gbif.org/v1/species/match">GBIF Backbone API</a>, die
<a href="https://api.checklistbank.org/">Catalogue of Life ChecklistBank API</a> und
<a href="https://query.wikidata.org/">Wikidata SPARQL</a> (P225 Taxonname) erzeugt; er liefert ausschließlich externe Links und Konsistenzhinweise und <strong>verändert keinerlei taxonomische Daten dieser Website</strong>.
{%- if site.data.authority_links %}{%- assign A = site.data.authority_links %}{%- assign C = A.meta.counts %}
Aktueller Cache (Abrufdatum {{ A.meta.generated | slice: 0, 10 }}): von <strong>{{ C.total }}</strong> wissenschaftlichen Namen sind <strong>{{ C.gbif_linked }}</strong> mit GBIF verlinkbar (akzeptiert {{ C.gbif_accepted }}, Synonym {{ C.gbif_synonym }}), <strong>{{ C.col_linked }}</strong> mit Catalogue of Life und <strong>{{ C.wikidata }}</strong> mit Wikidata; <strong>{{ C.consistent }}</strong> stimmen vollständig mit beiden akzeptierten Namen überein, <strong>{{ C.flagged }}</strong> tragen einen Hinweis.{%- endif %}</p>

<ul>
  <li><a href="{{ site.base_url }}/downloads/isoptera-authority-crossref.csv"><code>isoptera-authority-crossref.csv</code></a> — Konsistenz-Abgleichtabelle (listet für jeden Eintrag ID, Status, akzeptierten Namen, Wikidata-QID und Abweichungsmarkierung von GBIF / Catalogue of Life) zum Download und zur eigenen Prüfung</li>
  <li>Verlinkungsregeln: GBIF-Links werden nur bei <code>matchType=EXACT</code> (oder FUZZY mit confidence ≥ 95) und Rang Art/Unterart gesetzt, um Treffer auf Gattungsebene oder unsichere Zuordnungen zu vermeiden; Links zu Catalogue of Life verweisen auf die Name-Usage-Seite in ChecklistBank.</li>
  <li>Abgleich mit dem Weltkatalog: Blattodea Species File (<a href="https://cockroach.speciesfile.org">cockroach.speciesfile.org</a>, einschließlich des früheren Isoptera Species File, erstellt mit TaxonWorks / TaxonPages){% if site.data.bsf_links %}{% assign B = site.data.bsf_links.meta.counts %} — automatisch zugeordnet: <strong>{{ B.valid }}</strong> gültige Namen, <strong>{{ B.synonym }}</strong> Synonyme; offen für manuelle Prüfung bzw. nicht enthalten: <strong>{{ B.ambiguous }}</strong> / <strong>{{ B.missing }}</strong>. Automatische Zuordnungen werden auf Artenseiten als „automatisch zugeordnet“ markiert und erst nach manueller Prüfung als „manuell geprüft“ ausgewiesen; Ablauf siehe <code>_tools/bsf对照/操作说明.md</code> im Repository{% endif %}</li>
  <li>Strukturierte Daten: Artenseiten enthalten zudem schema.org <code>Taxon</code> + <code>BreadcrumbList</code> JSON-LD mit <code>sameAs</code>-Verweisen auf die genannten externen Datenbanken und <code>isPartOf</code> auf das Dataset-Objekt dieser Website.</li>
  <li><a href="{{ site.base_url }}/de/data/references.json"><code>data/references.json</code></a> — mit Crossref angereicherte Metadaten der 77 Literaturangaben (DOI, bibliografische Crossref-Felder, Zitierformate GB/T 7714 / APA / Vancouver sowie BibTeX / RIS / CSL-JSON).</li>
</ul>
