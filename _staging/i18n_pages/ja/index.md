---
layout: default
title: シロアリ目録 — 現生等翅下目：分類・学名・分布
description: "シロアリ目録：現生等翅下目 13 科・18 亜科・326 属・3021 種・68 亜種を収録。学名・シノニム・ピンイン・分布で検索でき、分類上の位置・模式産地・分布地図・語源・文献を確認可能。各階級の種数統計付き、データダウンロード対応（JSON、Darwin Core、DOI）、多言語 UI 対応。"
lang: ja
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [シロアリ, 等翅目, Isoptera, 学名, 中国語名, 目録, 分類, Termitidae]
permalink: /ja/
---

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "@id": "https://termite-extant-isoptera.org/#dataset",
{% if site.dataset.doi %} "identifier": { "@type": "PropertyValue", "propertyID": "DOI", "value": "{{ site.dataset.doi }}" },
 "sameAs": ["https://doi.org/{{ site.dataset.doi }}"{%- if site.dataset.checklistbank_url -%}, "https://doi.org/{{ site.dataset.checklistbank_doi }}", {{ site.dataset.checklistbank_url | jsonify }}{%- endif -%}],
{% endif %}
 "name": "現生等翅下目（シロアリ）ラテン学名—中国語正名対照目録（{{ site.dataset.version }}）",
 "alternateName": "Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List",
 "description": "現生等翅下目（シロアリ）の対照目録：13 科、326 属、3021 種、68 亜種。データは系統群/科/亜科別に分割され、入口の data/index.json に完全な分類ツリーを含みます。",
 "url": "https://termite-extant-isoptera.org/",
 "creator": {
  "@type": "Person",
  "name": "班奈特格林"
 },
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "inLanguage": "ja",
 "version": "{{ site.dataset.version }}",
 "datePublished": "2026-10-13",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "distribution": [
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "分類ツリーとファイル一覧 index.json",
   "contentUrl": "https://termite-extant-isoptera.org/data/index.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "ムカシシロアリ科 Mastotermitidae",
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
   "name": "レイビシロアリ科 Kalotermitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/kalotermitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "新等翅類（シロアリ科を除く）Neoisoptera excl. Termitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/neoisoptera-excl-termitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "アミテルメス亜科 Amitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/amitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "アピコテルメス亜科 Apicotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/apicotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Crepititermitinae 亜科 Crepititermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/crepititermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Cubitermitinae 亜科 Cubitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cubitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Cylindrotermitinae 亜科 Cylindrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cylindrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Engelitermitinae 亜科 Engelitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/engelitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Foraminitermitinae 亜科 Foraminitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/foraminitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Forficulitermitinae 亜科 Forficulitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/forficulitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "キノコシロアリ亜科 Macrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/macrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Microcerotermitinae 亜科 Microcerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/microcerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Mirocapritermitinae 亜科 Mirocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/mirocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "テングシロアリ亜科 Nasutitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/nasutitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Neocapritermitinae 亜科 Neocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/neocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Promirotermitinae 亜科 Promirotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/promirotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Protohamitermitinae 亜科 Protohamitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/protohamitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Sphaerotermitinae 亜科 Sphaerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/sphaerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Syntermitinae 亜科 Syntermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/syntermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "シロアリ亜科 Termitinae",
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

<section class="count-ledger" aria-label="目録の規模">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">科</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">亜科</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">属</span></div>
  <div class="count-item"><span class="count-num">3,021</span><span class="count-label">種</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">亜種</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/ja/list/">目録を開く</a>
    <a href="{{ site.base_url }}/ja/search/">全文検索</a>
  </div>
</section>

{% include morphology-coverage.html %}

## ページナビゲーション

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/list/"><div class="dir-head"><span class="dir-name">目録</span><span class="dir-meta">/list/</span></div><p class="dir-desc">全分類群対照目録のインデックス（系統群—科—亜科—属—種）。各科・属ページに GBIF 分布図を埋め込み、使用文献は各科・亜科解説内に掲載しています。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/search/"><div class="dir-head"><span class="dir-name">全文検索</span><span class="dir-meta">/search/</span></div><p class="dir-desc">サイト内検索：目録、3089 の種ページ、統計、データ（繁体字・ピンイン対応）。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/papers/"><div class="dir-head"><span class="dir-name">文献検索</span><span class="dir-meta">/papers/</span></div><p class="dir-desc">ラテン学名・中国語名・キーワードで OpenAlex と Crossref の文献を検索。シノニム自動統合、GB/T 7714 / BibTeX / RIS 形式出力に対応。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/basics/"><div class="dir-head"><span class="dir-name">基礎知識</span><span class="dir-meta">/basics/</span></div><p class="dir-desc">形態編（頭殻・泉孔・大顎・翅・跗節・腹板・尾須・内部器官の用語と識別要点、命名・シノニム対照付き）。用語基準はサイト全体で統一されています。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/stats/"><div class="dir-head"><span class="dir-name">統計</span><span class="dir-meta">/stats/</span></div><p class="dir-desc">各階級（科 / 亜科 / 属 / 種）の種数統計表。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/data/"><div class="dir-head"><span class="dir-name">データ</span><span class="dir-meta">/data/</span></div><p class="dir-desc">機械可読な構造化データ（JSON、分類群別分割、個別アクセス可能）および DOI 付きアーカイブデータセット。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/api/</span></div><p class="dir-desc">読み取り専用の静的 JSON インターフェース（名称検索、分類インデックス、3089 件の種レコード、CORS 対応、キー不要）。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/download/"><div class="dir-head"><span class="dir-name">ダウンロード</span><span class="dir-meta">/download/</span></div><p class="dir-desc">目録 CSV、アーカイブ ZIP、Darwin Core Archive および外部権威データベース対照表を直接ダウンロード。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/list/name-issues/"><div class="dir-head"><span class="dir-name">命名差異</span><span class="dir-meta">/list/name-issues/</span></div><p class="dir-desc">本サイト名と GBIF / Catalogue of Life / Blattodea Species File の照合で人手確認が必要な項目。種類・出典・キーワードで絞り込み可能。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/changelog/"><div class="dir-head"><span class="dir-name">更新履歴</span><span class="dir-meta">/changelog/</span></div><p class="dir-desc">各バージョン（公開日）の変更一覧。アーカイブおよび Atom 購読付き。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/guestbook/"><div class="dir-head"><span class="dir-name">掲示板</span><span class="dir-meta">/guestbook/</span></div><p class="dir-desc">掲示板（GitHub アカウントでログインが必要）。</p></a></li>
</ul>

<section class="colophon-grid" aria-label="概要と連絡先">
  <div class="colophon-col">
    <h2>概要と引用</h2>
    <p>出典：<strong>班奈特格林（bilibili）</strong>編纂、個人制作、無料公開（CC BY 4.0 相当、著者表記により自由に参照・利用可能。挿絵の著作権は各撮影者に帰属）。現行バージョン：<strong>{{ site.dataset.version }} 正式版</strong>。<code>*</code> は模式種、(N) は末尾の参考文献番号です。</p>
    <p>主な参考文献：『白蚁学』『世界白蚁中文名录』『中国动物志』、<a href="https://www.termitologia.net/">termitologia.net</a>、<a href="http://organismnames.com/query.htm">organismnames.com</a>、<a href="https://www.gbif.org/">GBIF</a>。その他の参考文献は目録末尾を参照してください。</p>
    <blockquote>{% if site.dataset.doi %}班奈特格林. (2026). 『現生等翅下目（シロアリ）ラテン学名—中国語正名対照目録』({{ site.dataset.version }} 版) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}班奈特格林. (2026). 『現生等翅下目（シロアリ）ラテン学名—中国語正名対照目録』({{ site.dataset.version }} 正式版). https://termite-extant-isoptera.org/{% endif %}</blockquote>
    {% if site.dataset.doi %}<p class="doi-line"><strong>データセット DOI</strong>：<a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>（バージョン DOI）{% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a>（コンセプト DOI、常に最新版を指す）{% endif %} · <a href="{{ site.base_url }}/ja/data/">データとフィールド説明</a> · <a href="{{ site.dataset.checklistbank_url }}">ChecklistBank データセットページ</a>（<a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>）</p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>交流と文献提供</h2>
    <p>新規発表または漏れている分類階級、学名変更やシノニム、模式産地、分布記録、中国語正名の旧訳および出典の提供を歓迎します。著者・年・誌名または書名・DOI やページ番号を添えてお送りいただければ、採用した訂正を目録と更新履歴に反映します。</p>
    <p><strong>QQ グループ</strong>：「班奈特格林的主巢」<code>952218784</code>（QQ で番号検索して参加）</p>
    <p><strong>メール</strong>：<a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a></p>
    <p><a href="{{ site.base_url }}/ja/guestbook/">掲示板</a>への直接投稿や、<a href="{{ site.base_url }}/changelog.atom">Atom 更新履歴</a>の購読も可能です。</p>
    <p><strong>多言語翻訳について</strong>：サイト内の各言語版には機械翻訳の内容が含まれています。著者が人手で確認できるのは中国語と英語のみです。誤訳や不適切な用語を見つけた場合は、上記メールまたは<a href="{{ site.base_url }}/ja/guestbook/">掲示板</a>にてお知らせください。</p>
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
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/ja/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
