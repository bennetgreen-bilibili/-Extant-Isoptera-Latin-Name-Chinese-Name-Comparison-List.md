---
layout: default
title: 全文検索
description: "サイト内検索：目録、3089 の種ページ、統計ページ、データページを一括検索。中国語（繁体字を含む）、ラテン学名、ピンインに対応。ローカル全文インデックスの検索はブラウザ内で完結し、検索語は送信されません。また「API Key 持参型」の AI 質問機能も付帯しています（先にサイト内を検索し、抜粋／レコードと質問を選択したプロバイダーへ直接送信します。本サイトは中継しません）。結果は項目別に分類され、種ページ・属ページ・文献エントリへ直接移動できます。｜シロアリ目録：現生等翅下目 13 科・326 属・3021 種・68 亜種。"
lang: ja
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [シロアリ, 等翅目, Isoptera, 検索, 全文検索, Pagefind, AI 質問, API Key 持参]
permalink: /ja/search/
noindex: true
sitemap: false
pagefind: true
---

# 全文検索

{% include ai-chat-block.html %}

<p><strong>分類群</strong>（科／亜科／属／種／亜種）のみを調べる場合は、<a href="{{ site.base_url }}/ja/list/">目録インデックスページの検索ボックス</a>のほうが速く、該当する科／亜科／属／種ページへ直接移動できます。下のサイト内検索はサイト全体のテキストを対象としています。</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>目録本文、3089 の種ページ、統計表、構造化データページなどサイト全体を検索します。インデックスはオープンソースツール <a href="https://pagefind.app/">Pagefind</a> によりビルド時に生成され、検索はブラウザ内でローカルインデックスと照合されるため、検索語はいかなるサーバー（本サイトを含む）にも送信されません。</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="ja" data-base="{{ site.base_url }}"></div>

<noscript><p>このページの全文検索には JavaScript が必要です。無効の場合は<a href="{{ site.base_url }}/ja/list/">目録検索</a>をご利用ください。</p></noscript>
