---
layout: default
title: "Khác biệt danh pháp: Đối chiếu tên với GBIF, CoL và BSF"
description: "Đối chiếu cấp tên giữa danh lục với GBIF Backbone, Catalogue of Life và Blattodea Species File: liệt kê từng mục đồng danh ngoài, khớp mơ hồ (đồng danh dị vật, chuyển chi) và khoảng trống bao phủ; lọc được theo loại, nguồn và từ khóa cùng xuất CSV. | Danh lục mối: 13 họ, 326 chi, 3021 loài, 68 phân loài thuộc phân bộ Mối hiện sinh."
lang: vi
author: 班奈特格林
date: 2026-10-29
version: 2026.11.21
keywords: [mối, Isoptera, danh lục, khác biệt danh pháp, đối soát phân loại, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /vi/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="Đường dẫn"><a href="{{ site.base_url }}/vi/">Trang chủ</a> › <a href="{{ site.base_url }}/vi/list/">Danh lục</a> › Khác biệt danh pháp và mục cần đối soát</nav>
<h1 class="ni-title">Khác biệt danh pháp và mục cần đối soát<span class="ni-title-alt" lang="en">Name discrepancies and review queue</span></h1>
<p class="ni-lead">Trang này tổng hợp kết quả đối chiếu có sẵn trong kho lưu trữ giữa «tên trên trang vs cơ sở dữ liệu uy tín bên ngoài» thành danh sách có thể lọc: GBIF Backbone, Catalogue of Life (ChecklistBank) và Blattodea Species File (BSF). Chỉ liệt kê các mục cần xem xét thủ công — tổng cộng <b>{{ C.total }}</b> mục, liên quan <b>{{ C.species_with_issue }}</b> loài/phân loài (danh lục có {{ C.species_total }} bản ghi). Nhóm «Khác biệt tên» đã được phán định từng cặp về <b>quan hệ</b> và <b>hướng tên tiếp nhận</b> (đồng danh {{ C.pairs_relation_synonym }} cặp · khác biệt tổ hợp {{ C.pairs_relation_combination }} cặp; tên tiếp nhận phía cơ sở dữ liệu ngoài {{ C.pairs_direction_external }} cặp · phía trang này {{ C.pairs_direction_site }} cặp · chưa quyết định {{ C.pairs_direction_disputed }} cặp), xem cuối trang <a href="#synonyms">Quy gộp từng cặp khác biệt tên</a>; trong đó {{ C.pairs_recorded }} cặp đã được bổ sung vào mục «Đồng danh thứ cấp» trên trang loài chấp nhận. <strong>Trang này chỉ thông báo khác biệt, không thay đổi dữ liệu phân loại trên trang</strong>; quy tắc khớp và tiêu chí phán định xem tại <a href="{{ site.base_url }}/vi/data/">trang Dữ liệu</a>, quy trình rà soát thủ công xem tại <code>_tools/外部权威库与一致性核对.md</code>.</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">Khác biệt tên</span>Cơ sở dữ liệu ngoài xem tên trên trang là đồng danh và đưa ra tên chấp nhận của họ — cần quyết định đổi tên, chú thích hay giữ nguyên.</span><span><span class="ni-badge is-match">Khớp không chắc chắn</span>Khớp mờ, hoặc cùng một học danh có nhiều OTU ứng viên trong BSF nên kịch bản không thể tự phán định, cần kiểm tra thủ công.</span><span><span class="ni-badge is-gap">Khoảng trống bao phủ</span>Chỉ khớp được bậc trên, cơ sở dữ liệu ngoài chưa có, hoặc không tìm thấy trong BSF — ảnh hưởng đến liên kết ngoài và tham chiếu chéo.</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> mục cần đối soát</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> khác biệt tên → {{ C.conflict_pairs }} cặp</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> cặp khác biệt tổ hợp</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> cặp hướng chưa rõ</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> cặp đã bổ sung</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> khớp không chắc chắn</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> khoảng trống bao phủ</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> loài liên quan</span><span class="ni-stat">Đã đối soát thủ công <b>{{ C.manually_reviewed }}</b> mục (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="Mục {a}–{b} / tổng {t}" data-text-page="Trang {p} / {pages}" data-text-empty="Không có mục phù hợp, hãy thử xóa bộ lọc.">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="Lọc theo loại">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">Tất cả {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">Khác biệt tên {{ C.by_group.conflict }} ({{ C.conflict_pairs }} cặp)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">Khớp không chắc chắn {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">Khoảng trống bao phủ {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">Nguồn <select id="ni-source"><option value="all">Tất cả</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">Tìm kiếm <input type="search" id="ni-q" placeholder="Tên Latinh / tiếng Trung / tên ngoài / tên họ" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">Xóa bộ lọc</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">Mục 1–50 / tổng {{ C.total }}</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">Tên</th><th scope="col">Họ</th><th scope="col">Nguồn</th><th scope="col">Loại</th><th scope="col">Bản ghi ngoài</th><th scope="col">Khớp</th><th scope="col">Ghi chú</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/vi/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_zh }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">Khác biệt tổ hợp</span>{%- else -%}<span class="ni-badge is-conflict">Đồng danh</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">Tên trên trang là tên tiếp nhận</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">Hướng chưa rõ</span>{%- elsif it.disputed -%} <span class="ni-badge">Hướng có bất đồng</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">Đã bổ sung</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}Chỉ bậc trên{%- elsif it.kind == 'missing' -%}Chưa có{%- elsif it.kind == 'fuzzy' -%}Khớp mờ{%- else -%}Khớp không chắc chắn{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">Tên chấp nhận {%- if it.accepted_slug %} <a href="{{ site.base_url }}/vi/species/{{ it.accepted_slug }}/" title="Danh lục này cũng có ghi nhận tên này"><i>{{ it.accepted }}</i></a><span class="ni-insite">Có trên trang</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">Đã đối soát thủ công</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">Khớp tự động</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}{{ it.note }}{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>Không có mục phù hợp, hãy thử xóa bộ lọc.</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ Trang trước</button><span id="ni-pageinfo" aria-current="true">Trang 1 / {{ ni_pages }}</span><button type="button" id="ni-next">Trang sau ›</button></div>
</div>
<noscript><p class="ni-noscript">Khi chưa bật JavaScript, trang này hiển thị toàn bộ {{ C.total }} mục cùng lúc, không lọc và không phân trang.</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">Quy gộp từng cặp khác biệt tên: quan hệ và hướng <span class="ni-syn-title-alt" lang="en">Each discrepancy as one pair, with relation and direction</span></h2>
<p class="ni-syn-lead">Bảng dưới đây gộp {{ C.by_group.conflict }} mục «Khác biệt tên» thành <b>{{ C.conflict_pairs }}</b> cặp «Tên trên trang ↔ Tên chấp nhận của cơ sở dữ liệu ngoài» (cùng một cặp xuất hiện ở nhiều nguồn chỉ tính một lần) và xác định hai yếu tố: <strong>quan hệ</strong> — khác tính từ chỉ loài thì ghi «đồng danh» (<b>{{ C.pairs_relation_synonym }}</b> cặp), cùng loài khác chi (chỉ chuyển chi) thì ghi «khác biệt tổ hợp» (<b>{{ C.pairs_relation_combination }}</b> cặp); <strong>hướng</strong> — tên tiếp nhận phía cơ sở dữ liệu ngoài <b>{{ C.pairs_direction_external }}</b> cặp, phía trang này <b>{{ C.pairs_direction_site }}</b> cặp, chưa quyết định <b>{{ C.pairs_direction_disputed }}</b> cặp. Cột «Phán định từng nguồn» là kết luận cấp loài của từng cơ sở dữ liệu ngoài đối với tên trên trang (bậc trên, khớp mờ, chưa có không tính phiếu).</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">Tên trên trang</th><th scope="col">Tên chấp nhận do nguồn ngoài đề xuất</th><th scope="col">Quan hệ</th><th scope="col">Hướng (tên tiếp nhận)</th><th scope="col">Phán định từng nguồn</th><th scope="col">Bổ sung</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/vi/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="Bản ghi này trong cơ sở dữ liệu ngoài">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/vi/species/{{ p.receiving.slug }}/">Có trên trang</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">Khác biệt tổ hợp</span>{%- else -%}<span class="ni-badge is-conflict">Đồng danh</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">Hướng có bất đồng</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}Tên nguồn ngoài là tên tiếp nhận{%- elsif p.direction == 'site' -%}Tên trên trang là tên tiếp nhận{%- else -%}Hướng chưa rõ{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF đồng danh</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF chấp nhận</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL đồng danh</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL chấp nhận</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF đồng danh</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF hợp lệ</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">Đã bổ sung</span>{%- elsif p.recordable -%}<span class="ni-badge">Có thể bổ sung</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">Quy tắc phán định: mỗi cơ sở dữ liệu ngoài chỉ được tính phiếu theo kết luận <strong>cấp loài</strong> (chỉ khớp chi/họ, khớp mờ, chưa có đều không tính). <strong>Đồng danh</strong> là khác tính từ chỉ loài, thực sự là hai tên khác nhau; <strong>khác biệt tổ hợp</strong> là cùng một loài chỉ khác chi, không tính là đồng danh — trong nhóm này GBIF thường gộp chi của danh lục vào chi cũ và ghi tên trên trang là «tên chấp nhận» của họ nên hướng rất dễ đảo ngược, do đó phải xét tên tiếp nhận theo số phiếu của các nguồn. Chỉ các cặp «đồng danh thực sự + tên nguồn ngoài là tên tiếp nhận + ít nhất hai cơ sở dữ liệu phân loại thống nhất» mới có thể bổ sung (nếu GBIF vẫn đánh dấu tên chấp nhận thì chỉ gắn nhãn «hướng có bất đồng», không bác bỏ): hiện tại <b>{{ C.pairs_recorded }}</b> cặp đã được ghi vào mục <strong>«Đồng danh bổ sung theo cơ sở dữ liệu uy tín bên ngoài»</strong> trong phần «Đồng danh thứ cấp» của trang loài chấp nhận (<code>authority_synonym_*</code> ở front matter, tìm kiếm cũng khớp theo đồng danh). Các mục còn lại (kể cả khác biệt tổ hợp và hướng chưa rõ) chỉ mang tính gợi ý đối soát; danh lục không xóa bỏ bất kỳ tên nào, việc hợp nhất chính thức căn cứ theo tài liệu gốc và hệ thống phân loại của trang.</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>Tải xuống danh sách đầy đủ CSV ({{ C.total }} mục)</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>CSV quy gộp từng cặp khác biệt tên ({{ C.conflict_pairs }} dòng)</a> · Truy cập lập trình: <code>{{ site.base_url }}/vi/data/name-issues.json</code></p>
<p class="ni-note-foot">Bộ nhớ đệm nguồn dữ liệu: GBIF / Catalogue of Life tạo ngày {{ D.meta.cache_dates.authority | slice: 0, 10 }}, Blattodea Species File tạo ngày {{ D.meta.cache_dates.bsf | slice: 0, 10 }}. BSF đã đối soát thủ công {{ C.bsf_verified }} / {{ C.species_total }} mục, các mục ghi «khớp tự động» chỉ để tham khảo; trang này do <code>.github/workflows/build_name_issues.py</code> tạo từ bộ nhớ đệm của kho lưu trữ (gồm phán định quan hệ/hướng và trạng thái bổ sung), tự động dựng lại khi danh lục cập nhật. Mục trên cơ sở dữ liệu uy tín lấy theo hiển thị hiện hành trên website của họ.</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
