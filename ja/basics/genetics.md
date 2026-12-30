---
layout: default
title: シロアリのゲノム・染色体・エピジェネティクス
description: "シロアリのゲノム解読マイルストーンと比較ゲノム全体像、化学感覚・免疫遺伝子ファミリーの進化、核型と雄の減数分裂における性染色体転座鎖、DNAメチル化とRNAiによるカースト制御の実証、ならびにトランスポゾン動態と水平遺伝子伝播の検証を総説する。"
lang: ja
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [シロアリ, ゲノム, 染色体, 転座鎖, エピジェネティクス, DNAメチル化, RNAi, トランスポゾン]
permalink: /ja/basics/genetics/
---

# シロアリ基礎知識：ゲノム・染色体・エピジェネティクス

<p class="muted">← <a href="{{ site.base_url }}/ja/basics/">基礎知識インデックス</a>に戻る。</p>

<ul class="basics-toc">
  <li><a href="#sec-1">1. ゲノム解読のマイルストーンと比較ゲノム全体像</a></li>
  <li><a href="#sec-2">2. 遺伝子ファミリーの拡大・縮小と社会性の進化</a></li>
  <li><a href="#sec-3">3. 染色体核型と性染色体転座鎖</a></li>
  <li><a href="#sec-4">4. エピジェネティクス・非コード制御と RNAi 機能実証</a></li>
  <li><a href="#sec-5">5. ゲノムサイズ進化・トランスポゾン動態と水平遺伝子伝播の検証</a></li>
  <li><a href="#sec-6">参考文献</a></li>
</ul>

## 1. ゲノム解読のマイルストーンと比較ゲノム全体像 {#sec-1}

2014年にシロアリ初の参照ゲノムが発表されて以来、シロアリのゲノム研究は初期のショートリードによるドラフト配列から、ロングリードを用いた染色体レベルのアセンブリや科を超えた大規模比較へと進展してきた。これらのマイルストーン・ゲノムは、単木巣型（one-piece nester）の下等シロアリ、移行群であるミゾガシラシロアリ科（Heterotermitidae）、菌栽培性および土壌食性の高等シロアリを網羅し、姉妹群であるキゴキブリ属（*Cryptocercus*）や単独性ゴキブリであるチャバネゴキブリ（*Blattella germanica*、約 2.0 Gb）、トウヨウゴキブリ（*Blatta orientalis*、約 2.88 Gb）とともに完全な進化比較系列を構成している<sup>[1,2,3,4,5,23,24,25,26]</sup>。

| 種／データセット（和名／学名） | 所属科と進化・社会的位置づけ | 発表文献・学術誌 | アセンブリ水準とゲノムサイズ | 予測タンパク質コード遺伝子数 | 主なゲノム学的知見 |
| --- | --- | --- | --- | --- | --- |
| ネバダオオシロアリ / *Zootermopsis nevadensis* | オオシロアリ科 Archotermopsidae；下等シロアリ、単木巣型、高い可塑性をもつ擬職蟻 | Terrapon et al. (2014) / *Nature Communications*<sup>[1]</sup> | ショートリード・ドラフト；推定 ~562 Mb（アセンブリ ~491 Mb） | ~15,100 | **シロアリ初の参照ゲノム**；雄の繁殖関連遺伝子が拡大し王で高発現；化学受容体ファミリーの分化；高水準の DNA メチル化とカースト特異的選択的スプライシング |
| ナタールキノコシロアリ / *Macrotermes natalensis* | シロアリ科 Termitidae（キノコシロアリ亜科）；高等シロアリ、菌栽培性、終末不妊の真職蟻 | Poulsen et al. (2014) / *PNAS*<sup>[2]</sup> | ショートリード・ドラフト；推定 ~1.3 Gb（アセンブリ ~1.17–1.31 Gb） | ~16,310 | **初の高等シロアリ・ゲノム**；共生菌オオシロアリタケ属（*Termitomyces*）および各カーストの腸内メタゲノムと統合解析され、三者で既知の糖質加水分解酵素ファミリー 111/128 種を網羅 |
| ダイコクシロアリ属の一種 / *Cryptotermes secundus* | レイビシロアリ科 Kalotermitidae；乾材単木巣型、単純コロニー | Harrison et al. (2018) / *Nature Ecology & Evolution*<sup>[3]</sup> | ショートリード（2023年に PacBio HiFi で更新）；~1.0–1.3 Gb | ~13,170–18,036 | 約 2.0 Gb のチャバネゴキブリおよび他 16 種の昆虫との比較により、シロアリ真社会性の起源にはフェロモン合成・受容遺伝子の顕著な適応進化、遺伝子制御系の再編およびトランスポゾン動態が伴ったことを解明 |
| イエシロアリ / *Coptotermes formosanus* | ミゾガシラシロアリ科 Heterotermitidae；地下分巣型、世界的な重要建築害虫 | Itakura et al. (2020) / *Journal of Asia-Pacific Entomology*<sup>[4]</sup> | ドラフト（CopFor1.0）；~876 Mb | ~12,983 | イエシロアリ初のゲノムドラフト。ピルビン酸デヒドロゲナーゼ複合体（PDC）およびエネルギー代謝関連遺伝子の特徴を解析 |
| ヤマトシロアリ / *Reticulitermes speratus* | ミゾガシラシロアリ科 Heterotermitidae；下等から高等シロアリへの移行群、AQS をもつ | Shigenobu et al. (2022) / *PNAS*<sup>[5]</sup> | 高精度ドラフト；アセンブリ ~881 Mb（フローサイトメトリー推定 ~1.0 Gb） | ~15,591 | ゲノム・多カーストのトランスクリプトーム・メチロームの統合解析により、**タンデム遺伝子重複**（リポカリン、セルラーゼ、リゾチーム、GGPP 合成酵素、シロアリ固有遺伝子）がカースト特殊化を駆動することを解明 |
| ヨーロッパヤマトシロアリ / *Reticulitermes lucifugus* | ミゾガシラシロアリ科 Heterotermitidae；地下分巣型、AQS をもつ | Martelossi et al. (2023) / *Insect Molecular Biology*<sup>[23]</sup> | Illumina ショートリード・ドラフト；811 Mb（N50 = 0.04 Mb） | — | ヨーロッパ産 *Reticulitermes* のゲノム資源。*Cryptocercus* や性決定遺伝子 *Doublesex* の種間比較に広く活用 |
| **ゴキブリ目 47 ゲノムデータセット**（シロアリ 45 種＋キゴキブリ＋トウヨウゴキブリ） | シロアリ 11/13 科・シロアリ科 12/18 亜科を網羅 | Liu et al. (2025) / *Nature Communications*<sup>[24]</sup> | ONT ロングリード＋Omni-C/Hi-C（22 種が準染色体レベル）；シロアリ 0.481–1.706 Gb | シロアリ 13,939–26,016（BUSCO 中央値 99.4%） | シロアリのゲノムサイズとトランスポゾン割合が強い正の相関（R<sup>2</sup>=0.909）を示すことを実証；シロアリ科派生系統のゲノム拡大と遺伝子数増加は土壌食性の起源と高度に一致 |
| チュウゴクヤマトシロアリ / *Reticulitermes chinensis* | ミゾガシラシロアリ科 Heterotermitidae；中国の重要な建築・林業害虫 | Yue et al. (2026) / *Scientific Data*<sup>[25]</sup> | PacBio＋Hi-C **染色体レベル**（21 本の擬染色体、94% アンカー）；1.02 Gb（N50 = 47.29 Mb） | 23,733（BUSCO 97.6%） | ヤマトシロアリ属の高連続性・染色体レベル参照ゲノム。反復配列の割合は 48.74% |
| 北米・アジア産キゴキブリ / *Cryptocercus punctulatus* & *C. meridianus* | キゴキブリ科 Cryptocercidae；シロアリの姉妹群（両親育児を行う材食性ゴキブリ） | Jones, Mikhailova et al. (2026) / *Genome Biology and Evolution*<sup>[26]</sup> | ONT＋Hi-C 準染色体レベル；*C. punctulatus* 1.189 Gb、*C. meridianus* 0.820 Gb | 18,688 / 15,909（BUSCO >99.5%） | ゲノム縮小、イオンチャネル型受容体の縮小、遺伝子体部の二峰性 CpG メチル化、選択圧の緩和（高 dN/dS）がいずれも**シロアリ真社会性の起源より前**のキゴキブリ段階で始まっていたことを実証 |

2014年のネバダオオシロアリとナタールキノコシロアリのゲノムは、シロアリの社会複雑性スペクトルの両端をそれぞれ規定した<sup>[1,2,20]</sup>。一方、2025〜2026年に発表された大規模なロングリード染色体レベル・ゲノム（ゴキブリ目 47 ゲノム、キゴキブリ 2 種、およびキゴキブリとシロアリの横断比較研究）は従来の多くの解釈を修正した。かつて真社会性そのものに帰属されていたゲノム形質（ゲノムサイズの縮小、化学受容体の縮小、一部免疫遺伝子の喪失など）の多くは、実際には材食性亜社会性共通祖先（キゴキブリ段階）ですでに生じていたのである。真社会性獲得後の中心的な遺伝的革新は、厳格な一夫一妻制の固定、カースト制御ネットワークの再プログラム、およびタンデム遺伝子重複へとより強く集約されている<sup>[5,22,24,26]</sup>。

## 2. 遺伝子ファミリーの拡大・縮小と社会性の進化 {#sec-2}

### 2.1 化学感覚遺伝子の縮小と定向的特殊化：膜翅目との分岐経路

化学コミュニケーションは社会性昆虫が巨大なコロニーを維持する生命線であるが、シロアリと膜翅目（アリ・ハチ）は化学感覚遺伝子ファミリーの進化において正反対の分岐経路をたどった。

- **ゴキブリ―シロアリにおけるイオンチャネル型受容体（IRs）のパターン**：広食性の単独性ゴキブリであるチャバネゴキブリ（*Blattella germanica*）において、Robertson ら（2018）は節足動物で既知最大級の化学感覚遺伝子レパートリーを発見した。味覚受容体（GRs）は 431 遺伝子に達し、**イオンチャネル型受容体（Ionotropic Receptors, IRs）は少なくとも 897 遺伝子（完全長 604 遺伝子）**にまで拡大している一方、嗅覚受容体（ORs）は比較的少ない（123 遺伝子）<sup>[27]</sup>。これに対し、閉鎖的な材食環境へ進出したキゴキブリとシロアリ（例：ネバダオオシロアリは約 150 個の IRs のみを保持）は全体として IRs および GRs の顕著な**縮小**を経験しており、広食性から専性材食・隠蔽巣生活への生態的転換を反映している<sup>[1,3,26,27]</sup>。

- **社会コミュニケーション遺伝子の定向的特殊化**：受容体総数はチャバネゴキブリより少ないものの、シロアリでは特定の **IR サブファミリー**、**リポカリン（lipocalins）**、**匂い結合タンパク質（OBPs）**、およびフェロモン合成酵素ファミリーに強い正の選択が働き、カースト特異的発現を示す。これらは同巣個体の体表炭化水素（CHCs）、王・女王フェロモン、道標フェロモンの識別に特化している<sup>[1,3,5]</sup>。これは、アリが CHC 認識のために**嗅覚受容体（ORs）**（特に 9-エクソン・サブファミリー）を大幅に拡大させたのと対照的な分子分岐進化の好例である<sup>[3,27]</sup>。

### 2.2 個体免疫遺伝子の縮小と社会的免疫による補償

He ら（2021）は単独性・亜社会性・真社会性のゴキブリとシロアリ計 18 種のゲノムおよびトランスクリプトームを比較し、シロアリ真社会性進化の転換点において**個体免疫遺伝子ファミリーの多様性縮小**が生じたことを明らかにした<sup>[21]</sup>。中核的な免疫シグナル伝達経路（IMD、Toll、JNK、JAK-STAT）は全体として保存されている一方、エフェクター抗菌ペプチドの種類は顕著に減少しており、抗真菌ペプチド ***drosomycin*** の喪失に至ってはキゴキブリとシロアリの共通祖先にまで遡る<sup>[21]</sup>。行動および発現プロファイル解析を総合すると、シロアリは進化の過程で、エネルギー消費の大きい個体自然免疫の冗長性をコロニーレベルの**社会的免疫**によって部分的に代替してきたことがわかる（社会的免疫の行動・効果機構の詳細は共生生物・好白蟻性昆虫・天敵篇を参照）<sup>[21]</sup>。

### 2.3 タンデム遺伝子重複・無尾精子と厳格な一夫一妻制の固定

- **タンデム重複が駆動するカースト機能革新**：Shigenobu ら（2022）によるヤマトシロアリの詳細解析は、染色体上に近接して並ぶ多数の**タンデム重複パラログ遺伝子（tandem gene duplicates）**が高度に分化したカースト・組織特異的発現プロファイルを獲得したことを明らかにした。これらはリポカリン（化学コミュニケーション）、内因性セルラーゼ（消化と栄養交換）、リゾチーム（卵認識と社会的免疫）、ゲラニルゲラニル二リン酸合成酵素（兵蟻の額腺化学防御）、および女王の卵巣付属腺で特異的に発現するシロアリ固有の新規遺伝子を含み、タンデム重複後の亜機能化および新機能化がカースト特殊化の重要な原動力であることを証明している<sup>[5]</sup>。

- **精子鞭毛遺伝子の段階的喪失と厳格な一夫一妻制**：Cui ら（2026）が *Science* に発表した、単独性ゴキブリ・キゴキブリおよび多様なシロアリにわたる大規模比較ゲノム研究は、厳格な一夫一妻制によって精子競争が消失した結果、精子鞭毛の構築および軸糸運動に関わるタンパク質をコードする遺伝子が**段階的に喪失**したことを実証した。最も基部のムカシシロアリ（*Mastotermes darwiniensis*）はなお関連遺伝子の一部を保持し約 100 本の鞭毛をもつ弱運動性の多鞭毛精子を産生するが、他のすべてのシロアリ系統は完全に**無尾・非運動性精子**へと進化し、遺伝学的・生理学的に厳格な一夫一妻制を不可逆的に固定した<sup>[22]</sup>。

### 2.4 長寿・DNA 修復およびトランスポゾン防御遺伝子

長寿の王・女王における抗老化ゲノム機構に関しては、スーパーオキシドジスムターゼ、カタラーゼ、ペルオキシレドキシンなどの抗酸化系の高発現に加え、*Macrotermes bellicosus* などの高等シロアリ研究により、生殖虫が体細胞においても **piRNA 経路関連遺伝子（*****piwi*****、*****ago3*** **など）**と DNA 修復遺伝子を持続的に高発現していることが示されている。これにより、十数年〜二十年以上にわたる寿命の間、トランスポゾン（TEs）の活性化が引き起こすゲノム損傷を強力に抑え込んでいる。対照的に、短命で巣外採餌を行う大型職蟻では加齢に伴い顕著なトランスポゾンの脱抑制と発現急増が生じる<sup>[28,29]</sup>。

## 3. 染色体核型と性染色体転座鎖 {#sec-3}

### 3.1 核型の多様性と XX/XY 性染色体の置換

ゴキブリ目 229 種・355 個体群（うちシロアリ **91 種・146 個体群**）を網羅する『ゴキブリ目核型データベース』（*Blattodea Karyotype Database*、Jankásek ら 2021）によれば、シロアリの二倍体染色体数は **2n = 22** から基部群ムカシシロアリ属（*Mastotermes*）の **2n = 96–98** まで極めて大きな変異を示す<sup>[10]</sup>。全体として**「下等群で多様、高等群で高度に保存」**という明瞭な傾向があり、レイビシロアリ科（Kalotermitidae）などの下等シロアリでは頻繁なロバートソン型融合・分裂や多重転座により属内・種内でも核型が大きく変動する一方、ミゾガシラシロアリ科／鼻白蟻科およびシロアリ科（Termitidae）の核型は極めて保守的で、大半の種が **2n = 42** 前後に安定している（単純な XX/XY または小規模な性連鎖転座複合体が主体）<sup>[9,10]</sup>。

性決定機構については、大半の単独性ゴキブリとキゴキブリ（*Cryptocercus*）が祖先型の **XX/X0** 型を保持するのに対し、シロアリでは一般に **XX/XY** 型およびそこから派生した多重性染色体システムへと進化している<sup>[10,11]</sup>。Fraser ら（2024）の比較ゲノム・トランスクリプトーム解析により、ナタールキノコシロアリ（*Macrotermes natalensis*）の X 染色体は大型かつ高度に分化し典型的な遺伝子量補償を示すものの、チャバネゴキブリの X 染色体とは**非相同**であることが判明し、シロアリ進化史における**性染色体置換（sex chromosome turnover）**の存在が実証された。一方、他のいくつかのシロアリ種では性染色体の分化度が低く、進化的により若い新生性染色体である可能性が示唆されている<sup>[11]</sup>。

### 3.2 雄の減数分裂における多重性染色体転座環・転座鎖と理論的論争

シロアリ細胞遺伝学で最も特徴的な現象は、雄の減数分裂に見られる**永久性連鎖相互転座複合体（sex-linked translocation rings/chains、別名 permanent segmental interchange complexes）**の広範な存在である。1977年に Syren と Luykx が *Incisitermes schwarzi* で初めて報告して以来<sup>[6]</sup>、*Incisitermes*、*Kalotermes*、*Neotermes*、*Reticulitermes* およびオーストラリア・ヨーロッパ・新熱帯の多数の系統で繰り返し確認されており、複数回の独立進化による産物である<sup>[7,9,10]</sup>。

その細胞遺伝学的機構と遺伝的帰結は以下の通りである。

- **多重性染色体の連鎖的拡大**：常染色体が X または Y 染色体と相互転座（reciprocal translocation）を起こすと、本来独立に分離していた常染色体が性連鎖系に組み込まれ、X<sub>1</sub>X<sub>2</sub>Y や X<sub>1</sub>X<sub>2</sub>Y<sub>1</sub>Y<sub>2</sub> などの多重性染色体システムが形成される<sup>[10]</sup>。複数回の転座が蓄積すると、*Incisitermes schwarzi* のような極端な種では、雄の減数分裂第一中期に転座に関与する染色体が二価染色体として対合せず、端々で連結して **12 本、14 本、さらには 16 本以上**もの染色体からなる巨大な環状または鎖状の多価染色体を形成する――すなわちゲノムの半数近い染色体が性決定領域に直接連鎖することになる<sup>[6,8]</sup>。

- **交互分離と「永久転座ヘテロ接合性」**：雄の減数分裂時、転座環・転座鎖は高度に秩序だった**交互分離（alternate segregation）**によって全 X 染色体群と全 Y 染色体群をそれぞれ一括して両極へ引き分け、2 種類の均衡配偶子（X 群のみ、または Y 群のみ）を生じる。Luykx（1981）は性連鎖エステラーゼ遺伝子座を用いてこの転座ヘテロ接合性に連動した遺伝様式を直接実証しており<sup>[8]</sup>、機能的にはマツヨイグサ属（*Oenothera*）植物の永久転座ヘテロ接合体に極めて類似している。

- **理論的論争：真社会性起源の駆動力か、近交の副産物か？** 転座鎖の発見直後から数十年にわたる進化理論論争が展開された。Luykx と Syren（1979）および Lacy（1980）は有名な**「性連鎖血縁非対称仮説」**を提唱した。多数の常染色体が性染色体に連鎖するため、雄は Y 連鎖遺伝子セット全体をすべての息子に、X 連鎖遺伝子セット全体をすべての娘に伝達し、二倍体のシロアリにおいて「同性きょうだい間の血縁度が異性きょうだい間より高くなる」（膜翅目の半倍数性に類似した）遺伝的非対称が生じ、これが真社会性起源を促進したのではないかという仮説である<sup>[7,30]</sup>。しかし、その後の系統解析と理論モデル（Crozier & Luykx 1985; Roisin 2001 など）はこの仮説を強力に反駁した。第一に、大型転座鎖は系統樹上に散在する複数回の独立派生形質であり、すべての基部シロアリの祖先状態ではない。第二に、同性きょうだいへの血縁度が高まれば同時に異性きょうだいへの血縁度が低下するため、雌雄双方が職蟻・兵蟻を担うシロアリのコロニーで利他行動を普遍的に駆動することは難しい<sup>[31]</sup>。現在の主流見解では、性連鎖転座鎖は真社会性起源の初期駆動因ではなく、補充生殖虫を介した頻繁な**きょうだい間近交に対する二次的適応**――雄の子孫において大規模なゲノム領域を世代を超えて永久ヘテロ接合状態に固定することで、強度の近交弱勢を緩和する仕組み――と考えられている<sup>[6,8,31]</sup>。

（注：染色体転座のほか、シロアリは条件付き単為生殖による王位継承システム AQS も複数回独立に進化させている。詳細は社会構造・カースト・生活史篇を参照<sup>[12]</sup>。）

## 4. エピジェネティクス・非コード制御と RNAi 機能実証 {#sec-4}

### 4.1 昆虫界でも稀な高水準 CpG DNA メチル化と選択的スプライシング

昆虫綱における DNA メチル化システムの保持状況は種間で大きく異なる。キイロショウジョウバエ（*Drosophila melanogaster*）は古典的なメチル基転移酵素 *Dnmt1* および *Dnmt3* を喪失しており古典的な遺伝子体部 CpG メチル化をほぼ欠くが、シロアリは *Dnmt1*/*Dnmt3* 酵素系を完全に保持し、昆虫で既知最高水準級の**遺伝子体部内（intragenic）CpG DNA メチル化**を有する<sup>[13,14]</sup>。

- **広範な存在と機能的保存性**：Glastad ら（2013）は *Reticulitermes flavipes* およびイエシロアリ（*Coptotermes formosanus*）の発現遺伝子に強い CpG メチル化シグナルを検出し、それが普遍的に高発現する進化的に保存されたハウスキーピング遺伝子を優先的に標的とすることを示した<sup>[13]</sup>。2026年のキゴキブリのゲノム解析により、この二峰性の遺伝子体部 CpG メチル化パターンはシロアリの姉妹群（キゴキブリ）の段階ですでに確立されていたことが確認された<sup>[26]</sup>。

- **カースト／性特異的な差異メチル化と選択的スプライシングの連動**：ネバダオオシロアリ（*Zootermopsis nevadensis*）の全ゲノムバイサルファイト解析において、Terrapon ら（2014）および Glastad ら（2016）は極めて高い遺伝子体部メチル化水準と、カースト間・雌雄間の顕著な差異メチル化領域（DMR）を実証した<sup>[1,14]</sup>。さらに重要な点として、カースト間で差異メチル化を示す遺伝子は**選択的スプライシング（alternative splicing）**を有意に起こしやすく、発生制御機能、転写因子結合部位、および microRNA 制御特徴に強く富んでおり、DNA メチル化が主にエクソンの選択的スプライシングと協調して各カースト固有の転写産物アイソフォームを精密に作り分けていることを示している<sup>[1,14]</sup>。

### 4.2 ホルモン―栄養制御軸と RNAi による遺伝子機能実証

シロアリにおいて二本鎖 RNA（dsRNA）のマイクロインジェクションや経口投与技術が確立されたことで、研究者は **RNA 干渉（RNAi）**により主要な候補遺伝子を直接ノックダウンし、幼若ホルモン（JH）とその保存された MEKRE93 変態制御経路<sup>[16,17]</sup>、脱皮ホルモン（20E）、栄養感知、および性決定経路がカースト分化に果たす因果的役割を実証してきた。

| 標的遺伝子／経路 | 研究対象種 | 生理的・制御的役割 | RNAi ノックダウン表現型と実証結論 | 参考文献 |
| --- | --- | --- | --- | --- |
| ヘキサメリン貯蔵タンパク質（*Hex-1*, *Hex-2*） | *Reticulitermes flavipes* | JH により誘導される貯蔵タンパク質で、兵蟻分化の負のブレーキとして機能 | *Hex-1*/*Hex-2* の発現抑制により職蟻から兵蟻への分化率が劇的に上昇し、高い職蟻比率を保つ「現状維持」機構を実証 | Zhou et al. (2006) *PNAS*<sup>[15]</sup> |
| JH 受容体遺伝子（*Methoprene-tolerant, Met*） | ネバダオオシロアリ（*Zootermopsis nevadensis*） | 幼若ホルモン核内受容体（MEKRE93 経路の起点） | *Met* のノックダウンは兵蟻特異的な形態形成（大顎の伸長と頭殻の膨大）を著しく阻害し、JH が *Met* を介して兵蟻形態分化を直接駆動することを実証 | Masuoka et al. (2015) *Insect Biochem. Mol. Biol.*<sup>[32]</sup> |
| 脱皮ホルモンシグナル経路 | ネバダオオシロアリ（*Zootermopsis nevadensis*） | 20-ヒドロキシエクジソン（20E）下流制御 | 脱皮ホルモンシグナルの阻害により兵蟻特有の頭殻硬化と色素沈着が遮断され、JH と 20E が協調して兵蟻の形態形成とクチクラ成熟を完了させることを証明 | Masuoka & Maekawa (2016) *FEBS Lett.*<sup>[33]</sup> |
| TGF-β シグナル経路関連遺伝子 | ネバダオオシロアリ（*Zootermopsis nevadensis*） | 栄養と成長・発生シグナルの橋渡し | 前兵蟻脱皮前の頭部で高発現。RNAi ノックダウンは高い致死率をもたらすか JH 誘導性の前兵蟻脱皮を阻害し、ホルモンシグナルをカースト脱皮へ変換する仲介役であることを実証 | Masuoka et al. (2018) *PLOS Genetics*<sup>[34]</sup> |
| 尿酸オキシダーゼ遺伝子（*RsUAOX*） | ヤマトシロアリ（*Reticulitermes speratus*） | 王・女王特異的な尿酸窒素リサイクル触媒酵素 | *RsUAOX* のノックダウンは成熟女王の産卵数と繁殖能力を著しく低下させ、王族による窒素リサイクルの代謝独占が高い繁殖力を支えていることを実証 | Konishi et al. (2023) *Proc. R. Soc. B*<sup>[35]</sup> |
| 性決定遺伝子 *Doublesex*（*RsDsx*） | ヤマトシロアリ（*Reticulitermes speratus*） | 雄特異的に発現する性分化転写因子 | dsRNA ノックダウンと結合部位予測の組み合わせにより、*RsDsx* が制御する雄の精子形成および長寿関連標的遺伝子（*piwi* などの候補遺伝子を含む）を同定 | Fujiwara, Miyazaki & Maekawa (2024) *PLOS ONE*<sup>[36]</sup> |

さらに、**ビテロジェニン（Vitellogenin, Vg）**の進化に関して、Yaguchi ら（2023）はヤマトシロアリの 4 つの *Vg* 遺伝子が *RsVg1–3* と *RsVg4* の 2 系統に分化していることを発見した。*RsVg1–3* は高繁殖力の女王で高発現する一方、*RsVg4* は不妊の職蟻・ニンフ・有翅虫の頭部および腹部脂肪体で特異的に高発現しており、遺伝子重複後に非繁殖カーストの機能へ転用された「新機能化」を示している<sup>[19]</sup>。また Korb ら（2021）は、社会性昆虫に共通して寿命と繁殖力のトレードオフを切り離す下流再編モジュールを **TI-J-LiFe ネットワーク（TOR/IIS–JH–Lifespan and Fecundity）**として体系化した<sup>[18]</sup>。

## 5. ゲノムサイズ進化・トランスポゾン動態と水平遺伝子伝播の検証 {#sec-5}

### 5.1 ゲノム縮小とトランスポゾン（TEs）の爆発的拡大・除去

単独性ゴキブリ（チャバネゴキブリ約 2.0 Gb、トウヨウゴキブリ約 2.88 Gb）、現生シロアリ（**0.48–1.71 Gb**、平均約 0.87 Gb）、および姉妹群キゴキブリ（0.82–1.19 Gb）を並べて比較すると、ゲノムサイズ進化における二つの異なる法則が明瞭に浮かび上がる<sup>[1,2,3,24,26]</sup>。

1. **材食性と社会性への移行に伴う全体的な縮小**：シロアリとキゴキブリのゲノムは、単独性雑食ゴキブリの半分以下にまで縮小しており、食性特化と隠蔽巣生活に伴う遺伝子ファミリーの縮小とゲノムの精簡化を反映している<sup>[22,26]</sup>。

2. **シロアリ内部におけるトランスポゾン駆動の双方向変動**：シロアリ内部でもゲノムサイズには 3 倍以上の変異が存在する（ネバダオオシロアリなどの ~0.48–0.56 Gb から、一部の土壌食性高等シロアリの 1.7 Gb 超まで）<sup>[24]</sup>。Liu ら（2025）によるゴキブリ目 47 ゲノムの回帰分析は、**トランスポゾン（TEs）割合がシロアリのゲノムサイズ変異の 90.9% を説明する（R**<sup>2</sup> **= 0.909, p < 10**<sup>-6</sup>**）**ことを実証し、キノコシロアリ亜科などの基部亜科を除くシロアリ科派生系統では土壌食性の出現に伴いゲノムと遺伝子数の顕著な拡大が起きたことを示した<sup>[24]</sup>。同時に、Post ら（2023）および Qiu ら（2023）の高精度ロングリード研究は、シロアリ系統間でトランスポゾン量と DNA メチル化水準が負の相関を示し系統特異的に変動することを明らかにし、トランスポゾン拡大とエピジェネティック抑制の間の絶え間ない「軍拡競争」を示唆している<sup>[29,37]</sup>。

### 5.2 水平遺伝子伝播（HGT）の実証と正確な切り分け

シロアリが微生物消化に高度に依存することから、シロアリゲノム進化における**水平遺伝子伝播（Horizontal Gene Transfer, HGT）**の役割は長らく議論の的となってきた。現在の分子証拠は、**シロアリ宿主ゲノム**と**腸内共生原生生物・細菌ゲノム**という二つの全く異なる階層を厳密に区別することを求めている。

- **宿主内因性 GHF9 セルラーゼは細菌由来の HGT ではない**：1998年にシロアリ自身がコードする GHF9 エンド-β-1,4-グルカナーゼが発見された当初、腸内細菌からの水平遺伝子伝播による獲得ではないかと推測された。しかし、Lo・Watanabe・Sugimura（2003）による左右相称動物を横断した系統解析はこの推測を明確に反証した。シロアリ、ゴキブリ、甲殻類、さらには軟体動物の GHF9 セルラーゼは単系統群を形成し典型的な真核生物型イントロン／エクソン構造を保持しており、腸内細菌から獲得した HGT 産物ではなく**左右相称動物の共通祖先にすでに存在した古い内因性遺伝子**であることが証明された<sup>[38]</sup>。

- **腸内共生系内部では高頻度の HGT が生じている**：シロアリ宿主ゲノムの高度な保存性とは対照的に、シロアリ後腸の共生微生物群内部では実際に活発な水平遺伝子伝播が生じている。例えば、下等シロアリ後腸の嫌気性鞭毛虫（パラバサリア門など）がもつセルラーゼ遺伝子の一部（GHF5、GHF7 などの関連系統）には、原核生物から真核鞭毛虫への伝播や、異なる腸内細菌系統間での伝播を示す証拠がある。また材食性高等シロアリ（タカサゴシロアリ *Nasutitermes takasagoensis*）の後腸においても、Tokuda ら（2018）はキシラン分解を担うスピロヘータ（*Treponema*）の GH11 キシラナーゼ遺伝子の一部がフィブロバクター門およびフィルミクテス門からの HGT に由来することを実証した<sup>[39]</sup>。したがって、シロアリ消化系における水平遺伝子伝播の主戦場は、宿主シロアリの核ゲノムそのものではなく**後腸微生物群集（鞭毛虫および細菌）**である。

## 参考文献 {#sec-6}

<sup>[1]</sup>Terrapon, N., Li, C., Robertson, H. M., et al. (2014). Molecular traces of alternative social organization in a termite genome. *Nature Communications*, 5, 3636. https://doi.org/10.1038/ncomms4636

<sup>[2]</sup>Poulsen, M., Hu, H., Li, C., Chen, Z., Xu, L., Otani, S., Nygaard, S., Nobre, T., et al. (2014). Complementary symbiont contributions to plant decomposition in a fungus-farming termite. *Proceedings of the National Academy of Sciences*, 111(40), 14500–14505. https://doi.org/10.1073/pnas.1319718111

<sup>[3]</sup>Harrison, M. C., Jongepier, E., Robertson, H. M., et al. (2018). Hemimetabolous genomes reveal molecular basis of termite eusociality. *Nature Ecology & Evolution*, 2(3), 557–566. https://doi.org/10.1038/s41559-017-0459-1

<sup>[4]</sup>Itakura, S., Yoshikawa, Y., Togami, Y., & Umezawa, K. (2020). Draft genome sequence of the termite, *Coptotermes formosanus*: Genetic insights into the pyruvate dehydrogenase complex of the termite. *Journal of Asia-Pacific Entomology*, 23(3), 666–674. https://doi.org/10.1016/j.aspen.2020.05.004

<sup>[5]</sup>Shigenobu, S., Hayashi, Y., Watanabe, D., et al. (2022). Genomic and transcriptomic analyses of the subterranean termite *Reticulitermes speratus*: Gene duplication facilitates social evolution. *Proceedings of the National Academy of Sciences*, 119(3), e2110361119. https://doi.org/10.1073/pnas.2110361119

<sup>[6]</sup>Syren, R. M., & Luykx, P. (1977). Permanent segmental interchange complex in the termite *Incisitermes schwarzi*. *Nature*, 266, 167–168. https://doi.org/10.1038/266167a0

<sup>[7]</sup>Luykx, P., & Syren, R. M. (1979). The cytogenetics of *Incisitermes schwarzi* and other Florida termites. *Sociobiology*, 4(3), 191–209.

<sup>[8]</sup>Luykx, P. (1981). A sex-linked esterase locus and translocation heterozygosity in a termite. *Heredity*, 46, 315–320. https://doi.org/10.1038/hdy.1981.43

<sup>[9]</sup>Bergamaschi, S., Dawes-Gromadzki, T. Z., Scali, V., Marini, M., & Mantovani, B. (2007). Karyology, mitochondrial DNA and the phylogeny of Australian termites. *Chromosome Research*, 15(6), 735–753. https://doi.org/10.1007/s10577-007-1158-6

<sup>[10]</sup>Jankásek, M., Kotyková Varadínová, Z., & Šťáhlavský, F. (2021). Blattodea Karyotype Database. *European Journal of Entomology*, 118, 192–199. https://doi.org/10.14411/eje.2021.020

<sup>[11]</sup>Fraser, R., Moraa, R., Djolai, A., et al. (2024). Evidence for a Novel X Chromosome in Termites. *Genome Biology and Evolution*, 16(12), evae265. https://doi.org/10.1093/gbe/evae265

<sup>[12]</sup>Matsuura, K., Vargo, E. L., Kawatsu, K., Labadie, P. E., Nakano, H., Yashiro, T., & Tsuji, K. (2009). Queen succession through asexual reproduction in termites. *Science*, 323(5922), 1687. https://doi.org/10.1126/science.1169702

<sup>[13]</sup>Glastad, K. M., Hunt, B. G., & Goodisman, M. A. D. (2013). Evidence of a conserved functional role for DNA methylation in termites. *Insect Molecular Biology*, 22(2), 143–154. https://doi.org/10.1111/imb.12010

<sup>[14]</sup>Glastad, K. M., Gokhale, K., Liebig, J., & Goodisman, M. A. D. (2016). The caste- and sex-specific DNA methylome of the termite *Zootermopsis nevadensis*. *Scientific Reports*, 6, 37110. https://doi.org/10.1038/srep37110

<sup>[15]</sup>Zhou, X., Oi, F. M., & Scharf, M. E. (2006). Social exploitation of hexamerin: RNAi reveals a major caste-regulatory factor in termites. *Proceedings of the National Academy of Sciences*, 103(12), 4499–4504. https://doi.org/10.1073/pnas.0508866103

<sup>[16]</sup>Korb, J. (2015). Juvenile hormone: A central regulator of termite caste polyphenism. *Advances in Insect Physiology*, 48, 131–161. https://doi.org/10.1016/bs.aiip.2014.12.004

<sup>[17]</sup>Korb, J., & Bellés, X. (2017). Juvenile hormone and hemimetabolous eusociality: a comparison of cockroaches with termites. *Current Opinion in Insect Science*, 22, 109–116. https://doi.org/10.1016/j.cois.2017.06.002

<sup>[18]</sup>Korb, J., Meusemann, K., Aumer, D., et al. (2021). Comparative transcriptomic analysis of the mechanisms underpinning ageing and fecundity in social insects. *Philosophical Transactions of the Royal Society B: Biological Sciences*, 376(1823), 20190728. https://doi.org/10.1098/rstb.2019.0728

<sup>[19]</sup>Yaguchi, H., Suzuki, S., Kanasaki, N., et al. (2023). Evolution and functionalization of vitellogenin genes in the termite *Reticulitermes speratus*. *Journal of Experimental Zoology Part B: Molecular and Developmental Evolution*, 340(1), 40–51. https://doi.org/10.1002/jez.b.23141

<sup>[20]</sup>Korb, J., Poulsen, M., Hu, H., et al. (2015). A genomic comparison of two termites with different social complexity. *Frontiers in Genetics*, 6, 9. https://doi.org/10.3389/fgene.2015.00009

<sup>[21]</sup>He, S., Sieksmeyer, T., Che, Y., et al. (2021). Evidence for reduced immune gene diversity and activity during the evolution of termites. *Proceedings of the Royal Society B: Biological Sciences*, 288(1951), 20203168. https://doi.org/10.1098/rspb.2020.3168

<sup>[22]</sup>Cui, Y., Liu, F., Yuan, D., Liao, M., Li, Z., Luan, Y.-X., Yu, S., Zhu, K., Gao, Q., Cheng, Y., Fang, G., Wang, Z., Zhu, S., Xu, J., Wang, S., Sánchez Herrera, M., Huang, Q., Su, X., Wang, Z., Xiang, H., Lo, N., Boomsma, J. J., Zhan, S., & Li, S. (2026). Nutritional specialization and social evolution in woodroaches and termites. *Science*, 392(6794), eadt2178. https://doi.org/10.1126/science.adt2178

<sup>[23]</sup>Martelossi, J., Forni, G., Iannello, M., Savojardo, C., Martelli, P. L., Casadio, R., Mantovani, B., & Luchetti, A. (2023). Draft genome assembly of the subterranean termite *Reticulitermes lucifugus*. *Insect Molecular Biology*, 32(2), 118–131. https://doi.org/10.1111/imb.12818

<sup>[24]</sup>Liu, C., et al. (2025). Comparative genomics of 47 Blattodea genomes reveals transposable element dynamics and genome expansion in higher termites. *Nature Communications*, 16(1), 11154. https://doi.org/10.1038/s41467-025-65969-5

<sup>[25]</sup>Yue, et al. (2026). A chromosome-level genome assembly of the subterranean termite *Reticulitermes chinensis*. *Scientific Data*. https://doi.org/10.1038/s41597-026-07026-4

<sup>[26]</sup>Jones, M., Mikhailova, A. A., et al. (2026). Woodroach genomes (*Cryptocercus punctulatus* and *C. meridianus*) reveal genomic streamlining and relaxed selection predating termite eusociality. *Genome Biology and Evolution*, 18(2), evag028. https://doi.org/10.1093/gbe/evag028

<sup>[27]</sup>Robertson, H. M., Baits, R. L., Walden, K. K. O., Wada-Katsumata, A., & Schal, C. (2018). Enormous expansion of the chemosensory gene repertoire in the omnivorous German cockroach *Blattella germanica*. *Journal of Experimental Zoology Part B: Molecular and Developmental Evolution*, 330(5), 265–278. https://doi.org/10.1002/jez.b.22797

<sup>[28]</sup>Elsner, D., Meusemann, K., & Korb, J. (2018). Longevity and transposon defense, the case of termite reproductives. *Proceedings of the National Academy of Sciences*, 115(21), 5504–5509. https://doi.org/10.1073/pnas.1804046115

<sup>[29]</sup>Post, F., Bornberg-Bauer, E., Vasseur-Cognet, M., & Harrison, M. C. (2023). More efficient transposon regulation in fertile, long-lived termite queens compared to sterile workers. *Molecular Ecology*, 32(2), 369–380. https://doi.org/10.1111/mec.16753

<sup>[30]</sup>Lacy, R. C. (1980). The evolution of eusociality in termites: a haplodiploid analogy? *The American Naturalist*, 116(4), 449–451. https://doi.org/10.1086/283638

<sup>[31]</sup>Roisin, Y. (2001). Caste sex ratios, sex linkage, and the evolution of sociality in termites. *Insectes Sociaux*, 48(3), 224–230. https://doi.org/10.1007/pl00001770

<sup>[32]</sup>Masuoka, Y., Yaguchi, H., Suzuki, R., & Maekawa, K. (2015). Knockdown of the juvenile hormone receptor gene inhibits soldier-specific morphogenesis in the damp-wood termite *Zootermopsis nevadensis* (Isoptera: Archotermopsidae). *Insect Biochemistry and Molecular Biology*, 64, 25–31. https://doi.org/10.1016/j.ibmb.2015.07.013

<sup>[33]</sup>Masuoka, Y., & Maekawa, K. (2016). Ecdysone signaling regulates soldier-specific cuticular pigmentation in the termite *Zootermopsis nevadensis*. *FEBS Letters*, 590(12), 1694–1703. https://doi.org/10.1002/1873-3468.12219

<sup>[34]</sup>Masuoka, Y., Yaguchi, H., Toga, K., Shigenobu, S., & Maekawa, K. (2018). TGFβ signaling related genes are involved in hormonal mediation during termite soldier differentiation. *PLOS Genetics*, 14(4), e1007338. https://doi.org/10.1371/journal.pgen.1007338

<sup>[35]</sup>Konishi, T., Tasaki, E., Takata, M., & Matsuura, K. (2023). King- and queen-specific degradation of uric acid contributes to reproduction in termites. *Proceedings of the Royal Society B: Biological Sciences*, 290(1990), 20221942. https://doi.org/10.1098/rspb.2022.1942

<sup>[36]</sup>Fujiwara, K., Miyazaki, S., & Maekawa, K. (2024). Candidate target genes of the male-specific expressed *Doublesex* in the termite *Reticulitermes speratus*. *PLOS ONE*, 19(3), e0299900. https://doi.org/10.1371/journal.pone.0299900

<sup>[37]</sup>Qiu, B., Elsner, D., & Korb, J. (2023). High-quality long-read genome assemblies reveal evolutionary patterns of transposable elements and DNA methylation in termites. *bioRxiv*. https://doi.org/10.1101/2023.10.31.564968

<sup>[38]</sup>Lo, N., Watanabe, H., & Sugimura, M. (2003). Evidence for the presence of a cellulase gene in the last common ancestor of bilaterian animals. *Proceedings of the Royal Society of London B: Biological Sciences*, 270(Suppl. 1), S69–S72. https://doi.org/10.1098/rsbl.2003.0016

<sup>[39]</sup>Tokuda, G., Mikaelyan, A., Fukui, C., Matsuura, Y., Watanabe, H., Fujishima, M., & Brune, A. (2018). Fiber-associated spirochetes are major agents of hemicellulose degradation in the hindgut of wood-feeding higher termites. *Proceedings of the National Academy of Sciences*, 115(51), E11996–E12004. https://doi.org/10.1073/pnas.1810550115
