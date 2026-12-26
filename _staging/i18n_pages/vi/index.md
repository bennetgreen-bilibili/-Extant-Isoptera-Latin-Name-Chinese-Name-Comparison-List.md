---
layout: default
title: "Danh lục mối — Phân bộ Mối hiện sinh: Phân loại · Học danh · Phân bố"
description: "Danh lục mối: ghi nhận 13 họ, 18 phân họ, 326 chi, 3021 loài và 68 phân loài thuộc phân bộ Mối hiện sinh. Có thể tra cứu theo tên khoa học, tên đồng danh, pinyin và phân bố; xem vị trí phân loại, địa điểm chuẩn gốc, bản đồ phân bố, từ nguyên và tài liệu; kèm thống kê số loài từng bậc, dữ liệu tải về (JSON, Darwin Core, DOI) và giao diện đa ngôn ngữ."
lang: vi
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [mối, Isoptera, tên khoa học, danh lục, phân loại, Termitidae]
permalink: /vi/
---

<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "@id": "https://termite-extant-isoptera.org/#dataset",
{% if site.dataset.doi %} "identifier": { "@type": "PropertyValue", "propertyID": "DOI", "value": "{{ site.dataset.doi }}" },
 "sameAs": ["https://doi.org/{{ site.dataset.doi }}"{%- if site.dataset.checklistbank_url -%}, "https://doi.org/{{ site.dataset.checklistbank_doi }}", {{ site.dataset.checklistbank_url | jsonify }}{%- endif -%}],
{% endif %}
 "name": "Danh lục đối chiếu tên khoa học Latinh – tên chuẩn tiếng Trung của Phân bộ Mối hiện sinh ({{ site.dataset.version }})",
 "alternateName": "Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List",
 "description": "Danh lục đối chiếu các nhóm mối hiện sinh (Isoptera): 13 họ, 326 chi, 3021 loài, 68 phân loài. Dữ liệu được tách theo nhánh/họ/phân họ, tệp đầu vào data/index.json chứa toàn bộ cây phân loại.",
 "url": "https://termite-extant-isoptera.org/",
 "creator": {
  "@type": "Person",
  "name": "班奈特格林"
 },
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "inLanguage": "vi",
 "version": "{{ site.dataset.version }}",
 "datePublished": "2026-10-13",
 "dateModified": "{{ site.dataset.version | replace: '.', '-' }}",
 "distribution": [
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Cây phân loại và danh mục tệp index.json",
   "contentUrl": "https://termite-extant-isoptera.org/data/index.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Mastotermitidae",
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
   "name": "Kalotermitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/kalotermitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Neoisoptera excl. Termitidae",
   "contentUrl": "https://termite-extant-isoptera.org/data/neoisoptera-excl-termitidae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Amitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/amitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Apicotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/apicotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Crepititermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/crepititermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Cubitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cubitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Cylindrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/cylindrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Engelitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/engelitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Foraminitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/foraminitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Forficulitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/forficulitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Macrotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/macrotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Microcerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/microcerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Mirocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/mirocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Nasutitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/nasutitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Neocapritermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/neocapritermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Promirotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/promirotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Protohamitermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/protohamitermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Sphaerotermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/sphaerotermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Syntermitinae",
   "contentUrl": "https://termite-extant-isoptera.org/data/termitidae/syntermitinae.json"
  },
  {
   "@type": "DataDownload",
   "encodingFormat": "application/json",
   "name": "Termitinae",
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

<section class="count-ledger" aria-label="Quy mô danh lục">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">họ</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">phân họ</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">chi</span></div>
  <div class="count-item"><span class="count-num">3,021</span><span class="count-label">loài</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">phân loài</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/vi/list/">Vào danh lục</a>
    <a href="{{ site.base_url }}/vi/search/">Tìm kiếm toàn văn</a>
  </div>
</section>

{% include morphology-coverage.html %}

## Điều hướng trang

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/list/"><div class="dir-head"><span class="dir-name">Danh lục</span><span class="dir-meta">/vi/list/</span></div><p class="dir-desc">Chỉ mục đối chiếu toàn bộ các nhóm (nhánh — họ — phân họ — chi — loài), các trang họ/chi nhúng bản đồ phân bố GBIF, tài liệu tham khảo được liệt kê ngay tại trang họ/phân họ tương ứng.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/search/"><div class="dir-head"><span class="dir-name">Tìm kiếm toàn văn</span><span class="dir-meta">/vi/search/</span></div><p class="dir-desc">Tìm kiếm toàn trang: danh lục, 3089 trang loài, thống kê và dữ liệu (hỗ trợ chữ phồn thể và pinyin).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/papers/"><div class="dir-head"><span class="dir-name">Tra cứu tài liệu</span><span class="dir-meta">/vi/papers/</span></div><p class="dir-desc">Tra cứu tài liệu OpenAlex và Crossref theo tên khoa học Latinh, tên tiếng Trung hoặc từ khóa, tự động hợp nhất đồng danh thứ cấp và hỗ trợ xuất định dạng GB/T 7714 / BibTeX / RIS.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/basics/"><div class="dir-head"><span class="dir-name">Kiến thức cơ bản</span><span class="dir-meta">/vi/basics/</span></div><p class="dir-desc">Phần hình thái học (thuật ngữ và điểm nhận dạng của bao đầu, lỗ trán, hàm trên, cánh, bàn chân, tấm bụng, lông đuôi và cơ quan nội tạng, kèm đối chiếu tên gọi và đồng danh), thống nhất thuật ngữ với toàn trang.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/stats/"><div class="dir-head"><span class="dir-name">Thống kê</span><span class="dir-meta">/vi/stats/</span></div><p class="dir-desc">Bảng thống kê số lượng loài ở từng bậc phân loại (họ / phân họ / chi / loài).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/data/"><div class="dir-head"><span class="dir-name">Dữ liệu</span><span class="dir-meta">/vi/data/</span></div><p class="dir-desc">Dữ liệu có cấu trúc máy đọc được (JSON, tách theo nhóm, truy cập được từng tệp) và bộ dữ liệu lưu trữ có DOI.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/vi/api/</span></div><p class="dir-desc">Giao diện JSON tĩnh chỉ đọc (tra cứu tên, chỉ mục phân loại, 3089 bản ghi loài, hỗ trợ CORS, không cần khóa API).</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/download/"><div class="dir-head"><span class="dir-name">Tải xuống</span><span class="dir-meta">/vi/download/</span></div><p class="dir-desc">Tải trực tiếp CSV danh lục, gói lưu trữ ZIP, Darwin Core Archive và bảng đối chiếu với cơ sở dữ liệu uy tín bên ngoài.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/list/name-issues/"><div class="dir-head"><span class="dir-name">Khác biệt danh pháp</span><span class="dir-meta">/vi/list/name-issues/</span></div><p class="dir-desc">Các mục cần đối soát thủ công khi đối chiếu tên trên trang với GBIF / Catalogue of Life / Blattodea Species File, có thể lọc theo loại, nguồn và từ khóa.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/changelog/"><div class="dir-head"><span class="dir-name">Lịch sử phiên bản</span><span class="dir-meta">/vi/changelog/</span></div><p class="dir-desc">Danh sách thay đổi của từng phiên bản (ngày phát hành), kèm gói lưu trữ và nguồn đăng ký Atom.</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/vi/guestbook/"><div class="dir-head"><span class="dir-name">Sổ lưu bút</span><span class="dir-meta">/vi/guestbook/</span></div><p class="dir-desc">Bảng để lại lời nhắn (yêu cầu đăng nhập tài khoản GitHub).</p></a></li>
</ul>

<section class="colophon-grid" aria-label="Giới thiệu và liên hệ">
  <div class="colophon-col">
    <h2>Giới thiệu và trích dẫn</h2>
    <p>Nguồn: do <strong>班奈特格林 (bilibili)</strong> biên soạn, thực hiện cá nhân và phát hành miễn phí (tương đương CC BY 4.0, ghi rõ tác giả thì có thể tự do tham khảo sử dụng; bản quyền hình minh họa thuộc về từng nhiếp ảnh gia). Phiên bản hiện tại: <strong>{{ site.dataset.version }} Bản chính thức</strong>; <code>*</code> là loài chuẩn, (N) là số thứ tự tài liệu tham khảo cuối bài.</p>
    <p>Tài liệu tham khảo chính: <i>Bạch nghĩ học</i>, <i>Thế giới bạch nghĩ Trung văn danh lục</i>, <i>Trung Quốc động vật chí</i>, <a href="https://www.termitologia.net/">termitologia.net</a>, <a href="http://organismnames.com/query.htm">organismnames.com</a>, <a href="https://www.gbif.org/">GBIF</a>; các tài liệu tham khảo khác xem ở cuối danh lục.</p>
    <blockquote>{% if site.dataset.doi %}班奈特格林. (2026). Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }}) [Data set]. {{ site.dataset.publisher }}. https://doi.org/{{ site.dataset.doi }}{% else %}班奈特格林. (2026). Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }}). https://termite-extant-isoptera.org/{% endif %}</blockquote>
    {% if site.dataset.doi %}<p class="doi-line"><strong>DOI bộ dữ liệu</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a> (DOI phiên bản){% if site.dataset.concept_doi %} · <a href="https://doi.org/{{ site.dataset.concept_doi }}">{{ site.dataset.concept_doi }}</a> (DOI khái niệm, luôn trỏ về phiên bản mới nhất){% endif %} · <a href="{{ site.base_url }}/vi/data/">Dữ liệu và mô tả trường</a> · <a href="{{ site.dataset.checklistbank_url }}">Trang bộ dữ liệu ChecklistBank</a> (<a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>)</p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>Trao đổi và bổ sung tài liệu</h2>
    <p>Hoan nghênh đóng góp các bậc phân loại mới công bố hoặc bị sót, thay đổi tên khoa học và tên đồng danh, địa điểm chuẩn gốc, ghi nhận phân bố, cũng như các bản dịch cũ và nguồn gốc tên chuẩn tiếng Trung. Khi gửi xin vui lòng kèm theo tác giả, năm, tên tạp chí hoặc sách, DOI hoặc số trang; các chỉnh sửa hữu ích sẽ được cập nhật vào danh lục và lịch sử phiên bản.</p>
    <p><strong>Nhóm QQ</strong>: «Tổ chính của 班奈特格林» <code>952218784</code> (tìm số nhóm trên QQ để tham gia)</p>
    <p><strong>Email</strong>: <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a></p>
    <p>Bạn cũng có thể để lại lời nhắn trực tiếp tại <a href="{{ site.base_url }}/vi/guestbook/">sổ lưu bút</a>, hoặc đăng ký <a href="{{ site.base_url }}/changelog.atom">lịch sử phiên bản Atom</a>.</p>
    <p><strong>Lưu ý về bản dịch đa ngôn ngữ</strong>: Các phiên bản ngôn ngữ trên trang đều có nội dung dịch máy; tác giả chỉ có khả năng đối soát thủ công tiếng Trung và tiếng Anh. Nếu phát hiện lỗi dịch thuật hoặc thuật ngữ chưa chuẩn, xin gửi phản hồi qua email trên hoặc <a href="{{ site.base_url }}/vi/guestbook/">sổ lưu bút</a>.</p>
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
  "target": { "@type": "EntryPoint", "urlTemplate": "{{ site.base_url }}/vi/search/?q={search_term_string}" },
  "query-input": "required name=search_term_string"
 }
}
</script>
