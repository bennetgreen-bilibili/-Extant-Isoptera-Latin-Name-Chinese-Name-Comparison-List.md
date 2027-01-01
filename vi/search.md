---
layout: default
title: Tìm kiếm toàn văn
description: "Tìm kiếm toàn văn trong danh lục, các trang loài và phân loài, thống kê và dữ liệu. Pagefind thực hiện truy vấn ngay trong trình duyệt."
lang: vi
author: 班奈特格林 (Bennet Green)
date: 2026-12-24
version: 2026.12.11
permalink: /vi/search/
noindex: true
sitemap: false
pagefind: true
---

# Tìm kiếm toàn văn

{% include ai-chat-block.html %}

<p>Để tra cứu nhanh một đơn vị phân loại (họ / phân họ / chi / loài), hãy dùng <a href="{{ site.base_url }}/vi/list/">chỉ mục danh lục</a>.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p><a href="https://pagefind.app/">Pagefind</a> tra cứu chỉ mục ngay trong trình duyệt của bạn. Trang web không gửi từ khóa tìm kiếm đến dịch vụ thống kê lượt truy cập. Đường dẫn đến kết quả mà bạn chia sẻ có thể chứa từ khóa tìm kiếm.</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="vi" data-base="{{ site.base_url }}"></div>

<noscript><p>Tìm kiếm toàn văn cần bật JavaScript. Bạn vẫn có thể duyệt qua <a href="{{ site.base_url }}/vi/list/">chỉ mục danh lục</a>.</p></noscript>
