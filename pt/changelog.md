---
layout: default
title: Registro de versões
description: "Histórico de lançamentos do catálogo: cada número de versão corresponde à sua data de publicação (YYYY.MM.DD), com alterações de dados, arquivos arquivados, DOIs no Zenodo e feed Atom."
lang: pt
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.12.11
permalink: /pt/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>Registro de versões <span class="page-title-alt" lang="zh-CN">版本记录</span></h1>
<p class="cl-lead">Cada número de versão é a data de publicação do catálogo (YYYY.MM.DD). Todas as alterações arquivadas estão listadas aqui. Assinar atualizações: <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · arquivo-fonte: <code>dataset/CHANGELOG.md</code> · DOI do conjunto de dados: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>. Os textos das entradas abaixo são mantidos em seu idioma original.</p>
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
<p class="cl-note">Gerado por <code>_tools/build_changelog.py</code> a partir de <code>dataset/CHANGELOG.md</code>; o CHANGELOG do repositório e o pacote de dados arquivado permanecem como fonte autoritativa. Nenhuma entrada constitui um ato nomenclatural (no nomenclatural act).</p>
