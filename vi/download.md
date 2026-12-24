---
layout: default
title: Tải xuống
description: "Khu vực tải xuống: CSV danh lục mối, gói ZIP theo phiên bản, Darwin Core Archive và bảng đối chiếu danh pháp (CC BY 4.0)."
lang: vi
author: 班奈特格林 (Bennet Green)
permalink: /vi/download/
---

# Tải xuống

<p>Các bảng danh lục và gói lưu trữ theo phiên bản (CC BY 4.0, tự do sử dụng khi ghi nguồn tác giả). Phiên bản hiện tại: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>Tệp</th><th>Định dạng</th><th>Cập nhật</th></tr></thead>
<tbody>
{% for f in downloads %}
  <tr>
    <td><a href="{{ site.base_url }}{{ f.path }}" download>{{ f.name }}</a></td>
    <td class="num">{{ f.extname | remove_first: '.' | upcase }}</td>
    <td class="num">{{ f.modified_time | date: "%Y-%m-%d" }}</td>
  </tr>
{% endfor %}
</tbody>
</table>
{% else %}
<p>Hiện chưa có tệp nào để tải xuống.</p>
{% endif %}

{% if site.dataset.checklistbank_url %}
## ChecklistBank

<p>Bản Darwin Core Archive cũng được đăng tải trên ChecklistBank: <a href="{{ site.dataset.checklistbank_url }}">trang bộ dữ liệu</a> (DOI: <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a>).</p>
{% endif %}
