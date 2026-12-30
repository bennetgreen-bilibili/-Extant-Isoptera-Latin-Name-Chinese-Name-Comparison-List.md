---
layout: default
title: 学名の相違と確認待ち一覧
description: "GBIF Backbone、Catalogue of Life、Blattodea Species File との学名照合結果：シノニム、曖昧な一致、収録漏れおよびCSVエクスポート。"
lang: ja
author: 班奈特格林 (Bennet Green)
date: 2026-10-29
version: 2026.11.21
keywords: [シロアリ, Isoptera, チェックリスト, 学名相違, 分類学確認, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /ja/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="パンくずリスト"><a href="{{ site.base_url }}/ja/">ホーム</a> › <a href="{{ site.base_url }}/ja/list/">名録</a> › 学名の相違</nav>
<h1 class="ni-title">学名の相違と確認待ち一覧<span class="ni-title-alt" lang="zh-CN">命名差异与待核对</span></h1>
<p class="ni-lead">本ページは、当チェックリストと3つの外部権威データベース（GBIF Backbone、Catalogue of Life [ChecklistBank]、Blattodea Species File [BSF]）とのキャッシュ済み学名照合結果をフィルタ可能な一覧にまとめたものです。人の確認が必要な項目のみを表示しています：全 {{ C.species_total }} 件のうち <b>{{ C.species_with_issue }}</b> 種・亜種にわたる <b>{{ C.total }}</b> 行。各<em>学名競合</em>は<strong>関係</strong>と<strong>方向</strong>を持つペアへ整理されています（<a href="#synonyms">関係と方向ごとのペア一覧</a>）：シノニムのペアが {{ C.pairs_relation_synonym }} 件、組み合わせ（属帰属）の相違が {{ C.pairs_relation_combination }} 件。受入学名が外部側のペアは {{ C.pairs_direction_external }} 件、当サイト側のペアは {{ C.pairs_direction_site }} 件、未確定は {{ C.pairs_direction_disputed }} 件です。すでに {{ C.pairs_recorded }} ペアが有効学名の種ページの<a href="#synonyms">新参シノニム欄</a>に記録されています。<strong>本ページの表示がチェックリスト本体を変更することはありません</strong>。照合ルールは<a href="{{ site.base_url }}/ja/data/">データページ</a>に記載しています。</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">学名競合</span>外部データベースが当サイトの学名をシノニム扱いとし、別の有効学名を提示しています — 改名・注記・維持の判断が必要です。</span><span><span class="ni-badge is-match">不確実な一致</span>あいまい一致、または複数の候補OTUが同一学名を共有しているため、スクリプトが自動判定できません。</span><span><span class="ni-badge is-gap">収録ギャップ</span>上位分類群のみ一致、未収録、またはBSFに見つからない項目です — 相互リンクに影響します。</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> 確認待ち行数</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> 学名競合 → {{ C.conflict_pairs }} ペア</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> 組み合わせ相違</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> 方向未確定ペア</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> 記録済みペア</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> 不確実な一致</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> 収録ギャップ</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> 対象分類群数</span><span class="ni-stat">手動確認済み: <b>{{ C.manually_reviewed }}</b> (BSF {{ C.bsf_verified }})</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="{t} 件中 {a}–{b} 行目" data-text-page="ページ {p} / {pages}" data-text-empty="一致する行がありません — フィルタを解除してみてください。">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="問題種別で絞り込む">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">すべて {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">学名競合 {{ C.by_group.conflict }} ({{ C.conflict_pairs }} ペア)</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">不確実 {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">ギャップ {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">出典 <select id="ni-source"><option value="all">すべて</option><option value="gbif">GBIF ({{ C.by_source.gbif }})</option><option value="col">Catalogue of Life ({{ C.by_source.col }})</option><option value="bsf">Blattodea Species File ({{ C.by_source.bsf }})</option></select></label>
<label class="ni-field" for="ni-q">検索 <input type="search" id="ni-q" placeholder="学名 / 中国語名 / 外部学名 / 科名" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">フィルタを解除</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">{{ C.total }} 件中 1–50 行目</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">名称</th><th scope="col">科</th><th scope="col">出典</th><th scope="col">種別</th><th scope="col">外部レコード</th><th scope="col">照合結果</th><th scope="col">備考</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/ja/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_latin }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">組み合わせ</span>{%- else -%}<span class="ni-badge is-conflict">シノニム</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">当サイト学名が受入先</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">方向未確定</span>{%- elsif it.disputed -%} <span class="ni-badge">DB間で不一致</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">記録済み</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}上位階級のみ{%- elsif it.kind == 'missing' -%}未収録{%- elsif it.kind == 'fuzzy' -%}あいまい一致{%- else -%}曖昧{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">有効学名{%- if it.accepted_slug %} <a href="{{ site.base_url }}/ja/species/{{ it.accepted_slug }}/" title="当チェックリストにも収録"><i>{{ it.accepted }}</i></a><span class="ni-insite">当サイト収録あり</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">確認済み</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">自動照合</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}<span lang="zh-CN">{{ it.note }}</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>一致する行がありません — フィルタを解除してみてください。</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ 前へ</button><span id="ni-pageinfo" aria-current="true">ページ 1 / {{ ni_pages }}</span><button type="button" id="ni-next">次へ ›</button></div>
</div>
<noscript><p class="ni-noscript">JavaScriptが無効な場合、フィルタやページ送りなしで全 {{ C.total }} 行を一括表示します。</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">各相違のペア整理：関係と方向 <span class="ni-syn-title-alt" lang="zh-CN">名称差异逐对归并：关系与方向</span></h2>
<p class="ni-syn-lead">{{ C.by_group.conflict }} 行の学名競合は、<b>{{ C.conflict_pairs }}</b> 組の「当サイト学名 ↔ 外部DBが主張する有効学名」ペアに集約されます（複数DBが報告する同一ペアは1件として計上）。各ペアでは2点を判定します：<strong>関係</strong>は、種小名が異なれば<em>シノニム</em>（<b>{{ C.pairs_relation_synonym }}</b> ペア）、同一種で属が異なる場合は<em>組み合わせ相違</em>（<b>{{ C.pairs_relation_combination }}</b> ペア）となります。<strong>方向</strong>は、受入学名が外部側のペアが <b>{{ C.pairs_direction_external }}</b> 件、当サイト側が <b>{{ C.pairs_direction_site }}</b> 件、未確定が <b>{{ C.pairs_direction_disputed }}</b> 件です。「DB判定」列は各DBの種レベル判定を示します（上位階級のみ・あいまい一致・未収録は投票対象外）。</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">当サイト学名</th><th scope="col">外部主張の有効学名</th><th scope="col">関係</th><th scope="col">方向（受入学名）</th><th scope="col">DB判定</th><th scope="col">記録</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/ja/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="外部データベースの該当レコード">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/ja/species/{{ p.receiving.slug }}/">当サイト収録あり</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">組み合わせ</span>{%- else -%}<span class="ni-badge is-conflict">シノニム</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">DB間で不一致</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}外部学名が受入先{%- elsif p.direction == 'site' -%}当サイト学名が受入先{%- else -%}未確定{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF シノニム</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF 有効</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL シノニム</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL 有効</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF シノニム</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF 有効</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">記録済み</span>{%- elsif p.recordable -%}<span class="ni-badge">記録可能</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">ルール：投票対象は<strong>種レベル</strong>の判定のみです（属・科レベルのみの一致、あいまい一致、未収録は除外）。<strong>シノニム</strong>は種小名が異なる別学名を指し、<strong>組み合わせ相違</strong>は同一種を別属に置くものでシノニムではありません。後者の場合、GBIFは当サイト採用属を旧属に統合して当サイト学名をその「有効学名」として返すことがあり方向が反転しやすいため、方向は各DBの投票で決定します。「真のシノニム＋外部学名が受入先＋2つ以上の分類DBが一致」を満たすペアのみ記録可能となります（GBIFの反対判定は「DB間で不一致」と表示され拒否権は持ちません）：<b>{{ C.pairs_recorded }}</b> ペアが有効学名の種ページの新参シノニム欄「外部権威DBから記録されたシノニム」（front-matter 項目 <code>authority_synonym_*</code>、検索対象）に書き込まれています。組み合わせ相違や方向未確定を含むその他すべては確認メモとして保持され、ここで学名が削除されることはありません。正式な統合は引き続き原記載文献と当サイトの分類体系に従います。</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>全件をCSVでダウンロード（{{ C.total }} 行）</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>ペア別関係・方向表（{{ C.conflict_pairs }} 行）</a> · 機械可読版: <code>{{ site.base_url }}/data/name-issues.json</code></p>
<p class="ni-note-foot">キャッシュ日：GBIF / Catalogue of Life {{ D.meta.cache_dates.authority | slice: 0, 10 }}；Blattodea Species File {{ D.meta.cache_dates.bsf | slice: 0, 10 }}。「自動照合」表示の行は手動未確認です（{{ C.species_total }} 件中 {{ C.bsf_verified }} 件確認済み）。本ページ（関係・方向表および記録状況を含む）はリポジトリキャッシュから <code>.github/workflows/build_name_issues.py</code> により生成され、チェックリスト更新時に再構築されます。表示される外部レコードは各データベースの現行報告に基づきます。</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
