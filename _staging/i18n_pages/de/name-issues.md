---
layout: default
title: Namensabweichungen — Abgleich mit GBIF, CoL und BSF
description: "Namensabgleich der Checkliste mit GBIF Backbone, Catalogue of Life und Blattodea Species File: listet externe Synonyme, Zuordnungsmehrdeutigkeiten (Homonyme, Gattungswechsel) und Abdeckungslücken einzeln auf – filterbar nach Typ, Quelle und Stichwort sowie als CSV exportierbar."
lang: de
author: 班奈特格林
date: 2026-10-29
version: 2026.11.21
keywords: [Termiten, Isoptera, Checkliste, Namensabweichungen, taxonomischer Abgleich, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /de/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="Brotkrumennavigation"><a href="{{ site.base_url }}/de/">Startseite</a> › <a href="{{ site.base_url }}/de/list/">Checkliste</a> › Namensabweichungen und offene Prüfungen</nav>
<h1 class="ni-title">Namensabweichungen und offene Prüfungen<span class="ni-title-alt" lang="en">Name discrepancies and review queue</span></h1>
<p class="ni-lead">Diese Seite bündelt die vorhandenen Abgleichergebnisse „Website-Name vs. externe Autoritätsdatenbank“ als filterbare Liste: GBIF Backbone, Catalogue of Life (ChecklistBank) und Blattodea Species File (BSF). Aufgeführt sind nur Einträge, die manuelle Aufmerksamkeit erfordern – insgesamt <b>{{ C.total }}</b> Einträge zu <b>{{ C.species_with_issue }}</b> Arten/Unterarten (die Checkliste umfasst {{ C.species_total }} Einträge). Bei „Namensabweichungen“ wurden <b>Beziehung</b> und <b>Richtung des aufnehmenden Namens</b> paarweise bestimmt (Synonyme {{ C.pairs_relation_synonym }} Paare · Kombinationsunterschiede {{ C.pairs_relation_combination }} Paare; aufnehmender Name auf Seiten der externen Datenbank {{ C.pairs_direction_external }} Paare · auf Seiten dieser Website {{ C.pairs_direction_site }} Paare · offen {{ C.pairs_direction_disputed }} Paare), siehe unten unter <a href="#synonyms">Paarweise Zusammenführung der Namensabweichungen</a>; davon sind {{ C.pairs_recorded }} Paare bereits unter „Jüngere Synonyme“ auf der Seite des akzeptierten Namens ergänzt worden. <strong>Diese Seite weist nur auf Abweichungen hin und ändert keine taxonomischen Daten dieser Website</strong>; Zuordnungsregeln und Kriterien siehe <a href="{{ site.base_url }}/de/data/">Datenseite</a>, manueller Prüfablauf siehe <code>_tools/外部权威库与一致性核对.md</code>.</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">Namensabweichung</span>Die externe Datenbank führt den Website-Namen als Synonym und nennt ihren akzeptierten Namen – hier ist zu prüfen, ob umbenannt, ergänzt oder beibehalten wird.</span><span><span class="ni-badge is-match">Unsichere Zuordnung</span>Unscharfe Übereinstimmung (fuzzy) oder mehrere Kandidaten-OTUs in BSF für denselben Namen; automatisch nicht eindeutig entscheidbar, manuelle Prüfung nötig.</span><span><span class="ni-badge is-gap">Abdeckungslücke</span>Nur auf höherem Rang gefunden, in der externen Datenbank nicht enthalten oder in BSF nicht auffindbar – betrifft externe Verlinkungen und Querverweise.</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> offen zur Prüfung</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> Namensabweichungen → {{ C.conflict_pairs }} Paare</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> Paare Kombinationsunterschiede</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> Paare Richtung offen</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> Paare ergänzt</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> unsichere Zuordnung</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> Abdeckungslücken</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> betroffene Arten</span><span class="ni-stat">manuell geprüft <b>{{ C.manually_reviewed }}</b> Einträge (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="Einträge {a}–{b} von {t}" data-text-page="Seite {p} / {pages}" data-text-empty="Keine passenden Einträge; versuchen Sie, die Filter zurückzusetzen.">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="Nach Typ filtern">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">Alle {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">Namensabweichungen {{ C.by_group.conflict }} ({{ C.conflict_pairs }} Paare)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">Unsichere Zuordnung {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">Abdeckungslücken {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">Quelle <select id="ni-source"><option value="all">Alle</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">Suche <input type="search" id="ni-q" placeholder="Lateinischer Name / chinesischer Name / externer Name / Familie" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">Filter zurücksetzen</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">Einträge 1–50 von {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">Name</th><th scope="col">Familie</th><th scope="col">Quelle</th><th scope="col">Typ</th><th scope="col">Externer Eintrag</th><th scope="col">Zuordnung</th><th scope="col">Anmerkung</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/de/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_zh }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">Kombinationsunterschied</span>{%- else -%}<span class="ni-badge is-conflict">Synonym</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">Website-Name aufnehmend</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">Richtung offen</span>{%- elsif it.disputed -%} <span class="ni-badge">Richtung strittig</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">ergänzt</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}nur höherer Rang{%- elsif it.kind == 'missing' -%}nicht enthalten{%- elsif it.kind == 'fuzzy' -%}unscharfe Zuordnung{%- else -%}Zuordnung unsicher{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">akzeptierter Name {%- if it.accepted_slug %} <a href="{{ site.base_url }}/de/species/{{ it.accepted_slug }}/" title="Dieser Name ist auch in dieser Checkliste enthalten"><i>{{ it.accepted }}</i></a><span class="ni-insite">ebenfalls auf der Website</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">manuell geprüft</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">automatisch zugeordnet</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}{{ it.note }}{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>Keine passenden Einträge; versuchen Sie, die Filter zurückzusetzen.</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ Zurück</button><span id="ni-pageinfo" aria-current="true">Seite 1 / {{ ni_pages }}</span><button type="button" id="ni-next">Weiter ›</button></div>
</div>
<noscript><p class="ni-noscript">Ohne JavaScript werden alle {{ C.total }} Einträge auf einmal ohne Filterung und Seitenumbruch angezeigt.</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">Paarweise Zusammenführung der Namensabweichungen: Beziehung und Richtung <span class="ni-syn-title-alt" lang="en">Each discrepancy as one pair, with relation and direction</span></h2>
<p class="ni-syn-lead">Die folgende Tabelle fasst die {{ C.by_group.conflict }} „Namensabweichungen“ zu <b>{{ C.conflict_pairs }}</b> Paaren „Website-Name ↔ extern beanspruchter akzeptierter Name“ zusammen (ein Paar, das in mehreren Datenbanken erscheint, wird nur einmal gezählt) und bewertet zwei Eigenschaften: <strong>Beziehung</strong> — unterschiedliches Epitheton zählt als „Synonym“ (<b>{{ C.pairs_relation_synonym }}</b> Paare), dieselbe Art in anderer Gattung als „Kombinationsunterschied“ (<b>{{ C.pairs_relation_combination }}</b> Paare); <strong>Richtung</strong> — aufnehmender Name auf Seiten der externen Datenbank (<b>{{ C.pairs_direction_external }}</b> Paare), auf Seiten dieser Website (<b>{{ C.pairs_direction_site }}</b> Paare) oder Richtung offen (<b>{{ C.pairs_direction_disputed }}</b> Paare). Die Spalte „Datenbank-Urteile“ zeigt das Urteil jeder externen Datenbank auf Artebene (Treffer auf höherem Rang, unscharfe Zuordnung und fehlende Einträge zählen nicht als Stimme).</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">Website-Name</th><th scope="col">Extern beanspruchter akzeptierter Name</th><th scope="col">Beziehung</th><th scope="col">Richtung (aufnehmender Name)</th><th scope="col">Datenbank-Urteile</th><th scope="col">Ergänzt</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/de/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="Dieser Eintrag in der externen Datenbank">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/de/species/{{ p.receiving.slug }}/">ebenfalls auf der Website</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">Kombinationsunterschied</span>{%- else -%}<span class="ni-badge is-conflict">Synonym</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">Richtung strittig</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}externer Name aufnehmend{%- elsif p.direction == 'site' -%}Website-Name aufnehmend{%- else -%}Richtung offen{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF Synonym</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF akzeptiert</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL Synonym</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL akzeptiert</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF Synonym</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF gültig</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">ergänzt</span>{%- elsif p.recordable -%}<span class="ni-badge">ergänzbar</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">Entscheidungsregeln: Jede externe Datenbank wird nur nach ihrem Urteil auf <strong>Artebene</strong> gewertet (Treffer nur auf Gattungs-/Familienebene, unscharfe Zuordnung oder fehlender Eintrag zählen nicht). <strong>Synonym</strong> bezeichnet ein anderes Epitheton und damit tatsächlich einen anderen Namen; ein <strong>Kombinationsunterschied</strong> betrifft dieselbe Art in einer anderen Gattung und gilt nicht als Synonym – hier ordnet GBIF häufig eine Gattung der Checkliste einer älteren Gattung zu, sodass die Richtung leicht umgekehrt dargestellt wird und anhand der Datenbankstimmen geprüft wird. Nur Paare mit „echtem Synonym + externem Namen als aufnehmendem Namen + Übereinstimmung mindestens zweier taxonomischer Datenbanken“ sind ergänzbar (wenn GBIF den Namen noch als akzeptiert führt, wird lediglich „Richtung strittig“ vermerkt, ohne das Paar abzulehnen): Derzeit sind <b>{{ C.pairs_recorded }}</b> Paare auf der Seite des akzeptierten Namens unter <strong>„Nach externen Autoritätsdatenbanken ergänzte Synonyme“</strong> eingetragen (Front-Matter-Felder <code>authority_synonym_*</code>, auch über die Suche als Synonym auffindbar). Alle übrigen Einträge (einschließlich Kombinationsunterschieden und offener Richtung) dienen ausschließlich als Prüfhinweis; diese Checkliste löscht keine Namen – maßgeblich für eine formale Zusammenführung bleiben die Originalliteratur und das hiesige Klassifikationssystem.</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>Vollständige Liste als CSV herunterladen ({{ C.total }} Einträge)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>Paarweise Zusammenführung als CSV ({{ C.conflict_pairs }} Zeilen)</a> · Programmatischer Zugriff: <code>{{ site.base_url }}/de/data/name-issues.json</code></p>
<p class="ni-note-foot">Cache-Stand der Datenquellen: GBIF / Catalogue of Life erstellt am {{ D.meta.cache_dates.authority | slice: 0, 10 }}, Blattodea Species File erstellt am {{ D.meta.cache_dates.bsf | slice: 0, 10 }}. Von BSF wurden {{ C.bsf_verified }} / {{ C.species_total }} Einträge manuell geprüft; als „automatisch zugeordnet“ markierte Einträge dienen nur zur Orientierung. Diese Seite wird durch <code>.github/workflows/build_name_issues.py</code> aus dem Repository-Cache erzeugt (inkl. Beziehungs-/Richtungsbewertung und Ergänzungsstatus) und bei jeder Aktualisierung der Checkliste automatisch neu aufgebaut. Maßgeblich sind stets die aktuellen Angaben auf den jeweiligen externen Websites.</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
