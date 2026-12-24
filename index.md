---
layout: default
title: 白蚁名录 — 现生等翅下目：分类·学名·中文名·分布
description: "白蚁名录：现生等翅下目 13 科、18 亚科、326 属、3021 种、68 亚种的拉丁学名—中文正名对照。可按学名、中文名、异名、拼音与分布检索，查分类位置、模式产地、分布地图、词源与文献；附各阶元物种数统计，数据可下载（JSON、Darwin Core、DOI），中英西三语。"
lang: zh-CN
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [白蚁, 等翅目, Isoptera, 学名, 中文名, 名录, 分类, Termitidae]
permalink: /
---

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "@id": "https://termite-extant-isoptera.org/#dataset",
{% if site.dataset.doi %} "identifier": { "@type": "PropertyValue", "propertyID": "DOI", "value": "{{ site.dataset.doi }}" },
 "sameAs": ["https://doi.org/{{ site.dataset.doi }}"{%- if site.dataset.checklistbank_url -%}, "https://doi.org/{{ site.dataset.checklistbank_doi }}", {{ site.dataset.checklistbank_url | jsonify }}{%- endif -%}],
{% endif %}
 "name": "现存等翅下目（白蚁）拉丁学名—中文正名对照名录（{{ site.dataset.version }}）",
 "alternateName": "Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List",
 "description": "现存等翅下目（白蚁）现生类群对照名录：13 科、326 属、3021 种、68 亚种。数据按支系/科/亚科拆分，入口 data/index.json 含完整分类树。",
 "url": "https://termite-extant-isoptera.org/",
 "creator": {
  "@type": "Person",
  "name": "班奈特格林"
 },
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "inLanguage": "zh-CN",
 "version": "{{ site.dataset.version }}",
 "datePublished": "2026-10-13",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "distribution": [
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "分类树与文件清单 index.json",
   "contentUrl": "https://termite-extant-isoptera.org/data/index.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "澳白蚁科 Mastotermitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/mastotermitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "远等翅类 Teletisoptera",
   "contentUrl": "https://termite-extant-isoptera.org/data/teletisoptera.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "木白蚁科 Kalotermitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/kalotermitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "新等翅类（除白蚁科）Neoisoptera excl. Termitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/neoisoptera-excl-termitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "弓白蚁亚科 Amitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/amitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "尖白蚁亚科 Apicotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/apicotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "响白蚁亚科 Crepititermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/crepititermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "方白蚁亚科 Cubitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cubitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "圆筒白蚁亚科 Cylindrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cylindrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "恩格尔白蚁亚科 Engelitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/engelitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "孔白蚁亚科 Foraminitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/foraminitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "剪白蚁亚科 Forficulitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/forficulitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "大白蚁亚科 Macrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/macrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "锯白蚁亚科 Microcerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/microcerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "瘤白蚁亚科 Mirocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/mirocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "象白蚁亚科 Nasutitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/nasutitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "新扭白蚁亚科 Neocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/neocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "前奇白蚁亚科 Promirotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/promirotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "始钩白蚁亚科 Protohamitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/protohamitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "圆球白蚁亚科 Sphaerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/sphaerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "聚白蚁亚科 Syntermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/syntermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "白蚁亚科 Termitinae",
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

<section class="count-ledger" aria-label="名录规模">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">科</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">亚科</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">属</span></div>
  <div class="count-item"><span class="count-num">3,021</span><span class="count-label">种</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">亚种</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/list/">进入名录</a>
    <a href="{{ site.base_url }}/search/">全文搜索</a>
  </div>
</section>

{% include morphology-coverage.html %}

## 页面导航

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/list/"><div class="dir-head"><span class="dir-name">名录</span><span class="dir-meta">/list/</span></div><p class="dir-desc">全部类群对照名录索引（支系—科—亚科—属—种），各级科/属页内嵌 GBIF 分布图，所用文献随各科/亚科介绍就地列出。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/search/"><div class="dir-head"><span class="dir-name">全文搜索</span><span class="dir-meta">/search/</span></div><p class="dir-desc">全站检索：名录、3089 个物种页、统计与数据（支持繁体与拼音）。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/papers/"><div class="dir-head"><span class="dir-name">文献检索</span><span class="dir-meta">/papers/</span></div><p class="dir-desc">按拉丁学名、中文名或关键词检索 OpenAlex 与 Crossref 文献，自动合并次异名并支持导出 GB/T 7714 / BibTeX / RIS。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/basics/"><div class="dir-head"><span class="dir-name">基础知识</span><span class="dir-meta">/basics/</span></div><p class="dir-desc">形态篇（头壳、囟、上颚、翅、跗节、腹板、尾须与内部器官的术语与识别要点，附命名与异名对照），术语口径与全站一致。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/stats/"><div class="dir-head"><span class="dir-name">统计</span><span class="dir-meta">/stats/</span></div><p class="dir-desc">各阶元（科 / 亚科 / 属 / 种）物种数统计表。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/data/"><div class="dir-head"><span class="dir-name">数据</span><span class="dir-meta">/data/</span></div><p class="dir-desc">机器可读结构化数据（JSON，按类群拆分，逐文件可访问）与带 DOI 的归档数据集。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/api/</span></div><p class="dir-desc">只读静态 JSON 接口（名称查找、分类索引、3089 条物种记录，支持跨域、无需密钥）。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/download/"><div class="dir-head"><span class="dir-name">下载</span><span class="dir-meta">/download/</span></div><p class="dir-desc">名录 CSV、归档包 ZIP、Darwin Core Archive 与外部权威库对照表直接下载。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/list/name-issues/"><div class="dir-head"><span class="dir-name">命名差异</span><span class="dir-meta">/list/name-issues/</span></div><p class="dir-desc">本站名与 GBIF / Catalogue of Life / Blattodea Species File 的对照中需要人工核对的条目，可按类型、来源、关键词筛选。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/changelog/"><div class="dir-head"><span class="dir-name">版本记录</span><span class="dir-meta">/changelog/</span></div><p class="dir-desc">每个版本（发布日期）的变更清单，附归档包与 Atom 订阅。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/guestbook/"><div class="dir-head"><span class="dir-name">留言</span><span class="dir-meta">/guestbook/</span></div><p class="dir-desc">留言板（需 GitHub 账号登录）。</p></a></li>
</ul>

<section class="colophon-grid" aria-label="简介与联系">
  <div class="colophon-col">
    <h2>简介与引用</h2>
    <p>出处：<strong>班奈特格林（bilibili）</strong>编纂，个人制作，免费发布（等效 CC BY 4.0，注明作者可随意参考使用；插图版权归各摄影师）。当前版本：<strong>{{ site.dataset.version }} 正式版</strong>；<code>*</code> 为模式种，(N) 为文末参考文献编号。</p>
    <p>主要参考：《白蚁学》《世界白蚁中文名录》《中国动物志》、<a href="https://www.termitologia.net/">termitologia.net</a>、<a href="http://organismnames.com/query.htm">organismnames.com</a>、<a href="https://www.gbif.org/">GBIF</a>；其他参考文献见名录末尾。</p>
    <blockquote>{% if site.dataset.doi %}班奈特格林. (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》({{ site.dataset.version }} 版) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}班奈特格林. (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》({{ site.dataset.version }} 正式版). https://termite-extant-isoptera.org/{% endif %}</blockquote>
    {% if site.dataset.doi %}<p class="doi-line"><strong>数据集 DOI</strong>：<a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>（版本 DOI）{% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a>（概念 DOI，始终指向最新版）{% endif %} · <a href="{{ site.base_url }}/data/">数据与字段说明</a> · <a href="{{ site.dataset.checklistbank_url }}">ChecklistBank 数据集页</a>（<a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>）</p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>交流与文献补充</h2>
    <p>欢迎补充新发表或漏掉的分类阶元、学名变动与异名、模式产地、分布记录、中文正名的旧译和出处。发的时候顺手带上作者、年份、刊物或书名、DOI 或页码即可，能用的补正会写进名录和版本记录。</p>
    <p><strong>QQ 群</strong>：「班奈特格林的主巢」<code>952218784</code>（在 QQ 搜索群号加入）</p>
    <p><strong>邮箱</strong>：<a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a></p>
    <p>也可以直接在<a href="{{ site.base_url }}/guestbook/">留言板</a>留言，或订阅 <a href="{{ site.base_url }}/changelog.atom">Atom 版本记录</a>。</p>
    <p><strong>多语言翻译说明</strong>：站内各语言版本均包含机器翻译内容；作者仅具备人工核对中文与英文的能力。如发现译文错误或术语不当，欢迎通过上方邮箱或<a href="{{ site.base_url }}/guestbook/">留言板</a>指正。</p>
  </div>
</section>


<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "WebSite",
 "@id": "{{ site.base_url }}/#website",
 "url": "{{ site.base_url }}/",
 "name": {{ site.title_zh | jsonify }},
 "alternateName": {{ site.title_en | jsonify }},
 "inLanguage": ["zh-CN", "en", "es", "vi", "fr", "pt", "de", "ja", "ar", "hi"],
 "publisher": { "@type": "Person", "name": "班奈特格林" },
 "potentialAction": {
  "@type": "SearchAction",
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
