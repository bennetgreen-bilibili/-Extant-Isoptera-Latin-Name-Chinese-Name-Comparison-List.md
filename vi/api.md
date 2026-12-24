---
layout: default
title: "API v1: JSON tĩnh cho danh lục"
description: "Truy vấn danh lục Isoptera hiện sinh qua JSON tĩnh, hỗ trợ CORS và không cần khóa API."
lang: vi
author: 班奈特格林 (Bennet Green)
permalink: /vi/api/
---

# API v1 (JSON tĩnh)

API v1 phục vụ trực tiếp các tệp JSON tĩnh, hỗ trợ CORS và **không yêu cầu khóa API**:

<table class="stats-table">
<thead><tr><th>Điểm cuối</th><th>Nội dung</th></tr></thead>
<tbody>
<tr><td><a href="{{ site.base_url }}/api/v1/meta.json"><code>/api/v1/meta.json</code></a></td><td>Siêu dữ liệu phiên bản và thống kê</td></tr>
<tr><td><a href="{{ site.base_url }}/api/v1/tree.json"><code>/api/v1/tree.json</code></a></td><td>Cây phân loại đầy đủ</td></tr>
<tr><td><a href="{{ site.base_url }}/api/v1/names.json"><code>/api/v1/names.json</code></a></td><td>Bảng tra cứu tên Latinh, tên tiếng Trung và tên đồng nghĩa</td></tr>
<tr><td><code>/api/v1/species/&lt;slug&gt;.json</code></td><td>Hồ sơ chi tiết của từng loài (3.089 mục)</td></tr>
</tbody>
</table>

Xem tài liệu đầy đủ và ví dụ truy vấn tại [API v1 (EN)](/en/api/).
