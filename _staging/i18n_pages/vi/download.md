---
layout: default
title: "Tải xuống: Danh lục CSV, JSON và danh mục tài liệu"
description: "Khu vực tải xuống: CSV danh lục mối hiện sinh, gói dữ liệu lưu trữ ZIP, Darwin Core Archive, bảng đối chiếu cơ sở dữ liệu uy tín và bảng khác biệt danh pháp, kèm mô tả công dụng, định dạng và ngày cập nhật, theo giấy phép CC BY 4.0. | Danh lục mối: 13 họ, 326 chi, 3021 loài, 68 phân loài thuộc phân bộ Mối hiện sinh."
lang: vi
author: 班奈特格林
permalink: /vi/download/
---

# Tải xuống

<p>Dữ liệu danh lục và gói lưu trữ (CC BY 4.0, ghi rõ tác giả được sử dụng miễn phí). Phiên bản bộ dữ liệu hiện tại: <strong>{{ site.dataset.version }}</strong>{% if site.dataset.doi %} · DOI: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>{% endif %}.</p>

{% assign downloads = site.static_files | where_exp: "f", "f.path contains '/downloads/'" | sort: "name" %}

{% if downloads.size > 0 %}
<table class="stats-table">
<thead><tr><th>Tệp</th><th>Mô tả nội dung</th><th>Định dạng</th><th>Ngày cập nhật</th></tr></thead>
<tbody>
{% for f in downloads %}
  {%- assign note = '' -%}
  {%- if f.name contains '-dwca.zip' -%}
    {%- assign note = 'Darwin Core Archive (tương thích GBIF / nền tảng đa dạng sinh học)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' and f.name contains site.dataset.version -%}
    {%- assign note = 'Gói lưu trữ đầy đủ phiên bản hiện tại (CSV, JSON, đồng danh thứ cấp, tài liệu tham khảo, siêu dữ liệu DataCite)' -%}
  {%- elsif f.name contains 'isoptera-checklist-v' -%}
    {%- assign note = 'Gói lưu trữ phiên bản lịch sử' -%}
  {%- elsif f.name == 'isoptera-authority-crossref.csv' -%}
    {%- assign note = 'Bảng đối chiếu từng mục GBIF / Catalogue of Life / Wikidata / BSF' -%}
  {%- elsif f.name == 'isoptera-name-issues.csv' -%}
    {%- assign note = 'Danh sách khác biệt danh pháp và mục cần đối soát' -%}
  {%- elsif f.name == 'isoptera-synonym-pairs.csv' -%}
    {%- assign note = 'Bảng quy gộp từng cặp tên trên trang và tên chấp nhận bên ngoài' -%}
  {%- elsif f.extname == '.csv' -%}
    {%- assign note = 'Bảng đối chiếu đầy đủ tên khoa học Latinh – tên chuẩn tiếng Trung' -%}
  {%- endif -%}
  <tr>
    <td><a href="{{ site.base_url }}{{ f.path }}" download>{{ f.name }}</a></td>
    <td>{{ note }}</td>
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
## Lưu trữ trên ChecklistBank

<p>Gói Darwin Core Archive lưu trữ đã được đăng tải đồng bộ trên ChecklistBank: <a href="{{ site.dataset.checklistbank_url }}">trang bộ dữ liệu</a> (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>). DOI khái niệm <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> luôn trỏ về phiên bản mới nhất; DOI phiên bản này <code>{{ site.dataset.checklistbank_version_doi }}</code> tương ứng với bản chụp nhập ngày {{ site.dataset.checklistbank_version_date }}. Điểm truy cập siêu dữ liệu ChecklistBank API chuẩn: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>.</p>
{% endif %}
