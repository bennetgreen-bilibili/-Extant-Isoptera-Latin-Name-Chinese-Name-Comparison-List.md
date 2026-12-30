---
layout: default
title: Namensabweichungen und Prüfwarteschlange
description: "Namensabgleich mit GBIF Backbone, Catalogue of Life und Blattodea Species File: Synonyme, unsichere Zuordnungen, Abdeckungslücken und CSV-Export."
lang: de
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.11.21
keywords: [Termiten, Isoptera, Checkliste, Namensabweichungen, taxonomische Prüfung, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /de/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="Brotkrümelnavigation"><a href="{{ site.base_url }}/de/">Startseite</a> › <a href="{{ site.base_url }}/de/list/">Checkliste</a> › Namensabweichungen</nav>
<h1 class="ni-title">Namensabweichungen und Prüfwarteschlange<span class="ni-title-alt" lang="zh-CN">命名差异与待核对</span></h1>
<p class="ni-lead">Diese Seite bereitet die zwischengespeicherten Ergebnisse des Namensabgleichs zwischen dieser Checkliste und drei externen Referenzdatenbanken — GBIF Backbone, Catalogue of Life (ChecklistBank) und Blattodea Species File (BSF) — als filterbare Liste auf. Angezeigt werden ausschließlich Einträge mit manuellem Prüfbedarf: <b>{{ C.total }}</b> Zeilen zu <b>{{ C.species_with_issue }}</b> Arten/Unterarten von insgesamt {{ C.species_total }} Einträgen der Checkliste. Jeder <em>Namenskonflikt</em> wird zudem zu einem Paar mit <strong>Beziehung</strong> und <strong>Richtung</strong> zusammengeführt (<a href="#synonyms">Paare mit Beziehung und Richtung</a>): {{ C.pairs_relation_synonym }} Synonympaare gegenüber {{ C.pairs_relation_combination }} Kombinationsunterschieden; der aufnehmende Name ist in {{ C.pairs_direction_external }} Paaren der externe Name, in {{ C.pairs_direction_site }} Paaren unserer und in {{ C.pairs_direction_disputed }} Paaren unentschieden. {{ C.pairs_recorded }} Paar(e) wurden bereits im <a href="#synonyms">Abschnitt der jüngeren Synonyme</a> auf der Artseite des akzeptierten Namens eingetragen. <strong>Nichts hier ändert die Daten der Checkliste</strong>; die Abgleichregeln sind auf der <a href="{{ site.base_url }}/de/data/">Datenseite</a> dokumentiert.</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">Namenskonflikt</span>die externe Datenbank führt unseren Namen als Synonym und nennt einen anderen akzeptierten Namen — entscheiden, ob umbenennen, anmerken oder beibehalten.</span><span><span class="ni-badge is-match">Unsichere Zuordnung</span>unscharfe Übereinstimmung oder mehrere Kandidaten-OTUs teilen den Namen, sodass das Skript nicht automatisch entscheiden kann.</span><span><span class="ni-badge is-gap">Abdeckungslücke</span>nur ein höheres Taxon passt, der Name fehlt oder ist im BSF nicht vorhanden — dies betrifft Querverweise.</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> Zeilen zur Prüfung</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> Namenskonflikte → {{ C.conflict_pairs }} Paare</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> Kombinationsunterschiede</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> Paare mit offener Richtung</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> Paare erfasst</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> unsichere Zuordnungen</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> Abdeckungslücken</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> betroffene Taxa</span><span class="ni-stat">Manuell geprüft: <b>{{ C.manually_reviewed }}</b> (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="Zeilen {a}–{b} von {t}" data-text-page="Seite {p} / {pages}" data-text-empty="Keine passenden Zeilen — versuchen Sie, die Filter zurückzusetzen.">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="Nach Problemtyp filtern">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">Alle {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">Namenskonflikte {{ C.by_group.conflict }} ({{ C.conflict_pairs }} Paare)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">Unsicher {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">Lücken {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">Quelle <select id="ni-source"><option value="all">Alle</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">Suche <input type="search" id="ni-q" placeholder="Wissenschaftlicher Name / chinesischer Name / externer Name / Familie" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">Filter zurücksetzen</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">Zeilen 1–50 von {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">Name</th><th scope="col">Familie</th><th scope="col">Quelle</th><th scope="col">Typ</th><th scope="col">Externer Eintrag</th><th scope="col">Abgleich</th><th scope="col">Hinweise</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/de/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_latin }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">Kombination</span>{%- else -%}<span class="ni-badge is-conflict">Synonym</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">unser Name ist aufnehmend</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">Richtung offen</span>{%- elsif it.disputed -%} <span class="ni-badge">Datenbanken uneinig</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">erfasst</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}nur höherer Rang{%- elsif it.kind == 'missing' -%}nicht gefunden{%- elsif it.kind == 'fuzzy' -%}unscharf{%- else -%}mehrdeutig{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">akzeptierter Name{%- if it.accepted_slug %} <a href="{{ site.base_url }}/de/species/{{ it.accepted_slug }}/" title="ebenfalls in dieser Checkliste geführt"><i>{{ it.accepted }}</i></a><span class="ni-insite">auch hier geführt</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">geprüft</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">automatisch</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}<span lang="zh-CN">{{ it.note }}</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>Keine passenden Zeilen — versuchen Sie, die Filter zurückzusetzen.</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ Zurück</button><span id="ni-pageinfo" aria-current="true">Seite 1 / {{ ni_pages }}</span><button type="button" id="ni-next">Weiter ›</button></div>
</div>
<noscript><p class="ni-noscript">Ohne JavaScript zeigt diese Seite alle {{ C.total }} Zeilen auf einmal, ohne Filterung oder Seitenumbruch.</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">Jede Abweichung als ein Paar: Beziehung und Richtung <span class="ni-syn-title-alt" lang="zh-CN">名称差异逐对归并：关系与方向</span></h2>
<p class="ni-syn-lead">Die {{ C.by_group.conflict }} Konfliktzeilen ergeben <b>{{ C.conflict_pairs }}</b> Paare „unser Name ↔ extern angegebener akzeptierter Name“ (dasselbe Paar aus mehreren Datenbanken zählt einfach). Pro Paar werden zwei Merkmale bestimmt: die <strong>Beziehung</strong> — ein abweichendes Epitheton ist ein <em>Synonym</em> (<b>{{ C.pairs_relation_synonym }}</b> Paare), dieselbe Art in einer anderen Gattung dagegen ein <em>Kombinationsunterschied</em> (<b>{{ C.pairs_relation_combination }}</b> Paare) — sowie die <strong>Richtung</strong> — der aufnehmende Name ist in <b>{{ C.pairs_direction_external }}</b> Paaren der externe Name, in <b>{{ C.pairs_direction_site }}</b> Paaren unserer und in <b>{{ C.pairs_direction_disputed }}</b> Paaren unentschieden. Die Spalte „Datenbank-Urteile“ zeigt das Urteil jeder Datenbank auf Artebene zu unserem Namen (Treffer nur höherer Ränge, unscharfe Treffer und „nicht gefunden“ stimmen nicht ab).</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">Unser Name</th><th scope="col">Extern akzeptierter Name</th><th scope="col">Beziehung</th><th scope="col">Richtung (aufnehmender Name)</th><th scope="col">Datenbank-Urteile</th><th scope="col">Erfasst</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/de/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="dieser Eintrag in der externen Datenbank">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/de/species/{{ p.receiving.slug }}/">auch hier geführt</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">Kombination</span>{%- else -%}<span class="ni-badge is-conflict">Synonym</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">Datenbanken uneinig</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}externer Name ist aufnehmend{%- elsif p.direction == 'site' -%}unser Name ist aufnehmend{%- else -%}unentschieden{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF Synonym</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF akzeptiert</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL Synonym</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL akzeptiert</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF Synonym</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF gültig</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">erfasst</span>{%- elsif p.recordable -%}<span class="ni-badge">erfassbar</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">Regeln: Nur Urteile auf <strong>Artebene</strong> zählen (Gattungs-/Familientreffer, unscharfe Treffer und „nicht gefunden“ bleiben außen vor). Ein <strong>Synonym</strong> bedeutet ein anderes Epitheton — also einen wirklich anderen Namen; ein <strong>Kombinationsunterschied</strong> bezeichnet dieselbe Art in einer anderen Gattung und ist kein Synonym. Im letzteren Fall zieht GBIF die hier verwendete Gattung oft in eine ältere ein und meldet unseren Namen als deren „akzeptierten Namen“, wodurch sich die Richtung leicht umkehrt — daher entscheiden die Datenbankstimmen über die Richtung. Nur Paare aus „echtem Synonym + externem aufnehmendem Namen + Übereinstimmung von mindestens zwei taxonomischen Datenbanken“ sind erfassbar (ein abweichendes GBIF-Urteil erscheint als „Datenbanken uneinig“ und blockiert nicht): <b>{{ C.pairs_recorded }}</b> Paar(e) wurden auf der Artseite des akzeptierten Namens unter „Aus externen Referenzdatenbanken erfasste Synonyme“ im Abschnitt der jüngeren Synonyme eingetragen (Front-Matter-Felder <code>authority_synonym_*</code>, ebenfalls durchsuchbar). Alles Übrige — einschließlich Kombinationsunterschieden und offener Richtungen — bleibt Prüfhinweis; hier wird kein Name gelöscht, und jede formelle Zusammenführung folgt weiterhin der Originalliteratur und der hier verwendeten Systematik.</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>Vollständige Liste als CSV herunterladen ({{ C.total }} Zeilen)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>Paar-Tabelle zu Beziehung/Richtung ({{ C.conflict_pairs }} Zeilen)</a> · maschinenlesbare Kopie: <code>{{ site.base_url }}/data/name-issues.json</code></p>
<p class="ni-note-foot">Cache-Daten: GBIF / Catalogue of Life {{ D.meta.cache_dates.authority | slice: 0, 10 }}; Blattodea Species File {{ D.meta.cache_dates.bsf | slice: 0, 10 }}. Als automatisch markierte Zeilen wurden nicht manuell geprüft ({{ C.bsf_verified }} von {{ C.species_total }} geprüft). Diese Seite samt Beziehungs-/Richtungstabelle und Erfassungsstatus wird aus den Repository-Caches durch <code>.github/workflows/build_name_issues.py</code> erzeugt und bei jeder Aktualisierung der Checkliste neu erstellt; die angezeigten externen Einträge spiegeln den jeweiligen Stand dieser Datenbanken wider.</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
