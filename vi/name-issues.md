---
layout: default
title: Khác biệt danh pháp và danh sách chờ rà soát
description: "Đối chiếu danh pháp cấp độ tên loài với GBIF Backbone, Catalogue of Life và Blattodea Species File: tên đồng nghĩa, khớp chưa chắc chắn, khoảng trống bao phủ và xuất CSV."
lang: vi
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.11.21
keywords: [mối, Isoptera, danh lục, khác biệt danh pháp, rà soát phân loại, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /vi/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="Đường dẫn điều hướng"><a href="{{ site.base_url }}/vi/">Trang chủ</a> › <a href="{{ site.base_url }}/vi/list/">Danh lục</a> › Khác biệt danh pháp</nav>
<h1 class="ni-title">Khác biệt danh pháp và danh sách chờ rà soát<span class="ni-title-alt" lang="zh-CN">命名差异与待核对</span></h1>
<p class="ni-lead">Trang này chuyển đổi kết quả đối chiếu danh pháp đã lưu đệm giữa danh lục này và ba cơ sở dữ liệu bên ngoài — GBIF Backbone, Catalogue of Life (ChecklistBank) và Blattodea Species File (BSF) — thành danh sách có thể lọc. Chỉ hiển thị các mục cần kiểm tra thủ công: <b>{{ C.total }}</b> dòng thuộc <b>{{ C.species_with_issue }}</b> loài/phân loài trong tổng số {{ C.species_total }} bản ghi của danh lục. Mỗi <em>xung đột tên</em> cũng được quy về một cặp kèm <strong>quan hệ</strong> và <strong>chiều hướng</strong> (<a href="#synonyms">các cặp kèm quan hệ và chiều hướng</a>): {{ C.pairs_relation_synonym }} cặp tên đồng nghĩa so với {{ C.pairs_relation_combination }} cặp khác biệt tổ hợp; tên tiếp nhận là tên ngoài ở {{ C.pairs_direction_external }} cặp, tên của trang ở {{ C.pairs_direction_site }} cặp và chưa xác định ở {{ C.pairs_direction_disputed }} cặp. Đã ghi nhận {{ C.pairs_recorded }} cặp vào <a href="#synonyms">mục tên đồng nghĩa thứ cấp</a> trên trang loài của tên hợp lệ. <strong>Không có thay đổi nào ở đây làm sửa dữ liệu danh lục</strong>; quy tắc đối chiếu được trình bày tại <a href="{{ site.base_url }}/vi/data/">trang dữ liệu</a>.</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">Xung đột tên</span>cơ sở dữ liệu ngoài coi tên của trang là tên đồng nghĩa và đưa ra tên chấp nhận khác — cần quyết định đổi tên, chú thích hay giữ nguyên.</span><span><span class="ni-badge is-match">Khớp chưa chắc chắn</span>khớp mờ hoặc có nhiều OTU ứng viên trùng tên nên kịch bản không thể tự quyết định.</span><span><span class="ni-badge is-gap">Khoảng trống bao phủ</span>chỉ khớp bậc phân loại cao hơn, không có tên hoặc không tìm thấy trong BSF — ảnh hưởng đến liên kết chéo.</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> dòng cần rà soát</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> xung đột tên → {{ C.conflict_pairs }} cặp</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> là khác biệt tổ hợp</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> cặp chưa rõ chiều hướng</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> cặp đã ghi nhận</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> khớp chưa chắc chắn</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> khoảng trống bao phủ</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> đơn vị phân loại liên quan</span><span class="ni-stat">Đã xác minh thủ công: <b>{{ C.manually_reviewed }}</b> (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="Dòng {a}–{b} / {t}" data-text-page="Trang {p} / {pages}" data-text-empty="Không có dòng phù hợp — hãy thử xóa bộ lọc.">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="Lọc theo loại vấn đề">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">Tất cả {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">Xung đột tên {{ C.by_group.conflict }} ({{ C.conflict_pairs }} cặp)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">Chưa chắc chắn {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">Khoảng trống {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">Nguồn <select id="ni-source"><option value="all">Tất cả</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">Tìm kiếm <input type="search" id="ni-q" placeholder="Tên khoa học / tên tiếng Trung / tên ngoài / họ" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">Xóa bộ lọc</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">Dòng 1–50 / {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">Tên</th><th scope="col">Họ</th><th scope="col">Nguồn</th><th scope="col">Loại</th><th scope="col">Bản ghi ngoài</th><th scope="col">Mức khớp</th><th scope="col">Ghi chú</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/vi/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_latin }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">tổ hợp</span>{%- else -%}<span class="ni-badge is-conflict">đồng nghĩa</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">tên của trang là tên tiếp nhận</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">chưa rõ chiều hướng</span>{%- elsif it.disputed -%} <span class="ni-badge">các CSDL bất đồng</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">đã ghi nhận</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}chỉ khớp bậc cao hơn{%- elsif it.kind == 'missing' -%}không tìm thấy{%- elsif it.kind == 'fuzzy' -%}khớp mờ{%- else -%}đa nghĩa{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">tên chấp nhận{%- if it.accepted_slug %} <a href="{{ site.base_url }}/vi/species/{{ it.accepted_slug }}/" title="cũng có trong danh lục này"><i>{{ it.accepted }}</i></a><span class="ni-insite">cũng có trên trang</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">đã xác minh</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">khớp tự động</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}<span lang="zh-CN">{{ it.note }}</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>Không có dòng phù hợp — hãy thử xóa bộ lọc.</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ Trước</button><span id="ni-pageinfo" aria-current="true">Trang 1 / {{ ni_pages }}</span><button type="button" id="ni-next">Sau ›</button></div>
</div>
<noscript><p class="ni-noscript">Khi không có JavaScript, trang này hiển thị toàn bộ {{ C.total }} dòng cùng lúc mà không lọc hay phân trang.</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">Gộp từng khác biệt thành một cặp: quan hệ và chiều hướng <span class="ni-syn-title-alt" lang="zh-CN">名称差异逐对归并：关系与方向</span></h2>
<p class="ni-syn-lead">{{ C.by_group.conflict }} dòng xung đột tên được gộp thành <b>{{ C.conflict_pairs }}</b> cặp “tên của trang ↔ tên chấp nhận theo CSDL ngoài” (cùng một cặp do nhiều CSDL báo cáo chỉ tính một lần). Mỗi cặp xác định hai yếu tố: <strong>quan hệ</strong> — khác tính từ loài là <em>tên đồng nghĩa</em> (<b>{{ C.pairs_relation_synonym }}</b> cặp), còn cùng loài dưới chi khác là <em>khác biệt tổ hợp</em> (<b>{{ C.pairs_relation_combination }}</b> cặp) — và <strong>chiều hướng</strong> — tên tiếp nhận là tên ngoài ở <b>{{ C.pairs_direction_external }}</b> cặp, tên của trang ở <b>{{ C.pairs_direction_site }}</b> cặp và chưa xác định ở <b>{{ C.pairs_direction_disputed }}</b> cặp. Cột “phán quyết CSDL” thể hiện kết luận cấp loài của từng CSDL đối với tên của trang (khớp bậc cao hơn, khớp mờ và không tìm thấy không tham gia bỏ phiếu).</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">Tên của trang</th><th scope="col">Tên chấp nhận theo nguồn ngoài</th><th scope="col">Quan hệ</th><th scope="col">Chiều hướng (tên tiếp nhận)</th><th scope="col">Phán quyết CSDL</th><th scope="col">Ghi nhận</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/vi/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="bản ghi này trong cơ sở dữ liệu ngoài">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/vi/species/{{ p.receiving.slug }}/">cũng có trên trang</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">tổ hợp</span>{%- else -%}<span class="ni-badge is-conflict">đồng nghĩa</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">các CSDL bất đồng</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}tên ngoài là tên tiếp nhận{%- elsif p.direction == 'site' -%}tên của trang là tên tiếp nhận{%- else -%}chưa xác định{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF đồng nghĩa</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF chấp nhận</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL đồng nghĩa</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL chấp nhận</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF đồng nghĩa</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF hợp lệ</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">đã ghi nhận</span>{%- elsif p.recordable -%}<span class="ni-badge">có thể ghi nhận</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">Quy tắc: chỉ các phán quyết ở <strong>cấp loài</strong> mới tham gia bỏ phiếu (khớp cấp chi/họ, khớp mờ và “không tìm thấy” không tính). <strong>Tên đồng nghĩa</strong> là khác tính từ loài — một tên thực sự khác; <strong>khác biệt tổ hợp</strong> là cùng một loài đặt dưới chi khác, không phải tên đồng nghĩa. Trong trường hợp sau, GBIF thường gộp chi đang dùng ở đây vào một chi cũ hơn và báo tên của trang là “tên chấp nhận” của nó, nên chiều hướng dễ bị đảo ngược — do đó chiều hướng được quyết định theo phiếu bầu của các CSDL. Chỉ những cặp “đồng nghĩa thực sự + tên ngoài là tên tiếp nhận + ít nhất hai CSDL phân loại học đồng thuận” mới đủ điều kiện ghi nhận (phán quyết trái chiều từ GBIF hiển thị là “các CSDL bất đồng” và không phủ quyết): <b>{{ C.pairs_recorded }}</b> cặp đã được ghi vào mục “Tên đồng nghĩa ghi nhận từ nguồn thẩm quyền bên ngoài” trên trang loài của tên chấp nhận (các trường front-matter <code>authority_synonym_*</code>, có thể tìm kiếm). Mọi trường hợp còn lại — gồm khác biệt tổ hợp và chiều hướng chưa xác định — chỉ giữ làm ghi chú rà soát; không xóa tên nào tại đây và việc gộp chính thức vẫn dựa theo tài liệu gốc và hệ thống phân loại của trang.</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>Tải toàn bộ danh sách dạng CSV ({{ C.total }} dòng)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>bảng quan hệ/chiều hướng theo cặp ({{ C.conflict_pairs }} dòng)</a> · bản máy đọc: <code>{{ site.base_url }}/data/name-issues.json</code></p>
<p class="ni-note-foot">Ngày lưu đệm: GBIF / Catalogue of Life {{ D.meta.cache_dates.authority | slice: 0, 10 }}; Blattodea Species File {{ D.meta.cache_dates.bsf | slice: 0, 10 }}. Các dòng đánh dấu khớp tự động chưa qua kiểm tra thủ công (đã xác minh {{ C.bsf_verified }} / {{ C.species_total }}). Trang này, bao gồm bảng quan hệ/chiều hướng và trạng thái ghi nhận, được tạo từ bộ đệm kho lưu trữ bởi <code>.github/workflows/build_name_issues.py</code> và được dựng lại mỗi khi danh lục cập nhật; các bản ghi bên ngoài phản ánh thông tin hiện tại của các CSDL đó.</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
