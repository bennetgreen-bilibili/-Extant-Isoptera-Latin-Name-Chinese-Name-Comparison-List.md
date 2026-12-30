---
layout: default
title: シロアリの巣の建築と防御機構
description: "シロアリの3つの営巣生活型、スティグマジーによる自己組織化建築、多様な巣のスペクトルと多巣ネットワーク、蟻塚の「肺式」換気と微気候恒常性、さらに兵蟻の機械的防御、前頭腺による化学的防御、自爆防御およびコロニーの警報協働を解説する。"
lang: ja
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [シロアリ, 巣, 蟻塚, 換気, 兵蟻, 化学的防御, 機械的防御, 自己組織化]
permalink: /ja/basics/nests-defense/
---

# シロアリ基礎知識：巣の建築と防御機構

<p class="muted">← <a href="{{ site.base_url }}/ja/basics/">基礎知識インデックス</a>に戻る。</p>

> シロアリ（Blattodea: Isoptera）は中央司令塔のない集団協働によって、材内の簡素な坑道から高さ数メートルに達する地上蟻塚まで多様な巣構造を構築し、物理的障壁、警報コミュニケーション、機械的攻撃、化学物質の噴射、さらには自爆的な体壁破裂に及ぶ多層的な防御システムを進化させてきた。巣の物理的密閉性、微気候調節能力、そして兵蟻と職蟻の防御分業は相互に連動し、数千から数百万個体に達する真社会性コロニーを支えている。

<ul class="basics-toc">
  <li><a href="#sec-1">一、3つの営巣生活型</a></li>
  <li><a href="#sec-2">二、自己組織化建築メカニズムと建築材料</a></li>
  <li><a href="#sec-3">三、巣のタイプ全スペクトル、内部トポロジー区画と多巣ネットワーク</a></li>
  <li><a href="#sec-4">四、蟻塚の微気候、換気機構と動的修復</a></li>
  <li><a href="#sec-5">五、兵蟻の形態分化と機械的防御</a></li>
  <li><a href="#sec-6">六、化学的防御、防御腺の進化と自爆防御</a></li>
  <li><a href="#sec-7">七、コロニーの防御協働、警報コミュニケーションと防御投資のトレードオフ</a></li>
  <li><a href="#sec-8">八、参考文献</a></li>
</ul>

## 一、3つの営巣生活型 {#sec-1}

日本の生態学者・安部琢哉（Takuya Abe, 1987）は、巣の位置と採餌場所との空間的関係に基づき、シロアリを**単材型**（one-piece type）、**中間型**（intermediate type）、**分離型**（separate-piece type）の3つの営巣生活型に区分した。この分類枠組みはシロアリの営巣生態における進化勾配を要約しており、コロニー規模、労働カーストの分化、ならびに社会寄生リスクと高度に対応している<sup>[13,14]</sup>。

| 生活型 | 英語名 | 巣と食物の関係 | 巣外採餌 | コロニー規模と寿命 | 労働カーストの特徴 | 代表的な科・属 |
| --- | --- | --- | --- | --- | --- | --- |
| 単材型 | One-piece | 巣と食物が一体であり、生涯を通じて同一の木材内部に棲息・摂食する | なし | 小規模（数百〜数千頭）；木材の枯渇とともに終結 | 真の永続的職蟻を欠き、高い発生可塑性をもつ擬職蟻（pseudergates）が労働を担う | レイビシロアリ科（Kalotermitidae）の大部分、ムカシシロアリ科（Archotermopsidae）、オオシロアリ科（Hodotermopsidae）、Stolotermitidae |
| 中間型 | Intermediate | 1つの木材内に営巣するが、坑道や蟻道を通じて近隣の別の木材へ採餌範囲を拡張できる | 局所的な短距離採餌 | 中規模；複数の木材をまたいで存続可能 | 多くは早期分化または半固定の職蟻発生系統をもち、一部の分類群は発生可塑性を保持 | ヤマトシロアリ科の一部（ヤマトシロアリ属 *Reticulitermes* の一部種など）、Psammotermitidae（タカサゴシロアリモドキ属 *Prorhinotermes* など；両科は従来ミゾガシラシロアリ科に含められた） |
| 分離型 | Separate-piece | 固定された高度に構造化された中心巣（地下巣、地上蟻塚、樹上巣）を築き、食物源と空間的に完全に分離する | 長距離の系統的採餌 | 巨大（数万〜数百万頭）；コロニー寿命は十数年〜数十年に達する | 永続的かつ不妊の真の職蟻カースト（true workers）をもち、有翅繁殖虫系統とは発生初期に分岐する | ムカシシロアリ科の基底群たるオーストラリアムカシシロアリ科（Mastotermitidae）、シュウカクシロアリ科（Hodotermitidae）、ヤマトシロアリ科の大部分（イエシロアリ属 *Coptotermes* など）および狭義ミゾガシラシロアリ科の一部、シロアリ科（Termitidae）のほぼすべて |

進化的観点から見ると、単材型は祖先的な材食性ゴキブリ（キゴキブリ属 *Cryptocercus* など）に最も近い原始的生態地位を代表する。分類群が中間型から分離型へと進化するにつれ、中心巣と採餌域の分離が、密閉された土被覆の蟻道、大型の固定巣体、そして不可逆的な職蟻カーストの出現を促した<sup>[14]</sup>。もっとも、Abe（1987）の3生活型は連続的な進化勾配を描いたものであり、いくつかの境界例外が存在する。系統樹上もっとも基底に位置するムカシシロアリ属（*Mastotermes*）はすでに分離型の巣外採餌を行い、Psammotermitidae の *Prorhinotermes* は単材型から中間型への移行段階にある。また、レイビシロアリ科は単材型が主体であるものの、乾材・湿材・枯死樹幹など多様な微生息地にまたがり、*Neotermes* 属や *Glyptotermes* 属の大半は枯死材・湿材・生木の枯死部に棲息して一部種のみが生立木組織に侵入でき、きわめて少数の系統（*Paraneotermes* 属など）は砂漠土壌に坑道を掘って埋没材や樹根を探索することさえある。さらに、分離型の巣外採餌への進化は社会寄生者の侵入確率を大きく高めた。比較研究によれば、既知の好シロアリ性ハネカクシの約 99.6% が巣外採餌を行う分離型・中間型シロアリに随伴し、密閉された単材型シロアリに見られるものはわずか 0.4% にすぎない<sup>[13]</sup>。

## 二、自己組織化建築メカニズムと建築材料 {#sec-2}

### 1. スティグマジー（Stigmergy）と多モダリティ環境フィードバック

シロアリの巣のマクロな規模は職蟻1頭の体長の数百倍に達することも珍しくないが、コロニー内に全体設計図を把握する「司令官」は存在しない。フランスの動物学者 Grassé（1959）は、アフリカ産キノコシロアリ属（*Macrotermes*）や *Cubitermes* の巣修復過程を観察し、**スティグマジー（stigmergy）**仮説を初めて提唱した。すなわち職蟻は直接的な情報伝達によって全体建築を調整するのではなく、先行個体が局所的な物理環境に加えた改変（積み上げられた土粒や形成されたアーチ柱など）に応答し、「個体行動—環境変化—後続個体の応答」という閉ループの中で複雑な三次元建築が自己組織化的に創発する<sup>[6]</sup>。

近年の実験と物理モデリングにより、シロアリの自己組織化建築は複数の物理・化学的手がかりの連動によって駆動されることが明らかになっている。

- **表面曲率と幾何学的テンプレート**：Calovi ら（2019）は *Macrotermes* の営巣初期を定量追跡・三次元実験で解析し、職蟻の土粒運搬・堆積活動が傾斜や絶対高度ではなく局所的な表面曲率（surface curvature）と安定的に相関することを見いだした。こうした地形的幾何学手がかりは揮発性フェロモンよりも持続的な「物理的記憶」を提供し、柱状構造や交差壁面の自発的発生を駆動するのに十分である<sup>[3]</sup>。さらに Facchini ら（2020）は局所平均曲率に基づくフェーズフィールド成長モデルと、樹上性テングシロアリ巣のマイクロ CT 計測を組み合わせ、カートン巣内部の特徴的スケールと鞍点面トポロジーをもつ規則的な層状空室構造の再現に成功した<sup>[5]</sup>。

- **局所湿度・蒸発フラックスと気流勾配**：職蟻は空気湿度と蒸発速度に対してきわめて敏感である。巣壁の破損口や突起部では風速と表面積効果により局所的な水分蒸発フラックスが高まり、職蟻が高蒸発域へ湿った土粒を運び続けて開口部を封鎖し湿度勾配を解消する。また微気流と CO₂ 濃度勾配は通気ダクトの走行を導き、管径を動的に調整する<sup>[11,22]</sup>。

- **化学的テンプレートと王室の位置決定**：女王の腹部から放出される揮発性フェロモンは周囲に安定した化学濃度勾配を形成し、天然の「建築テンプレート」として機能する。これにより職蟻は一定半径の外側に厚壁の王室を築き、肥大した女王の腹部に接触することなく、女王の体格成長に合わせて王室を同調拡張させる<sup>[14]</sup>。

### 2. 建築材料の理化学的特性と生物学的機能

シロアリは周囲の土壌をそのまま積み上げるのではなく、粒子選別と生物学的接着剤の加工を通じて、巣材に優れた力学強度、温湿度緩衝性、抗菌性を付与している<sup>[11,14]</sup>。

- **土壌粒子の選別と粘土濃縮**：多くの蟻塚建築種（*Macrotermes* 属や *Odontotermes* 属など）は、通常地下深層から粘土（clay）とシルト（silt）に富む細粒底土を採取し粗砂を避けるため、蟻塚の粘土含有率は周辺表土を大きく上回る<sup>[11,14]</sup>。高い粘土比率に唾液中のムチンや多糖類接着剤が加わることで、乾燥後の土粒は緻密な微多孔構造を形成し、高い圧縮強度と良好な毛細管吸湿・保水能を両立させる。

- **糞モルタル（Faecal mortar）**：非キノコ栽培性シロアリの大多数（ヤマトシロアリ科、テングシロアリ亜科、*Cubitermes* 属など）は、消化管から排出される半流動状の糞を主要な膠結材・内壁塗布材として用いる。糞モルタルは未完全消化のリグニン残渣や鉱物を含み、乾燥すると疎水性または半透水性の被膜へと硬化して地下坑道壁の崩落を防ぐとともに、内因性抗菌成分や共生放線菌の代謝物によって土壌病原菌の定着抑制にも寄与する<sup>[4,14]</sup>。

- **カートン（Carton）**：樹上巣および一部地下巣の中核材料であり、咀嚼した植物繊維、リグニンに富む排泄物、唾液、少量の鉱物土粒子を混合・膠結させて作られる<sup>[14]</sup>。カートンは低密度かつ低熱伝導率で、軽量性・断熱性・防水性を兼ね備える。外層は緻密で硬く豪雨の侵食に耐え、内層は軽量なハニカム構造をなして樹枝への荷重を軽減する<sup>[14]</sup>。

## 三、巣のタイプ全スペクトル、内部トポロジー区画と多巣ネットワーク {#sec-3}

### 1. シロアリの巣の4大基本タイプと細分亜型

シロアリの巣の立地、形態、建築材料は科・属、食性、生息環境に応じてきわめて多様である（Noirot & Darlington, 2000; Korb, 2011）<sup>[11,14]</sup>。

| 巣の大分類 | 細分亜型 | 構造・材料の特徴 | 代表的分類群 |
| --- | --- | --- | --- |
| **材内坑道**（Wood galleries） | 乾材／湿材／生立木坑道 | 木材内部を直接食害して扁平な空室と狭長な坑道を形成し、外部巣殻を作らない。乾材シロアリは六角柱状の糞粒を廃室に堆積するか排糞孔から排出し、唾液と糞で封鎖する<sup>[14]</sup> | ダイコクシロアリ属 *Cryptotermes*、*Incisitermes*（乾材）；*Zootermopsis*（湿材）；*Neotermes* 属および *Glyptotermes* 属（多くは枯材・湿材または樹幹枯死部に棲息、一部種は生立木組織に営巣） |
| **地下巣**（Subterranean nests） | びまん型地下巣 | 単一の大型中心巣をもたず、地下に縦横に張り巡らされた坑道と分散した摂食・育児室から構成される。外出時には完全密閉された土被覆や管状蟻道（shelter tubes）を築く<sup>[14]</sup> | ヤマトシロアリ属 *Reticulitermes*、*Heterotermes* |
|  | 集中型地下巣 | 地下に境界明瞭な球形・卵形または海綿状の主巣（カートン核、菌園室、精巧な土壁室など）を築く。一部分類群は囲巣空隙と衛星副巣をもつ | イエシロアリ属 *Coptotermes*（一部種はカートン主巣を築く）、*Hodotermes*（深層の球形貯草巣）、*Apicotermes*（螺旋スロープ巣） |
| **樹上巣と寄居巣**（Arboreal & inquiline nests） | 樹上カートン巣 | 樹幹の分岐部や枝に付着する球形・楕円体・瘤状のカートン巣。外層は緻密で防水性が高く、内部はハニカム状で、樹皮上のカートン蟻道を通じて地表と樹冠を結ぶ<sup>[14]</sup> | テングシロアリ属 *Nasutitermes*、*Microcerotermes*、*Constrictotermes* |
|  | 生木心材巣 | 生立木主幹の空洞内部に棲息し、樹心腔をカートンで充填して樹根経由で地下と連絡する | イエシロアリ属 *Coptotermes* の熱帯・オーストラリア産一部種 |
|  | 寄居巣と二次占拠巣 | 他の大型シロアリ（*Cornitermes* 属、*Macrotermes* 属など）の蟻塚外壁や廃棄室に同居・棲息する | *Inquilinitermes*、*Termes*、*Microcerotermes* の一部種および Apicotermitinae 類群 |
| **地上蟻塚**（Epigeal mounds） | 開放煙突型蟻塚 | 頂部または側面に外界と直接通じる太い煙突口を備え、熱浮力および強風時の風速勾配（ベンチュリ効果）を利用してガス交換を補助する<sup>[11,14]</sup> | *Macrotermes subhyalinus*、タイワンシロアリ属（*Odontotermes*）の一部種 |
|  | 密閉大聖堂／高塔型蟻塚 | 外壁は完全密閉だが微孔に富み、高さ 2–5 m（極端例では 5–9 m）。内部に広い通気道と中央煙突をもち、昼夜熱対流による「肺式」換気を行う<sup>[10,11,15]</sup> | *Macrotermes bellicosus*、*M. michaelseni*、*M. natalensis*、*Odontotermes obesus* |
|  | 非キノコ栽培性土殻／カートン複合蟻塚 | 外層は堅牢な粘土殻、内部は緻密なカートン空室からなる地上蟻塚。高さは種により異なり、オーストラリアの *Nasutitermes triodiae* は極端例で 5–7 m に達する一方、新熱帯の *Cornitermes cumulans* は通常約 1–2 m | *Nasutitermes triodiae*、*Cornitermes cumulans* |
|  | キノコ型・パゴダ型蟻塚 | 熱帯雨林や湿潤サバンナの土食性シロアリが有機物に富む消化土で築く。高さ数十センチ程度で、豪雨を逸らす単層または多層の傘状ひさしをもつ<sup>[14]</sup> | *Cubitermes*（キノコ型）、*Thoracotermes*、*Procubitermes* |
|  | コンパス（磁気）蟻塚 | 高さ 3–4 m に達する扁平な薄い楔形で、長軸が南北に揃う。乾季の太陽放射による温度調節と雨季の冠水回避を兼ね備える<sup>[9]</sup> | *Amitermes meridionalis*、*A. laurensis* |
|  | 乾燥地収穫蟻塚 | 堅硬で低いドーム形・円錐形の土塚で、内部に乾燥した草種子や枯草を貯蔵する多数の貯蔵室を備える | オーストラリア産 *Tumulitermes*、*Drepanotermes* |

### 2. 巣内の精密な機能区画と代表的微細建築

成熟した分離型シロアリの巣内部は均質な空洞ではない。Noirot による古典的な巣トポロジー区分によれば、大型で複雑な巣体は通常、内側から外側へ向かって3つの機能階層に分かれる<sup>[14]</sup>。

- **内巣（Endoecie）**：巣の中核となる居住・繁殖区画であり、**王室（royal cell）**、**育児室（nursery）**、およびキノコ栽培性シロアリの**菌園室（fungus comb chambers）**を含む。王室はきわめて厚く堅牢な粘土または高密度カートン壁に囲まれ、職蟻と兵蟻のみが通行できる狭い微孔しか開いておらず、孔径は女王の体幅よりはるかに小さいため、自衛能力を欠く王・女王を外部捕食者から物理的に隔離する。育児室は王室に隣接するか熱安定性の最も高い中央層に配置され、薄壁の密な小室群からなる。乾燥地の収穫シロアリ（*Hodotermes* 属、*Drepanotermes* 属など）は、中核区画の外縁に乾燥した**草種子・植物片貯蔵室（granaries）**を設ける<sup>[14]</sup>。

- **囲巣空隙（Paraecie）**：多くの集中型地下巣や一部の地上蟻塚において、内巣外壁と周囲の土壌または外巣との間に保たれる連続した空隙層である。囲巣空隙は断熱および排水・浸水防止を担うだけでなく、土壌捕食者が内巣壁を直接掘削するのを阻む物理的な堀としても機能する<sup>[14]</sup>。

- **外巣（Exoecie）**：主体巣殻の外側に付随する構造群であり、換気煙突、地下の放射状採餌トンネル、地表の土被覆蟻道、さらに群飛直前に職蟻が一時的に開削する**群飛孔（flight slits）**や離陸台が含まれる。

加えて、一部の分類群はきわめて特徴的な特化型微細建築を進化させている。

- ***Apicotermes* 属の地下螺旋巣**：アフリカ産の地下土食性シロアリである *Apicotermes* 属は、地中に深く埋もれながらも卵形または紡錘形の多層等間隔水平室を築き、層間を規則的な**螺旋スロープ（helical ramps）**で上下に貫通させている。外壁には高度に規則的な環状微孔（wall pores）や外突する通気リングが配列し、深層土壌での効率的なガス拡散を実現している<sup>[14]</sup>。

- **熱帯雨林の樹幹防雨微細建築**：多雨な熱帯雨林に棲息する一部のシロアリ（*Procubitermes* 属など）は、多層の傘蓋状樹上巣を築くだけでなく、巣の上方の樹幹表面に下向きに傾斜した**「人字形」の防雨導流リッジ（chevron ridges）**を幾列も築き、樹幹を伝って流れ落ちる雨水を左右に逸らして下方の巣の侵食・浸水を防いでいる<sup>[14]</sup>。

### 3. 多巣システム（Polycalism）と衛星巣ネットワーク

多くの大型分離型シロアリ（*Coptotermes*、*Nasutitermes*、*Macrotermes*、*Microcerotermes* など）は**多巣システム（polycalism）**を進化させており、単一のコロニーが地下坑道や樹皮上の蟻道ネットワークを通じて広い縄張り内に、創設王・女王を収める主巣と複数の衛星副巣（calies）を同時に維持する<sup>[14]</sup>。衛星巣は遠距離の食源を往復する職蟻の運搬コストを大幅に削減し、局所的な微気候変動を緩衝する。さらに主巣が専門捕食者に破壊されたり局所的な感染症が発生したりした場合でも、衛星巣内の成員は連絡坑道を迅速に遮断し、必要に応じて補充生殖虫（neotenics）を分化させてコロニーの血統を存続させることができ、リスク分散と空間拡張能力を大きく高めている。

## 四、蟻塚の微気候、換気機構と動的修復 {#sec-4}

### 1. 蟻塚の「肺式」換気とオーストラリアのコンパス蟻塚

大型キノコ栽培性シロアリコロニーと巨大な菌園の代謝は絶えず酸素を消費し、大量の二酸化炭素と代謝熱を放出する。効率的なガス交換がなければ、密閉された地下巣室は速やかに窒息に陥る。過去20年以上にわたる現地気流計測とトレーサー実験により、蟻塚の中核的な生理機能は単なる恒温空調装置というよりも、外界とガス交換を行う体外の「肺臓」（respiratory organ）に近いことが明らかになった<sup>[22]</sup>。

- **昼夜温度差が駆動する「肺式」対流換気**：Turner（2001）はナミビアにおける *Macrotermes michaelseni* 密閉型蟻塚のトレーサー研究で、地表の風速・風向の瞬間的変動が多孔質の塚壁を透過して巣内に潮汐的な往復空気交換を引き起こし、代謝浮力と協働してガス恒常性を維持することを先駆的に示した<sup>[22]</sup>。さらに Turner & Soar（2008）は、従来のバイオミメティクス建築分野における「単方向熱圧煙突モデル」の誤解を訂正した。2015年、King、Ocko、Mahadevan は『米国科学アカデミー紀要』（*PNAS*）において、インド産 *Odontotermes obesus* 蟻塚内部の直接現場気流計測を報告した<sup>[10]</sup>。昼間は蟻塚外周の薄壁の溝状ダクト（flutes）が熱容量が小さく速やかに昇温するため、外周の暖気が上昇し中央の冷たい主煙突（chimney）で空気が下降する閉じた対流循環が形成され、深層の CO₂ を表層へ運んで拡散させる。夜間は外周が中央主煙突より速く放熱して低温となるため対流方向が反転し、24時間周期で肺呼吸に類似した完全なガス反転を完了する<sup>[10]</sup>。Ocko ら（2017）は直接気流・CO₂ 計測をアフリカの *M. michaelseni* にも拡張し、太陽放射駆動の昼夜熱対流がアフリカの大型蟻塚でも中核的な換気機構であること、さらにサバンナの強い太陽方位変化が内部対流に特徴的な時空間差をもたらすことを実証した<sup>[15]</sup>。一方、開放煙突口をもつ蟻塚（*Macrotermes subhyalinus* など）では、強風時に高い煙突頂部の高風速が**ベンチュリ効果（Venturi effect）**を補助し、負圧吸引によって巣内の廃気を主煙突から外部へ排出する<sup>[11]</sup>。

- **オーストラリアのコンパス蟻塚（磁気蟻塚）**：オーストラリア北部の季節的氾濫原では、*Amitermes meridionalis* および近縁種 *A. laurensis* が高さ 3–4 m に達する扁平な薄楔形の**コンパス蟻塚**（compass mounds、別名 magnetic mounds）を築く。その長軸はきわめて一貫して南北方向を指し、広い扁平面が正東と正西を向く<sup>[9]</sup>。乾季の朝夕には広い東西面が低角度の日射を受けて速やかに昇温し、酷暑の正午には狭い南北の頂稜のみが太陽に向くため過熱を回避できる。Jacklyn（1992）は日射モデリング、回転実験、伝熱解析を通じて、地理的集団ごとの平均方位の微細なずれが地域の長期風速と日陰条件に精密に対応し、乾季の日中を通じて東壁に安定した温度プラトーを維持していることを証明した<sup>[9]</sup>。また雨季に低地草原が冠水した際には、高い地上楔形構造によってコロニー全体が上部の乾燥室へ退避し浸水を免れる。

### 2. 温湿度恒常性、極限環境適応と巣の動的修復

- **高湿維持と乾燥地での深掘採水**：シロアリのクチクラはきわめて薄く、多くの地下性・築塚性分類群では脱水を防ぐために巣内相対湿度を高水準（多くは 95% 以上）に保つ必要がある<sup>[14]</sup>。密閉巣壁と代謝水に加え、極端な砂漠や半乾燥サバンナに棲息する一部分類群（*Psammotermes* 属、*Anacanthotermes* 属、*Macrotermes* 属の一部種など）は卓越した深掘能力を進化させており、職蟻は地下数十メートル（地下水面まで達する記録もある）の垂直採水坑を掘り下げ、深層の湿潤土壌と水分を巣内へ運搬することで水分補給と蒸発冷却による温度調節を同時に果たす<sup>[11,14]</sup>。

- **温帯での季節的垂直移動**：温帯に分布する多くの地下シロアリ（ヤマトシロアリ属 *Reticulitermes* の一部種など）は断熱性の高い大型蟻塚をもたないため、冬季に地表が凍結すると地下坑道に沿って深層の不凍土層へ垂直移動して越冬し、春に地温が上昇すると再び浅層土や地表木材での採餌に戻る。

- **破損の迅速修復と動的再構築バランス**：蟻塚や蟻道の外壁に破損が生じると、気流の流入と光・湿度の急変が即座に兵蟻の出動と警戒陣形を誘発し、同時に多数の職蟻が唾液を混ぜた湿潤土粒を運んで数分から数時間以内に封鎖を完了する。より長期的な時間スケールでは、大型地上蟻塚は静的な建築物ではなく「雨水による侵食—職蟻による継続的修復と再構築」の動的平衡状態にあり、表層形態や内部通気道はコロニー規模の拡大や季節気候の変化に応じて絶えず調整されている<sup>[11,22]</sup>。

## 五、兵蟻の形態分化と機械的防御 {#sec-5}

アリはシロアリにとって最も重要な捕食者である。アリをはじめとする節足動物の頻繁な襲撃に対抗するため、シロアリは防衛専任の不妊カーストである兵蟻（soldier caste）を進化させた。頭部と大顎が武器として高度に特化しているため、大半の兵蟻は自律的摂食能力を失い、生涯にわたり職蟻からの給餌に依存して生きる。

### 1. 兵蟻の多型分化

種の生態地位と防御分業の複雑さに応じて、兵蟻は形態的に3つのタイプに区分される。

- **単型兵蟻（Monomorphic）**：シロアリの大多数（レイビシロアリ科、*Reticulitermes*、*Coptotermes*、多くの土食性シロアリなど）は1種類の規格の兵蟻のみをもつ。

- **二型兵蟻（Dimorphic）**：*Macrotermes*、*Odontotermes*、*Schedorhinotermes*、*Rhinotermes*、およびテングシロアリ亜科の一部分類群に広く見られる。大兵蟻と小兵蟻は体格差だけでなく形態・戦術分業も高度に分化している。たとえば *Macrotermes* では、数が多く機動性に富む小兵蟻が職蟻に随伴して採餌坑道や前線で活躍する一方、重装甲で強大な大顎をもつ大兵蟻は巣の中核や主坑道の要衝を守るほか、多くの種で巣外採餌隊にも加わり食源外縁を巡回する。また *Rhinotermes* では、大兵蟻が頑強な咬合大顎を持つのに対し、小兵蟻は大顎が極度に退化し、分岐したブラシ状の上唇を発達させて前頭腺毒液の塗布に特化している<sup>[21]</sup>。

- **三型兵蟻（Trimorphic）**：少数のアフリカ産キノコ栽培性シロアリ（*Acanthotermes acanthothorax* など）は大・中・小の3つの明確に異なる兵蟻形態を分化させ、巣内中核、主幹道、外縁採餌線の精緻な防衛を担う。

### 2. 機械的防御の形態学・バイオメカニクス全スペクトル

Prestwich（1984）の古典分類および Scholtz、MacLeod、Eggleton（2008）による頭殻・大顎の拡張固有形状解析（extended eigenshape analysis）に基づく再評価によれば、兵蟻の機械的防御は主に咬合・刺切・挟圧型、スナップ大顎型、栓頭閉塞型の3大類型に分けられる<sup>[17,18]</sup>。

| 機械的防御の大分類 | 形態亜型 | バイオメカニクスおよび形態的特徴 | 代表的分類群 |
| --- | --- | --- | --- |
| **咬合・刺切・挟圧型**（Biting & crushing） | 重厚挟圧／鋸歯咬合 | 頭殻が高度にキチン化し、強大な大顎に多数の鋭歯を備え、強力な内転筋で外敵の付属肢を切断し体表を破砕する<sup>[17]</sup> | *Mastotermes*、*Zootermopsis*、レイビシロアリ科、*Microcerotermes* |
|  | 鎌状刺切／鉤状 | 大顎が鎌のように細長く平滑、あるいは内湾した鉤歯をもち、外敵の腹柄や頸部の穿刺・切断に優れる（*Coptotermes* など一部は前頭腺の粘液噴射を併用） | *Macrotermes*、*Syntermes*、*Coptotermes*、*Drepanotermes* |
| **スナップ大顎型**（Snapping mandibles） | 対称スナップ型（Symmetric） | 細長く対称な左右大顎を互いに押し当てて撓ませ弾性エネルギーを蓄え、滑脱解放の瞬間に高速弾撃する。*Termes panamaensis* のピーク線速度は約 67 m/s（約 241 km/h）に達する<sup>[19]</sup> | *Termes*、*Cavitermes*、*Inquilinitermes* |
|  | 非対称スナップ型（Asymmetric） | 左右の大顎が高度にねじれた非対称構造をなし、左大顎を右大顎に当てて蓄勢し左前方へ猛烈に弾射する。ニトベシロアリ（*Pericapritermes nitobei*）は 8.68 μs 以内にピーク線速度 89.7–132.4 m/s、衝撃力 105.8–156.2 mN に達し、1回の弾撃で広食性アリの 90–100% を即死させ、動物界既知最速級のスナップ運動に位置づけられる（アギトアリ *Odontomachus* の 35–64 m/s やドラキュラアリ *Mystrium camillae* の約 90 m/s を上回る）<sup>[12]</sup> | Mirocapritermitinae（*Pericapritermes*）、Neocapritermitinae（*Neocapritermes*、*Planicapritermes*；後者は狭隙潜伏に適した扁平頭殻をもつ）、Termitinae（*Capritermes*） |
| **栓頭閉塞型**（Phragmosis） | 典型的「栓頭兵」（Plug-headed） | 頭殻は短太な円筒状で、額部が急峻に截断されて平坦または微凹となり、クチクラが極度に厚硬・粗面化する。大顎は短縮して額突起の下に隠れ、額面で材壁孔を隙間なく塞ぐ「生きた木栓」として機能する<sup>[17,18]</sup> | ダイコクシロアリ属 *Cryptotermes*、*Calcaritermes*、*Glyptotermes* の一部種 |

## 六、化学的防御、防御腺の進化と自爆防御 {#sec-6}

### 1. 防御腺の解剖学的進化と主要化合物

純粋な機械的武器に加え、シロアリは多様な外分泌防御腺を進化させた。その中核は新等翅類（Neoisoptera；Hellemans ら（2024）のゲノム系統改訂に基づき、ヤマトシロアリ科 Heterotermitidae、狭義ミゾガシラシロアリ科 Rhinotermitidae *s.s.*、Psammotermitidae、Termitogetonidae、Stylotermitidae、Serritermitidae、シロアリ科 Termitidae の7科から構成される<sup>[8]</sup>）の頭部に特有の**前頭腺（frontal gland）**であり、頭頂中央の囟門（fontanelle）を通じて防御物質を分泌する。進化勾配の上で、前頭腺は頭腔内の小さな嚢状構造（*Reticulitermes* 属など）から、後方へ極度に膨大して胸腹腔の大半を占める巨大貯液嚢（*Coptotermes*、*Prorhinotermes*、*Globitermes* など）、さらには円錐形の鼻突起と連動する高圧噴射器官（テングシロアリ亜科）へと著しい適応放散を遂げた<sup>[21]</sup>。また、前頭腺を欠く基底群 Mastotermitidae や前頭腺が退化した一部キノコシロアリ亜科（*Macrotermes* の一部種など）は、高度に発達した**唾液腺（下唇腺、labial glands）**を用いて腐食性のキノン類や粘着性タンパク質液を分泌する<sup>[21]</sup>。

Šobotník、Jirošová、Hanus（2010）は126編の原著研究を総括し、シロアリの化学戦における3大主要化合物群を体系化した<sup>[17,21]</sup>。

- **テルペン類（Terpenes）**：揮発性モノテルペン（α-ピネンやリモネンなど；溶媒・刺激剤・警報フェロモンの機能を兼ねる）、セスキテルペン、高粘度ジテルペン樹脂を含み、テングシロアリ亜科（Nasutitermitinae）でとりわけ豊富である。

- **キノン類（Quinones）**：強い細胞毒性とタンパク質架橋作用をもち、外敵の体表を腐食させ接触後に速やかに黒化・硬化する。Mastotermitidae、キノコシロアリ亜科の一部（唾液腺由来）、およびシロアリ科一部の前頭腺分泌物に見られる。

- **脂肪族毒物とムコ多糖類**：Psammotermitidae の *Prorhinotermes* 属や狭義ミゾガシラシロアリ科の *Schedorhinotermes* 属の前頭腺は強い接触毒性をもつニトロアルケン（nitroalkenes）やビニルケトン（vinyl ketones）を産生する。一方、ヤマトシロアリ科イエシロアリ属（*Coptotermes*）の兵蟻は、巨大な前頭腺から広い囟門を通じて白色ラテックス状のムコ多糖／脂質エマルションを噴射し、空気に触れて速やかに凝固させることでアリの口器や脚を拘束する<sup>[21]</sup>。

### 2. 機械—化学協働とテング兵蟻（Nasute soldiers）

狭義ミゾガシラシロアリ科の多く（*Rhinotermes* 属、*Schedorhinotermes* 属など）では、兵蟻が殺傷力のある大顎を維持しつつ、ブラシ状に伸長した上唇で前頭腺毒液を敵の傷口や体表に塗布し、機械的・化学的二重攻撃を実現している<sup>[21]</sup>。新熱帯区の Syntermitinae 亜科では、*Cornitermes* 属や *Armitermes* 属の兵蟻が独立・収斂的に突出した管状の額突起（鼻突起）を進化させながら、発達した咬合大顎も保持しており（「有顎テング兵」、mandibulate nasutes）、近接咬合と前頭腺分泌物の塗布による複合防御を行う。

遠距離噴射による化学的防御の極致は、テングシロアリ亜科（Nasutitermitinae）の真のテング兵蟻（nasutes）に見られる。テング兵蟻では大顎が極度に退化して咬合機能をほぼ失う一方、額部が前方へ細長い円錐状の鼻（rostrum / nasus）として伸長し、巨大な前頭腺が頭殻容積の大部分を占めて脳を圧迫変形させるほど発達し、腺管が鼻先端の開口へ直結する<sup>[18,21]</sup>。脅威に遭遇すると、テング兵蟻は体長の数倍離れた距離からモノテルペン溶媒とジテルペン樹脂からなる細い粘着糸を正確に噴射し、アリの触角や脚を瞬時に膠着させて行動不能に陥れるとともに、揮発したモノテルペンが警報フェロモンとして周囲の兵蟻を招集し協働包囲を促す<sup>[17,21]</sup>。Scholtz ら（2008）の形態計測研究は、粘液噴射型テング兵蟻と非対称スナップ兵蟻が、全シロアリ兵蟻の中で頭部形態の特化度が最も高く、他タイプとの重複が最も少ない二大群であることを実証した<sup>[18]</sup>。

### 3. 自爆防御と無兵蟻分類群

高度な真社会性シロアリコロニーでは、不妊の兵蟻と職蟻は直接的な繁殖利益をもたないため、極限の防御局面において個体死を代償とする**自爆防御**（suicidal autothysis / dehiscence）が複数回独立に進化した<sup>[21]</sup>。

- ***Globitermes sulphureus* 兵蟻の前頭腺自爆**：東南アジアに広く分布する *Globitermes sulphureus* の兵蟻はアリに包囲されると、腹部筋群の激しい収縮によって胸部腹面（前脚基節の前方）の脆弱なクチクラ領域を破裂させ、鮮やかな黄色の高粘度液体を瞬時に噴出させて空気に触れて凝固させ、外敵をその場に粘着・殺傷する。Bordereau ら（1997）の解剖学的・組織学的研究は、この粘液が唾液腺由来であるとする初期の誤認を訂正し、胸腹腔の大半を占める巨大腺体が実際には正常な外部開口を失った高度特化型前頭腺であり、前頭腺の自裂（frontal gland dehiscence）によってのみ分泌物を放出できることを証明した<sup>[2]</sup>。

- ***Neocapritermes taracua* 老齢職蟻の「青いバックパック」**：Šobotník ら（2012）は『サイエンス』（*Science*）誌において、南米熱帯雨林産の *Neocapritermes taracua* の職蟻が加齢に伴う大顎の摩耗と採餌効率低下につれて、胸腹境界の背側にある一対の外生嚢に銅を含む青いタンパク質結晶（ラッカーゼ様タンパク質 BP76、通称「青いバックパック」）を蓄積することを報告した<sup>[20]</sup>。襲撃を受けると、この老齢の「青斑職蟻」は体壁を破裂させ、嚢内のラッカーゼ BP76 と体内唾液腺分泌物中の無害なヒドロキノン（hydroquinone）前駆体を瞬時に混合・酵素酸化させ、強い毒性と腐食・粘着性をもつベンゾキノン類（benzoquinones）液滴を生成する。これは残存採餌価値に応じて高リスクの防衛任務を老齢職蟻へ割り当てる防御分業の典型例である<sup>[20]</sup>。

- **無兵蟻性 Apicotermitinae 職蟻の体壁裂解**：Apicotermitinae の複数系統（新熱帯区の *Ruptitermes* 属やアフリカ産土食性類群など）は二次的に兵蟻カーストを完全に喪失しており、職蟻が腹部または胸腹境界を自裂させて粘稠な腸内容物や体腔分泌物を放出し外敵に対抗する<sup>[16]</sup>。Poiani & Costa-Leonardo（2016）が *Ruptitermes* 属3種（*R. reconditus*、*R. xanthochiton*、*R. pitan*）で行った超微細構造およびタンパク質電気泳動解析により、後胸と腹部の間にある一対の背側裂解構造は典型的な昆虫外分泌腺ではなく、脂肪体細胞から特化発生した**裂解器官（dehiscent organs）**であり、破裂時にタンパク質に富む粘着性分泌物を放出して捕食者を制圧することが明らかになった<sup>[16]</sup>。

## 七、コロニーの防御協働、警報コミュニケーションと防御投資のトレードオフ {#sec-7}

### 1. 基質振動警報と化学警報フェロモン

外敵の侵入に際し、シロアリは機械的振動と化学信号の協働により、暗黒で密閉された巣内ネットワーク全体で迅速な集団動員を実現する。

- **基質振動警報**：多くのシロアリ（*Zootermopsis*、*Macrotermes*、*Cryptotermes* など）は撹乱を受けると、**頭部で坑道壁を叩打する行動**（head-banging / drumming）や**高周波の体震顫**（tremulation）を行い、木材や土壌基質へ低周波のパルス振動信号を発信する。この振動は固体基質中を低減衰で遠距離伝播し、深層巣室へ迅速に警報を伝えて近隣の職蟻に退避を促すとともに、兵蟻を振動源へ定位集結させる。

- **化学警報フェロモンとカースト別の分化応答**：新等翅類兵蟻の前頭腺から放出される揮発性モノテルペンと、職蟻・兵蟻の胸板腺（sternal gland）が分泌する道しるべフェロモン（trail pheromones）は二重チャネルの化学警報系を形成する<sup>[21]</sup>。襲撃地点では高濃度の前頭腺揮発物と道しるべフェロモンが相乗的に作用し、カースト間で正反対の行動応答を引き起こす。すなわち**兵蟻**は正の走化性と攻撃興奮を示してフェロモン勾配に沿って突進・増援する一方、**職蟻**は負の走化性または防御的退避を示し、卵や幼虫を安全域へ運ぶと同時に一部が土粒を運んで坑道封鎖に移行する<sup>[21]</sup>。

### 2. 建築幾何防御、職蟻の協働戦術と巣外採餌防衛線

- **坑道の幾何学的防御と築壁隔離**：地下巣やカートン巣の入口および主幹道は、しばしば狭い単線通路、多段の迷路状分岐、行き止まりの偽坑道として設計されており、捕食性アリの数的優位を大きく削ぎ、少数の守衛兵蟻による局所戦力を倍増させる<sup>[14]</sup>。防衛線が局所的に突破されたり巣室で重篤な感染が発生したりした場合、職蟻は直ちに**築壁隔離・封鎖（walling-off / entombment）**を開始し、数分以内に土と糞で破損坑道を封じ切る。必要時には外周で交戦中の味方兵蟻や感染区画ごと隔離壁の外側に封じ込めてコロニー中核を守り抜く<sup>[14]</sup>。また一部土食性シロアリ（*Cubitermes* 属や無兵蟻性 Apicotermitinae の一部）の職蟻は、襲撃時に腹部を曲げて粘稠または忌避性の糞を侵入者の口器や触角に塗布する（**排糞防御**）。

- **隠蔽回避と露天採餌隊列**：地下性・材棲性シロアリの大多数は夜行性であり完全密閉の土被覆蟻道に守られて行動し、撹乱時には兵蟻が欠口を支える間に職蟻が退避・封鎖する。一方、少数の露天採餌群（東南アジアの *Hospitalitermes* 属・*Longipeditermes* 属や、アフリカの *Hodotermes* 属・*Macrotermes* 属の一部種など）が土被覆なしで集団長距離行軍を行う際には、無防備な職蟻が隊列中央を密集して進み、兵蟻が隊列の両側面に外側を向いて整列警戒することで移動式の「生きた防護柵」を形成する<sup>[14,17]</sup>。

- **同種異巣間の境界防御**：分離型シロアリは採餌縄張りの境界で同種異コロニーとの競争に頻繁に直面する。シロアリは主に**体表炭化水素（cuticular hydrocarbons, CHCs）**プロファイルによって同巣個体を識別しており、坑道内で CHCs パターンが一致しない異巣個体に遭遇すると、双方の兵蟻・職蟻が激しく交戦し、速やかに壁を築いて通路を遮断することで縄張り境界と資源独占を維持する。

### 3. 兵蟻比率の範囲とマクロ進化的トレードオフ

兵蟻は完全に不妊かつ大半が自力摂食できないため、兵蟻比率が高すぎるとコロニーの栄養資源を大きく圧迫し、逆に低すぎると外敵への防衛力が不足する。そのため兵蟻比率には大きな種間差が見られ（大半の種で 1%–30% の範囲にあり、*Hospitalitermes* 属やレイビシロアリ科の一部種ではさらに高く、Apicotermitinae の一部属では 0% に低下する）<sup>[7]</sup>、コロニー単位でも捕食圧・栄養状態・コロニー規模に応じて動的な可塑的調節がなされる。

マクロ進化の視点から見ると、シロアリの**物理的営巣防御、機械的武器、化学的武器**の間には顕著な機能的トレードオフが存在する。

- **単材型材棲系統**：木材そのものの堅固な物理的障壁に依拠するため、低個体数投資の**栓頭兵**や強力な咬合兵を進化させる傾向があり、複雑な化学噴射にはほとんど依存しない。

- **分離型巣外採餌系統**：地表や樹冠での捕食圧に頻繁に晒されるため、個体当たりコストが比較的低く遠距離集団戦に適した**粘液噴射型テング兵蟻**（テングシロアリ亜科）、あるいは機械・化学攻撃を兼ね備えた**二型／三型兵蟻**を大規模に進化させた。

- **地下土食性系統**：土壌障壁と狭隘な坑道に支えられ、一撃必殺の**非対称スナップ兵蟻**へ高度特化するか、あるいは Apicotermitinae の一部のように兵蟻カースト自体を放棄し、職蟻が担う**自爆的体壁裂解**・排糞防御・築壁隔離といった低維持コスト戦略へと転換している<sup>[12,16,18,21]</sup>。

## 八、参考文献 {#sec-8}

<sup>[1]</sup>Abe, T. (1987). Evolution of life types in termites. In: Kawano, S., Connell, J. H., & Hidaka, T. (Eds.), *Evolution and Coadaptation in Biotic Communities* (pp. 125–148). Tokyo: University of Tokyo Press.

<sup>[2]</sup>Bordereau, C., Robert, A., Van Tuyen, V., & Peppuy, A. (1997). Suicidal defensive behaviour by frontal gland dehiscence in *Globitermes sulphureus* Haviland soldiers (Isoptera). *Insectes Sociaux*, 44(3), 289–297. https://doi.org/10.1007/s000400050049

<sup>[3]</sup>Calovi, D. S., Bardunias, P., Carey, N., Turner, J. S., Nagpal, R., & Werfel, J. (2019). Surface curvature guides early construction activity in mound-building termites. *Philosophical Transactions of the Royal Society B: Biological Sciences*, 374(1774), 20180374. https://doi.org/10.1098/rstb.2018.0374

<sup>[4]</sup>Chouvenc, T., Efstathion, C. A., Elliott, M. L., & Su, N.-Y. (2013). Extended disease resistance emerging from the faecal nest of a subterranean termite. *Proceedings of the Royal Society B: Biological Sciences*, 280(1770), 20131885. https://doi.org/10.1098/rspb.2013.1885

<sup>[5]</sup>Facchini, G., Lazarescu, A., Perna, A., & Douady, S. (2020). A growth model driven by curvature reproduces geometric features of arboreal termite nests. *Journal of The Royal Society Interface*, 17(168), 20200093. https://doi.org/10.1098/rsif.2020.0093

<sup>[6]</sup>Grassé, P.-P. (1959). La reconstruction du nid et les coordinations interindividuelles chez *Bellicositermes natalensis* et *Cubitermes* sp. La théorie de la stigmergie: Essai d'interprétation du comportement des termites constructeurs. *Insectes Sociaux*, 6(1), 41–80. https://doi.org/10.1007/bf02223791

<sup>[7]</sup>Haverty, M. I. (1977). The proportion of soldiers in termite colonies: a list and a bibliography (Isoptera). *Sociobiology*, 2(3), 199–216.

<sup>[8]</sup>Hellemans, S., Rocha, M. M., Wang, M., et al. (2024). Genomic data provide insights into the classification of extant termites. *Nature Communications*, 15, 6724. https://doi.org/10.1038/s41467-024-51028-y

<sup>[9]</sup>Jacklyn, P. M. (1992). "Magnetic" termite mound surfaces are oriented to suit wind and shade conditions. *Oecologia*, 91(3), 385–395. https://doi.org/10.1007/bf00317628

<sup>[10]</sup>King, H., Ocko, S., & Mahadevan, L. (2015). Termite mounds harness diurnal temperature oscillations for ventilation. *Proceedings of the National Academy of Sciences*, 112(37), 11589–11593. https://doi.org/10.1073/pnas.1423242112

<sup>[11]</sup>Korb, J. (2011). Termite mound architecture, from function to construction. In: Bignell, D. E., Roisin, Y., & Lo, N. (Eds.), *Biology of Termites: A Modern Synthesis* (pp. 349–373). Dordrecht: Springer. https://doi.org/10.1007/978-90-481-3977-4_13

<sup>[12]</sup>Kuan, K.-C., Chiu, C.-I., Shih, M.-C., Chi, K.-J., & Li, H.-F. (2020). Termite's twisted mandible presents fast, powerful, and precise strikes. *Scientific Reports*, 10, 9462. https://doi.org/10.1038/s41598-020-66294-1

<sup>[13]</sup>Mizumoto, N., Bourguignon, T., & Kanao, T. (2022). Termite nest evolution fostered social parasitism by termitophilous rove beetles. *Evolution*, 76(5), 1064–1072. https://doi.org/10.1111/evo.14457

<sup>[14]</sup>Noirot, C., & Darlington, J. P. E. C. (2000). Termite nests: architecture, regulation and defence. In: Abe, T., Bignell, D. E., & Higashi, M. (Eds.), *Termites: Evolution, Sociality, Symbioses, Ecology* (pp. 121–139). Dordrecht: Kluwer Academic Publishers. https://doi.org/10.1007/978-94-017-3223-9_6

<sup>[15]</sup>Ocko, S. A., King, H., Andreen, D., Bardunias, P., Turner, J. S., Soar, R., & Mahadevan, L. (2017). Solar-powered ventilation of African termite mounds. *Journal of Experimental Biology*, 220(18), 3260–3269. https://doi.org/10.1242/jeb.160895

<sup>[16]</sup>Poiani, S. B., & Costa-Leonardo, A. M. (2016). Dehiscent organs used for defensive behavior of kamikaze termites of the genus *Ruptitermes* (Termitidae, Apicotermitinae) are not glands. *Micron*, 82, 63–73. https://doi.org/10.1016/j.micron.2015.12.011

<sup>[17]</sup>Prestwich, G. D. (1984). Defense mechanisms of termites. *Annual Review of Entomology*, 29(1), 201–232. https://doi.org/10.1146/annurev.en.29.010184.001221

<sup>[18]</sup>Scholtz, O., MacLeod, N., & Eggleton, P. (2008). Termite soldier defence strategies: a reassessment of Prestwich's classification and an examination of the evolution of defence morphology using extended eigenshape analyses of head morphology. *Zoological Journal of the Linnean Society*, 153(4), 631–650. https://doi.org/10.1111/j.1096-3642.2008.00396.x

<sup>[19]</sup>Seid, M. A., Scheffrahn, R. H., & Niven, J. E. (2008). The rapid mandible strike of a termite soldier. *Current Biology*, 18(22), R1049–R1050. https://doi.org/10.1016/j.cub.2008.09.033

<sup>[20]</sup>Šobotník, J., Bourguignon, T., Hanus, R., Demianová, Z., Pytelková, J., Mareš, M., Foltynová, P., Preisler, J., Cvačka, J., Krasulová, J., & Roisin, Y. (2012). Explosive backpacks in old termite workers. *Science*, 337(6093), 436. https://doi.org/10.1126/science.1219129

<sup>[21]</sup>Šobotník, J., Jirošová, A., & Hanus, R. (2010). Chemical warfare in termites. *Journal of Insect Physiology*, 56(9), 1012–1021. https://doi.org/10.1016/j.jinsphys.2010.02.012

<sup>[22]</sup>Turner, J. S. (2001). On the mound of *Macrotermes michaelseni* as an organ of respiratory gas exchange. *Physiological and Biochemical Zoology*, 74(6), 798–822. https://doi.org/10.1086/323990

<sup>[23]</sup>Turner, J. S., & Soar, R. C. (2008). Beyond biomimicry: What termites can tell us about realizing the living building. *Proceedings of the First International Conference on Industrialized, Integrated, Intelligent Construction (I3CON)*, Loughborough University, 221–237.
