---
layout: default
title: Lịch sử phiên bản — Danh lục phân bộ Mối hiện sinh (Isoptera)
description: "Nhật ký phát hành phiên bản: mỗi số phiên bản chính là ngày phát hành (YYYY.MM.DD), liệt kê các thay đổi dữ liệu, tệp lưu trữ và Zenodo DOI của bản đó; có thể đăng ký theo dõi qua nguồn Atom. | Phiên bản 2026.12.11 của Danh lục đối chiếu tên khoa học Latinh – tên chuẩn tiếng Trung phân bộ Mối hiện sinh, ghi nhận 13 họ, 18 phân họ, 326 chi, 3021 loài và 68 phân loài."
lang: vi
author: 班奈特格林
date: 2026-10-29
version: 2026.12.11
permalink: /vi/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>Lịch sử phiên bản <span class="page-title-alt" lang="en">Changelog</span></h1>
<p class="cl-lead">Số phiên bản chính là ngày phát hành danh lục (YYYY.MM.DD). Mọi thay đổi của mỗi lần lưu trữ đều nằm ở đây. Đăng ký cập nhật: <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · Bản gốc trong kho lưu trữ: <code>dataset/CHANGELOG.md</code> · DOI bộ dữ liệu: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>.</p>
{%- for v in CH.versions %}
<section class="cl-version" id="v{{ v.version | replace: '.', '-' }}">
<h2 class="cl-title"><span class="cl-ver">{{ v.version }}</span> <span class="cl-name">{{ v.title }}</span></h2>
<ul class="cl-items">
{%- for it in v.items %}
<li class="cl-item{% if it.depth == 1 %} cl-sub{% endif %}">{{ it.html }}</li>
{%- endfor %}
</ul>
</section>
{%- endfor %}
<p class="cl-note">Trang này được <code>_tools/build_changelog.py</code> sinh tự động từ <code>dataset/CHANGELOG.md</code>; nguồn chính thống là tệp CHANGELOG trong kho lưu trữ và gói lưu trữ bộ dữ liệu. Các mục thay đổi không cấu thành bất kỳ hành vi danh pháp nào (no nomenclatural act).</p>
