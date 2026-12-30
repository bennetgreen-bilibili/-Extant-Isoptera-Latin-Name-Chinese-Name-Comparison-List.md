---
layout: default
title: Divergences nomenclaturales et file de révision
description: "Comparaison nomenclaturale avec GBIF Backbone, Catalogue of Life et Blattodea Species File : synonymes, correspondances ambiguës, lacunes de couverture et export CSV."
lang: fr
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.11.21
keywords: [termites, Isoptera, catalogue, divergences nomenclaturales, révision taxonomique, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /fr/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="Fil d'Ariane"><a href="{{ site.base_url }}/fr/">Accueil</a> › <a href="{{ site.base_url }}/fr/list/">Catalogue</a> › Divergences nomenclaturales</nav>
<h1 class="ni-title">Divergences nomenclaturales et file de révision<span class="ni-title-alt" lang="zh-CN">命名差异与待核对</span></h1>
<p class="ni-lead">Cette page transforme les résultats mis en cache de l'appariement des noms entre ce catalogue et trois référentiels externes — GBIF Backbone, Catalogue of Life (ChecklistBank) et Blattodea Species File (BSF) — en une liste filtrable. Seules les entrées nécessitant une vérification humaine sont affichées : <b>{{ C.total }}</b> lignes couvrant <b>{{ C.species_with_issue }}</b> espèces/sous-espèces sur {{ C.species_total }} entrées du catalogue. Chaque <em>conflit de nom</em> est également résolu en une paire dotée d'une <strong>relation</strong> et d'une <strong>direction</strong> (<a href="#synonyms">paires avec relation et direction</a>) : {{ C.pairs_relation_synonym }} paires de synonymes contre {{ C.pairs_relation_combination }} différences de combinaison ; le nom receveur est le nom externe dans {{ C.pairs_direction_external }} paires, le nôtre dans {{ C.pairs_direction_site }} paires, et indécis dans {{ C.pairs_direction_disputed }} paires. {{ C.pairs_recorded }} paire(s) ont déjà été inscrites dans la <a href="#synonyms">section des synonymes juniors</a> de la fiche espèce du nom accepté. <strong>Rien ici ne modifie les données du catalogue</strong> ; les règles d'appariement sont documentées sur la <a href="{{ site.base_url }}/fr/data/">page données</a>.</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">Conflit de nom</span>la base externe traite notre nom comme synonyme et indique son nom accepté — décider s'il faut renommer, annoter ou conserver le nôtre.</span><span><span class="ni-badge is-match">Correspondance incertaine</span>correspondance floue ou plusieurs OTU candidates partagent le même nom, empêchant le script de trancher automatiquement.</span><span><span class="ni-badge is-gap">Lacune de couverture</span>seul un taxon supérieur correspond, le nom est absent ou introuvable dans le BSF — cela affecte les liens croisés.</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> lignes à vérifier</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> conflits de nom → {{ C.conflict_pairs }} paires</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> différences de combinaison</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> paires à direction indécise</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> paires enregistrées</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> correspondances incertaines</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> lacunes de couverture</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> taxons concernés</span><span class="ni-stat">Vérifié manuellement: <b>{{ C.manually_reviewed }}</b> (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="Lignes {a}–{b} sur {t}" data-text-page="Page {p} / {pages}" data-text-empty="Aucune ligne correspondante — essayez de réinitialiser les filtres.">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="Filtrer par type de problème">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">Tout {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">Conflits de nom {{ C.by_group.conflict }} ({{ C.conflict_pairs }} paires)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">Incertains {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">Lacunes {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">Source <select id="ni-source"><option value="all">Tout</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">Recherche <input type="search" id="ni-q" placeholder="Nom scientifique / nom chinois / nom externe / famille" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">Réinitialiser les filtres</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">Lignes 1–50 sur {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">Nom</th><th scope="col">Famille</th><th scope="col">Source</th><th scope="col">Type</th><th scope="col">Notice externe</th><th scope="col">Appariement</th><th scope="col">Notes</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/fr/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_latin }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">combinaison</span>{%- else -%}<span class="ni-badge is-conflict">synonyme</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">notre nom est le nom receveur</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">direction indécise</span>{%- elsif it.disputed -%} <span class="ni-badge">bases en désaccord</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">enregistré</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}rang supérieur uniquement{%- elsif it.kind == 'missing' -%}introuvable{%- elsif it.kind == 'fuzzy' -%}correspondance floue{%- else -%}ambigu{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">nom accepté{%- if it.accepted_slug %} <a href="{{ site.base_url }}/fr/species/{{ it.accepted_slug }}/" title="également présent dans ce catalogue"><i>{{ it.accepted }}</i></a><span class="ni-insite">aussi sur ce site</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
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
<noscript><p class="ni-noscript">Sans JavaScript, cette page affiche l'ensemble des {{ C.total }} lignes à la fois, sans filtrage ni pagination.</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">Chaque divergence en une paire : relation et direction <span class="ni-syn-title-alt" lang="zh-CN">名称差异逐对归并：关系与方向</span></h2>
<p class="ni-syn-lead">Les {{ C.by_group.conflict }} lignes de conflit de nom deviennent <b>{{ C.conflict_pairs }}</b> paires « notre nom ↔ nom accepté revendiqué par la base externe » (une même paire signalée par plusieurs bases ne compte qu'une fois). Deux points sont tranchés par paire : la <strong>relation</strong> — une épithète différente constitue un <em>synonyme</em> (<b>{{ C.pairs_relation_synonym }}</b> paires), tandis que la même espèce sous un autre genre est une <em>différence de combinaison</em> (<b>{{ C.pairs_relation_combination }}</b> paires) — et la <strong>direction</strong> — le nom receveur est le nom externe dans <b>{{ C.pairs_direction_external }}</b> paires, notre nom dans <b>{{ C.pairs_direction_site }}</b> paires et indécis dans <b>{{ C.pairs_direction_disputed }}</b> paires. La colonne « verdicts des bases » indique le verdict au rang espèce de chaque base sur notre nom (les correspondances de rang supérieur, floues ou introuvables ne votent pas).</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">Notre nom</th><th scope="col">Nom accepté externe</th><th scope="col">Relation</th><th scope="col">Direction (nom receveur)</th><th scope="col">Verdicts des bases</th><th scope="col">Enregistré</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/fr/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="cette notice dans la base externe">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/fr/species/{{ p.receiving.slug }}/">aussi sur ce site</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">combinaison</span>{%- else -%}<span class="ni-badge is-conflict">synonyme</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">bases en désaccord</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}le nom externe est le nom receveur{%- elsif p.direction == 'site' -%}notre nom est le nom receveur{%- else -%}indécis{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF synonyme</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF accepté</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL synonyme</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL accepté</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF synonyme</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF valide</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">enregistré</span>{%- elsif p.recordable -%}<span class="ni-badge">enregistrable</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">Règles : seuls les verdicts au <strong>rang espèce</strong> votent (les correspondances de genre/famille, floues ou « introuvable » ne comptent pas). Un <strong>synonyme</strong> implique une épithète différente — un nom réellement distinct ; une <strong>différence de combinaison</strong> désigne la même espèce placée dans un autre genre, ce qui n'est pas un synonyme. Dans ce dernier cas, GBIF place souvent le genre utilisé ici en synonymie d'un genre plus ancien et renvoie notre nom comme son « nom accepté », inversant facilement la direction — d'où la détermination de la direction par le vote des bases. Seules les paires « vrai synonyme + nom receveur externe + accord d'au moins deux bases taxonomiques » sont enregistrables (un avis contraire de GBIF apparaît comme « bases en désaccord » sans droit de veto) : <b>{{ C.pairs_recorded }}</b> paire(s) ont été ajoutées à la fiche espèce du nom accepté sous « Synonymes enregistrés depuis des référentiels externes » dans sa section des synonymes juniors (champs front-matter <code>authority_synonym_*</code>, indexés dans la recherche). Tout le reste — y compris les différences de combinaison et directions indécises — demeure une note de révision ; aucun nom n'est supprimé ici, et toute fusion formelle reste soumise à la littérature originale et à la classification du site.</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>Télécharger la liste complète en CSV ({{ C.total }} lignes)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>tableau relation/direction par paire ({{ C.conflict_pairs }} lignes)</a> · copie lisible par machine: <code>{{ site.base_url }}/data/name-issues.json</code></p>
<p class="ni-note-foot">Dates de cache : GBIF / Catalogue of Life {{ D.meta.cache_dates.authority | slice: 0, 10 }} ; Blattodea Species File {{ D.meta.cache_dates.bsf | slice: 0, 10 }}. Les lignes marquées appariement auto n'ont pas été vérifiées manuellement ({{ C.bsf_verified }} sur {{ C.species_total }} vérifiées). Cette page, incluant le tableau relation/direction et le statut d'enregistrement, est générée à partir des caches du dépôt par <code>.github/workflows/build_name_issues.py</code> et reconstruite à chaque mise à jour du catalogue ; les notices externes reflètent ce que ces bases rapportent actuellement.</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
