---
layout: default
title: 标本鉴定检索器：分层多入口形态矩阵
description: "现存等翅下目（白蚁）标本自助鉴定检索器：按分类树逐级定位、按解剖部位折叠展开、信息增益推荐下一步性状、支持容错与软地理权重及种级实测量度比对。现已覆盖全部 12 个非白蚁科及白蚁科前 8 个高覆盖亚科（126 属 1,161 种/亚种）。"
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
