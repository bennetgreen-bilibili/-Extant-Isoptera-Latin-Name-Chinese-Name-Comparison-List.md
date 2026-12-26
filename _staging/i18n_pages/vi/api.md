---
layout: default
title: "API v1: Giao diện JSON tĩnh của danh lục"
description: "Giao diện JSON đọc danh lục phân bộ Mối hiện sinh theo tên khoa học Latinh, tên chuẩn tiếng Trung, tên đồng danh, tên chi hoặc tên họ: bảng tra cứu tên, phân cấp phân loại và 3089 bản ghi loài; lưu trữ tĩnh, hỗ trợ CORS, không cần khóa API."
lang: vi
author: 班奈特格林
date: 2026-11-26
version: 2026.12.11
keywords: [mối, Isoptera, API, JSON, tên khoa học, danh lục, phân loại]
permalink: /vi/api/
single_lang: true
---

# API v1

Giao diện JSON chỉ đọc của danh lục, cho phép truy xuất dữ liệu theo tên, cấp phân loại hoặc slug. Các tệp được sinh tại thời điểm xây dựng trang và trả về trực tiếp qua GitHub Pages, không qua máy chủ ứng dụng.

- Địa chỉ gốc: `https://termite-extant-isoptera.org/api/v1/`
- Phiên bản: `{{ site.dataset.version }}`, đồng nhất với phiên bản dữ liệu danh lục
- Giấy phép: CC BY 4.0, cách trích dẫn xem bên dưới
- Xác thực: không cần; phản hồi có `Access-Control-Allow-Origin: *`, trình duyệt có thể đọc chéo miền trực tiếp
- Bộ nhớ đệm: do CDN của GitHub Pages cung cấp, `Cache-Control: max-age=600`

## Các điểm cuối (Endpoints)

| URL | Nội dung |
| --- | --- |
| `/api/v1/index.json` | Phiên bản, giấy phép, định dạng trích dẫn, danh sách điểm cuối và ngữ nghĩa khớp tên |
| `/api/v1/names.json` | Bảng tra cứu tên → đơn vị phân loại, gồm tên chấp nhận, đồng danh, tên tiếng Trung, chi, họ, phân họ |
| `/api/v1/taxonomy.json` | Phân cấp nhánh → họ → phân họ / chi và số lượng, không gồm chi tiết cấp loài |
| `/api/v1/species/<slug>.json` | Bản ghi đầy đủ của một loài hoặc phân loài, tổng cộng 3089 tệp |
| `/api/v1/genus/<slug>.json` | Chi tiết các thành viên (loài và phân loài) của một chi kèm phân bố từng loài, tổng cộng 326 tệp |
| `/api/v1/morphology/<trait>.json` | Danh sách loài lập chỉ mục theo đặc điểm hình thái (13 đặc điểm), mỗi mục gồm câu trích nguyên văn và `b` (species / genus) |
| `/data/name-issues.json` | Đối chiếu tên với GBIF, Catalogue of Life, BSF và phán định thủ công |

`<slug>` được tạo từ tên khoa học: tên chi, tính từ chỉ loài, tính từ chỉ phân loài nối lần lượt bằng dấu gạch nối, viết thường toàn bộ. Ví dụ `Coptotermes formosanus` tương ứng `coptotermes-formosanus`, `Zootermopsis nevadensis nevadensis` tương ứng `zootermopsis-nevadensis-nevadensis`.

```bash
curl -s https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json
```

## Tra cứu tên

`names.json` là bảng tra cứu tên đầy đủ: tải một lần rồi tra cục bộ theo khóa đã chuẩn hóa. Lưu trữ tĩnh không có truy vấn máy chủ dạng `?q=`, tệp này đóng vai trò tầng truy vấn.

Thứ tự chuẩn hóa khóa: Unicode NFKC → cắt khoảng trắng đầu cuối → gộp khoảng trắng liên tiếp thành một dấu cách → chuyển thành chữ thường. Tên khoa học không phân biệt chữ hoa/thường. Tên tiếng Trung khớp theo nguyên ký tự, không chuyển đổi phồn/giản thể.

```python
import re
import unicodedata

def normalize(name):
    text = unicodedata.normalize("NFKC", name)
    return re.sub(r"\s+", " ", text).strip().lower()
```

Mỗi giá trị có trường `match` với các giá trị như sau:

| `match` | Ý nghĩa | Trường chính |
| --- | --- | --- |
| `accepted` | Tên chấp nhận (loài hoặc phân loài) | `slug`, `rank`, `page` |
| `synonym` | Tên đồng danh | `acceptedSlug`, `accepted` |
| `zh` | Tên chuẩn tiếng Trung | `slug`, `latin` |
| `genus` | Chi | `slug`, `page` |
| `family` | Họ | `slug`, `page` |
| `subfamily` | Phân họ | `slug`, `page` |
| `ambiguous` | Một khóa khớp nhiều đơn vị phân loại | `candidates` |

Khóa không tồn tại nghĩa là danh lục chưa ghi nhận tên đó. `ambiguous` không tự ý chọn một kết quả: `candidates` liệt kê toàn bộ ứng viên để bên gọi tự quyết định. Tên tiếng Trung «阿马尼» đồng thời tương ứng hai loài mối đất (*Odontotermes amanicus* và *Odontotermes amaniensis*), là trường hợp trùng tên có thật trên trang.

Bảng tra cứu còn ghi nhận hai dạng biến thể: tên khoa học kèm tác giả định danh (ví dụ `coptotermes formosanus shiraki, 1909`) và dạng bỏ ngoặc đơn tên phân chi (ví dụ `coptotermes changtaiensis` có thể khớp `Coptotermes (Polycrinitermes) changtaiensis`).

## Bản ghi loài

`/api/v1/species/<slug>.json` chứa toàn bộ các trường của một loài hoặc phân loài:

| Trường | Mô tả |
| --- | --- |
| `apiVersion`, `version` | Phiên bản giao diện và phiên bản dữ liệu |
| `latin`, `zh`, `rank` | Tên khoa học, tên chuẩn tiếng Trung, bậc phân loại (`species` hoặc `subspecies`) |
| `authorship` | Tác giả và năm định danh |
| `isTypeSpecies` | Có phải là loài chuẩn hay không |
| `typeLocality` | Địa điểm chuẩn gốc |
| `classification` | Bốn bậc `clade`, `family`, `subfamily`, `genus`, mỗi bậc gồm `id`, `latin`, `zh`; nếu không có phân họ thì `subfamily` là `null` |
| `distribution` | Phân bố ở ba ngôn ngữ `zh`, `en`, `es`; chỉ có ở cấp loài. Địa danh ở `es` được đổi sang tiếng Tây Ban Nha theo `_data/place_names_es.yml`, phần còn lại giữ nguyên văn tiếng Anh |
| `morphology` | Đặc điểm hình thái có cấu trúc: `basis` (`species` / `genus`), `status`, `castes` (mối lính/mối thợ/mối cánh/thiếu trùng → các câu nguyên văn về đầu, râu, v.v.), `diagnosis`, `source`; rỗng khi chưa có nguồn |
| `synonyms` | Mảng đồng danh gồm `asPublished`, `name`, `authorship`, `reference`, `note`, `typeLocality`, `localityAlignment` |
| `subspecies` | Mảng phân loài, chỉ có ở cấp loài |
| `parent` | `latin`, `zh`, `slug` của loài trực thuộc; chỉ có ở cấp phân loài |
| `authorityChecks` | Các mục khác biệt giữa tên này với GBIF / CoL / BSF; chỉ xuất hiện khi có khác biệt |
| `authorityReview` | Bản ghi phán định thủ công; chỉ xuất hiện khi có bản ghi |
| `pageUrl`, `apiUrl` | Địa chỉ trang đọc cho người và địa chỉ API tương ứng |

`reference` là số trang tài liệu gốc, `asPublished` là cách viết gốc trong danh lục. `localityAlignment` biểu thị địa điểm chuẩn gốc của tên đồng danh có khớp với tên chấp nhận hay không.

## Bản ghi chi

`/api/v1/genus/<slug>.json` là chi tiết thành viên của một chi, dùng cho truy vấn kiểu «chi này gồm những loài nào, phân bố ở đâu». Slug của chi là tên chi viết thường, ví dụ `Amitermes` tương ứng `amitermes`.

| Trường | Mô tả |
| --- | --- |
| `latin`, `zh`, `slug` | Tên chi, tên chi tiếng Trung, slug |
| `classification` | Bốn bậc `clade`, `family`, `subfamily`, `genus` |
| `counts` | Số loài và số phân loài thuộc chi đó |
| `members` | Mảng thành viên, mỗi mục gồm `latin`, `zh`, `rank`, `authorship`, `distribution` (chỉ cấp loài), `slug`, `pageUrl` |
| `pageUrl`, `apiUrl` | Địa chỉ trang chi và địa chỉ API |

## Chỉ mục phân loại

`/api/v1/taxonomy.json` trả về nhánh, họ, phân họ, chi và số lượng tương ứng, phù hợp để dựng hộp chọn, bộ lọc hoặc bảng thống kê. Chi tiết cấp loài chỉ nằm trong từng bản ghi loài riêng, không lặp lại trong chỉ mục phân loại.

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

## Khác biệt danh pháp

`/data/name-issues.json` là bản sao công khai có sẵn trên trang, ghi nhận kết quả đối chiếu tên trên trang với GBIF, Catalogue of Life và Blattodea Species File: mỗi mục gồm các trường `source`, `group`, `kind`, `theirs`, `accepted`, `match`, `note`, v.v.; `synonym_pairs` ghi các cặp đồng danh liên cơ sở dữ liệu, `species_authority` tổng hợp các đồng danh từ nguồn ngoài theo tên chấp nhận.

## Ví dụ mã nguồn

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

Lấy trực tiếp một bản ghi theo slug:

```text
let
    Source = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json")),
    Synonyms = Source[synonyms]
in
    Synonyms
```

Tra theo tên: tải `names.json` trước, sau đó dùng `Record.Field` để lấy khóa.

```text
let
    Names = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/names.json")),
    Hit = Record.Field(Names, "coptotermes formosanus")
in
    Hit
```

Khi làm sạch hàng loạt chỉ cần tải `names.json` một lần, chuyển thành bảng cục bộ rồi nối (join) với cột tên của bạn, không nên gửi yêu cầu từng dòng.

### curl và jq

```bash
curl -s https://termite-extant-isoptera.org/api/v1/names.json \
  | jq '.["termes errabundus"]'
```

## Phiên bản và trích dẫn

`apiVersion` là `1`. Thêm trường mới không làm đổi phiên bản; khi xóa trường hoặc đổi ngữ nghĩa sẽ mở `/api/v2/` và giữ nguyên v1. Phiên bản dữ liệu cập nhật theo đợt phát hành danh lục; `dateModified` trong `index.json` cho biết ngày sửa đổi gần nhất.

Khi trích dẫn giao diện hoặc dữ liệu này, vui lòng dùng DOI phiên bản bộ dữ liệu:

> 班奈特格林. Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }}). Zenodo. https://doi.org/{{ site.dataset.doi }}

{% if site.dataset.checklistbank_url %}<p>Danh lục này được lưu trữ đồng bộ trên ChecklistBank (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>), cũng có thể truy vấn siêu dữ liệu qua ChecklistBank API chuẩn: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>. DOI khái niệm <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> luôn trỏ về phiên bản mới nhất, DOI phiên bản này <code>{{ site.dataset.checklistbank_version_doi }}</code> tương ứng với bản chụp nhập ngày {{ site.dataset.checklistbank_version_date }}.</p>{% endif %}

Giấy phép là [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): được sao chép, phân phối và chỉnh sửa, miễn là ghi rõ tác giả và nguồn.

## Lỗi và giới hạn

- Slug không tồn tại sẽ trả về trang 404 (HTML) của GitHub Pages, không phải JSON; bên gọi cần kiểm tra theo mã trạng thái HTTP.
- Giao diện không hỗ trợ tìm kiếm mờ, tìm theo pinyin hay tìm kiếm toàn văn; các chức năng đó được thực hiện trên trang tìm kiếm của website.
- Khớp tên chỉ bao phủ các cách viết có trong danh lục, không tự sửa lỗi chính tả và không tự động mở rộng theo cơ sở dữ liệu đồng danh.
- `names.json` chưa nén khoảng 2.9 MB; khi truyền qua HTTP sẽ được nén gzip. Trường hợp xử lý hàng loạt chỉ cần tải một lần.
