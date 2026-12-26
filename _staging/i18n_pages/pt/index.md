---
layout: default
title: "Lista de térmitas — Isoptera viventes: taxonomia · nomes · distribuição"
description: "Lista de térmitas: abrange Isoptera viventes com 13 famílias, 18 subfamílias, 326 gêneros, 3021 espécies e 68 subespécies. Pesquise por nome científico, sinônimo, pinyin e distribuição; consulte posição taxonômica, localidade-tipo, mapa de distribuição, etimologia e referências; inclui estatísticas, dados para download (JSON, Darwin Core, DOI) e interface multilíngue."
lang: pt
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [térmitas, Isoptera, nome científico, lista taxonômica, classificação, Termitidae]
permalink: /pt/
---

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "@id": "https://termite-extant-isoptera.org/#dataset",
{% if site.dataset.doi %} "identifier": { "@type": "PropertyValue", "propertyID": "DOI", "value": "{{ site.dataset.doi }}" },
 "sameAs": ["https://doi.org/{{ site.dataset.doi }}"{%- if site.dataset.checklistbank_url -%}, "https://doi.org/{{ site.dataset.checklistbank_doi }}", {{ site.dataset.checklistbank_url | jsonify }}{%- endif -%}],
{% endif %}
 "name": "Lista comparativa de nomes científicos em latim e nomes em chinês de Isoptera viventes (térmitas) ({{ site.dataset.version }})",
 "alternateName": "Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List",
 "description": "Lista comparativa de táxons viventes de Isoptera (térmitas): 13 famílias, 326 gêneros, 3021 espécies e 68 subespécies. Dados divididos por clado/família/subfamília, com entrada data/index.json contendo a árvore taxonômica completa.",
 "url": "https://termite-extant-isoptera.org/pt/",
 "creator": {
  "@type": "Person",
  "name": "班奈特格林"
 },
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "inLanguage": "pt",
 "version": "{{ site.dataset.version }}",
 "datePublished": "2026-10-13",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "distribution": [
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Árvore taxonômica e manifesto de arquivos index.json",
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

<section class="count-ledger" aria-label="Dimensão da lista">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">Famílias</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">Subfamílias</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">Gêneros</span></div>
  <div class="count-item"><span class="count-num">3,021</span><span class="count-label">Espécies</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">Subespécies</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/pt/list/">Acessar a lista</a>
    <a href="{{ site.base_url }}/pt/search/">Pesquisa em texto completo</a>
  </div>
</section>

{% include morphology-coverage.html %}

## Navegação

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/list/"><div class="dir-head"><span class="dir-name">Lista</span><span class="dir-meta">/list/</span></div><p class="dir-desc">Índice completo de todos os táxons (clado—família—subfamília—gênero—espécie), com mapas de distribuição do GBIF incorporados nas páginas de família/gênero e referências junto a cada grupo.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/search/"><div class="dir-head"><span class="dir-name">Pesquisa em texto completo</span><span class="dir-meta">/search/</span></div><p class="dir-desc">Pesquisa em todo o site: lista, 3089 páginas de espécies, estatísticas e dados (com suporte a chinês tradicional e pinyin).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/papers/"><div class="dir-head"><span class="dir-name">Pesquisa bibliográfica</span><span class="dir-meta">/papers/</span></div><p class="dir-desc">Pesquise literatura no OpenAlex e Crossref por nome científico, nome em chinês ou palavras-chave, mesclando sinônimos automaticamente e exportando em GB/T 7714 / BibTeX / RIS.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/basics/"><div class="dir-head"><span class="dir-name">Fundamentos</span><span class="dir-meta">/basics/</span></div><p class="dir-desc">Morfologia (cápsula cefálica, fontanela, mandíbulas, asas, tarsos, esternitos, cercos e órgãos internos, com nomenclatura e sinônimos), alinhada à terminologia de todo o site.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/stats/"><div class="dir-head"><span class="dir-name">Estatísticas</span><span class="dir-meta">/stats/</span></div><p class="dir-desc">Tabelas de contagem de espécies por categoria taxonômica (família / subfamília / gênero / espécie).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/data/"><div class="dir-head"><span class="dir-name">Dados</span><span class="dir-meta">/data/</span></div><p class="dir-desc">Dados estruturados legíveis por máquina (JSON divididos por táxon) e conjunto de dados arquivado com DOI.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/api/</span></div><p class="dir-desc">Interface JSON estática somente leitura (consulta de nomes, índice taxonômico e 3089 registros de espécies, CORS habilitado, sem chave).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/download/"><div class="dir-head"><span class="dir-name">Downloads</span><span class="dir-meta">/download/</span></div><p class="dir-desc">Download direto do CSV da lista, arquivo ZIP, Darwin Core Archive e tabelas de referência cruzada.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/list/name-issues/"><div class="dir-head"><span class="dir-name">Divergências nomenclaturais</span><span class="dir-meta">/list/name-issues/</span></div><p class="dir-desc">Registros que exigem revisão manual na comparação com GBIF / Catalogue of Life / Blattodea Species File, filtráveis por tipo, fonte e palavra-chave.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/changelog/"><div class="dir-head"><span class="dir-name">Histórico de versões</span><span class="dir-meta">/changelog/</span></div><p class="dir-desc">Registro de alterações por versão (data de publicação), com pacotes de arquivamento e feed Atom.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/pt/guestbook/"><div class="dir-head"><span class="dir-name">Mural de recados</span><span class="dir-meta">/guestbook/</span></div><p class="dir-desc">Mural de comentários (requer login no GitHub).</p></a></li>
</ul>

<section class="colophon-grid" aria-label="Sobre e contato">
  <div class="colophon-col">
    <h2>Sobre e citação</h2>
    <p>Organização: <strong>班奈特格林 (bilibili)</strong>, projeto independente e gratuito (equivalente a CC BY 4.0, uso livre mediante atribuição; direitos autorais das ilustrações pertencem aos respectivos fotógrafos). Versão atual: <strong>{{ site.dataset.version }} final</strong>; <code>*</code> indica espécie-tipo e (N) numera as referências ao final.</p>
    <p>Fontes principais: <em>Termitology</em> (白蚁学), <em>World Termite Chinese Name List</em>, <em>Fauna Sinica</em>, <a href="https://www.termitologia.net/">termitologia.net</a>, <a href="http://organismnames.com/query.htm">organismnames.com</a>, <a href="https://www.gbif.org/">GBIF</a>; demais referências ao final da lista.</p>
    <blockquote>{% if site.dataset.doi %}班奈特格林. (2026). <em>Extant Isoptera (Termitoidae) — Lista de nomes científicos em latim e nomes em chinês</em> (versão {{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}班奈特格林. (2026). <em>Extant Isoptera (Termitoidae) — Lista de nomes científicos em latim e nomes em chinês</em> (versão {{ site.dataset.version }} final). https://termite-extant-isoptera.org/pt/{% endif %}</blockquote>
    {% if site.dataset.doi %}<p class="doi-line"><strong>DOI do conjunto de dados</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a> (DOI da versão){% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a> (DOI de conceito, sempre para a versão mais recente){% endif %} · <a href="{{ site.base_url }}/pt/data/">Dados e documentação</a> · <a href="{{ site.dataset.checklistbank_url }}">ChecklistBank</a> (<a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>)</p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>Contato e contribuições</h2>
    <p>Contribuições são bem-vindas: táxons recém-descritos ou ausentes, mudanças nomenclaturais e sinônimos, localidades-tipo, registros de distribuição e antigas traduções de nomes. Basta enviar autor, ano, periódico ou livro, DOI ou páginas; correções aproveitadas são registradas na lista e no histórico de versões.</p>
    <p><strong>Grupo QQ</strong>: «班奈特格林的主巢» <code>952218784</code> (pesquise o número no QQ para ingressar)</p>
    <p><strong>E-mail</strong>: <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a></p>
    <p>Você também pode deixar recado no <a href="{{ site.base_url }}/pt/guestbook/">mural de recados</a> ou assinar o <a href="{{ site.base_url }}/changelog.atom">feed Atom de versões</a>.</p>
    <p><strong>Nota sobre traduções multilíngues</strong>: todas as versões idiomáticas do site contêm trechos traduzidos por máquina; o autor consegue revisar manualmente apenas chinês e inglês. Caso encontre erros de tradução ou terminologia inadequada, avise pelo e-mail acima ou pelo <a href="{{ site.base_url }}/pt/guestbook/">mural de recados</a>.</p>
  </div>
</section>


<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "WebSite",
 "@id": "{{ site.base_url }}/#website",
 "url": "{{ site.base_url }}/pt/",
 "name": {{ site.title_zh | jsonify }},
 "alternateName": {{ site.title_en | jsonify }},
 "inLanguage": ["zh-CN", "en", "es", "vi", "fr", "pt", "de", "ja", "ar", "hi"],
 "publisher": { "@type": "Person", "name": "班奈特格林" },
 "potentialAction": {
  "@type": "SearchAction",
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/pt/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
