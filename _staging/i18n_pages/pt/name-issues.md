---
layout: default
title: "Divergências nomenclaturais: comparação com GBIF, CoL e BSF"
description: "Comparação em nível de nome entre a lista e GBIF Backbone, Catalogue of Life e Blattodea Species File: sinônimos externos, ambiguidades de correspondência (homônimos, transferências de gênero) e lacunas de cobertura, filtráveis por categoria, fonte e palavra-chave e exportáveis em CSV.｜Lista de térmitas: Isoptera viventes com 13 famílias, 326 gêneros, 3021 espécies e 68 subespécies."
lang: pt
author: 班奈特格林
date: 2026-10-29
version: 2026.11.21
keywords: [térmitas, Isoptera, lista taxonômica, divergências nomenclaturais, verificação taxonômica, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /pt/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="Navegação estrutural"><a href="{{ site.base_url }}/pt/">Início</a> › <a href="{{ site.base_url }}/pt/list/">Lista</a> › Divergências nomenclaturais e pendências</nav>
<h1 class="ni-title">Divergências nomenclaturais e pendências<span class="ni-title-alt" lang="en">Name discrepancies and review queue</span></h1>
<p class="ni-lead">Esta página reúne os resultados da comparação «nome neste site vs. bases autoritativas externas» em uma lista filtrável: GBIF Backbone, Catalogue of Life (ChecklistBank) e Blattodea Species File (BSF). Apenas os itens que exigem atenção manual são listados — total de <b>{{ C.total }}</b> registros envolvendo <b>{{ C.species_with_issue }}</b> espécies/subespécies (de {{ C.species_total }} registros na lista). As «divergências de nome» já tiveram sua <b>relação</b> e <b>direção do nome aceito</b> avaliadas em pares (sinônimos: {{ C.pairs_relation_synonym }} pares · diferenças de combinação: {{ C.pairs_relation_combination }} pares; nome aceito na base externa: {{ C.pairs_direction_external }} pares · neste site: {{ C.pairs_direction_site }} pares · pendente: {{ C.pairs_direction_disputed }} pares), veja <a href="#synonyms">divergências consolidadas em pares</a> no final da página; destes, {{ C.pairs_recorded }} pares já foram adicionados à seção «sinônimos juniores» da página da espécie aceita. <strong>Esta página apenas sinaliza divergências e não altera dados taxonômicos do site</strong>; consulte regras de correspondência na <a href="{{ site.base_url }}/pt/data/">página de dados</a> e o fluxo de revisão manual em <code>_tools/外部权威库与一致性核对.md</code>.</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">Divergência de nome</span>A base externa trata o nome deste site como sinônimo e indica outro nome aceito — exige decidir se deve renomear, anotar ou manter.</span><span><span class="ni-badge is-match">Correspondência incerta</span>Correspondência aproximada ou múltiplos OTUs candidatos no BSF para o mesmo nome científico; requer revisão manual.</span><span><span class="ni-badge is-gap">Lacuna de cobertura</span>Correspondência apenas em categoria superior, ausente na base externa ou não encontrado no BSF — afeta links externos e referências cruzadas.</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> pendências</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> divergências → {{ C.conflict_pairs }} pares</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> diferenças de combinação</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> direções pendentes</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> já registrados</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> correspondências incertas</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> lacunas de cobertura</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> espécies envolvidas</span><span class="ni-stat">Revisados manualmente: <b>{{ C.manually_reviewed }}</b> (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="Registros {a}–{b} de {t}" data-text-page="Página {p} / {pages}" data-text-empty="Nenhum registro correspondente. Tente limpar os filtros.">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="Filtrar por tipo">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">Todos {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">Divergências {{ C.by_group.conflict }} ({{ C.conflict_pairs }} pares)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">Incertos {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">Lacunas {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">Fonte <select id="ni-source"><option value="all">Todas</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">Filtrar <input type="search" id="ni-q" placeholder="nome em latim / chinês / externo / família" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">Limpar filtros</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">Registros 1–50 de {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">Nome</th><th scope="col">Família</th><th scope="col">Fonte</th><th scope="col">Tipo</th><th scope="col">Registro externo</th><th scope="col">Correspondência</th><th scope="col">Nota</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/pt/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_zh }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">Diferença de combinação</span>{%- else -%}<span class="ni-badge is-conflict">Sinônimo</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">Nome deste site aceito</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">Direção pendente</span>{%- elsif it.disputed -%} <span class="ni-badge">Direção divergente</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">Registrado</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}Apenas táxon superior{%- elsif it.kind == 'missing' -%}Ausente{%- elsif it.kind == 'fuzzy' -%}Correspondência aproximada{%- else -%}Incerto{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">Aceito {%- if it.accepted_slug %} <a href="{{ site.base_url }}/pt/species/{{ it.accepted_slug }}/" title="Também presente nesta lista"><i>{{ it.accepted }}</i></a><span class="ni-insite">Também neste site</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">Verificado manualmente</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">Automático</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}{{ it.note }}{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>Nenhum registro correspondente. Tente limpar os filtros.</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ Anterior</button><span id="ni-pageinfo" aria-current="true">Página 1 / {{ ni_pages }}</span><button type="button" id="ni-next">Próxima ›</button></div>
</div>
<noscript><p class="ni-noscript">Sem JavaScript, esta página exibe todos os {{ C.total }} registros de uma vez, sem filtros nem paginação.</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">Divergências consolidadas em pares: relação e direção <span class="ni-syn-title-alt" lang="en">Each discrepancy as one pair, with relation and direction</span></h2>
<p class="ni-syn-lead">A tabela abaixo agrupa as {{ C.by_group.conflict }} divergências em <b>{{ C.conflict_pairs }}</b> pares «nome neste site ↔ nome aceito sugerido pela base externa» (o mesmo par em várias bases conta apenas uma vez), determinando dois aspectos: <strong>relação</strong> — epítetos distintos são marcados como «sinônimo» (<b>{{ C.pairs_relation_synonym }}</b> pares) e mesma espécie em gênero distinto como «diferença de combinação» (<b>{{ C.pairs_relation_combination }}</b> pares); <strong>direção</strong> — nome aceito na base externa (<b>{{ C.pairs_direction_external }}</b> pares), neste site (<b>{{ C.pairs_direction_site }}</b> pares) ou pendente (<b>{{ C.pairs_direction_disputed }}</b> pares). A coluna «Decisão por base» mostra a conclusão em nível de espécie de cada fonte externa (táxon superior, correspondência aproximada e ausência não votam).</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">Nome neste site</th><th scope="col">Nome aceito externo</th><th scope="col">Relação</th><th scope="col">Direção (aceito)</th><th scope="col">Decisão por base</th><th scope="col">Registro</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/pt/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="Registro na base externa">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/pt/species/{{ p.receiving.slug }}/">Também neste site</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">Diferença de combinação</span>{%- else -%}<span class="ni-badge is-conflict">Sinônimo</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">Direção divergente</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}Base externa aceita{%- elsif p.direction == 'site' -%}Nome deste site aceito{%- else -%}Direção pendente{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF sinônimo</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF aceito</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL sinônimo</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL aceito</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF sinônimo</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF válido</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">Registrado</span>{%- elsif p.recordable -%}<span class="ni-badge">Registrável</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">Regras de decisão: cada base externa vota apenas com conclusões em <strong>nível de espécie</strong> (correspondências em gênero/família, aproximadas ou ausentes não contam). <strong>Sinônimo</strong> indica epítetos diferentes; <strong>diferença de combinação</strong> indica a mesma espécie alocada em outro gênero, não sendo sinônimo propriamente dito — nesses casos o GBIF frequentemente mescla o gênero atual em um antigo e inverte a direção, motivo pelo qual se decide pela votação entre bases. Apenas pares com «sinônimo verdadeiro + nome externo aceito + concordância de pelo menos duas bases taxonômicas» são registráveis (quando o GBIF mantém o nome como aceito, marca-se apenas «direção divergente» sem vetar): atualmente <b>{{ C.pairs_recorded }}</b> pares foram incluídos na subseção <strong>«sinônimos adicionados de bases autoritativas externas»</strong> nas páginas das espécies aceitas (<code>authority_synonym_*</code> no front matter, também pesquisáveis). Os demais servem apenas como alerta de revisão; nenhum nome é excluído desta lista e qualquer fusão formal baseia-se na literatura original e no sistema taxonômico adotado.</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>Baixar lista completa CSV ({{ C.total }} itens)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>Divergências em pares CSV ({{ C.conflict_pairs }} linhas)</a> · Acesso programático: <code>{{ site.base_url }}/pt/data/name-issues.json</code></p>
<p class="ni-note-foot">Caches de origem: GBIF / Catalogue of Life gerados em {{ D.meta.cache_dates.authority | slice: 0, 10 }}; Blattodea Species File gerado em {{ D.meta.cache_dates.bsf | slice: 0, 10 }}. No BSF foram verificados manualmente {{ C.bsf_verified }} / {{ C.species_total }} registros; itens marcados como «automático» têm caráter apenas indicativo. Esta página é gerada por <code>.github/workflows/build_name_issues.py</code> a partir dos caches do repositório e reconstruída automaticamente a cada atualização. Prevalecem sempre as versões atuais exibidas nos sites das bases autoritativas.</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
