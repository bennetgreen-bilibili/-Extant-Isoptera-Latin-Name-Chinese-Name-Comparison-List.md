---
layout: default
title: "全文検索"
description: "ブラウザ内検索（Pagefind）と AI チャット"
lang: ja
author: 班奈特格林 (Bennet Green)
date: 2026-12-24
version: 2026.12.11
permalink: /ja/search/
noindex: true
sitemap: false
pagefind: true
---

# 全文検索

{% include ai-chat-block.html %}

<p>分類群の素早い検索には以下をご利用ください： <a href="{{ site.base_url }}/ja/list/">目録索引</a>.</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p><a href="https://pagefind.app/">Pagefind</a> がブラウザ内で索引を検索します。当サイトは検索語をアクセス解析サービスに送信しません。検索結果へのリンクを共有する際は、URL に検索語が含まれることがあります。</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="ja" data-base="{{ site.base_url }}"></div>
