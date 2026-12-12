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
 "sameAs": "https://doi.org/{{ site.dataset.doi }}",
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

<p>白蚁名录 · 现生等翅下目：<strong>13 科、326 属、3021 种、68 亚种</strong>的拉丁学名—中文正名对照，含模式种标记、分布信息与参考文献。作者班奈特格林，{{ site.dataset.version | replace: '.', '-' }} 正式版，注明作者可免费引用。</p>

## 简介

> 出处：bilibili: 班奈特格林 编，个人制作，免费发布，注明作者可随意参考使用。
> 共收录 13 科、326 属、3021 种、68 亚种；`*` 模式种；(N) 为文末参考文献编号。
> 主要参考：《白蚁学》《世界白蚁中文名录》《中国动物志》[termitologia.net](https://www.termitologia.net/)、[organismnames.com](http://organismnames.com/query.htm)、[GBIF](https://www.gbif.org/)、其他参考文献见名录末尾。

**作者**：班奈特格林（bilibili）　**版本**：{{ site.dataset.version }} 正式版　**许可**：免费发布，注明作者可随意参考使用（等效 CC BY 4.0；插图版权归各摄影师，按各图署名与许可使用）。

**建议引用格式**（APA）：
{% if site.dataset.doi %}> 班奈特格林. (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》({{ site.dataset.version }} 版) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}> 班奈特格林. (2026). 《现存等翅下目（白蚁）拉丁学名—中文正名对照名录》(2026.10.17 正式版). https://termite-extant-isoptera.org/{% endif %}

{% if site.dataset.doi %}<p class="doi-line"><strong>数据集 DOI</strong>：<a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>（版本 DOI）{% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a>（概念 DOI，始终指向最新版）{% endif %} · <a href="{{ site.base_url }}/data/">数据与字段说明</a></p>{% endif %}

## 交流与文献补充

**QQ 群**：「班奈特格林的主巢」<code>952218784</code>，在 QQ 里搜索群号就能加入。

**邮箱**：<a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a>

本站想多收集一些能补充名录的文献：新发表或漏掉的分类阶元、学名变动与异名、模式产地、分布记录、中文正名的旧译和出处都行。发的时候顺手带上作者、年份、刊物或书名、DOI 或页码即可，能用的补正会写进名录和版本记录。群里说一声、发邮件，或者去[留言板](https://termite-extant-isoptera.org/guestbook/)留言。

## 页面导航

<ul>
  <li><a href="https://termite-extant-isoptera.org/list/"><strong>名录</strong></a> — 全部类群对照名录（支系—科—亚科—属—种），每个科/属标题下方内嵌 GBIF 分布图。</li>
  <li><a href="https://termite-extant-isoptera.org/search/"><strong>全文搜索</strong></a> — 全站检索：名录、3089 个物种页、统计与数据（支持繁体与拼音）。</li>
  <li><a href="{{ site.base_url }}/papers/"><strong>文献检索</strong></a> — 按拉丁学名、中文名或关键词检索 OpenAlex 与 Crossref 文献，自动合并次异名并支持导出 GB/T 7714 / BibTeX / RIS。</li>
  <li><a href="https://termite-extant-isoptera.org/stats/"><strong>统计</strong></a> — 各阶元（科/亚科/属/种）物种数统计表。</li>
  <li><a href="https://termite-extant-isoptera.org/data/"><strong>数据</strong></a> — 机器可读结构化数据（JSON，按类群拆分，逐文件可访问）。</li>
  <li><a href="{{ site.base_url }}/api/"><strong>API v1</strong></a> — 只读静态 JSON 接口（名称查找、分类索引、3089 条物种记录，支持跨域、无需密钥）。</li>
  <li><a href="https://termite-extant-isoptera.org/download/"><strong>下载</strong></a> — 下载区文件（随 downloads/ 文件夹自动更新）。</li>
  <li><a href="https://termite-extant-isoptera.org/guestbook/"><strong>留言</strong></a> — 留言板（需 GitHub 账号登录）。</li>
  <li><a href="{{ site.base_url }}/basics/"><strong>基础知识</strong></a> — 索引：形态篇（头壳、囟、上颚、翅、跗节、腹板、尾须与内部器官的术语与识别要点，附命名与异名对照），术语口径与名录及各科属页的形态描述一致。</li>
  <li><a href="{{ site.base_url }}/list/name-issues/"><strong>命名差异</strong></a> — 本站名与 GBIF / Catalogue of Life / Blattodea Species File 的对照中需要人工核对的条目，可按类型、来源、关键词筛选。</li>
  <li><a href="{{ site.base_url }}/changelog/"><strong>版本记录</strong></a> — 每个版本（发布日期）的变更清单，可订阅 <a href="{{ site.base_url }}/changelog.atom">Atom</a>。</li>
</ul>


<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "WebSite",
 "@id": "{{ site.base_url }}/#website",
 "url": "{{ site.base_url }}/",
 "name": {{ site.title_zh | jsonify }},
 "alternateName": {{ site.title_en | jsonify }},
 "inLanguage": ["zh-CN", "en", "es"],
 "publisher": { "@type": "Person", "name": "班奈特格林" },
 "potentialAction": {
  "@type": "SearchAction",
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
