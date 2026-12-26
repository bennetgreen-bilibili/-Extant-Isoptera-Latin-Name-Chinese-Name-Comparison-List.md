---
layout: default
title: "API v1：目録の静的 JSON インターフェース"
description: "ラテン学名・中国語正名・シノニム・属名・科名から現生等翅下目目録を読み取れる JSON インターフェース：名称検索テーブル、分類階層、3089 件の種レコード。静的ホスティング、CORS 対応、API キー不要。"
lang: ja
author: 班奈特格林
date: 2026-11-26
version: 2026.12.11
keywords: [シロアリ, 等翅目, Isoptera, API, JSON, 学名, 中国語名, 分類]
permalink: /ja/api/
single_lang: true
---

# API v1

目録の読み取り専用 JSON インターフェースです。名称・分類階層・slug によってデータを取得できます。ファイルはビルド時に生成され、アプリケーションサーバーを経由せず GitHub Pages から直接返されます。

- ベース URL：`https://termite-extant-isoptera.org/api/v1/`
- バージョン：`{{ site.dataset.version }}`（目録データのバージョンと一致）
- ライセンス：CC BY 4.0（引用方法は下記参照）
- 認証：なし。レスポンスには `Access-Control-Allow-Origin: *` が付与され、ブラウザから直接クロスドメイン取得可能
- キャッシュ：GitHub Pages CDN により提供、`Cache-Control: max-age=600`

## エンドポイント

| URL | 内容 |
| --- | --- |
| `/api/v1/index.json` | バージョン、ライセンス、引用形式、エンドポイント一覧、照合仕様 |
| `/api/v1/names.json` | 名称 → 分類群の検索テーブル（有効名、シノニム、中国語名、属、科、亜科を含む） |
| `/api/v1/taxonomy.json` | 系統群 → 科 → 亜科 / 属の階層と件数（種レベル明細を含まない） |
| `/api/v1/species/<slug>.json` | 単一種または亜種の完全レコード（計 3089 件） |
| `/api/v1/genus/<slug>.json` | 単一属の構成種明細（種・亜種）と各分布（計 326 件） |
| `/api/v1/morphology/<trait>.json` | 形態形質別インデックスの種リスト（13 形質）。各項目に原文文言と `b`（species / genus）を含む |
| `/data/name-issues.json` | GBIF、Catalogue of Life、BSF との名称照合および人手による判定結果 |

`<slug>` は学名から生成されます：属名・種小名・亜種小名をハイフンでつなぎ、すべて小文字にします。例えば `Coptotermes formosanus` は `coptotermes-formosanus`、`Zootermopsis nevadensis nevadensis` は `zootermopsis-nevadensis-nevadensis` に対応します。

```bash
curl -s https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json
```

## 名称検索

`names.json` は完全な名称検索テーブルです：一度取得し、ローカルで正規化後のキーによって検索します。静的ホスティングには `?q=` 形式のサーバー側クエリがないため、このファイルが検索層となります。

キーの正規化順序：Unicode NFKC → 前後の空白除去 → 連続する空白を単一スペースへ集約 → 小文字化。学名は大文字・小文字を区別しません。中国語名は簡繁変換せず元の文字のまま一致させます。

```python
import re
import unicodedata

def normalize(name):
    text = unicodedata.normalize("NFKC", name)
    return re.sub(r"\s+", " ", text).strip().lower()
```

各値には `match` フィールドが付与され、値は以下のとおりです：

| `match` | 意味 | 主なフィールド |
| --- | --- | --- |
| `accepted` | 有効名（種または亜種） | `slug`、`rank`、`page` |
| `synonym` | シノニム | `acceptedSlug`、`accepted` |
| `zh` | 中国語正名 | `slug`、`latin` |
| `genus` | 属 | `slug`、`page` |
| `family` | 科 | `slug`、`page` |
| `subfamily` | 亜科 | `slug`、`page` |
| `ambiguous` | 同一キーが複数の分類群に一致 | `candidates` |

キーが存在しない場合は目録に未収録であることを示します。`ambiguous` では勝手に 1 件を選ばず、`candidates` に全候補を列挙して呼び出し側の判断に委ねます。中国語名「阿马尼」が 2 種のツチシロアリ（*Odontotermes amanicus* と *Odontotermes amaniensis*）に同時に対応する例は、サイト内に実在する重複名です。

検索テーブルにはさらに 2 種類の表記揺れも収録されています：学名＋命名者（例：`coptotermes formosanus shiraki, 1909`）、および亜属括弧を除いた表記（例：`coptotermes changtaiensis` で `Coptotermes (Polycrinitermes) changtaiensis` に一致）です。

## 種レコード

`/api/v1/species/<slug>.json` は 1 種または 1 亜種の全フィールドを含みます：

| フィールド | 説明 |
| --- | --- |
| `apiVersion`、`version` | API バージョンおよびデータバージョン |
| `latin`、`zh`、`rank` | 学名、中国語正名、階級（`species` または `subspecies`） |
| `authorship` | 命名者と発表年 |
| `isTypeSpecies` | 模式種かどうか |
| `typeLocality` | 模式産地 |
| `classification` | `clade`、`family`、`subfamily`、`genus` の 4 階層（各階層に `id`、`latin`、`zh`）。亜科がない場合 `subfamily` は `null` |
| `distribution` | `zh`、`en`、`es` の 3 言語による分布情報（種レベルのみ）。`es` は `_data/place_names_es.yml` に基づき地名をスペイン語に置換し、その他は英語原文を保持 |
| `morphology` | 構造化形態形質：`basis`（`species` / `genus`）、`status`、`castes`（兵蟻/職蟻/有翅虫/ニンフ → 頭部・触角などの原文文言）、`diagnosis`、`source`。出典がない場合は空オブジェクト |
| `synonyms` | シノニム配列。`asPublished`、`name`、`authorship`、`reference`、`note`、`typeLocality`、`localityAlignment` を含む |
| `subspecies` | 亜種配列（種レベルのみ） |
| `parent` | 所属種の `latin`、`zh`、`slug`（亜種のみ） |
| `authorityChecks` | 該当名称と GBIF / CoL / BSF との差異項目（差異がある場合のみ出現） |
| `authorityReview` | 人手による判定記録（記録がある場合のみ出現） |
| `pageUrl`、`apiUrl` | 対応する人間可読ページ URL と API URL |

`reference` は原典のページ番号、`asPublished` は目録での原表記です。`localityAlignment` はシノニムの模式産地が有効名と一致するかどうかを示します。

## 属レコード

`/api/v1/genus/<slug>.json` は 1 属の構成種明細で、「ある属にどの種が含まれ、どこに分布するか」といった検索に利用できます。属の slug は属名の小文字（例：`Amitermes` → `amitermes`）です。

| フィールド | 説明 |
| --- | --- |
| `latin`、`zh`、`slug` | 属名、中国語属名、slug |
| `classification` | `clade`、`family`、`subfamily`、`genus` の 4 階層 |
| `counts` | その属の種数および亜種数 |
| `members` | 構成種配列。各項目に `latin`、`zh`、`rank`、`authorship`、`distribution`（種レベルのみ）、`slug`、`pageUrl` を含む |
| `pageUrl`、`apiUrl` | 属ページ URL と API URL |

## 分類インデックス

`/api/v1/taxonomy.json` は系統群・科・亜科・属とその件数を返し、ドロップダウン・フィルタ・統計表の構築に適しています。種レベルの明細は個別の種レコードにのみ格納され、分類インデックスには重複して含めません。

```json
{
  "apiVersion": "1",
  "version": "2026.12.11",
  "counts": {"clades": 6, "families": 13, "subfamilies": 18, "genera": 326, "species": 3021, "subspecies": 68},
  "clades": [{"id": "isoptera", "latin": "Extant Isoptera", "zh": "现存等翅下目", "parentId": ""}],
  "families": [
    {
      "id": "mastotermitidae",
      "latin": "Mastotermitidae",
      "zh": "澳白蚁科",
      "cladeId": "isoptera",
      "subfamilies": [],
      "genera": [
        {
          "id": "mastotermes",
          "latin": "Mastotermes",
          "zh": "澳白蚁属",
          "subfamilyId": "",
          "typeSpecies": "Mastotermes darwiniensis",
          "counts": {"species": 1, "subspecies": 0}
        }
      ]
    }
  ]
}
```

## 命名の差異

`/data/name-issues.json` は本サイト既存の公開コピーであり、本サイト名と GBIF・Catalogue of Life・Blattodea Species File との照合結果を記録しています。各項目に `source`、`group`、`kind`、`theirs`、`accepted`、`match`、`note` などのフィールドを含み、`synonym_pairs` はデータベース間のシノニムペアを、`species_authority` は有効名ごとに外部シノニムを集約して記録しています。

## コード例

### Python

```python
import json
import urllib.request

base = "https://termite-extant-isoptera.org/api/v1"
names = json.load(urllib.request.urlopen(base + "/names.json"))
hit = names.get("台湾乳白蚁")

if hit and hit["match"] == "zh":
    record = json.load(urllib.request.urlopen(base + "/species/" + hit["slug"] + ".json"))
    print(record["latin"], record["classification"]["family"]["latin"])
```

### R

```r
library(jsonlite)
x <- fromJSON("https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json")
x$classification$family$latin
x$synonyms$name
```

### Excel Power Query

slug を指定して 1 件のレコードを直接取得する場合：

```text
let
    Source = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json")),
    Synonyms = Source[synonyms]
in
    Synonyms
```

名称で検索する場合：まず `names.json` を取得し、`Record.Field` でキーを取り出します。

```text
let
    Names = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/names.json")),
    Hit = Record.Field(Names, "coptotermes formosanus")
in
    Hit
```

一括クレンジングの際は `names.json` を 1 回だけダウンロードし、ローカルでテーブルに変換してからご自身の名称列と結合してください（1 件ずつのリクエストは行わないでください）。

### curl と jq

```bash
curl -s https://termite-extant-isoptera.org/api/v1/names.json \
  | jq '.["termes errabundus"]'
```

## バージョンと引用

`apiVersion` は `1` です。フィールドの追加ではバージョンは変わりません。フィールドの削除や意味の変更を行う場合は `/api/v2/` を新設し、v1 は維持されます。データバージョンは目録の公開に合わせて更新され、最終更新日は `index.json` の `dateModified` に記録されています。

本インターフェースまたはデータを引用する際は、データセットのバージョン DOI をご使用ください：

> 班奈特格林. 现存等翅下目（白蚁）拉丁学名—中文正名对照名录（{{ site.dataset.version }} 版）. Zenodo. https://doi.org/{{ site.dataset.doi }}

{% if site.dataset.checklistbank_url %}<p>本目録は ChecklistBank（Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>）でも公開されており、標準 ChecklistBank API からメタデータを照会できます：<a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>。コンセプト DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> は常に最新版を指し、本版の DOI <code>{{ site.dataset.checklistbank_version_doi }}</code> は {{ site.dataset.checklistbank_version_date }} のインポートスナップショットに対応します。</p>{% endif %}

ライセンスは [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) です：著者と出典を明記すれば、複製・再配布・改変が自由に行えます。

## エラーと制限

- 存在しない slug は JSON ではなく GitHub Pages の 404 ページ（HTML）を返します。呼び出し側は HTTP ステータスコードで判定してください。
- 本 API はあいまい検索・ピンイン検索・全文検索を提供していません。これらはサイト内検索ページで提供されています。
- 名称照合は目録に収録された綴りのみを対象とし、スペル修正や外部シノニムデータベースの自動展開は行いません。
- `names.json` は非圧縮で約 2.9 MB です（HTTP 転送時には gzip 圧縮されます）。一括処理の際は 1 回のみ取得してください。
