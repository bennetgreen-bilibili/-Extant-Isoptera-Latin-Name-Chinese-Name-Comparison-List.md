---
layout: default
title: Divergências nomenclaturais e fila de revisão
description: "Comparação nomenclatural com GBIF Backbone, Catalogue of Life e Blattodea Species File: sinônimos, correspondências ambíguas, lacunas de cobertura e exportação CSV."
lang: pt
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.11.21
keywords: [cupins, Isoptera, catálogo, divergências nomenclaturais, revisão taxonômica, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /pt/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="Trilha de navegação"><a href="{{ site.base_url }}/pt/">Início</a> › <a href="{{ site.base_url }}/pt/list/">Catálogo</a> › Divergências nomenclaturais</nav>
<h1 class="ni-title">Divergências nomenclaturais e fila de revisão<span class="ni-title-alt" lang="zh-CN">命名差异与待核对</span></h1>
<p class="ni-lead">Esta página transforma os resultados em cache do cruzamento de nomes entre este catálogo e três bases externas — GBIF Backbone, Catalogue of Life (ChecklistBank) e Blattodea Species File (BSF) — em uma lista filtrável. Apenas entradas que exigem atenção humana são exibidas: <b>{{ C.total }}</b> linhas cobrindo <b>{{ C.species_with_issue }}</b> espécies/subespécies de {{ C.species_total }} registros do catálogo. Cada <em>conflito de nome</em> também é resolvido em um par com <strong>relação</strong> e <strong>direção</strong> (<a href="#synonyms">pares com relação e direção</a>): {{ C.pairs_relation_synonym }} pares de sinônimos contra {{ C.pairs_relation_combination }} diferenças de combinação; o nome receptor é o externo em {{ C.pairs_direction_external }} pares, o nosso em {{ C.pairs_direction_site }} pares e indefinido em {{ C.pairs_direction_disputed }} pares. {{ C.pairs_recorded }} par(es) já foram registrados na <a href="#synonyms">seção de sinônimos juniores</a> da página da espécie do nome aceito. <strong>Nada aqui altera os dados do catálogo</strong>; as regras de correspondência estão documentadas na <a href="{{ site.base_url }}/pt/data/">página de dados</a>.</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">Conflito de nome</span>a base externa trata nosso nome como sinônimo e indica seu nome aceito — decidir se renomear, anotar ou manter o nosso.</span><span><span class="ni-badge is-match">Correspondência incerta</span>correspondência aproximada ou várias OTUs candidatas compartilham o nome, impedindo decisão automática pelo script.</span><span><span class="ni-badge is-gap">Lacuna de cobertura</span>apenas um táxon superior correspondeu, o nome está ausente ou não foi encontrado no BSF — isso afeta os links cruzados.</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> linhas para revisar</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> conflitos de nome → {{ C.conflict_pairs }} pares</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> diferenças de combinação</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> pares com direção indefinida</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> pares registrados</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> correspondências incertas</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> lacunas de cobertura</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> táxons envolvidos</span><span class="ni-stat">Verificados manualmente: <b>{{ C.manually_reviewed }}</b> (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="Linhas {a}–{b} de {t}" data-text-page="Página {p} / {pages}" data-text-empty="Nenhuma linha correspondente — tente limpar os filtros.">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="Filtrar por tipo de problema">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">Todos {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">Conflitos de nome {{ C.by_group.conflict }} ({{ C.conflict_pairs }} pares)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">Incertos {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">Lacunas {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">Fonte <select id="ni-source"><option value="all">Todos</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">Buscar <input type="search" id="ni-q" placeholder="Nome científico / nome chinês / nome externo / família" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">Limpar filtros</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">Linhas 1–50 de {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">Nome</th><th scope="col">Família</th><th scope="col">Fonte</th><th scope="col">Tipo</th><th scope="col">Registro externo</th><th scope="col">Correspondência</th><th scope="col">Notas</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/pt/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_latin }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">combinação</span>{%- else -%}<span class="ni-badge is-conflict">sinônimo</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">nosso nome é o receptor</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">direção indefinida</span>{%- elsif it.disputed -%} <span class="ni-badge">bases divergem</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">registrado</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}apenas nível superior{%- elsif it.kind == 'missing' -%}não encontrado{%- elsif it.kind == 'fuzzy' -%}aproximado{%- else -%}ambíguo{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">nome aceito{%- if it.accepted_slug %} <a href="{{ site.base_url }}/pt/species/{{ it.accepted_slug }}/" title="também listado neste catálogo"><i>{{ it.accepted }}</i></a><span class="ni-insite">também listado aqui</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">verificado</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">automático</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}<span lang="zh-CN">{{ it.note }}</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>Nenhuma linha correspondente — tente limpar os filtros.</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ Anterior</button><span id="ni-pageinfo" aria-current="true">Página 1 / {{ ni_pages }}</span><button type="button" id="ni-next">Próxima ›</button></div>
</div>
<noscript><p class="ni-noscript">Sem JavaScript, esta página exibe todas as {{ C.total }} linhas de uma vez, sem filtragem ou paginação.</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">Cada divergência como um par: relação e direção <span class="ni-syn-title-alt" lang="zh-CN">名称差异逐对归并：关系与方向</span></h2>
<p class="ni-syn-lead">As {{ C.by_group.conflict }} linhas de conflito de nome tornam-se <b>{{ C.conflict_pairs }}</b> pares “nosso nome ↔ nome aceito alegado pela base externa” (o mesmo par reportado por várias bases conta uma vez). Dois pontos são definidos por par: a <strong>relação</strong> — um epíteto diferente é um <em>sinônimo</em> (<b>{{ C.pairs_relation_synonym }}</b> pares), enquanto a mesma espécie sob outro gênero é uma <em>diferença de combinação</em> (<b>{{ C.pairs_relation_combination }}</b> pares) — e a <strong>direção</strong> — o nome receptor é o externo em <b>{{ C.pairs_direction_external }}</b> pares, o nosso em <b>{{ C.pairs_direction_site }}</b> pares e indefinido em <b>{{ C.pairs_direction_disputed }}</b> pares. A coluna “vereditos das bases” mostra o veredito em nível de espécie de cada base sobre nosso nome (correspondências apenas de nível superior, aproximadas ou não encontradas não votam).</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">Nosso nome</th><th scope="col">Nome aceito alegado externamente</th><th scope="col">Relação</th><th scope="col">Direção (nome receptor)</th><th scope="col">Vereditos das bases</th><th scope="col">Registrado</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/pt/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="este registro na base externa">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/pt/species/{{ p.receiving.slug }}/">também listado aqui</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">combinação</span>{%- else -%}<span class="ni-badge is-conflict">sinônimo</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">bases divergem</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}nome externo é o receptor{%- elsif p.direction == 'site' -%}nosso nome é o receptor{%- else -%}indefinido{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF sinônimo</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF aceito</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL sinônimo</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL aceito</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF sinônimo</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF válido</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">registrado</span>{%- elsif p.recordable -%}<span class="ni-badge">registrável</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">Regras: apenas vereditos em <strong>nível de espécie</strong> votam (correspondências apenas de gênero/família, aproximadas e “não encontrado” não votam). Um <strong>sinônimo</strong> significa epíteto diferente — um nome genuinamente distinto; uma <strong>diferença de combinação</strong> significa a mesma espécie em outro gênero, não sendo sinônimo. Neste último caso, o GBIF frequentemente reduz o gênero aqui usado a um gênero mais antigo e reporta nosso nome como seu “nome aceito”, invertendo facilmente a direção — por isso a direção é decidida pelos votos das bases. Somente pares que sejam “sinônimo verdadeiro + nome receptor externo + consenso de pelo menos duas bases taxonômicas” são registráveis (um veredito contrário do GBIF aparece como “bases divergem” e não veta): <b>{{ C.pairs_recorded }}</b> par(es) foram gravados na página da espécie do nome aceito sob “Sinônimos registrados de autoridades externas” em sua seção de sinônimos juniores (campos front-matter <code>authority_synonym_*</code>, também pesquisáveis). Todo o restante — incluindo diferenças de combinação e direções indefinidas — permanece como nota de revisão; nenhum nome é excluído aqui, e uma fusão formal segue a literatura original e a classificação adotada no site.</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>Baixar a lista completa em CSV ({{ C.total }} linhas)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>tabela de relação/direção por par ({{ C.conflict_pairs }} linhas)</a> · cópia legível por máquina: <code>{{ site.base_url }}/data/name-issues.json</code></p>
<p class="ni-note-foot">Datas de cache: GBIF / Catalogue of Life {{ D.meta.cache_dates.authority | slice: 0, 10 }}; Blattodea Species File {{ D.meta.cache_dates.bsf | slice: 0, 10 }}. Linhas marcadas como automático não foram verificadas por um humano ({{ C.bsf_verified }} de {{ C.species_total }} verificadas). Esta página, incluindo a tabela de relação/direção e o status de registro, é gerada a partir dos caches do repositório por <code>.github/workflows/build_name_issues.py</code> e reconstruída sempre que o catálogo é atualizado; os registros externos refletem o que essas bases informam atualmente.</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
