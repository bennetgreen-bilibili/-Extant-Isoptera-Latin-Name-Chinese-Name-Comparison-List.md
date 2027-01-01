---
layout: default
title: 全文搜索
description: "全文检索涵盖名录、种及亚种页面、统计页与数据页，支持简繁中文、拉丁学名与拼音。查询在浏览器内完成。可选的 AI 问答使用你自己的 API Key，先在站内检索，再把相关片段、记录与问题直接发往你选择的服务商。"
lang: zh-CN
author: 班奈特格林
date: 2026-10-17
version: 2026.12.11
keywords: [白蚁, 等翅目, Isoptera, 搜索, 全文检索, Pagefind, AI 问答, 自带 API Key]
permalink: /search/
noindex: true
sitemap: false
pagefind: true
---

# 全文搜索

{% include ai-chat-block.html %}

<p>只查<strong>分类群</strong>（科／亚科／属／种／亚种）时，用<a href="{{ site.base_url }}/list/">名录索引页的检索框</a>更快，可直接跳到对应的科／亚科／属／物种页面；下面的站内检索用于全站文字。</p>

<h2 id="local-fulltext">{{ site.data.i18n[page.lang].search_local_heading }}</h2>

<p>全文检索涵盖名录正文、种及亚种页面、统计表与结构化数据页。<a href="https://pagefind.app/">Pagefind</a> 在浏览器中检索本站索引。本站不会将搜索词发送给访问统计服务。分享搜索结果链接时，请留意网址中可能包含搜索词。</p>

<div id="pagefind-search" data-pagefind-ignore data-lang="zh-CN" data-base="{{ site.base_url }}"></div>

<noscript><p>本页全文检索需要 JavaScript。未启用时可改用<a href="{{ site.base_url }}/list/">名录检索</a>。</p></noscript>
