---
layout: default
title: "Dữ liệu có cấu trúc: Cây phân loại JSON và Darwin Core"
description: "Dữ liệu có cấu trúc máy đọc được dạng JSON: tệp đầu vào data/index.json cung cấp toàn bộ cây phân loại, 22 tệp còn lại tách theo nhánh, họ và phân họ, gồm các trường học danh, tên tiếng Trung, tác giả định danh, địa điểm chuẩn gốc và phân bố; đi kèm gói lưu trữ Darwin Core và bộ dữ liệu có DOI. | Danh lục mối: 13 họ, 326 chi, 3021 loài, 68 phân loài thuộc phân bộ Mối hiện sinh."
lang: vi
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [mối, Isoptera, dữ liệu có cấu trúc, JSON, danh lục, phân loại, Termitidae]
permalink: /vi/data/
---

# Dữ liệu có cấu trúc

<p>Dữ liệu máy đọc được của trang này được tách theo nhóm phân loại, đầu vào là <a href="{{ site.base_url }}/vi/data/index.json"><code>data/index.json</code></a> (chứa toàn bộ cây phân loại gồm 6 nhánh, 13 họ, 18 phân họ và danh mục đầy đủ các tệp). <strong>22 tệp JSON</strong> dưới đây đều có thể truy cập và tải xuống độc lập.</p>

## Bộ dữ liệu lưu trữ và DOI

<p>Toàn bộ danh lục còn được đóng gói thành bộ dữ liệu lưu trữ có thể trích dẫn (<strong>3089 bản ghi</strong>: bảng CSV từng mục, cây phân loại JSON, bảng dài đồng danh thứ cấp, bảng tài liệu tham khảo, kèm siêu dữ liệu DataCite 4.6 và giấy phép CC BY 4.0), có thể tải xuống trực tiếp:
<a href="{{ site.base_url }}/{{ site.dataset.archive_file }}"><code>{{ site.dataset.archive_file }}</code></a>.</p>

<ul>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-checklist.csv"><code>dataset/data/isoptera-checklist.csv</code></a> — 3089 dòng bảng đơn vị phân loại (gồm tên chuẩn tiếng Trung, địa điểm chuẩn gốc, phân bố, đồng danh thứ cấp)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-taxonomy.json"><code>dataset/data/isoptera-taxonomy.json</code></a> — toàn bộ cây phân loại (nhánh — họ — phân họ — chi — loài/phân loài)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-synonyms.csv"><code>dataset/data/isoptera-synonyms.csv</code></a> — bảng dài đồng danh thứ cấp (gồm địa điểm chuẩn gốc, trạng thái đối soát và cột tham chiếu localitySource / localityCounts)</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-counts.csv"><code>dataset/data/isoptera-counts.csv</code></a> — số lượng cấp họ/phân họ</li>
  <li><a href="{{ site.base_url }}/dataset/data/isoptera-references.csv"><code>dataset/data/isoptera-references.csv</code></a> — 77 tài liệu tham khảo (có kèm DOI nếu có)</li>
  <li><a href="{{ site.base_url }}/dataset/datapackage.json"><code>datapackage.json</code></a> — từ điển trường (Frictionless Data Package)</li>
  <li><a href="{{ site.base_url }}/dataset/datacite-metadata.xml"><code>datacite-metadata.xml</code></a> — bản ghi siêu dữ liệu DataCite</li>
  <li><a href="{{ site.base_url }}/dataset/README.md">Mô tả bộ dữ liệu README</a> — nguồn, phương pháp, trường dữ liệu, hạn chế và trích dẫn</li>
</ul>

{% if site.dataset.checklistbank_url %}<p><strong>Lưu trữ trên ChecklistBank</strong>: Gói Darwin Core Archive của danh lục đã được đăng tải đồng bộ trên ChecklistBank, <a href="{{ site.dataset.checklistbank_url }}">trang bộ dữ liệu</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). DOI khái niệm <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> luôn trỏ về phiên bản mới nhất; DOI phiên bản này <code>{{ site.dataset.checklistbank_version_doi }}</code> tương ứng với bản chụp nhập ngày {{ site.dataset.checklistbank_version_date }}. API siêu dữ liệu máy đọc được: <a href="{{ site.dataset.checklistbank_api }}"><code>api.checklistbank.org/dataset/{{ site.dataset.checklistbank_key }}</code></a>.</p>{% endif %}

{% if site.dataset.doi %}<p><strong>DOI (phiên bản {{ site.dataset.version }})</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% if site.dataset.concept_doi %}　<strong>DOI khái niệm (luôn trỏ về phiên bản mới nhất)</strong>: <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a>{% endif %}</p>

<p><strong>Định dạng trích dẫn (APA)</strong>: 班奈特格林. (2026). Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. <a href="https://doi.org/{{ site.dataset.doi }}">https://doi.org/{{ site.dataset.doi }}</a></p>{% else %}<p><strong>Định dạng trích dẫn (APA)</strong>: 班奈特格林. (2026). Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }}) [Data set]. <a href="{{ site.base_url }}/">{{ site.base_url }}/</a></p>

<p>Gói lưu trữ này đã chuẩn bị theo định dạng lưu trữ DOI (gồm README, siêu dữ liệu DataCite, giấy phép CC BY 4.0 và mã kiểm tra SHA-256); DOI vĩnh viễn sau khi được cấp sẽ hiển thị tại mục này và chân trang toàn site.</p>{% endif %}

{% include citation.html %}


## Theo nhánh / họ

<ul>
  <li><a href="{{ site.base_url }}/vi/data/mastotermitidae.json"><strong>Mastotermitidae</strong></a> — 1 chi · 1 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/teletisoptera.json"><strong>Teletisoptera</strong> (Archotermopsidae / Hodotermitidae / Hodotermopsidae / Stolotermitidae)</a> — 4 họ · 8 chi · 37 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/kalotermitidae.json"><strong>Kalotermitidae</strong></a> — 23 chi · 480 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/neoisoptera-excl-termitidae.json"><strong>Neoisoptera excl. Termitidae</strong> (Psammotermitidae / Rhinotermitidae / Serritermitidae / Stylotermitidae / Termitogetonidae / Heterotermitidae)</a> — 6 họ · 14 chi · 359 loài</li>
</ul>

## Họ Termitidae (18 phân họ · tệp từng phân họ)

<ul>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/amitermitinae.json">Amitermitinae</a> — 14 chi · 194 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/apicotermitinae.json">Apicotermitinae</a> — 68 chi · 241 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/crepititermitinae.json">Crepititermitinae</a> — 1 chi · 1 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/cubitermitinae.json">Cubitermitinae</a> — 28 chi · 149 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/cylindrotermitinae.json">Cylindrotermitinae</a> — 2 chi · 9 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/engelitermitinae.json">Engelitermitinae</a> — 1 chi · 1 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/foraminitermitinae.json">Foraminitermitinae</a> — 3 chi · 10 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/forficulitermitinae.json">Forficulitermitinae</a> — 1 chi · 1 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/macrotermitinae.json">Macrotermitinae</a> — 12 chi · 373 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/microcerotermitinae.json">Microcerotermitinae</a> — 2 chi · 150 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/mirocapritermitinae.json">Mirocapritermitinae</a> — 14 chi · 135 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/nasutitermitinae.json">Nasutitermitinae</a> — 81 chi · 606 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/neocapritermitinae.json">Neocapritermitinae</a> — 3 chi · 20 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/promirotermitinae.json">Promirotermitinae</a> — 2 chi · 39 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/protohamitermitinae.json">Protohamitermitinae</a> — 2 chi · 2 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/sphaerotermitinae.json">Sphaerotermitinae</a> — 1 chi · 1 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/syntermitinae.json">Syntermitinae</a> — 22 chi · 105 loài</li>
  <li><a href="{{ site.base_url }}/vi/data/termitidae/termitinae.json">Termitinae</a> — 23 chi · 107 loài</li>
</ul>

## Chỉ mục tìm kiếm và truy cập lập trình

<ul>
  <li><a href="{{ site.base_url }}/search-index.json"><code>search-index.json</code></a> — chỉ mục tìm kiếm danh lục (pinyin / chữ phồn thể / đồng danh thứ cấp, gồm trường họ trực thuộc; do <code>build_search_index.py</code> tạo)</li>
  <li><a href="{{ site.base_url }}/vi/api/"><strong>API v1</strong></a> — giao diện JSON chỉ đọc: <a href="{{ site.base_url }}/vi/api/v1/names.json"><code>api/v1/names.json</code></a> ghi nhận 11,486 khóa tên (học danh, tên chuẩn tiếng Trung, đồng danh thứ cấp, chi/họ, trả về <code>match</code> và các ứng viên trùng), <a href="{{ site.base_url }}/vi/api/v1/species/coptotermes-formosanus.json"><code>api/v1/species/&lt;slug&gt;.json</code></a> trả về bản ghi một loài/phân loài; các điểm cuối và trường dữ liệu xem tại <a href="{{ site.base_url }}/vi/api/">tài liệu API</a>, <a href="{{ site.base_url }}/vi/api/v1/index.json"><code>index.json</code></a> là danh mục điểm cuối máy đọc được.</li>
  <li><a href="{{ site.base_url }}/vi/data/name-issues.json"><code>data/name-issues.json</code></a> — danh sách khác biệt danh pháp và mục cần đối soát (ba nhóm vấn đề, liên kết bản ghi ngoài, độ tin cậy khớp; <code>synonym_pairs</code> liệt kê từng cặp quan hệ giữa tên trên trang và tên chấp nhận của cơ sở dữ liệu ngoài (đồng danh / khác biệt tổ hợp), hướng tên tiếp nhận (tên ngoài / tên trang / chưa quyết định), phán định từng nguồn và trạng thái bổ sung, <code>species_authority</code> phục vụ tra ngược trên trang loài; bản cùng nội dung <a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv">CSV</a> và <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv">CSV quy gộp từng cặp</a>)</li>
  <li><a href="{{ site.base_url }}/sitemap.txt">sitemap.txt</a> — danh sách URL toàn trang (mỗi dòng một URL tuyệt đối)</li>
  <li>Đăng ký theo dõi: <a href="{{ site.base_url }}/feed.xml">feed.xml (Atom)</a> · <a href="{{ site.base_url }}/feed.json">feed.json (JSON Feed)</a> · <a href="{{ site.base_url }}/changelog.atom">changelog.atom (lịch sử phiên bản)</a></li>
  <li>Khám phá tìm kiếm: <a href="{{ site.base_url }}/opensearch.xml">opensearch.xml</a> (trình duyệt có thể thêm trang này làm công cụ tìm kiếm; địa chỉ truy vấn <code>/search/?q=…</code>)</li>
</ul>

<h2 id="authority">Đối chiếu cơ sở dữ liệu uy tín bên ngoài</h2>

<p>Khối «Cơ sở dữ liệu khác» trên mỗi trang loài được <code>.github/workflows/build_authority_links.py</code> tạo bằng cách truy vấn theo học danh qua
<a href="https://api.gbif.org/v1/species/match">GBIF Backbone API</a>,
<a href="https://api.checklistbank.org/">Catalogue of Life ChecklistBank API</a> và
<a href="https://query.wikidata.org/">Wikidata SPARQL</a> (tên khoa học đơn vị phân loại P225), chỉ cung cấp liên kết ngoài và gợi ý nhất quán, <strong>không thay đổi bất kỳ dữ liệu phân loại nào trên trang</strong>.
{%- if site.data.authority_links %}{%- assign A = site.data.authority_links %}{%- assign C = A.meta.counts %}
Bộ nhớ đệm hiện tại (ngày thu thập {{ A.meta.generated | slice: 0, 10 }}): trong <strong>{{ C.total }}</strong> tên khoa học, có <strong>{{ C.gbif_linked }}</strong> tên liên kết được tới GBIF (tên chấp nhận {{ C.gbif_accepted }}, đồng danh {{ C.gbif_synonym }}), <strong>{{ C.col_linked }}</strong> tên liên kết được tới Catalogue of Life, <strong>{{ C.wikidata }}</strong> mục có trên Wikidata; hoàn toàn nhất quán với tên chấp nhận của cả hai nguồn là <strong>{{ C.consistent }}</strong> tên, có gắn cờ nhắc nhở <strong>{{ C.flagged }}</strong> tên.{%- endif %}</p>

<ul>
  <li><a href="{{ site.base_url }}/downloads/isoptera-authority-crossref.csv"><code>isoptera-authority-crossref.csv</code></a> — bảng đối soát nhất quán (liệt kê từng mục ID, trạng thái, tên chấp nhận của GBIF / Catalogue of Life, Wikidata QID và cờ khác biệt), có thể tải xuống để tự đối chiếu hoặc chỉnh sửa</li>
  <li>Quy tắc liên kết ngoài: GBIF chỉ tạo liên kết khi <code>matchType=EXACT</code> (hoặc FUZZY với confidence ≥ 95) và bậc là loài/phân loài, tránh gán kết quả cấp chi hoặc độ tin cậy thấp cho loài này; liên kết Catalogue of Life trỏ về trang name usage trên ChecklistBank.</li>
  <li>Đối chiếu danh lục thế giới: Blattodea Species File (<a href="https://cockroach.speciesfile.org">cockroach.speciesfile.org</a>, đã hợp nhất với Isoptera Species File cũ, xây dựng bằng TaxonWorks / TaxonPages){% if site.data.bsf_links %}{% assign B = site.data.bsf_links.meta.counts %} — đã tự động khớp <strong>{{ B.valid }}</strong> tên hợp lệ, <strong>{{ B.synonym }}</strong> đồng danh, chờ đối soát thủ công hoặc chưa có <strong>{{ B.ambiguous }}</strong> / <strong>{{ B.missing }}</strong> mục; các mục khớp tự động trên trang loài ghi chú «khớp tự động», chỉ sau khi đối soát thủ công mới ghi «đã đối soát thủ công», quy trình xem tại <code>_tools/bsf对照/操作说明.md</code> trong kho lưu trữ{% endif %}</li>
  <li>Dữ liệu có cấu trúc: trang loài còn có schema.org <code>Taxon</code> + <code>BreadcrumbList</code> JSON-LD, <code>sameAs</code> trỏ tới các mục cơ sở dữ liệu ngoài nêu trên, và liên kết với thực thể Dataset của trang qua <code>isPartOf</code>.</li>
  <li><a href="{{ site.base_url }}/vi/data/references.json"><code>data/references.json</code></a> — dữ liệu tăng cường Crossref cho 77 tài liệu tham khảo (DOI, trường thư mục Crossref, trích dẫn kiểu GB/T 7714 / APA / Vancouver, BibTeX / RIS / CSL-JSON).</li>
</ul>
