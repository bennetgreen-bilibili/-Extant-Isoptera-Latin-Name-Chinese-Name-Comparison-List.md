---
layout: default
title: Nhật ký phiên bản
description: "Lịch sử phát hành danh lục: mỗi số phiên bản tương ứng với ngày phát hành (YYYY.MM.DD), kèm chi tiết thay đổi dữ liệu, tệp lưu trữ, Zenodo DOI và nguồn cấp Atom."
lang: vi
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.12.11
permalink: /vi/changelog/
---
{%- assign CH = site.data.changelog -%}
<h1>Nhật ký phiên bản <span class="page-title-alt" lang="zh-CN">版本记录</span></h1>
<p class="cl-lead">Mỗi số phiên bản chính là ngày phát hành của danh lục (YYYY.MM.DD). Mọi thay đổi đã lưu trữ đều được liệt kê tại đây. Đăng ký cập nhật: <a href="{{ site.base_url }}/changelog.atom">changelog.atom (Atom)</a> · tệp gốc trong kho lưu trữ: <code>dataset/CHANGELOG.md</code> · DOI bộ dữ liệu: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a>. Nội dung chi tiết các mục bên dưới được giữ nguyên ngôn ngữ gốc.</p>
{%- for v in CH.versions %}
<section class="cl-version" id="v{{ v.version | replace: '.', '-' }}">
<h2 class="cl-title"><span class="cl-ver">{{ v.version }}</span> <span class="cl-name" lang="zh-CN">{{ v.title }}</span></h2>
<ul class="cl-items">
{%- for it in v.items %}
<li class="cl-item{% if it.depth == 1 %} cl-sub{% endif %}" lang="zh-CN">{{ it.html }}</li>
{%- endfor %}
</ul>
</section>
{%- endfor %}
<p class="cl-note">Trang này được tạo bởi <code>_tools/build_changelog.py</code> từ <code>dataset/CHANGELOG.md</code>; tệp CHANGELOG trong kho lưu trữ và gói dữ liệu lưu trữ là nguồn chuẩn mực. Không có mục nào cấu thành hành vi danh pháp (no nomenclatural act).</p>
