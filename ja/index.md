---
layout: default
title: "シロアリ目録 — 現生 Isoptera：分類と学名"
description: "現生 Isoptera 目録：13 科・18 亜科・326 属・3,021 種・68 亜種。国際標準のラテン学名とオープン JSON データ。"
lang: ja
author: 班奈特格林 (Bennet Green)
date: 2026-12-24
version: 2026.12.11
permalink: /ja/
---

<section class="count-ledger" aria-label="シロアリ目録 — 現生 Isoptera：分類と学名">
  <div class="count-item"><span class="count-num">13</span><span class="count-label">科</span></div>
  <div class="count-item"><span class="count-num">18</span><span class="count-label">亜科</span></div>
  <div class="count-item"><span class="count-num">326</span><span class="count-label">属</span></div>
  <div class="count-item"><span class="count-num">3,021</span><span class="count-label">種</span></div>
  <div class="count-item"><span class="count-num">68</span><span class="count-label">亜種</span></div>
  <div class="count-actions">
    <a class="action-primary" href="{{ site.base_url }}/ja/list/">目録を見る</a>
    <a href="{{ site.base_url }}/ja/search/">全文検索</a>
  </div>
</section>

{% include morphology-coverage.html %}

## 主要ページ

<ul class="directory-list">
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/list/"><div class="dir-head"><span class="dir-name">目録索引</span><span class="dir-meta">/ja/list/</span></div><p class="dir-desc">13 科・18 亜科・326 属・3,021 種を国際標準のラテン学名で閲覧。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/search/"><div class="dir-head"><span class="dir-name">全文検索</span><span class="dir-meta">/ja/search/</span></div><p class="dir-desc">ブラウザ内ローカル検索（Pagefind）と AI チャット。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/identify/"><div class="dir-head"><span class="dir-name">同定キー</span><span class="dir-meta">/ja/identify/</span></div><p class="dir-desc">対話型マルチアクセス同定キー。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/basics/"><div class="dir-head"><span class="dir-name">基礎知識</span><span class="dir-meta">/ja/basics/</span></div><p class="dir-desc">シロアリの生態・形態・分類の解説。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/stats/"><div class="dir-head"><span class="dir-name">統計</span><span class="dir-meta">/ja/stats/</span></div><p class="dir-desc">階級・科ごとの種数・属数集計。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/data/"><div class="dir-head"><span class="dir-name">データ</span><span class="dir-meta">/ja/data/</span></div><p class="dir-desc">クレード・科・亜科別に分割した構造化 JSON データ。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/api/"><div class="dir-head"><span class="dir-name">API v1</span><span class="dir-meta">/ja/api/</span></div><p class="dir-desc">CORS 対応・API キー不要の静的 JSON エンドポイント。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/download/"><div class="dir-head"><span class="dir-name">ダウンロード</span><span class="dir-meta">/ja/download/</span></div><p class="dir-desc">CSV・ZIP アーカイブ・Darwin Core Archive（CC BY 4.0）。</p></a></li>
  <li class="directory-item"><a class="directory-link" href="{{ site.base_url }}/ja/guestbook/"><div class="dir-head"><span class="dir-name">ゲストブック</span><span class="dir-meta">/ja/guestbook/</span></div><p class="dir-desc">GitHub Discussions による連絡・訂正提案。</p></a></li>
</ul>

<section class="colophon-grid" aria-label="概要と引用">
  <div class="colophon-col">
    <h2>概要と引用</h2>
    <p>編纂：<strong>班奈特格林 (Bennet Green, bilibili)</strong>。個人制作・出典表記で自由利用可（CC BY 4.0）。現行版：<strong>{{ site.dataset.version }}</strong>。</p>
    {% if site.dataset.doi %}<p class="doi-line"><strong>DOI</strong>: <a href="https://doi.org/{{ site.dataset.doi }}">{{ site.dataset.doi }}</a></p>{% endif %}
  </div>
  <div class="colophon-col">
    <h2>連絡先・翻訳に関する注意</h2>
    <p><strong>翻訳に関する注意</strong>：本サイトの各言語には機械翻訳による内容が含まれます。作者が手動で検証できるのは中国語と英語のみです。誤訳や用語の誤りは <a href="{{ site.base_url }}/ja/guestbook/">ゲストブック</a> または <a href="mailto:Termite-Extant-Isoptera@protonmail.com">Termite-Extant-Isoptera@protonmail.com</a> までお知らせください。</p>
  </div>
</section>
