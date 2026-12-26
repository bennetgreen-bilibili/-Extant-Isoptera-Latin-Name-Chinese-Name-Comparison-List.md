---
layout: default
title: 命名差異：GBIF・CoL・BSF との名称照合
description: "目録と GBIF Backbone・Catalogue of Life・Blattodea Species File との名称レベル照合：外部シノニム、一致の曖昧さ（同名異物・属の移動）、収録漏れを個別に一覧化。種別・出典・キーワードでの絞り込みと CSV エクスポートに対応。｜シロアリ目録：現生等翅下目 13 科・326 属・3021 種・68 亜種。"
lang: ja
author: 班奈特格林
date: 2026-10-29
version: 2026.11.21
keywords: [シロアリ, 等翅目, 目録, 命名差異, 分類確認, GBIF, Catalogue of Life, Blattodea Species File]
permalink: /ja/list/name-issues/
pagefind: true
---
{%- assign D = site.data.name_issues -%}
{%- assign C = D.meta.counts -%}
<nav class="ni-crumbs" aria-label="パンくずリスト"><a href="{{ site.base_url }}/ja/">ホーム</a> › <a href="{{ site.base_url }}/ja/list/">目録</a> › 命名の差異と要確認項目</nav>
<h1 class="ni-title">命名の差異と要確認項目<span class="ni-title-alt" lang="en">Name discrepancies and review queue</span></h1>
<p class="ni-lead">本ページは、リポジトリ内の「本サイト名 vs 外部権威データベース」照合結果（GBIF Backbone、Catalogue of Life（ChecklistBank）、Blattodea Species File（BSF））を絞り込み可能なリストとして整理したものです。人手による確認が必要な項目のみを掲載しており、合計 <b>{{ C.total }}</b> 件・<b>{{ C.species_with_issue }}</b> 種/亜種が関係しています（目録全体は {{ C.species_total }} レコード）。「名称差異」はペアごとに<b>関係</b>と<b>有効名の方向</b>を判定済みです（シノニム {{ C.pairs_relation_synonym }} ペア · 組み合わせ差異 {{ C.pairs_relation_combination }} ペア；有効名が外部データベース側 {{ C.pairs_direction_external }} ペア · 本サイト側 {{ C.pairs_direction_site }} ペア · 未定 {{ C.pairs_direction_disputed }} ペア）。ページ末尾の<a href="#synonyms">名称差異のペア別統合</a>をご参照ください。そのうち {{ C.pairs_recorded }} ペアは有効名種ページの「シノニム」節へ補記済みです。<strong>本ページは差異を示すのみで、サイト内の分類データは変更しません</strong>。照合規則と判定基準は<a href="{{ site.base_url }}/ja/data/">データページ</a>、人手確認手順は <code>_tools/外部权威库与一致性核对.md</code> をご覧ください。</p>
<div class="ni-legend"><span><span class="ni-badge is-conflict">名称差異</span>外部データベースが本サイト名をシノニムとして扱い、別の有効名を提示しているもの——改名・注記追加・現状維持の判断が必要です。</span><span><span class="ni-badge is-match">一致に疑義</span>あいまい一致、または BSF 内で同一学名に複数の候補 OTU があり、スクリプトで自動判定できないため人手確認が必要なもの。</span><span><span class="ni-badge is-gap">カバレッジ不足</span>上位階級までしか一致しない、外部データベースに未収録、または BSF で検索できないもの——外部リンクや相互参照に影響します。</span></div>
<div class="ni-summary"><span class="ni-stat"><b>{{ C.total }}</b> 件要確認</span><span class="ni-stat"><b>{{ C.by_group.conflict }}</b> 名称差異 → {{ C.conflict_pairs }} ペア</span><span class="ni-stat"><b>{{ C.pairs_relation_combination }}</b> ペアが組み合わせ差異</span><span class="ni-stat"><b>{{ C.pairs_direction_disputed }}</b> ペアが方向未定</span><span class="ni-stat"><b>{{ C.pairs_recorded }}</b> ペア補記済み</span><span class="ni-stat"><b>{{ C.by_group.match }}</b> 一致に疑義</span><span class="ni-stat"><b>{{ C.by_group.gap }}</b> カバレッジ不足</span><span class="ni-stat"><b>{{ C.species_with_issue }}</b> 種に関係</span><span class="ni-stat">人手確認済み <b>{{ C.manually_reviewed }}</b> 件（BSF {{ C.bsf_verified }}）</span></div>
<div class="ni-app" id="ni-root" data-page-size="50" data-text-range="{a}–{b} 件目 / 全 {t} 件" data-text-page="{p} / {pages} ページ" data-text-empty="一致する項目がありません。フィルタをクリアしてみてください。">
<div class="ni-controls">
<div class="ni-filters" role="group" aria-label="種類で絞り込み">
<button type="button" class="ni-chip is-active" data-group="all" aria-pressed="true">すべて {{ C.total }}</button>
<button type="button" class="ni-chip" data-group="conflict" aria-pressed="false">名称差異 {{ C.by_group.conflict }}（{{ C.conflict_pairs }} ペア）</button>
<button type="button" class="ni-chip" data-group="match" aria-pressed="false">一致に疑義 {{ C.by_group.match }}</button>
<button type="button" class="ni-chip" data-group="gap" aria-pressed="false">カバレッジ不足 {{ C.by_group.gap }}</button>
</div>
<label class="ni-field" for="ni-source">出典 <select id="ni-source"><option value="all">すべて</option><option value="gbif">GBIF（{{ C.by_source.gbif }}）</option><option value="col">Catalogue of Life（{{ C.by_source.col }}）</option><option value="bsf">Blattodea Species File（{{ C.by_source.bsf }}）</option></select></label>
<label class="ni-field" for="ni-q">検索 <input type="search" id="ni-q" placeholder="ラテン名 / 中国語名 / 外部名 / 科名" autocomplete="off"></label>
<button type="button" class="ni-chip" id="ni-reset">フィルタをクリア</button>
</div>
<p class="ni-status" id="ni-status" role="status" aria-live="polite">1–50 件目 / 全 {{ C.total }} 件</p>
<div class="ni-table-wrap">
<table class="ni-table">
<thead><tr><th scope="col">名称</th><th scope="col">科</th><th scope="col">出典</th><th scope="col">種別</th><th scope="col">外部レコード</th><th scope="col">一致</th><th scope="col">備考</th></tr></thead>
<tbody id="ni-body">
{%- for it in D.issues %}
<tr class="ni-row" data-group="{{ it.group }}" data-source="{{ it.source }}" data-q="{{ it.latin | downcase }} {{ it.zh }} {{ it.theirs | downcase }} {{ it.accepted | downcase }} {{ it.family_latin | downcase }}">
<td class="ni-name"><a href="{{ site.base_url }}/ja/species/{{ it.slug }}/">{{ it.zh }}<i>{{ it.latin }}</i></a></td>
<td class="ni-family">{{ it.family_zh }}</td>
<td class="ni-src">{%- if it.source == 'gbif' -%}GBIF{%- elsif it.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</td>
<td class="ni-kind">{%- if it.group == 'conflict' -%}{%- if it.relation == 'combination' -%}<span class="ni-badge is-comb">組み合わせ差異</span>{%- else -%}<span class="ni-badge is-conflict">シノニム</span>{%- endif -%}{%- if it.direction == 'site' -%} <span class="ni-badge is-verified">本サイト名が有効名</span>{%- elsif it.direction == 'disputed' -%} <span class="ni-badge">方向未定</span>{%- elsif it.disputed -%} <span class="ni-badge">方向に相違あり</span>{%- endif -%}{%- if it.recorded %} <span class="ni-badge is-verified">補記済み</span>{%- endif -%}{%- else -%}<span class="ni-badge is-{{ it.group }}">{%- if it.kind == 'higherrank' -%}上位階級のみ{%- elsif it.kind == 'missing' -%}未収録{%- elsif it.kind == 'fuzzy' -%}あいまい一致{%- else -%}一致不確定{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-ext">{%- if it.url -%}<a href="{{ it.url }}" rel="noopener external" target="_blank"><i>{{ it.theirs }}</i></a>{%- elsif it.theirs -%}<i>{{ it.theirs }}</i>{%- else -%}—{%- endif -%}{%- if it.accepted -%}<span class="ni-accepted">有効名 {%- if it.accepted_slug %} <a href="{{ site.base_url }}/ja/species/{{ it.accepted_slug }}/" title="本目録にも収録"><i>{{ it.accepted }}</i></a><span class="ni-insite">本サイトにも収録</span>{%- elsif it.accepted_url %} <a href="{{ it.accepted_url }}" rel="noopener external" target="_blank"><i>{{ it.accepted }}</i></a>{%- else %} <i>{{ it.accepted }}</i>{%- endif -%}</span>{%- endif -%}</td>
<td class="ni-match">{%- if it.match -%}<span class="ni-match-type">{{ it.match }}</span>{%- if it.confidence %} · {{ it.confidence }}%{%- endif -%}{%- endif -%}{%- if it.verified %} <span class="ni-badge is-verified">人手確認済み</span>{%- elsif it.source == 'bsf' %} <span class="ni-badge">自動一致</span>{%- endif -%}</td>
<td class="ni-note">{%- if it.note -%}{{ it.note }}{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-empty" id="ni-empty" hidden>一致する項目がありません。フィルタをクリアしてみてください。</p>
{%- assign ni_pages = C.total | plus: 49 | divided_by: 50 -%}
<div class="ni-pager" id="ni-pager"><button type="button" id="ni-prev">‹ 前へ</button><span id="ni-pageinfo" aria-current="true">1 / {{ ni_pages }} ページ</span><button type="button" id="ni-next">次へ ›</button></div>
</div>
<noscript><p class="ni-noscript">JavaScript が無効の場合、本ページは全 {{ C.total }} 件を一括表示し、絞り込みやページ分割を行いません。</p></noscript>
{%- assign P = D.synonym_pairs -%}
<h2 id="synonyms" class="ni-syn-title">名称差異のペア別統合：関係と方向 <span class="ni-syn-title-alt" lang="en">Each discrepancy as one pair, with relation and direction</span></h2>
<p class="ni-syn-lead">下の表は {{ C.by_group.conflict }} 件の「名称差異」を <b>{{ C.conflict_pairs }}</b> ペアの「本サイト名 ↔ 外部データベースが主張する有効名」に整理し（同一ペアが複数のデータベースに現れても 1 回のみ計上）、次の 2 点を判定しています。<strong>関係</strong>——種小名が異なるものは「シノニム」<b>{{ C.pairs_relation_synonym }}</b> ペア、同種異属（所属属の変更のみ）は「組み合わせ差異」<b>{{ C.pairs_relation_combination }}</b> ペア。<strong>方向</strong>——有効名が外部データベース側 <b>{{ C.pairs_direction_external }}</b> ペア、本サイト側 <b>{{ C.pairs_direction_site }}</b> ペア、方向未定 <b>{{ C.pairs_direction_disputed }}</b> ペア。「各データベースの判定」列は各外部データベースによる本サイト名への種レベル結論です（上位階級・あいまい一致・未収録は計票しません）。</p>
{%- if P %}
<div class="ni-table-wrap ni-syn-wrap">
<table class="ni-table ni-syn-table">
<thead><tr><th scope="col">本サイト名</th><th scope="col">外部データベースの主張する有効名</th><th scope="col">関係</th><th scope="col">方向（有効名）</th><th scope="col">各データベースの判定</th><th scope="col">補記</th></tr></thead>
<tbody>
{%- for p in P %}
<tr>
<td class="ni-syn-our"><a href="{{ site.base_url }}/ja/species/{{ p.our.slug }}/">{{ p.our.zh }}<i>{{ p.our.latin }}</i></a></td>
<td class="ni-syn-extname"><i>{{ p.external.name }}</i>{%- for l in p.external_links %} <a class="ni-syn-ext" href="{{ l.url }}" rel="noopener external" target="_blank" title="外部データベースの該当レコード">{%- if l.source == 'gbif' -%}GBIF{%- elsif l.source == 'col' -%}CoL{%- else -%}BSF{%- endif -%}</a>{%- endfor %}{%- if p.receiving.in_site and p.receiving.slug and p.receiving.latin != p.our.latin %} <a class="ni-insite" href="{{ site.base_url }}/ja/species/{{ p.receiving.slug }}/">本サイトにも収録</a>{%- endif -%}</td>
<td class="ni-syn-rel">{%- if p.relation == 'combination' -%}<span class="ni-badge is-comb">組み合わせ差異</span>{%- else -%}<span class="ni-badge is-conflict">シノニム</span>{%- endif -%}{%- if p.disputed %} <span class="ni-badge">方向に相違あり</span>{%- endif -%}</td>
<td class="ni-syn-dir">{%- if p.direction == 'external' -%}外部データベース名が有効名{%- elsif p.direction == 'site' -%}本サイト名が有効名{%- else -%}方向未定{%- endif -%}</td>
<td class="ni-syn-votes">{%- if p.votes.synonym contains 'gbif' -%}<span class="ni-vote is-syn">GBIF シノニム</span>{%- elsif p.votes.accepted contains 'gbif' -%}<span class="ni-vote is-acc">GBIF 有効</span>{%- endif -%}{%- if p.votes.synonym contains 'col' -%}<span class="ni-vote is-syn">CoL シノニム</span>{%- elsif p.votes.accepted contains 'col' -%}<span class="ni-vote is-acc">CoL 有効</span>{%- endif -%}{%- if p.votes.synonym contains 'bsf' -%}<span class="ni-vote is-syn">BSF シノニム</span>{%- elsif p.votes.accepted contains 'bsf' -%}<span class="ni-vote is-acc">BSF 有効</span>{%- endif -%}{%- if p.votes.synonym.size == 0 and p.votes.accepted.size == 0 -%}—{%- endif -%}</td>
<td class="ni-syn-rec">{%- if p.recorded -%}<span class="ni-badge is-verified">補記済み</span>{%- elsif p.recordable -%}<span class="ni-badge">補記可能</span>{%- else -%}—{%- endif -%}</td>
</tr>
{%- endfor %}
</tbody>
</table>
</div>
<p class="ni-syn-foot">判定規則：いずれの外部データベースも<strong>種レベル</strong>の結論のみで計票します（属/科までの一致、あいまい一致、未収録は計上しません）。<strong>シノニム</strong>は種小名が異なり確かに別名であるもの、<strong>組み合わせ差異</strong>は同一種で所属属が変わっただけのものを指し、シノニムとはみなさず——この種の例では GBIF が本目録の属を旧属に統合して本サイト名を「有効名」として記述することが多く方向が反転しやすいため、各データベースの票数で有効名を判定します。「真のシノニム ＋ 外部データベース名が有効名 ＋ 少なくとも 2 つの分類データベースが一致して認定」のペアのみ補記可能とします（GBIF がなお有効名と表示している場合は「方向に相違あり」とのみ記し、否決しません）。現在 <b>{{ C.pairs_recorded }}</b> ペアが有効名種ページの「シノニム」節内<strong>「外部権威データベースに基づき補記したシノニム」</strong>小節（front matter の <code>authority_synonym_*</code>、検索でもシノニムとして一致可能）に記録されています。残り（組み合わせ差異や方向未定を含む）は確認用の注記にとどまります。本目録はいかなる名称も削除せず、正式な統合の有無は原典文献と本サイトの分類体系を基準とします。</p>
{%- endif %}

<p class="ni-download"><a href="{{ site.base_url }}/downloads/isoptera-name-issues.csv" download>完全リスト CSV をダウンロード（{{ C.total }} 件）</a> · <a href="{{ site.base_url }}/downloads/isoptera-synonym-pairs.csv" download>名称差異ペア別統合 CSV（{{ C.conflict_pairs }} 行）</a> · プログラムアクセス：<code>{{ site.base_url }}/ja/data/name-issues.json</code></p>
<p class="ni-note-foot">データ出典キャッシュ：GBIF / Catalogue of Life は {{ D.meta.cache_dates.authority | slice: 0, 10 }} 生成、Blattodea Species File は {{ D.meta.cache_dates.bsf | slice: 0, 10 }} 生成。BSF は {{ C.bsf_verified }} / {{ C.species_total }} 件を人手確認済みで、「自動一致」と記された項目は参考情報です。本ページは <code>.github/workflows/build_name_issues.py</code> によりリポジトリのキャッシュから生成され（関係/方向判定と補記状況を含む）、目録の更新に合わせて自動再構築されます。権威データベース側の項目は相手サイトの現在の表示を基準とします。</p>
<script src="{{ site.base_url }}/assets/name-issues.js?v={{ site.time | date: '%s' }}" defer></script>
