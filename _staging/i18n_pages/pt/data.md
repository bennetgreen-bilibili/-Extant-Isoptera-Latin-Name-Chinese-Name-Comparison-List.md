---
layout: default
title: "Dados estruturados: árvore taxonômica JSON e Darwin Core"
description: "Dados estruturados legíveis por máquina: a entrada data/index.json fornece a árvore taxonômica completa, e os demais 22 arquivos dividem os dados por clado, família e subfamília, com nome científico, nome em chinês, autoria, localidade-tipo e distribuição; acompanhados de arquivo Darwin Core e conjunto de dados com DOI.｜Lista de térmitas: Isoptera viventes com 13 famílias, 326 gêneros, 3021 espécies e 68 subespécies."
lang: pt
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [térmitas, Isoptera, dados estruturados, JSON, lista taxonômica, classificação, Termitidae]
permalink: /pt/data/
---

# Dados estruturados

<p>Os dados legíveis por máquina deste site estão divididos por grupo taxonômico; o ponto de entrada é <a href="{{ site.base_url }}/pt/data/index.json"><code>data/index.json</code></a> (contendo a árvore taxonômica completa de 6 clados, 13 famílias e 18 subfamílias e o manifesto de arquivos). Os <strong>22 arquivos JSON</strong> abaixo podem ser acessados e baixados individualmente.</p>

## Conjunto de dados arquivado e DOI

<p>Toda a lista também foi empacotada como conjunto de dados citável (<strong>3089 registros</strong>: CSV registro a registro, árvore taxonômica JSON, tabela longa de sinônimos juniores e tabela de referências, acompanhados de metadados DataCite 4.6 e licença CC BY 4.0), disponível para download direto:
<a href="{{ site.base_url }}/{{ site.dataset.archive_file }}"><code>{{ site.dataset.archive_file }}</code></a>.</p>

<ul>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-checklist.csv"><code>dataset/data/isoptera-checklist.csv</code></a> — tabela de 3089 linhas por táxon (nome padrão em chinês, localidade-tipo, distribuição, sinônimos juniores)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-taxonomy.json"><code>dataset/data/isoptera-taxonomy.json</code></a> — árvore taxonômica completa (clado—família—subfamília—gênero—espécie/subespécie)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-synonyms.csv"><code>dataset/data/isoptera-synonyms.csv</code></a> — tabela longa de sinônimos juniores (localidade-tipo, status de alinhamento e colunas localitySource / localityCounts)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-counts.csv"><code>dataset/data/isoptera-counts.csv</code></a> — contagens por família e subfamília</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-references.csv"><code>dataset/data/isoptera-references.csv</code></a> — 77 referências bibliográficas (com DOI quando disponível)</li>
  <li><a href="{{ site.base_url }}/dataset/datapackage.json"><code>datapackage.json</code></a> — dicionário de campos (Frictionless Data Package)</li>
  <li><a href="{{ site.base_url }}/dataset/datacite-metadata.xml"><code>datacite-metadata.xml</code></a> — registro de metadados DataCite</li>
  <li><a href="{{ site.base_url }}/dataset/README.md">README do conjunto de dados</a> — fontes, métodos, campos, limitações e citação</li>
</ul>

{% if site.dataset.checklistbank_url %}<p><strong>Hospedagem no ChecklistBank</strong>: o Darwin Core Archive desta lista também foi publicado no ChecklistBank, <a href="{{ site.dataset.checklistbank_url }}">página do conjunto de dados</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). O DOI de conceito <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> aponta sempre para a versão mais recente; o DOI desta versão, <code>{{ site.dataset.checklistbank_version_doi }}</code>, corresponde ao instantâneo importado em {{ site.dataset.checklistbank_version_date }}. API de metadados legíveis por máquina: <a href="{{ site.dataset.checklistbank_api }}"><code>api.checklistbank.org/dataset/{{ site.dataset.checklistbank_key }}</code></a>.</p>{% endif %}

{% if site.dataset.doi %}<p><strong>DOI (versão {{ site.dataset.version }})</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% if site.dataset.concept_doi %}　<strong>DOI de conceito (aponta sempre para a versão mais recente)</strong>: <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a>{% endif %}</p>

<p><strong>Formato de citação (APA)</strong>: 班奈特格林. (2026). <em>Extant Isoptera (Termitoidae) — Lista de nomes científicos em latim e nomes em chinês</em> (versão {{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. <a href="https://doi.org/{{ site.dataset.doi }}">https://doi.org/{{ site.dataset.doi }}</a></p>{% else %}<p><strong>Formato de citação (APA)</strong>: 班奈特格林. (2026). <em>Extant Isoptera (Termitoidae) — Lista de nomes científicos em latim e nomes em chinês</em> (versão {{ site.dataset.version }}) [Data set]. <a href="{{ site.base_url }}/">{{ site.base_url }}/</a></p>

<p>O pacote está preparado no formato de arquivamento DOI (incluindo README, metadados DataCite, licença CC BY 4.0 e somas de verificação SHA-256); assim que um DOI permanente for emitido, ele aparecerá nesta seção e no rodapé de todo o site.</p>{% endif %}

{% include citation.html %}


## Por clado / família

<ul>
  <li><a href="{{ site.base_url }}/pt/data/mastotermitidae.json"><strong>Mastotermitidae</strong></a> — 1 gênero · 1 espécie</li>
  <li><a href="{{ site.base_url }}/pt/data/teletisoptera.json"><strong>Teletisoptera</strong> (Archotermopsidae / Hodotermitidae / Hodotermopsidae / Stolotermitidae)</a> — 4 famílias · 8 gêneros · 37 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/kalotermitidae.json"><strong>Kalotermitidae</strong></a> — 23 gêneros · 480 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/neoisoptera-excl-termitidae.json"><strong>Neoisoptera excl. Termitidae</strong> (Psammotermitidae / Rhinotermitidae / Serritermitidae / Stylotermitidae / Termitogetonidae / Heterotermitidae)</a> — 6 famílias · 14 gêneros · 359 espécies</li>
</ul>

## Termitidae (18 subfamílias · um arquivo por subfamília)

<ul>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/amitermitinae.json">Amitermitinae</a> — 14 gêneros · 194 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/apicotermitinae.json">Apicotermitinae</a> — 68 gêneros · 241 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/crepititermitinae.json">Crepititermitinae</a> — 1 gênero · 1 espécie</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/cubitermitinae.json">Cubitermitinae</a> — 28 gêneros · 149 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/cylindrotermitinae.json">Cylindrotermitinae</a> — 2 gêneros · 9 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/engelitermitinae.json">Engelitermitinae</a> — 1 gênero · 1 espécie</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/foraminitermitinae.json">Foraminitermitinae</a> — 3 gêneros · 10 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/forficulitermitinae.json">Forficulitermitinae</a> — 1 gênero · 1 espécie</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/macrotermitinae.json">Macrotermitinae</a> — 12 gêneros · 373 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/microcerotermitinae.json">Microcerotermitinae</a> — 2 gêneros · 150 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/mirocapritermitinae.json">Mirocapritermitinae</a> — 14 gêneros · 135 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/nasutitermitinae.json">Nasutitermitinae</a> — 81 gêneros · 606 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/neocapritermitinae.json">Neocapritermitinae</a> — 3 gêneros · 20 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/promirotermitinae.json">Promirotermitinae</a> — 2 gêneros · 39 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/protohamitermitinae.json">Protohamitermitinae</a> — 2 gêneros · 2 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/sphaerotermitinae.json">Sphaerotermitinae</a> — 1 gênero · 1 espécie</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/syntermitinae.json">Syntermitinae</a> — 22 gêneros · 105 espécies</li>
  <li><a href="{{ site.base_url }}/pt/data/termitidae/termitinae.json">Termitinae</a> — 23 gêneros · 107 espécies</li>
</ul>

## Índices de busca e acesso programático

<ul>
  <li><a href="{{ site.base_url }}/search-index.json"><code>search-index.json</code></a> — índice de pesquisa da lista (pinyin / chinês tradicional / sinônimos juniores, com campo de família; gerado por <code>build_search_index.py</code>)</li>
  <li><a href="{{ site.base_url }}/pt/api/"><strong>API v1</strong></a> — interface JSON somente leitura: <a href="{{ site.base_url }}/pt/api/v1/names.json"><code>api/v1/names.json</code></a> reúne 11,486 chaves de nomes (nomes científicos, nomes em chinês, sinônimos juniores, gêneros/famílias, retornando <code>match</code> e candidatos ambíguos), <a href="{{ site.base_url }}/pt/api/v1/species/coptotermes-formosanus.json"><code>api/v1/species/&lt;slug&gt;.json</code></a> fornece o registro individual de espécie/subespécie; endpoints e campos em <a href="{{ site.base_url }}/pt/api/">documentação da API</a>, e <a href="{{ site.base_url }}/pt/api/v1/index.json"><code>index.json</code></a> traz o manifesto legível por máquina.</li>
  <li><a href="{{ site.base_url }}/pt/data/name-issues.json"><code>data/name-issues.json</code></a> — divergências nomenclaturais e pendências (três tipos de problemas, links externos e confiança de correspondência; <code>synonym_pairs</code> detalha em pares a relação entre nomes deste site e nomes aceitos externos, direção e status de registro; <code>species_authority</code> serve à consulta reversa nas páginas de espécies; versões em <a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv">CSV</a> e <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv">CSV em pares</a>)</li>
  <li><a href="{{ site.base_url }}/sitemap.txt">sitemap.txt</a> — lista completa de URLs do site (um URL absoluto por linha)</li>
  <li>Assinaturas: <a href="{{ site.base_url }}/feed.xml">feed.xml (Atom)</a> · <a href="{{ site.base_url }}/feed.json">feed.json (JSON Feed)</a> · <a href="{{ site.base_url }}/changelog.atom">changelog.atom (histórico de versões)</a></li>
  <li>Descoberta de busca: <a href="{{ site.base_url }}/opensearch.xml">opensearch.xml</a> (permite adicionar o site como mecanismo de busca no navegador; endereço <code>/search/?q=…</code>)</li>
</ul>

<h2 id="authority">Referência cruzada com bases autoritativas externas</h2>

<p>A seção «Outras bases de dados» de cada página de espécie é gerada por <code>.github/workflows/build_authority_links.py</code> consultando por nome científico a
<a href="https://api.gbif.org/v1/species/match">GBIF Backbone API</a>, a
<a href="https://api.checklistbank.org/">Catalogue of Life ChecklistBank API</a> e o
<a href="https://query.wikidata.org/">Wikidata SPARQL</a> (P225 nome científico do táxon), oferecendo apenas links externos e avisos de consistência <strong>sem alterar nenhum dado taxonômico deste site</strong>.
{%- if site.data.authority_links %}{%- assign A = site.data.authority_links %}{%- assign C = A.meta.counts %}
Cache atual (coleta em {{ A.meta.generated | slice: 0, 10 }}): dos <strong>{{ C.total }}</strong> nomes científicos, há <strong>{{ C.gbif_linked }}</strong> com link no GBIF (aceitos {{ C.gbif_accepted }}, sinônimos {{ C.gbif_synonym }}), <strong>{{ C.col_linked }}</strong> no Catalogue of Life e <strong>{{ C.wikidata }}</strong> no Wikidata; <strong>{{ C.consistent }}</strong> coincidem totalmente com os nomes aceitos das duas bases e <strong>{{ C.flagged }}</strong> têm sinalização.{%- endif %}</p>

<ul>
  <li><a href="{{ site.base_url }}/downloads/isoptera-authority-crossref.csv"><code>isoptera-authority-crossref.csv</code></a> — tabela de verificação de consistência (IDs, status, nome aceito no GBIF / Catalogue of Life, QID no Wikidata e marcadores de divergência), disponível para download e conferência independente</li>
  <li>Regras de links externos: o GBIF recebe link apenas quando <code>matchType=EXACT</code> (ou FUZZY com confidence ≥ 95) e categoria de espécie/subespécie, evitando confundir resultados genéricos ou de baixa confiança com a espécie; links do Catalogue of Life apontam para a página de uso de nome no ChecklistBank.</li>
  <li>Comparação com o catálogo mundial: Blattodea Species File (<a href="https://cockroach.speciesfile.org">cockroach.speciesfile.org</a>, que incorporou o antigo Isoptera Species File, construído com TaxonWorks / TaxonPages){% if site.data.bsf_links %}{% assign B = site.data.bsf_links.meta.counts %} — correspondidos automaticamente: <strong>{{ B.valid }}</strong> nomes válidos e <strong>{{ B.synonym }}</strong> sinônimos; pendentes de revisão manual ou ausentes: <strong>{{ B.ambiguous }}</strong> / <strong>{{ B.missing }}</strong>; nas páginas de espécies, itens automáticos trazem o rótulo «correspondência automática» e passam a «verificado manualmente» após revisão conforme o guia <code>_tools/bsf对照/操作说明.md</code> no repositório{% endif %}</li>
  <li>Dados estruturados: as páginas de espécies também incluem JSON-LD schema.org <code>Taxon</code> + <code>BreadcrumbList</code>, com <code>sameAs</code> apontando para as bases externas acima e <code>isPartOf</code> vinculando à entidade Dataset do site.</li>
  <li><a href="{{ site.base_url }}/pt/data/references.json"><code>data/references.json</code></a> — dados enriquecidos via Crossref das 77 referências (DOI, campos bibliográficos, citações GB/T 7714 / APA / Vancouver, BibTeX / RIS / CSL-JSON).</li>
</ul>
