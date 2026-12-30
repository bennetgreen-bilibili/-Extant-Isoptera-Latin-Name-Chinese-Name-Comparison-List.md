---
layout: default
title: 白蚁巢穴建筑与防御机制
description: "介绍白蚁三大筑巢生活型、共识主动性自组织建造、巢穴谱系与多巢网络、蚁丘“肺式”通风与微气候稳态，以及兵蚁机械防御、额腺化学防御、自爆防御与群体报警协同。"
lang: zh-CN
author: 班奈特格林
date: 2026-12-30
version: 2026.12.30
keywords: [白蚁, 巢穴, 蚁丘, 通风, 兵蚁, 化学防御, 机械防御, 自组织]
permalink: /basics/nests-defense/
---

# 白蚁基础知识：巢穴建筑与防御机制

<p class="muted">← 返回<a href="{{ site.base_url }}/basics/">基础知识索引</a>。</p>

> 白蚁（Blattodea: Isoptera）依靠无中心指挥的群体协作，构筑出从木内简易坑道到数米高地上蚁丘的多样化巢穴结构，并演化出涵盖物理屏障、报警通讯、机械打击、化学喷射与自杀性体壁破裂的多层次防御体系。巢穴的物理封闭性、微气候调控能力与兵蚁及工蚁的防御分工相互耦合，共同维系着数千至数百万个体组成的真社会性群体。

<ul class="basics-toc">
  <li><a href="#sec-1">一、三大筑巢生活型</a></li>
  <li><a href="#sec-2">二、自组织建造机制与建筑材料</a></li>
  <li><a href="#sec-3">三、巢穴类型全谱系、内部拓扑分区与多巢网络</a></li>
  <li><a href="#sec-4">四、蚁丘微气候、通风机制与动态修复</a></li>
  <li><a href="#sec-5">五、兵蚁的形态分化与机械防御</a></li>
  <li><a href="#sec-6">六、化学防御、腺体演化与自杀性自爆防御</a></li>
  <li><a href="#sec-7">七、群体防御协同、报警通讯与防御投入权衡</a></li>
  <li><a href="#sec-8">八、参考文献</a></li>
</ul>

## 一、三大筑巢生活型 {#sec-1}

日本生态学家 Takuya Abe（1987）依据巢穴位置与取食场所的空间关系，将白蚁划分为**单块型**（one-piece type）、**中间型**（intermediate type）与**多块型**（separate-piece type，亦称分离型）三大筑巢生活型。这一分类框架概括了白蚁筑巢生态的演化梯度，并与群体规模、劳动品级分化及社会寄生风险高度对应<sup>[13,14]</sup>。

| 生活型 | 英文名 | 巢穴与食物关系 | 巢外觅食 | 群体规模与寿命 | 劳动品级特征 | 代表科属 |
| --- | --- | --- | --- | --- | --- | --- |
| 单块型 | One-piece | 巢穴与食物合二为一，终生栖居并取食于同一块木材内部 | 无 | 较小（数百至数千头），随木材耗尽而终结 | 无真正永久工蚁，以具高度发育可塑性的拟工蚁（pseudergates）承担劳动 | 多数木白蚁科（Kalotermitidae）、古白蚁科（Archotermopsidae）、原白蚁科（Hodotermopsidae）、胄白蚁科（Stolotermitidae） |
| 中间型 | Intermediate | 营巢于一块木材中，但可通过坑道或泥被向邻近其他木材扩展取食 | 局部短距离觅食 | 中等，可跨越多块木材延续 | 多具早期分化或半固定的工蚁发育谱系，部分类群保留发育可塑性 | 异白蚁科部分类群（如散白蚁属 *Reticulitermes* 部分种类）、沙白蚁科（Psammotermitidae，如原鼻白蚁属 *Prorhinotermes*）（两科传统归鼻白蚁科） |
| 多块型（分离型） | Separate-piece | 筑有固定且高度结构化的中心巢穴（地下巢、地上蚁丘或树栖巢），与食物源在空间上完全分离 | 远距离系统性觅食 | 庞大（数万至数百万头），群体寿命可达十余年至数十年 | 具有永久性、不育的真正工蚁品级（true workers），与有翅繁殖品级在发育早期分离 | 澳白蚁科（Mastotermitidae）、草白蚁科（Hodotermitidae）、多数异白蚁科（如乳白蚁属 *Coptotermes*）及部分狭义鼻白蚁科、几乎全部白蚁科（Termitidae） |

从演化历程来看，单块型代表了白蚁最接近祖先木食性蜚蠊（如隐尾蠊属 *Cryptocercus*）的原始生态位。随着类群向中间型与多块型演化，中心巢穴与觅食区的分离推动了封闭泥被蚁路、大型固定巢体以及不可逆工蚁品级的出现<sup>[14]</sup>。Abe（1987）的三大生活型框架刻画的是连续的演化梯度，存在若干边界例外：系统发育最基部的澳白蚁属（*Mastotermes*）已行多块型外出觅食；沙白蚁科的原鼻白蚁属（*Prorhinotermes*）处于单块型向中间型的过渡状态；木白蚁科虽以单块型为主，但涵盖干木、湿木与枯死树干等多种微生境，其中新白蚁属（*Neotermes*）与树白蚁属（*Glyptotermes*）的多数种类栖居于枯木、湿木或活树的枯死部位，仅部分种类可侵染活立木组织，极少数成员（如近新白蚁属 *Paraneotermes*）甚至能在沙漠土壤中掘道搜寻埋木与树根。此外，巢穴向多块型外展觅食的演化也显著提高了社会寄生虫入侵概率：比较研究表明，已知好白蚁隐翅虫中约 99.6% 关联于外出觅食的多块型/中间型白蚁，仅 0.4% 见于封闭的单块型白蚁<sup>[13]</sup>。

## 二、自组织建造机制与建筑材料 {#sec-2}

### 1. 共识主动性（Stigmergy）与多模态环境反馈

白蚁巢穴的宏观尺度常超出单头工蚁体长数百倍，且群体中不存在掌握全局蓝图的“指挥者”。法国动物学家 Grassé（1959）在观察非洲大白蚁与方白蚁的巢穴修复过程时，首次提出**共识主动性（stigmergy）**假说：工蚁并非通过直接交流协调整体建筑，而是响应前序个体对局部物理环境所做的改造（如堆积的土粒或形成的拱柱），在“个体行为—环境改变—后续个体响应”的闭环中自组织涌现出复杂的三维建筑<sup>[6]</sup>。

现代实验与物理建模表明，白蚁的自组织建造受多模态物理与化学线索的耦合驱动：

- **表面曲率与几何模板**：Calovi 等人（2019）对大白蚁筑巢初期进行定量追踪与三维实验，发现，工蚁的土壤搬运与堆砌活动与局部表面曲率稳定相关（surface curvature），而非坡度或绝对高度；这类地形几何线索提供了比易挥发信息素更持久的“物理记忆”，足以自发驱动柱状结构与交联墙体的萌发<sup>[3]</sup>。Facchini 等人（2020）进一步利用基于局部平均曲率的相场生长模型，并结合微米 CT 扫描实测树栖象白蚁巢穴，成功复现了纸壳巢内部具有特征尺度与马鞍面拓扑的规则层状腔室结构<sup>[5]</sup>。

- **局部湿度、蒸发通量与气流梯度**：工蚁对空气湿度与蒸发速率极其敏感。巢壁破口或凸起处因风速与表面积效应产生更高的局部水分蒸发通量，吸引工蚁向高蒸发区持续搬运湿润土粒，直至通道封闭、湿度梯度消弭；微气流与 CO₂ 浓度梯度则引导通气管道的走向，并动态调整管径<sup>[11,22]</sup>。

- **化学模板与王室定位**：蚁后腹部释放的挥发性信息素在周围形成稳定的化学浓度梯度，充当天然的“建筑模板”，引导工蚁在固定半径外砌筑厚壁王室，既避免触碰蚁后膨大的腹部，又确保王室尺寸随蚁后体型增长而同步扩张<sup>[14]</sup>。

### 2. 建筑材料的理化与生物功能

白蚁并非被动堆砌原生土壤，而是通过颗粒分选与生物黏合剂加工，赋予巢材优异的力学强度、热湿缓冲与抑菌性能<sup>[11,14]</sup>：

- **土壤颗粒分选与黏土富集**：许多筑丘白蚁（如大白蚁属 *Macrotermes*、土白蚁属 *Odontotermes*）通常从地下深层采集富含黏土（clay）与粉砂（silt）的细粒底土，避开粗砂，使其蚁丘黏土含量显著高于周边表层土壤<sup>[11,14]</sup>。高黏土比例配合唾液中的黏蛋白与多糖黏合剂，使干燥后的土粒形成致密微孔结构，兼具高抗压强度与良好的毛细吸湿—保水能力。

- **粪便泥浆（Faecal mortar）**：多数非培菌白蚁（如异白蚁科、象白蚁亚科、方白蚁属 *Cubitermes*）以消化道排出的半流质粪便作为主要胶结剂与涂抹层。粪便泥浆富含未完全消化的木质素残余与矿物质，干燥后硬化为疏水或半透水薄膜，既能加固地下坑道壁防止坍塌，又因含内源抗菌成分及共生放线菌代谢物而有助于抑制土壤病原真菌定殖<sup>[4,14]</sup>。

- **纸壳（Carton）**：树栖巢与部分地下巢的核心材料，由咀嚼后的植物纤维、富含木质素的排泄物、唾液及少量矿物土颗粒混合胶结而成<sup>[14]</sup>。纸壳密度低、热导率小，兼具轻盈、隔热与防水特性，外层致密坚硬以抵御暴雨冲刷，内层呈轻质蜂窝状以减轻枝条负重<sup>[14]</sup>。

## 三、巢穴类型全谱系、内部拓扑分区与多巢网络 {#sec-3}

### 1. 白蚁巢穴的四大基础类型与细分亚型

白蚁巢穴的选址、形态与建筑材料随科属、食性与生境而高度多样化（Noirot & Darlington, 2000; Korb, 2011）<sup>[11,14]</sup>：

| 巢穴大类 | 细分亚型 | 结构与材料特征 | 代表类群 |
| --- | --- | --- | --- |
| **木内坑道**（Wood galleries） | 干木/湿木/活立木坑道 | 直接在木材内部蛀食形成扁平腔室与狭长坑道，不构筑外部巢壳；干木白蚁将六棱粪粒堆积于废弃腔室或经排粪孔排出，以唾液与粪便封口<sup>[14]</sup> | 堆砂白蚁属 *Cryptotermes*、楹白蚁属 *Incisitermes*（干木）；动白蚁属 *Zootermopsis*（湿木）；新白蚁属 *Neotermes* 与树白蚁属 *Glyptotermes*（多数栖居枯木/湿木或树干枯死部，部分种类可营巢于活立木组织） |
| **地下巢**（Subterranean nests） | 弥散型地下巢 | 无单一大型中心巢体，由地下纵横交错的坑道与分散的取食/育幼腔室构成，外出时修筑全封闭泥被与管状蚁路（shelter tubes）<sup>[14]</sup> | 散白蚁属 *Reticulitermes*、异白蚁属 *Heterotermes* |
|  | 集中型地下巢 | 在地下构筑边界清晰的球形、卵形或海绵状主巢（纸壳核、菌圃室或精巧土壁腔室），部分类群具围巢空隙与卫星副巢 | 乳白蚁属 *Coptotermes*（部分种类建纸壳主巢）、草白蚁属 *Hodotermes*（深层球形储草巢）、尖白蚁属 *Apicotermes*（螺旋坡道巢） |
| **树栖巢与寄居巢**（Arboreal & inquiline nests） | 树栖纸壳巢 | 附着于树干分叉或枝条的球形、椭球形或瘤状纸壳巢，外层致密防水，内部蜂窝状，经树皮纸壳通道连通地表与树冠<sup>[14]</sup> | 象白蚁属 *Nasutitermes*、锯白蚁属 *Microcerotermes*、缩白蚁属 *Constrictotermes* |
|  | 活树心巢 | 栖居于活立木主干空心内部，以纸壳填充树心腔室并经树根连通地下 | 乳白蚁属 *Coptotermes* 的部分热带及澳大利亚种类 |
|  | 寄居巢与次生占巢 | 栖居于其他大型白蚁（如角象白蚁属 *Cornitermes*、大白蚁属 *Macrotermes*）的蚁丘外墙或废弃腔室中 | 客白蚁属 *Inquilinitermes*、白蚁属 *Termes*、锯白蚁属部分种类与尖白蚁亚科类群 |
| **地上蚁丘**（Epigeal mounds） | 开放烟囱型蚁丘 | 顶部或侧面具直接连通外界的宽大烟囱口，利用热压及强风条件下的风速梯度（文丘里效应）辅助驱动气体交换<sup>[11,14]</sup> | 近明大白蚁 *Macrotermes subhyalinus*、土白蚁属（*Odontotermes*）部分种类 |
|  | 封闭教堂/高塔型蚁丘 | 外壁完全封闭但布满微孔，高 2–5 米（极端个体可达 5–9 米），内部具宽阔风道与中央烟囱，行昼夜热对流“肺式”通风<sup>[10,11,15]</sup> | 勇猛大白蚁 *Macrotermes bellicosus*、米夏埃尔森大白蚁 *M. michaelseni*、纳塔尔大白蚁 *M. natalensis*、胖身土白蚁 *Odontotermes obesus* |
|  | 非培菌土壳/纸壳复合蚁丘 | 外层为坚硬黏土壳、内部为密集纸壳腔室的地上蚁丘；高度因种而异，澳大利亚三齿程草象白蚁（*Nasutitermes triodiae*）极端高度可达 5–7 米，而新热带成堆角象白蚁（*Cornitermes cumulans*）通常高约 1–2 米 | 三齿程草象白蚁 *Nasutitermes triodiae*、成堆角象白蚁 *Cornitermes cumulans* |
|  | 蘑菇状与宝塔状蚁丘 | 热带雨林与湿润草原食土白蚁以富含有机质的消化土建造，高约数十厘米，具单层或多层伞檐以分流强降雨<sup>[14]</sup> | 方白蚁属 *Cubitermes*（蘑菇状）、胸白蚁属 *Thoracotermes*、原方白蚁属 *Procubitermes* |
|  | 罗盘（磁向）蚁丘 | 高可达 3–4 米的扁平薄楔形，长轴呈南北向，兼具旱季太阳辐射温度调控与雨季防洪避险功能<sup>[9]</sup> | 南方弓白蚁 *Amitermes meridionalis*、劳拉弓白蚁 *A. laurensis* |
|  | 干旱区收获蚁丘 | 坚硬低矮的圆顶或锥形土丘，内部含大量干燥草籽与枯草储藏室 | 澳大利亚冢白蚁属 *Tumulitermes*、镰白蚁属 *Drepanotermes* |

### 2. 巢内精细功能分区与经典微建筑

成熟的多块型白蚁巢穴内部并非均质空腔。依据 Noirot 的经典巢穴拓扑划分，大型复杂巢体通常由内向外分为三个功能层级<sup>[14]</sup>：

- **内巢（Endoecie）**：巢体最核心的居住与繁殖区，包含**王室（royal cell）**、**育幼室（nursery）**以及培菌白蚁的**菌圃室（fungus comb chambers）**。王室由极厚且坚硬的黏土或高密度纸壳围成，壁面仅留狭窄微孔供工蚁与兵蚁出入，孔径却远小于蚁后体宽，将缺乏自卫能力的蚁王、蚁后与外部掠食者物理隔绝；育幼室紧邻王室或位于热稳定性最高的中央层，由薄壁密集小腔室构成；干旱区收获白蚁（如草白蚁属 *Hodotermes*、镰白蚁属 *Drepanotermes*）则在核心区外围辟出干燥的**草籽与植物碎屑储藏室（granaries）**<sup>[14]</sup>。

- **围巢空隙（Paraecie）**：许多地下集中巢与部分地上蚁丘在内巢外壁与周围土壤或外巢之间保留的一圈连续空腔。围巢空隙不仅起到隔热与排水防涝作用，还构成一道物理壕沟，阻断土壤掠食者直接掘穿内巢壁<sup>[14]</sup>。

- **外巢（Exoecie）**：主体巢壳之外的附属结构，包括通气烟囱、地下辐射状觅食隧道、地表泥被蚁路以及分飞前夕工蚁临时修建的**分飞孔（flight slits）**与起飞台。

此外，部分类群演化出极具代表性的特化微建筑：

- **尖白蚁属（*****Apicotermes*****）的地下螺旋巢**：非洲地下食土白蚁尖白蚁属虽深埋土壤，却能建造出卵圆形或纺锤形的多层等距水平腔室，层间通过规则的**螺旋坡道（helical ramps）**上下贯通，外壁排列着高度规则的环状微孔（wall pores）或外突通气环，实现深层土壤中的高效气体扩散<sup>[14]</sup>。

- **热带雨林树干防雨微建筑**：生活在多雨热带雨林中的部分白蚁（如原方白蚁属 *Procubitermes* 等）不仅建造多层伞盖状树栖巢，还会在巢体上方树干表面砌筑一排排向下倾斜的**“人字形”防雨引流脊（chevron ridges）**，将沿树干倾泻而下的雨水向两侧导流，避免水流直接冲刷并浸淹下方巢体<sup>[14]</sup>。

### 3. 多巢系统（Polycalism）与卫星巢网络

许多大型多块型白蚁（如乳白蚁属 *Coptotermes*、象白蚁属 *Nasutitermes*、大白蚁属 *Macrotermes*、锯白蚁属 *Microcerotermes* 等）演化出**多巢系统（polycalism）**——单个群体通过地下坑道或树表通道网络，在较大领地内同时维系一个包含原始蚁王蚁后的主巢与若干个卫星副巢（calies）<sup>[14]</sup>。卫星巢可大幅降低工蚁往返远距离食源的运输成本，缓冲局部微气候波动；当主巢遭遇特化掠食者摧毁或局部爆发感染时，位于卫星巢中的群体成员可迅速切断连通通道，甚至分化出补充生殖蚁（neotenics）延续群体血脉，显著提升群体的风险分散与空间扩张能力。

## 四、蚁丘微气候、通风机制与动态修复 {#sec-4}

### 1. 蚁丘“肺式”通风与澳大利亚罗盘蚁丘

大型培菌白蚁群体连同其庞大菌圃的新陈代谢会持续消耗氧气并释放大量二氧化碳与代谢热；若缺乏高效气体交换，封闭的地下巢室将迅速窒息。二十余年来的实地气流与示踪测量揭示，蚁丘的核心生理功能更接近于一座与外界进行气体交换的体外“肺脏”（respiratory organ），而非单纯的恒温空调<sup>[22]</sup>。

- **昼夜温差驱动的“肺式”对流通风**：Turner（2001）在纳米比亚对米夏埃尔森大白蚁（*Macrotermes michaelseni*）封闭式蚁丘的示踪研究率先指出，地表风速与风向的瞬时波动可穿透多孔丘壁，在巢内驱动潮汐式的空气往复交换，并与代谢浮力协同维持巢内气体稳态<sup>[22]</sup>。Turner 与 Soar（2008）进一步澄清了传统仿生建筑界对蚁丘“单向热压烟囱”模型的误读。2015 年，King、Ocko 与 Mahadevan 在《美国国家科学院院刊》（*PNAS*）发表了对印度胖身土白蚁（*Odontotermes obesus*）蚁丘内部气流的直接原位测量结果<sup>[10]</sup>：白天，蚁丘外围薄壁的沟槽状管道（flutes）热容小、升温快，促使外围暖空气上升、中央较冷的主烟囱（chimney）空气下沉，形成闭合对流环流将深层 CO₂ 输运至表层扩散；夜晚，外围散热更快、温度低于中央主烟囱，对流方向随之反转，在 24 小时周期内完成一次类似肺部呼吸的完整气体翻转<sup>[10]</sup>。Ocko 等人（2017）进一步将直接气流与 CO₂ 测量拓展至非洲的米夏埃尔森大白蚁，证实太阳能驱动的昼夜热对流同样是大型非洲蚁丘通风的核心机制，且非洲稀树草原强烈的太阳直射方位变化会导致内部对流模式呈现特征性的时空差异<sup>[15]</sup>。而在具开放烟囱口的蚁丘（如近明大白蚁 *Macrotermes subhyalinus*）中，在强风条件下，高耸烟囱顶部的较高风速还可辅助形成**文丘里效应（Venturi effect）**，通过负压抽吸将巢内废气经主烟囱向外排出<sup>[11]</sup>。

- **澳大利亚罗盘蚁丘（磁向蚁丘）**：在澳大利亚北部的季节性泛滥平原上，南方弓白蚁（*Amitermes meridionalis*）及近缘种劳拉弓白蚁（*A. laurensis*）修筑出高可达 3–4 米的扁平薄楔形**罗盘蚁丘**（compass mounds，又称磁向蚁丘 magnetic mounds），长轴高度一致地指向南北方向，宽阔的扁平面朝向正东与正西<sup>[9]</sup>。旱季清晨与傍晚，宽阔的东西面截获低角度阳光快速升温，酷热正午则仅以狭窄的南北顶脊正对太阳避免过热；Jacklyn（1992）通过太阳辐射建模、旋转实验与传热分析证明，不同地理种群平均朝向的细微偏转精准对应当地长期风速与遮阴条件，以在旱季全天于东壁维持稳定的温度平台<sup>[9]</sup>。雨季低洼草原积水时，高耸的地上楔形结构使群体得以整体迁往地上干燥腔室躲避洪涝。

### 2. 温湿度稳态、极端生境适应与巢穴动态修复

- **高湿维持与干旱区深掘取水**：白蚁表皮角质层极薄，许多地下与筑丘类群的巢内相对湿度通常需维持在较高水平（多数可达 95% 以上）以防群体脱水<sup>[14]</sup>。除依靠封闭巢壁与代谢水外，生活在极端干旱荒漠与半干旱稀树草原的部分类群（如沙白蚁属 *Psammotermes*、无刺白蚁属 *Anacanthotermes* 及大白蚁属 *Macrotermes* 的部分种类）演化出突出的深掘能力，工蚁可向下开挖深达数十米（部分记录深达地下潜水面）的垂直取水通道，将深层湿润土壤与水分运回巢内，既补充水分，又通过水分蒸发冷却调节巢温<sup>[11,14]</sup>。

- **温带季节性垂直迁徙**：分布于温带地区的许多地下白蚁（如散白蚁属 *Reticulitermes* 部分种类）缺乏高大保温蚁丘，在冬季地表冻结时，群体会沿地下坑道系统向深层未冻土层垂直迁徙避寒，待春季地温回升后再重返浅层土与地表木材觅食。

- **破损快速修复与动态重塑平衡**：一旦蚁丘或泥被外壁出现破口，气流涌入与光照/湿度骤变会立即触发兵蚁冲向破口结阵警戒，同时大批工蚁衔取湿润土粒，混以唾液，在数分钟至数小时内完成封堵。在更长的时间尺度上，大型地上蚁丘并非静态建筑，而是处于“雨水侵蚀—工蚁持续修补重塑”的动态平衡之中，其表层形态与内部风道会随群体规模扩张与季节气候变化而不断调整<sup>[11,22]</sup>。

## 五、兵蚁的形态分化与机械防御 {#sec-5}

蚂蚁是白蚁最主要的捕食者。面对蚂蚁及其他节肢动物的频繁袭击，白蚁演化出了专职防卫的不育兵蚁品级（soldier caste）。由于头部与上颚高度特化为武器，绝大多数兵蚁丧失了自主取食能力，需终身依赖工蚁哺喂维生。

### 1. 兵蚁的多型性分化

依据物种生态位与防御分工的复杂程度，兵蚁在形态上可分为三类：

- **单型兵蚁（Monomorphic）**：绝大多数白蚁（如木白蚁科、散白蚁属、乳白蚁属、多数食土白蚁）仅具一种规格的兵蚁。

- **二型兵蚁（Dimorphic）**：常见于大白蚁属（*Macrotermes*）、土白蚁属（*Odontotermes*）、长鼻白蚁属（*Schedorhinotermes*）、鼻白蚁属（*Rhinotermes*）及部分象白蚁亚科类群。大小兵蚁不仅体型悬殊，形态与战术分工也高度分化：例如大白蚁的小兵蚁数量多、机动灵活，常随工蚁活跃于觅食通道与前线，而重装甲、上颚粗大的大兵蚁除镇守巢穴核心与主通道枢纽外，在许多物种中也会加入外出采食队伍巡逻食源外围；而在鼻白蚁属（*Rhinotermes*）中，大兵蚁具粗壮的咬合上颚，小兵蚁则上颚极度退化、演化出分叉的刷状上唇专职涂抹额腺毒液<sup>[21]</sup>。

- **三型兵蚁（Trimorphic）**：少数非洲培菌白蚁（如刺胸刺白蚁 *Acanthotermes acanthothorax*）分化出大、中、小三种截然不同的兵蚁形态，对应巢内核心、主干道与外围觅食线的精细化防卫。

### 2. 机械防御的形态学与生物力学全谱系

根据 Prestwich（1984）的经典分类以及 Scholtz、MacLeod 与 Eggleton（2008）基于头壳与上颚扩展特征形状分析（extended eigenshape analysis）的重评估，兵蚁的机械防御主要可分为咬合、刺切与钳压型、弹击上颚型与堵口防御型三大类<sup>[17,18]</sup>：

| 机械防御大类 | 形态亚型 | 生物力学与形态特征 | 代表类群 |
| --- | --- | --- | --- |
| **咬合、刺切与钳压型**（Biting & crushing） | 重型钳压 / 锯齿咬合 | 头壳高度骨化、上颚粗壮具多枚锐齿，靠强大内收肌咬断敌害肢体或粉碎表皮<sup>[17]</sup> | 澳白蚁科 *Mastotermes*、动白蚁属 *Zootermopsis*、木白蚁科、锯白蚁属 *Microcerotermes* |
|  | 镰刀状刺切 / 钩状 | 上颚修长平滑如镰刀或具内弯钩齿，擅长穿刺与剪断敌害腹柄或颈部（部分类群如乳白蚁属 *Coptotermes* 兼用额腺喷胶） | 大白蚁属 *Macrotermes*、聚白蚁属 *Syntermes*、乳白蚁属 *Coptotermes*、镰白蚁属 *Drepanotermes* |
| **弹击上颚型**（Snapping mandibles） | 对称弹击型（Symmetric） | 修长对称的左右上颚相互顶紧压弯蓄积弹性势能，滑动释放瞬间高速弹击；巴拿马白蚁（*Termes panamaensis*）峰值线速度达约 67 m/s（约 241 km/h）<sup>[19]</sup> | 白蚁属 *Termes*、腔白蚁属 *Cavitermes*、客白蚁属 *Inquilinitermes* |
|  | 不对称弹击型（Asymmetric） | 左右上颚高度扭曲不对称，左上颚抵住右上颚蓄能后猛力向左前方弹射；新渡户近扭白蚁（*Pericapritermes nitobei*）在 8.68 μs 内峰值线速度达 89.7–132.4 m/s，撞击力 105.8–156.2 mN，单次弹击可击杀 90–100% 广食性蚂蚁，稳居动物界已知最快弹击运动之列（高于大齿猛蚁 *Odontomachus* 的 35–64 m/s 与德古拉蚁 *Mystrium camillae* 的约 90 m/s）<sup>[12]</sup> | 瘤白蚁亚科（近扭白蚁属 *Pericapritermes*）、新扭白蚁亚科（新扭白蚁属 *Neocapritermes*、平扭白蚁属 *Planicapritermes*，后者头壳扁平适于狭缝隐蔽）、白蚁亚科（扭白蚁属 *Capritermes*） |
| **堵口防御型**（Phragmosis） | 典型“塞头兵”（Plug-headed） | 头壳短粗呈圆柱状，额部急剧截断，平直或微凹，表皮极端厚硬粗糙，上颚缩短隐于额突下，以额面严丝合缝堵住木壁孔洞充当“活体木塞”<sup>[17,18]</sup> | 堆砂白蚁属 *Cryptotermes*、距白蚁属 *Calcaritermes*、树白蚁属 *Glyptotermes* 部分种类 |

## 六、化学防御、腺体演化与自杀性自爆防御 {#sec-6}

### 1. 防御腺体的解剖学演化与主要化合物

除纯机械武器外，白蚁演化出多种外分泌防御腺体。其中最核心的是新等翅类（Neoisoptera；依 Hellemans 等人（2024）基于基因组的修订，包含异白蚁科 Heterotermitidae、狭义鼻白蚁科 Rhinotermitidae *s.s.*、沙白蚁科 Psammotermitidae、寡脉白蚁科 Termitogetonidae、杆白蚁科 Stylotermitidae、齿白蚁科 Serritermitidae 与白蚁科 Termitidae 共 7 科<sup>[8]</sup>）头部特有的**额腺（frontal gland）**，经由头顶中央的囟（fontanelle）向外分泌防御物质。在演化梯度上，额腺经历了从头腔内小型囊袋（如散白蚁属 *Reticulitermes*），到向后极度膨大并延伸占据胸腹腔大部分容积的巨型储液囊（如乳白蚁属 *Coptotermes*、原鼻白蚁属 *Prorhinotermes*、球白蚁属 *Globitermes*），再到与圆锥形鼻突耦合的高压喷射器官（象白蚁亚科）的显著辐射<sup>[21]</sup>。此外，缺乏额腺的基部类群澳白蚁科（Mastotermitidae）以及额腺退化的部分大白蚁亚科物种（如大白蚁属部分种类）则利用高度发达的**唾腺（下唇腺，labial glands）**分泌具腐蚀性的醌类或黏性蛋白液<sup>[21]</sup>。

Šobotník、Jirošová 与 Hanus（2010）综述了 126 篇原始研究，系统归纳了白蚁化学战的三大核心化合物谱系<sup>[17,21]</sup>：

- **萜类化合物（Terpenes）**：包括挥发性单萜（如 α-蒎烯、柠檬烯，兼具溶剂、刺激剂与报警信息素功能）、倍半萜以及高黏度二萜树脂，在象白蚁亚科（Nasutitermitinae）中尤为丰富。

- **醌类化合物（Quinones）**：具强烈细胞毒性与蛋白交联作用，能灼伤敌害体壁并在接触后迅速变黑固化，见于澳白蚁科、部分大白蚁亚科物种（源自唾腺）及部分白蚁科的额腺分泌物。

- **脂族毒物与黏多糖**：沙白蚁科原鼻白蚁属（*Prorhinotermes*）与狭义鼻白蚁科长鼻白蚁属（*Schedorhinotermes*）的额腺产生具强接触毒性的硝基烯烃（nitroalkenes）或乙烯基酮（vinyl ketones）；异白蚁科乳白蚁属（*Coptotermes*）兵蚁则从巨大的额腺经由宽大囟门喷射白色乳胶状黏多糖/脂质乳液，遇空气迅速凝结以缠缚蚂蚁口器与附肢<sup>[21]</sup>。

### 2. 机械—化学协同与象鼻兵（Nasute soldiers）

在许多狭义鼻白蚁科类群（如鼻白蚁属 *Rhinotermes*、长鼻白蚁属 *Schedorhinotermes*）中，兵蚁保留了具杀伤力的上颚，同时以刷状延长的上唇将额腺毒液涂抹在敌人伤口或体表，实现机械与化学的双重打击<sup>[21]</sup>。在新热带区的聚白蚁亚科（Syntermitinae）中，角象白蚁属（*Cornitermes*）、戟白蚁属（*Armitermes*）等类群的兵蚁独立趋同演化出了突出的管状额突（鼻突），同时保留发达且具咬合功能的上颚（即“具颚象鼻兵”，mandibulate nasutes），通过近身撕咬并将额腺分泌物涂抹于敌害体表完成复合防御。

远距离喷射化学防御的极致形态出现在象白蚁亚科（Nasutitermitinae）的真象鼻兵（nasutes）中。象鼻兵的上颚极度退化、几乎丧失咬合功能，额部向前伸长形成细长的圆锥形象鼻（rostrum / nasus），巨大的额腺占据头壳绝大部分容积并将脑部挤压变形，腺管直通象鼻顶端开口<sup>[18,21]</sup>。遭遇威胁时，象鼻兵从数倍体长的距离外精准喷射由单萜溶剂与二萜胶质构成的细长黏性胶丝，瞬间粘连蚂蚁的触角与足部，使其失去活动能力，同时挥发出的单萜充当报警信息素召集周边兵蚁协同围攻<sup>[17,21]</sup>。Scholtz 等人（2008）的形态计量学研究证实，喷胶象鼻兵与不对称弹击兵是所有白蚁兵蚁中头部形态特化程度最高、与其他防御类型重叠最少的两大类群<sup>[18]</sup>。

### 3. 自杀性自爆防御与无兵蚁类群

在高度真社会性的白蚁群体中，不育的兵蚁与工蚁没有直接繁殖收益，白蚁因此在极端防御情境下多次独立演化出以个体死亡为代价的**自杀性自爆防御**（suicidal autothysis / dehiscence）<sup>[21]</sup>：

- **黄球白蚁兵蚁（*****Globitermes sulphureus*****）的额腺自爆**：东南亚常见的黄球白蚁兵蚁在遭遇蚂蚁围攻时，通过腹部肌群剧烈收缩使胸部腹面（前足基节前方）的薄弱表皮区破裂，瞬间涌出大量亮黄色高度黏稠液体，遇空气迅速凝固并将敌害粘死在原地。Bordereau 等人（1997）的解剖与组织学研究纠正了早期认为该黏液源自唾腺的误判，证实该占据胸腹腔大部分空间的巨型腺体实为失去正常外部开口的高度特化额腺，唯有依靠额腺自裂（frontal gland dehiscence）才能释放分泌物<sup>[2]</sup>。

- **塔拉夸新扭白蚁老年工蚁（*****Neocapritermes taracua*****）的“蓝色背包”**：Šobotník 等人（2012）在《科学》（*Science*）报道，南美洲热带雨林中的塔拉夸新扭白蚁工蚁随年龄增长、上颚磨损且觅食效率下降，会在胸腹交界处背侧的一对外生囊袋中不断积累蓝色的含铜蛋白晶体（漆酶类蛋白 BP76，俗称“蓝色背包”）<sup>[20]</sup>。遇袭时，年迈的“蓝点工蚁”体壁破裂，使囊袋中的漆酶 BP76 与体内唾腺分泌物中的无害对苯二酚（hydroquinone）前体瞬间混合并发生酶促氧化，生成剧毒且具腐蚀黏附性的苯醌类毒素（benzoquinones）液滴，体现了按剩余觅食价值分配高风险防御任务的老年工蚁防御分工<sup>[20]</sup>。

- **无兵蚁的尖白蚁亚科（Apicotermitinae）工蚁体壁裂解**：尖白蚁亚科多个类群（如新热带区的腹爆白蚁属 *Ruptitermes* 及非洲若干食土类群）次生性完全丧失了兵蚁品级，由工蚁通过腹部或胸腹交界处自裂释放黏稠肠内容物或体腔分泌物御敌<sup>[16]</sup>。Poiani 与 Costa-Leonardo（2016）对腹爆白蚁属（Ruptitermes）的 *R. reconditus*、*R. xanthochiton* 与 *R. pitan* 三种所作的超微结构与蛋白电泳研究表明，其后胸与腹部之间的成对背侧裂解结构并非典型的昆虫外分泌腺，而是由脂肪体细胞特化发育而成的**裂解器官（dehiscent organs）**，破裂后释放富含蛋白质的黏附性分泌物以制服敌害<sup>[16]</sup>。

## 七、群体防御协同、报警通讯与防御投入权衡 {#sec-7}

### 1. 基质振动报警与化学报警信息素

面对外敌入侵，白蚁依靠机械振动与化学信号的协同，在黑暗封闭的巢穴网络中实现快速群体动员：

- **基质振动报警**：多种白蚁（如动白蚁属 *Zootermopsis*、大白蚁属 *Macrotermes*、堆砂白蚁属 *Cryptotermes* 等）在受扰时会通过**头部撞击坑道壁**（head-banging / drumming）或**高频身体震颤**（tremulation），向木材或土壤基质发射低频脉冲振动信号。该振动可在固体基质中远距离、低衰减传播，迅速将警报传递至深层巢室，促使邻近工蚁撤离并引导兵蚁向振源定向集结。

- **化学报警信息素与品级差异化响应**：新等翅类兵蚁额腺释放的挥发性单萜以及工蚁/兵蚁胸板腺（sternal gland）分泌的踪迹信息素（trail pheromones）构成双通道化学报警系统<sup>[21]</sup>。在遇袭点，高浓度额腺挥发物与踪迹信息素协同作用，引发截然相反的品级行为分化：**兵蚁**表现为正趋化性与激惹攻击，迅速沿信息素梯度冲锋增援；**工蚁**则表现为负趋化性或防御性撤离，迅速携带卵与幼蚁退往安全区，同时部分工蚁转而搬运土粒封堵通道<sup>[21]</sup>。

### 2. 建筑几何防御、工蚁协同战术与外出觅食防线

- **坑道几何防御与筑墙隔离**：地下巢与纸壳巢的入口与主干道常呈狭窄单行道、多级迷宫式分岔与盲端假通道，大幅削弱掠夺性蚂蚁的数量优势，使少数守口兵蚁实现局部战力倍增<sup>[14]</sup>。当防线局部失守或巢室爆发严重感染时，工蚁迅速启动**筑墙隔离与封锁（walling-off / entombment）**，用泥土与粪便在数分钟内封死破损坑道，必要时甚至将外围激战的己方兵蚁或染病区域封闭在隔离墙外以保全核心群体<sup>[14]</sup>。此外，部分食土白蚁（如方白蚁属 *Cubitermes* 及部分无兵蚁尖白蚁亚科类群）的工蚁在遇袭时还会弯曲腹部，将黏稠或具驱避性的粪便涂抹在入侵者口器与触角上（**排粪防御**）。

- **隐蔽避敌与露天觅食阵型**：绝大多数地下与木栖白蚁采取夜行习性和全封闭泥被掩护的策略，遇扰后兵蚁顶住缺口、工蚁迅速撤回封口。而少数露天觅食类群（如东南亚的须白蚁属 *Hospitalitermes*、长足白蚁属 *Longipeditermes*，以及非洲的草白蚁属 *Hodotermes*、大白蚁属 *Macrotermes* 部分种类）在无泥被掩护下成群长距离行军时，无武装的工蚁密集行走于队伍中央，成排的兵蚁则沿队伍两侧面朝外侧列队警戒，形成移动的“活体护栏”<sup>[14,17]</sup>。

- **同种异巢边界防御**：多块型白蚁在觅食领地边界常面临同种异巢竞争。白蚁主要依靠**表皮碳氢化合物（cuticular hydrocarbons, CHCs）**谱识别巢友；一旦在通道中遭遇 CHCs 特征不符的异巢个体，双方兵蚁与工蚁常爆发激烈搏斗并迅速筑墙隔断通道，以维护领地边界与资源独占权。

### 3. 兵蚁比例范围与宏观演化权衡

由于兵蚁完全不育且多数无法自行取食，维持过高比例的兵蚁会显著消耗群体营养资源；反之，兵蚁比例过低则难以抵御天敌。因此，不同类群的兵蚁比例呈现出巨大的种间差异（多数物种介于 1%–30% 之间，少数类群如须白蚁属部分种类或木白蚁科部分物种可更高，而尖白蚁亚科部分属则完全降至 0%）<sup>[7]</sup>，并在群体尺度上随捕食压力、营养状况与群体规模发生动态可塑性调整。

从宏观演化视角看，白蚁的**物理筑巢防御、机械武器与化学武器**之间存在显著的功能权衡：

- **单块型木栖类群**：依托木材本身的坚固物理屏障，倾向于演化出低数量投入的**堵口塞头兵**或强力咬合兵，几乎不依赖复杂化学喷射；

- **多块型外出觅食类群**：因频繁暴露于地表与树冠的捕食压力之下，大规模演化出单兵成本相对较低、可远距离集群作战的**喷胶象鼻兵**（象白蚁亚科）或兼具机械与化学打击的**二型/三型兵蚁**；

- **地下食土类群**：依托土壤屏障与狭窄坑道，高度特化出单次打击致命的**不对称弹击兵**，或在尖白蚁亚科部分类群中干脆放弃兵蚁品级，转向由工蚁承担**自杀性体壁裂解**、排粪防御与筑墙隔离的低维护防御策略<sup>[12,16,18,21]</sup>。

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
