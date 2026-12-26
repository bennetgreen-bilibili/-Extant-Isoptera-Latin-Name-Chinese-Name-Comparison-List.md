---
layout: default
title: Divergences de noms et file de vérification
description: "Comparaison au niveau des noms avec GBIF Backbone, Catalogue of Life et Blattodea Species File : synonymes, correspondances ambiguës et lacunes de couverture, export CSV."
lang: fr
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.11.21
keywords: [termites, Isoptera, liste, divergences de noms, révision taxonomique, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /fr/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="Fil d'Ariane"><a href="{{ site.base_url }}/fr/">Accueil</a> › <a href="{{ site.base_url }}/fr/list/">Liste</a> › Divergences de noms</nav>
<h1 class="ni-title">Divergences de noms et file de vérification<span class="ni-title-alt" lang="zh-CN">命名差异与待核对</span></h1>
<p class="ni-lead">Cette page présente sous forme de liste filtrable les résultats en cache de l'appariement des noms entre cette liste et trois autorités externes — GBIF Backbone, Catalogue of Life (ChecklistBank) et Blattodea Species File (BSF). Seules les entrées nécessitant une attention humaine sont affichées : <b>{{ C.total }}</b> lignes couvrant <b>{{ C.species_with_issue }}</b> espèces/sous-espèces sur {{ C.species_total }} enregistrements de la liste. Chaque <em>divergence de nom</em> est également résolue en une paire dotée d'une <strong>relation</strong> et d'un <strong>sens</strong> (<a href="#synonyms">paires avec relation et sens</a>) : {{ C.pairs_relation_synonym }} paires de synonymes contre {{ C.pairs_relation_combination }} différences de combinaison ; le nom retenu est le nom externe dans {{ C.pairs_direction_external }} paires, le nôtre dans {{ C.pairs_direction_site }} paires, et indécis dans {{ C.pairs_direction_disputed }} paires. {{ C.pairs_recorded }} paire(s) ont déjà été inscrites dans la <a href="#synonyms">section des synonymes récents</a> de la fiche de l'espèce acceptée. <strong>Rien ici ne modifie les données de la liste</strong> ; les règles d'appariement sont documentées sur la <a href="{{ site.base_url }}/fr/data/">page des données</a>.</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">Divergence de nom</span>la base externe traite notre nom comme un synonyme et indique son nom accepté — à décider s'il faut renommer, annoter ou conserver le nôtre.</span><span><span class="ni-badge is-match">Correspondance incertaine</span>correspondance floue ou plusieurs taxons candidats partageant le même nom, empêchant le script de trancher automatiquement.</span><span><span class="ni-badge is-gap">Lacune de couverture</span>seul un rang supérieur correspond, le nom est absent ou introuvable dans BSF — ce qui affecte les liens croisés.</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> lignes à vérifier</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> divergences → {{ C.conflict_pairs }} paires</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> différences de combinaison</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> paires à sens indécis</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> paires enregistrées</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> correspondances incertaines</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> lacunes de couverture</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> taxons concernés</span><span class="ni-stat">Vérifiés manuellement : <b>{{ C.manually_reviewed }}</b> (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="Lignes {a}–{b} sur {t}" data-text-page="Page {p} / {pages}" data-text-empty="Aucune ligne correspondante — essayez de réinitialiser les filtres.">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="Filtrer par type">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">Tout {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">Divergences {{ C.by_group.conflict }} ({{ C.conflict_pairs }} paires)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">Incertains {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">Lacunes {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">Source <select id="ni-source"><option value="all">Toutes</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">Recherche <input type="search" id="ni-q" placeholder="Nom scientifique / nom chinois / nom externe / famille" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">Réinitialiser</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">Lignes 1–50 sur {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">Nom</th><th scope="col">Famille</th><th scope="col">Source</th><th scope="col">Type</th><th scope="col">Enregistrement externe</th><th scope="col">Correspondance</th><th scope="col">Notes</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/fr/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_latin }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">combinaison</span>{%- else -%}<span class="ni-badge is-conflict">synonyme</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">notre nom est retenu</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">sens indécis</span>{%- elsif it.disputed -%} <span class="ni-badge">désaccord entre bases</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">enregistré</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}rang supérieur seul{%- elsif it.kind == 'missing' -%}introuvable{%- elsif it.kind == 'fuzzy' -%}correspondance floue{%- else -%}ambigu{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">nom accepté {%- if it.accepted_slug %} <a href="{{ site.base_url }}/fr/species/{{ it.accepted_slug }}/" title="également listé ici"><i>{{ it.accepted }}</i></a><span class="ni-insite">aussi sur le site</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">vérifié</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">appariement auto</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}<span lang="zh-CN">{{ it.note }}</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>Aucune ligne correspondante — essayez de réinitialiser les filtres.</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ Précédent</button><span id="ni-pageinfo" aria-current="true">Page 1 / {{ ni_pages }}</span><button type="button" id="ni-next">Suivant ›</button></div>
</div>
<noscript><p class="ni-noscript">Sans JavaScript, cette page affiche toutes les {{ C.total }} lignes d'un coup, sans filtrage ni pagination.</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">Chaque divergence par paire : relation et sens <span class="ni-syn-title-alt" lang="zh-CN">名称差异逐对归并：关系与方向</span></h2>
<p class="ni-syn-lead">Les {{ C.by_group.conflict }} lignes de divergence de noms forment <b>{{ C.conflict_pairs }}</b> paires « notre nom ↔ nom accepté revendiqué par la base externe » (une même paire signalée par plusieurs bases ne compte qu'une fois). Deux éléments sont déterminés par paire : la <strong>relation</strong> — une épithète différente constitue un <em>synonyme</em> (<b>{{ C.pairs_relation_synonym }}</b> paires), tandis que la même espèce sous un genre différent constitue une <em>différence de combinaison</em> (<b>{{ C.pairs_relation_combination }}</b> paires) — et le <strong>sens</strong> — le nom retenu est le nom externe dans <b>{{ C.pairs_direction_external }}</b> paires, le nôtre dans <b>{{ C.pairs_direction_site }}</b> paires, et indécis dans <b>{{ C.pairs_direction_disputed }}</b> paires. La colonne « verdicts des bases » indique l'avis de chaque base au niveau de l'espèce sur notre nom (les correspondances de rang supérieur, floues ou introuvables ne votent pas).</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">Notre nom</th><th scope="col">Nom accepté revendiqué en externe</th><th scope="col">Relation</th><th scope="col">Sens (nom retenu)</th><th scope="col">Verdicts des bases</th><th scope="col">Enregistré</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/fr/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="cet enregistrement dans la base externe">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/fr/species/{{ p.receiving.slug }}/">aussi sur le site</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">combinaison</span>{%- else -%}<span class="ni-badge is-conflict">synonyme</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">désaccord entre bases</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}le nom externe est retenu{%- elsif p.direction == 'site' -%}notre nom est retenu{%- else -%}indécis{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF synonyme</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF accepté</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL synonyme</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL accepté</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF synonyme</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF valide</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">enregistré</span>{%- elsif p.recordable -%}<span class="ni-badge">enregistrable</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">Règles : seuls les verdicts au <strong>niveau de l'espèce</strong> votent (les correspondances genre/famille, floues et « introuvable » sont exclues). Un <strong>synonyme</strong> correspond à une épithète différente — un nom réellement distinct ; une <strong>différence de combinaison</strong> désigne la même espèce placée dans un autre genre, ce qui n'est pas un synonyme. Dans ce second cas, GBIF place souvent le genre utilisé ici en synonymie d'un genre plus ancien et signale notre nom comme « nom accepté », inversant facilement le sens — c'est pourquoi le sens est déterminé par le vote des bases. Seules les paires réunissant « vrai synonyme + nom externe retenu + accord d'au moins deux bases taxonomiques » sont enregistrables (un avis contraire de GBIF est affiché comme « désaccord entre bases » sans veto) : <b>{{ C.pairs_recorded }}</b> paire(s) ont été inscrites sur la fiche de l'espèce acceptée sous « Synonymes enregistrés auprès d'autorités externes » dans la section des synonymes récents (champs d'en-tête <code>authority_synonym_*</code>, également indexés dans la recherche). Tout le reste — y compris les différences de combinaison et les sens indécis — reste une note de vérification ; aucun nom n'est supprimé ici, et toute fusion formelle suit la littérature originale et la classification retenue.</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>Télécharger la liste complète en CSV ({{ C.total }} lignes)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>table relation/sens par paires ({{ C.conflict_pairs }} lignes)</a> · copie lisible par machine : <code>{{ site.base_url }}/fr/data/name-issues.json</code></p>
<p class="ni-note-foot">Dates des caches : GBIF / Catalogue of Life {{ D.meta.cache_dates.authority | slice: 0, 10 }} ; Blattodea Species File {{ D.meta.cache_dates.bsf | slice: 0, 10 }}. Les lignes marquées « appariement auto » n'ont pas été vérifiées par un humain ({{ C.bsf_verified }} sur {{ C.species_total }} vérifiées). Cette page, y compris la table relation/sens et le statut d'enregistrement, est générée à partir des caches du dépôt par <code>.github/workflows/build_name_issues.py</code> et reconstruite à chaque mise à jour de la liste ; les enregistrements externes affichés correspondent aux données actuelles de ces bases.</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
