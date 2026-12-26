---
layout: default
title: Histórico de versões — Lista de Isoptera viventes (térmitas)
description: "Registro de versões: cada número de versão corresponde à sua data de publicação (YYYY.MM.DD), listando alterações de dados, arquivos de arquivamento e Zenodo DOI, com assinatura de atualizações via feed Atom.｜Lista de nomes científicos em latim e nomes de referência de Isoptera viventes (versão 2026.12.11), abrangendo 13 famílias, 18 subfamílias, 326 gêneros, 3021 espécies e 68 subespécies."
lang: pt
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.12.11
permalink: /pt/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>Histórico de versões <span class="page-title-alt" lang="en">Changelog</span></h1>
<p class="cl-lead">Cada número de versão corresponde à data de publicação da lista (YYYY.MM.DD). Todas as alterações arquivadas estão listadas aqui. Assinar atualizações: <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · arquivo-fonte no repositório: <code>dataset/CHANGELOG.md</code> · DOI do conjunto de dados: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>. Os textos dos itens abaixo são mantidos em seu idioma original.</p>
{%- for v in CH.versions %}
<section class="cl-version" id="v{{ v.version | replace: '.', '-' }}">
<h2 class="cl-title"><span class="cl-ver">{{ v.version }}</span> <span class="cl-name" lang="zh-CN">{{ v.title }}</span></h2>
<ul class="cl-items">
{%- for it in v.items %}
<li class="cl-item{% if it.depth == 1 %} cl-sub{% endif %}" lang="zh-CN">{{ it.html }}</li>
{%- endfor %}
</ul>
</section>
{%- endfor %}
<p class="cl-note">Gerado por <code>_tools/build_changelog.py</code> a partir de <code>dataset/CHANGELOG.md</code>; a fonte autoritativa permanece sendo o CHANGELOG no repositório e o pacote arquivado do conjunto de dados. Nenhum item constitui ato nomenclatural (no nomenclatural act).</p>
