---
layout: default
title: 标本鉴定检索器：分层多入口矩阵与二叉检索表
description: "现存等翅下目（白蚁）标本自助鉴定检索器：支持按品级（兵蚁、有翅成虫）分层筛查、多入口形态性状矩阵、信息增益排序、容错与冲突明细、软地理权重、交互式二叉检索表联动及种级量度比对。试点覆盖木白蚁科（Kalotermitidae）23 属 480 种。"
lang: zh-CN
author: 班奈特格林
date: 2026-12-12
version: 2026.12.12
keywords: [白蚁, 等翅目, Isoptera, 木白蚁科, Kalotermitidae, 鉴定, 检索表, 形态特征, 多入口检索]
permalink: /identify/
---

{%- assign T = site.data.i18n[page.lang] | default: site.data.i18n['zh-CN'] -%}

<h1 class="id-page-title">{{ T.identify_heading }}</h1>

<div id="identify-app" class="id-app" data-base="{{ site.base_url }}" data-lang="zh-CN" data-pagefind-ignore>
  <div class="id-loading">正在加载鉴定检索数据…</div>
</div>

<noscript><p>标本鉴定检索器需要启用 JavaScript。</p></noscript>
