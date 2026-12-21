---
layout: default
title: "古白蚁属 Archotermopsis 物种名录（2 种）"
description: "古白蚁属（Archotermopsis，古白蚁科）：2 种。模式种 Archotermopsis wroughtoni。含属级形态特征、词源、分布地图、全部物种与参考文献。物种页附模式产地、异名、分布地图与 GB/T 7714、BibTeX、RIS 引用格式。中拉双名对照，附命名人与年份。附数据下载与 API。"
lang: zh-CN
single_lang: true
author: 班奈特格林
family_id: archotermopsidae
genus_id: archotermopsis
last_modified_at: 2026-12-11
permalink: /genus/archotermopsis/
sitemap: true
has_map: true
taxon_search: true
image: "/assets/images/archotermopsidae.jpg"
breadcrumb:
  - name: "名录"
    url: "/list/"
  - name: "古白蚁科"
    url: "/family/archotermopsidae/"
  - name: "古白蚁属 Archotermopsis"
    url: "/genus/archotermopsis/"
---
<article class="taxon-page">
<nav class="taxon-crumbs" aria-label="分类位置"><a href="{{ site.base_url }}/list/">名录</a> › <a href="{{ site.base_url }}/family/archotermopsidae/">古白蚁科</a> › <a href="{{ site.base_url }}/genus/archotermopsis/">古白蚁属 <i>Archotermopsis</i></a> › <span>本属</span></nav>
<header class="taxon-header">
<h1>古白蚁属 <i>Archotermopsis</i></h1>
<p class="taxon-meta">古白蚁科 Archotermopsidae · 2 种</p>
</header>
<div class="taxon-search" data-pagefind-ignore data-lang="zh-CN" data-lang-prefix="" data-anchors="archotermopsis" data-index="{{ site.base_url }}/search-index.json" data-search-page="{{ site.base_url }}/search/">
<label class="taxon-search-label" for="taxon-search-input">在本属范围内全文检索（2 个种与亚种）：名字、分布、模式产地与研究记述</label>
<input type="search" id="taxon-search-input" class="taxon-search-input" placeholder="如 白蚁 / Amitermes / 澳大利亚" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="false" aria-controls="taxon-search-results" aria-autocomplete="list">
<p class="taxon-search-status" hidden></p>
<ul class="taxon-search-results" hidden></ul>
<p class="taxon-search-hint">检索本属范围内所有页面的全文（含研究记述）；全站网页请用<a href="{{ site.base_url }}/search/">全文搜索</a>。</p>
</div>
<section class="taxon-section taxon-distribution" data-pagefind-ignore>
<h2>分布图</h2>
{% include distribution-map.html mode="genus" id="archotermopsis" %}
</section>
<section class="taxon-section taxon-intro" data-pagefind-ignore>
<h2>属级介绍</h2>
<p>本属隶属<a href="{{ site.base_url }}/family/archotermopsidae/">古白蚁科 <i>Archotermopsidae</i></a>，本站收录 2 种。</p>
<p>模式种：<i>Archotermopsis wroughtoni</i>。</p>
<p>本页附有本属的分布图（GBIF 记录按 1° 网格汇总）；点开物种条目可查看各自模式产地、分布与参考文献。</p>
</section>
{%- assign fz = site.data.fauna_genera["/genus/archotermopsis/"] -%}{%- if fz %}
{% include fauna-genus.html fauna=fz %}
{%- endif %}
{% include genus-morphology.html %}
{% include taxon-literature.html %}
<section class="taxon-section">
<h2>物种（2 种）</h2><div class="table-wrap taxon-species-wrap"><table class="taxon-species-table"><thead><tr><th scope="col" class="col-latin">拉丁学名</th><th scope="col" class="col-author">命名人与年份</th><th scope="col" class="col-zh">中文正名</th></tr></thead><tbody><tr><td class="col-latin"><a href="{{ site.base_url }}/species/archotermopsis-kuznetsovi/"><i>Archotermopsis kuznetsovi</i></a></td><td class="col-author">Belyaeva, 2004</td><td class="col-zh"><a href="{{ site.base_url }}/species/archotermopsis-kuznetsovi/">库兹涅佐夫古白蚁</a></td></tr><tr><td class="col-latin"><a href="{{ site.base_url }}/species/archotermopsis-wroughtoni/"><i>Archotermopsis wroughtoni</i></a> <span class="taxon-type" title="模式种">★ 模式种</span></td><td class="col-author">Desneux, 1904</td><td class="col-zh"><a href="{{ site.base_url }}/species/archotermopsis-wroughtoni/">罗夫顿古白蚁</a></td></tr></tbody></table></div>
</section>
<p class="taxon-more">上一级：<a href="{{ site.base_url }}/list/">名录索引</a> · <a href="{{ site.base_url }}/family/archotermopsidae/">古白蚁科 <i>Archotermopsidae</i></a> · <a href="{{ site.base_url }}/data/">数据与下载</a></p>
<p class="taxon-back"><a href="{{ site.base_url }}/list/">← 返回名录索引</a> · <a href="{{ site.base_url }}/">首页</a></p>
</article>
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Taxon",
 "@id": "{{ site.base_url }}/genus/archotermopsis/#taxon",
 "name": "Archotermopsis",
 "alternateName": [
  "古白蚁属"
 ],
 "taxonRank": "Genus",
 "url": "{{ site.base_url }}/genus/archotermopsis/",
 "isPartOf": {
  "@id": "{{ site.base_url }}/#dataset"
 },
 "version": "{{ site.dataset.version }}",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "parentTaxon": {
  "@type": "Taxon",
  "name": "Archotermopsidae",
  "alternateName": [
   "古白蚁科"
  ],
  "taxonRank": "Family",
  "url": "{{ site.base_url }}/family/archotermopsidae/"
 }
}
</script>