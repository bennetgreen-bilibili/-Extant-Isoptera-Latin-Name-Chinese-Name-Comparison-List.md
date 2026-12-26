---
layout: default
title: 構造化データ：JSON 分類ツリーと Darwin Core
description: "機械可読な JSON 構造化データ：入口 data/index.json に完全な分類ツリーを収録し、残りの 22 ファイルは系統群・科・亜科ごとに分割。フィールドには学名・中国語名・命名者・模式産地・分布を含み、Darwin Core アーカイブおよび DOI 付きデータセットを併設。｜シロアリ目録：現生等翅下目 13 科・326 属・3021 種・68 亜種。"
lang: ja
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [シロアリ, 等翅目, Isoptera, 構造化データ, JSON, 目録, 分類, Termitidae]
permalink: /ja/data/
---

# 構造化データ

<p>本サイトの機械可読データは分類群ごとに分割されており、入口は <a href="{{ site.base_url }}/ja/data/index.json"><code>data/index.json</code></a>（6 系統群・13 科・18 亜科の完全な分類ツリーと全ファイルリストを含む）です。以下の <strong>22 個の JSON ファイル</strong>は個別にアクセス・ダウンロードできます。</p>

## アーカイブデータセットと DOI

<p>全目録は引用可能なアーカイブデータセットとしても整理されています（<strong>3089 レコード</strong>：個別 CSV、分類ツリー JSON、シノニム縦持ち表、参考文献表。DataCite 4.6 メタデータおよび CC BY 4.0 ライセンス付き）。直接ダウンロード可能：
<a href="{{ site.base_url }}/{{ site.dataset.archive_file }}"><code>{{ site.dataset.archive_file }}</code></a>。</p>

<ul>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-checklist.csv"><code>dataset/data/isoptera-checklist.csv</code></a> — 3089 行の個別分類群表（中国語正名・模式産地・分布・シノニムを含む）</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-taxonomy.json"><code>dataset/data/isoptera-taxonomy.json</code></a> — 完全分類ツリー（系統群—科—亜科—属—種/亜種）</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-synonyms.csv"><code>dataset/data/isoptera-synonyms.csv</code></a> — シノニム縦持ち表（模式産地・整列ステータス・参照列 localitySource / localityCounts を含む）</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-counts.csv"><code>dataset/data/isoptera-counts.csv</code></a> — 科/亜科レベルの件数</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-references.csv"><code>dataset/data/isoptera-references.csv</code></a> — 77 件の参考文献（DOI があるものは各項目に記載）</li>
  <li><a href="{{ site.base_url }}/dataset/datapackage.json"><code>datapackage.json</code></a> — フィールド辞書（Frictionless Data Package）</li>
  <li><a href="{{ site.base_url }}/dataset/datacite-metadata.xml"><code>datacite-metadata.xml</code></a> — DataCite メタデータ記録</li>
  <li><a href="{{ site.base_url }}/dataset/README.md">データセット説明 README</a> — 出典、方法、フィールド、制限、引用</li>
</ul>

{% if site.dataset.checklistbank_url %}<p><strong>ChecklistBank での公開</strong>：本目録の Darwin Core Archive は ChecklistBank にも同期公開されています。<a href="{{ site.dataset.checklistbank_url }}">データセットページ</a>（Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>）。コンセプト DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> は常に最新版を指し、本版の DOI <code>{{ site.dataset.checklistbank_version_doi }}</code> は {{ site.dataset.checklistbank_version_date }} のインポートスナップショットに対応します。機械可読メタデータ API：<a href="{{ site.dataset.checklistbank_api }}"><code>api.checklistbank.org/dataset/{{ site.dataset.checklistbank_key }}</code></a>。</p>{% endif %}

{% if site.dataset.doi %}<p><strong>DOI（バージョン {{ site.dataset.version }}）</strong>：<a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% if site.dataset.concept_doi %}　<strong>コンセプト DOI（常に最新版を指す）</strong>：<a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a>{% endif %}</p>

<p><strong>引用形式（APA）</strong>：班奈特格林. (2026). 『現生等翅下目（シロアリ）ラテン学名—中国語正名対照目録』({{ site.dataset.version }} 版) [Data set]. {{ site.dataset.publisher }}. <a href="https://doi.org/{{ site.dataset.doi }}">https://doi.org/{{ site.dataset.doi }}</a></p>{% else %}<p><strong>引用形式（APA）</strong>：班奈特格林. (2026). 『現生等翅下目（シロアリ）ラテン学名—中国語正名対照目録』({{ site.dataset.version }} 版) [Data set]. <a href="{{ site.base_url }}/">{{ site.base_url }}/</a></p>

<p>このアーカイブパッケージは DOI アーカイブ形式で準備されています（README、DataCite メタデータ、CC BY 4.0 ライセンス、SHA-256 チェックサムを含む）。永続 DOI の発行後は本節と全サイトのフッターに表示されます。</p>{% endif %}

{% include citation.html %}


## 系統群 / 科別

<ul>
  <li><a href="{{ site.base_url }}/ja/data/mastotermitidae.json"><strong>ムカシシロアリ科</strong> Mastotermitidae</a> — 1 属 · 1 種</li>
  <li><a href="{{ site.base_url }}/ja/data/teletisoptera.json"><strong>Teletisoptera</strong>（オオシロアリ科 Archotermopsidae / シュウカクシロアリ科 / オオシロアリ科 Hodotermopsidae / カブトシロアリ科）</a> — 4 科 · 8 属 · 37 種</li>
  <li><a href="{{ site.base_url }}/ja/data/kalotermitidae.json"><strong>レイビシロアリ科</strong> Kalotermitidae</a> — 23 属 · 480 種</li>
  <li><a href="{{ site.base_url }}/ja/data/neoisoptera-excl-termitidae.json"><strong>新等翅類（シロアリ科を除く）</strong> Neoisoptera excl. Termitidae（スナシロアリ科 / ミゾガシラシロアリ科 / ノコギリシロアリ科 / ハシラシロアリ科 / Termitogetonidae / イシロアリ科）</a> — 6 科 · 14 属 · 359 種</li>
</ul>

## シロアリ科 Termitidae（18 亜科 · 亜科別ファイル）

<ul>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/amitermitinae.json">アミテルメス亜科 Amitermitinae</a> — 14 属 · 194 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/apicotermitinae.json">アピコテルメス亜科 Apicotermitinae</a> — 68 属 · 241 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/crepititermitinae.json">Crepititermitinae 亜科 Crepititermitinae</a> — 1 属 · 1 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/cubitermitinae.json">Cubitermitinae 亜科 Cubitermitinae</a> — 28 属 · 149 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/cylindrotermitinae.json">Cylindrotermitinae 亜科 Cylindrotermitinae</a> — 2 属 · 9 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/engelitermitinae.json">Engelitermitinae 亜科 Engelitermitinae</a> — 1 属 · 1 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/foraminitermitinae.json">Foraminitermitinae 亜科 Foraminitermitinae</a> — 3 属 · 10 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/forficulitermitinae.json">Forficulitermitinae 亜科 Forficulitermitinae</a> — 1 属 · 1 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/macrotermitinae.json">キノコシロアリ亜科 Macrotermitinae</a> — 12 属 · 373 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/microcerotermitinae.json">Microcerotermitinae 亜科 Microcerotermitinae</a> — 2 属 · 150 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/mirocapritermitinae.json">Mirocapritermitinae 亜科 Mirocapritermitinae</a> — 14 属 · 135 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/nasutitermitinae.json">テングシロアリ亜科 Nasutitermitinae</a> — 81 属 · 606 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/neocapritermitinae.json">Neocapritermitinae 亜科 Neocapritermitinae</a> — 3 属 · 20 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/promirotermitinae.json">Promirotermitinae 亜科 Promirotermitinae</a> — 2 属 · 39 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/protohamitermitinae.json">Protohamitermitinae 亜科 Protohamitermitinae</a> — 2 属 · 2 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/sphaerotermitinae.json">Sphaerotermitinae 亜科 Sphaerotermitinae</a> — 1 属 · 1 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/syntermitinae.json">Syntermitinae 亜科 Syntermitinae</a> — 22 属 · 105 種</li>
  <li><a href="{{ site.base_url }}/ja/data/termitidae/termitinae.json">シロアリ亜科 Termitinae</a> — 23 属 · 107 種</li>
</ul>

## 検索インデックスとプログラムアクセス

<ul>
  <li><a href="{{ site.base_url }}/search-index.json"><code>search-index.json</code></a> — 目録検索インデックス（ピンイン / 繁体字 / シノニム、所属科フィールドを含む；<code>build_search_index.py</code> により生成）</li>
  <li><a href="{{ site.base_url }}/ja/api/"><strong>API v1</strong></a> — 読み取り専用 JSON インターフェース：<a href="{{ site.base_url }}/ja/api/v1/names.json"><code>api/v1/names.json</code></a> に 11,486 の名称キー（学名・中国語正名・シノニム・属/科。<code>match</code> と曖昧さ候補を返す）を収録し、<a href="{{ site.base_url }}/ja/api/v1/species/coptotermes-formosanus.json"><code>api/v1/species/&lt;slug&gt;.json</code></a> が単一の種/亜種レコードを返します。エンドポイントとフィールドは <a href="{{ site.base_url }}/ja/api/">API ドキュメント</a> を、機械可読なエンドポイント一覧は <a href="{{ site.base_url }}/ja/api/v1/index.json"><code>index.json</code></a> を参照してください。</li>
  <li><a href="{{ site.base_url }}/ja/data/name-issues.json"><code>data/name-issues.json</code></a> — 命名の差異と要確認リスト（3 種類の問題、外部レコードリンク、一致信頼度；<code>synonym_pairs</code> は本サイト名と外部データベース有効名の関係（シノニム / 組み合わせ差異）・有効名の方向（外部名 / 本サイト名 / 未定）・各データベースの判定と補記状況をペアごとに示し、<code>species_authority</code> は種ページからの逆引き用。同内容の <a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv">CSV</a> および <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv">ペア対応 CSV</a>）</li>
  <li><a href="{{ site.base_url }}/sitemap.txt">sitemap.txt</a> — 全サイト URL リスト（1 行 1 絶対 URL）</li>
  <li>購読：<a href="{{ site.base_url }}/feed.xml">feed.xml（Atom）</a> · <a href="{{ site.base_url }}/feed.json">feed.json（JSON Feed）</a> · <a href="{{ site.base_url }}/changelog.atom">changelog.atom（更新履歴）</a></li>
  <li>検索発見：<a href="{{ site.base_url }}/opensearch.xml">opensearch.xml</a>（ブラウザに本サイトを検索エンジンとして追加可能。検索 URL は <code>/search/?q=…</code>）</li>
</ul>

<h2 id="authority">外部権威データベースとの照合</h2>

<p>各種ページの「他データベース」セクションは、<code>.github/workflows/build_authority_links.py</code> が学名で
<a href="https://api.gbif.org/v1/species/match">GBIF Backbone API</a>、
<a href="https://api.checklistbank.org/">Catalogue of Life ChecklistBank API</a>、
<a href="https://query.wikidata.org/">Wikidata SPARQL</a>（P225 分類群学名）に照会して生成しており、外部リンクと整合性の注記を提供するのみで、<strong>本サイトの分類データは一切変更しません</strong>。
{%- if site.data.authority_links %}{%- assign A = site.data.authority_links %}{%- assign C = A.meta.counts %}
現在のキャッシュ（取得日 {{ A.meta.generated | slice: 0, 10 }}）：<strong>{{ C.total }}</strong> 学名のうち、GBIF 外部リンクあり <strong>{{ C.gbif_linked }}</strong> 件（有効名 {{ C.gbif_accepted }}、シノニム {{ C.gbif_synonym }}）、Catalogue of Life 外部リンクあり <strong>{{ C.col_linked }}</strong> 件、Wikidata 項目あり <strong>{{ C.wikidata }}</strong> 件。両データベースの有効名と完全一致 <strong>{{ C.consistent }}</strong> 件、注記付き <strong>{{ C.flagged }}</strong> 件。{%- endif %}</p>

<ul>
  <li><a href="{{ site.base_url }}/downloads/isoptera-authority-crossref.csv"><code>isoptera-authority-crossref.csv</code></a> — 整合性照合表（GBIF / Catalogue of Life の ID・ステータス・有効名・Wikidata QID・差異フラグを個別に記載）。ダウンロードして独自の照合や改訂に利用できます。</li>
  <li>外部リンク規則：GBIF は <code>matchType=EXACT</code>（または FUZZY かつ confidence ≥ 95）かつ階級が種/亜種の場合にのみリンクを付与し、属レベルや低信頼度の結果を本種として誤認することを防ぎます。Catalogue of Life のリンクは ChecklistBank の name usage ページを指します。</li>
  <li>世界目録との照合：Blattodea Species File（<a href="https://cockroach.speciesfile.org">cockroach.speciesfile.org</a>、旧 Isoptera Species File を統合、TaxonWorks / TaxonPages により構築）{% if site.data.bsf_links %}{% assign B = site.data.bsf_links.meta.counts %}——有効名 <strong>{{ B.valid }}</strong> 件、シノニム <strong>{{ B.synonym }}</strong> 件を自動一致、人手確認待ちまたは未収録は <strong>{{ B.ambiguous }}</strong> / <strong>{{ B.missing }}</strong> 件です。種ページ上では自動一致項目に「自動一致」と表示され、人手確認後に初めて「人手確認済み」と表示されます（確認手順はリポジトリ内 <code>_tools/bsf对照/操作说明.md</code> を参照）{% endif %}</li>
  <li>構造化データ：種ページにはさらに schema.org <code>Taxon</code> + <code>BreadcrumbList</code> JSON-LD を備え、<code>sameAs</code> は上記外部データベース項目を指し、<code>isPartOf</code> を通じて本サイトの Dataset エンティティと関連付けられています。</li>
  <li><a href="{{ site.base_url }}/ja/data/references.json"><code>data/references.json</code></a> — 77 件の参考文献の Crossref 拡張データ（DOI、Crossref 書誌フィールド、GB/T 7714 形式 / APA / Vancouver 引用、BibTeX / RIS / CSL-JSON）。</li>
</ul>
