---
layout: default
title: 白蚁基因组、染色体与表观遗传
description: "综述白蚁基因组测序里程碑与比较基因组全景、化学感受与免疫基因家族演化、染色体核型与雄性减数分裂性染色体易位链、DNA 甲基化与 RNAi 品级调控实证及转座子与水平基因转移辨析。"
lang: zh-CN
author: 班奈特格林
date: 2026-12-30
version: 2026.12.30
keywords: [白蚁, 基因组, 染色体, 易位链, 表观遗传, DNA甲基化, RNAi, 转座子]
permalink: /basics/genetics/
---

# 白蚁基础知识：基因组、染色体与表观遗传

<p class="muted">← 返回<a href="{{ site.base_url }}/basics/">基础知识索引</a>。</p>

<ul class="basics-toc">
  <li><a href="#sec-1">一、基因组测序里程碑与比较基因组全景</a></li>
  <li><a href="#sec-2">二、基因家族扩张、收缩与社会性演化</a></li>
  <li><a href="#sec-3">三、染色体核型与性染色体易位链</a></li>
  <li><a href="#sec-4">四、表观遗传、非编码调控与 RNAi 功能验证</a></li>
  <li><a href="#sec-5">五、基因组大小演化、转座子动态与水平基因转移辨析</a></li>
  <li><a href="#sec-6">参考文献</a></li>
</ul>

## 一、基因组测序里程碑与比较基因组全景 {#sec-1}

自 2014 年首例白蚁参考基因组发表以来，白蚁基因组学逐步从早期短读长草图推进至长读长染色体级组装与大规模跨科比较。这些里程碑基因组横跨单块型低等白蚁、过渡类群异白蚁科、培菌与食土高等白蚁，并与姐妹群隐尾蠊属（*Cryptocercus*）及独居蜚蠊德国小蠊（*Blattella germanica*，约 2.0 Gb）、东方蜚蠊（*Blatta orientalis*，约 2.88 Gb）构成完整的演化对照序列<sup>[1,2,3,4,5,23,24,25,26]</sup>。

| 物种/数据集（中文名/学名） | 所属科与演化/社会位置 | 发表文献与期刊 | 组装层级与基因组大小 | 预测蛋白编码基因数 | 核心基因组学发现 |
| --- | --- | --- | --- | --- | --- |
| 内华达动白蚁 / *Zootermopsis nevadensis* | 古白蚁科 Archotermopsidae；低等白蚁、单块型、高可塑性拟工蚁 | Terrapon et al. (2014) / *Nature Communications*<sup>[1]</sup> | 短读长草图；估算 ~562 Mb（组装 ~491 Mb） | ~15,100 | **首个白蚁参考基因组**；雄性繁殖相关基因扩张且在蚁王中上调；化学感受器家族分化；高水平 DNA 甲基化与品级偏向选择性剪接 |
| 纳塔尔大白蚁 / *Macrotermes natalensis* | 白蚁科 Termitidae（大白蚁亚科）；高等白蚁、培菌、终末不育真工蚁 | Poulsen et al. (2014) / *PNAS*<sup>[2]</sup> | 短读长草图；估算 ~1.3 Gb（组装 ~1.17–1.31 Gb） | ~16,310 | **首个高等白蚁基因组**；与共生蚁巢伞真菌（*Termitomyces*）及各品级肠道宏基因组联合解析，三方共涵盖 111/128 个已知糖苷水解酶家族 |
| 第二堆砂白蚁 / *Cryptotermes secundus* | 木白蚁科 Kalotermitidae；干木单块型、简单群体 | Harrison et al. (2018) / *Nature Ecology & Evolution*<sup>[3]</sup> | 短读长（2023 年已有 PacBio HiFi 升级）；~1.0–1.3 Gb | ~13,170–18,036 | 与约 2.0 Gb 德国小蠊及另 16 种昆虫比较，揭示白蚁真社会性起源伴随信息素合成/感知基因的剧烈适应性演化、基因调控重塑与转座元件动态变化 |
| 台湾乳白蚁 / *Coptotermes formosanus* | 异白蚁科 Heterotermitidae；地下分巢型、全球重大结构害虫 | Itakura et al. (2020) / *Journal of Asia-Pacific Entomology*<sup>[4]</sup> | 草图（CopFor1.0）；~876 Mb | ~12,983 | 首个台湾乳白蚁基因组草图，重点解析丙酮酸脱氢酶复合体（PDC）及能量代谢基因特征 |
| 栖北散白蚁 / *Reticulitermes speratus* | 异白蚁科 Heterotermitidae；低等向高等白蚁过渡类群、具 AQS | Shigenobu et al. (2022) / *PNAS*<sup>[5]</sup> | 高质量草图；组装 ~881 Mb（流式估算 ~1.0 Gb） | ~15,591 | 联合基因组、多品级转录组与甲基化组，揭示**串联基因重复**（脂质运载蛋白、纤维素酶、溶菌酶、GGPP 合成酶及白蚁特有基因）驱动品级特化 |
| 暗黑散白蚁 / *Reticulitermes lucifugus* | 异白蚁科 Heterotermitidae；地下分巢型、具 AQS | Martelossi et al. (2023) / *Insect Molecular Biology*<sup>[23]</sup> | Illumina 短读长草图；811 Mb（N50 = 0.04 Mb） | — | 欧洲散白蚁基因组资源，广泛用于 *Cryptocercus* 与性别决定基因 *Doublesex* 跨种比较 |
| **47 个蜚蠊目基因组数据集**（含 45 种白蚁 + 隐尾蠊 + 东方蜚蠊） | 覆盖 11/13 个白蚁科与 12/18 个白蚁科亚科 | Liu et al. (2025) / *Nature Communications*<sup>[24]</sup> | ONT 长读长 + Omni-C/Hi-C（22 个近染色体级）；白蚁 0.481–1.706 Gb | 白蚁 13,939–26,016（中位 BUSCO 99.4%） | 揭示白蚁基因组大小与转座子占比高度正相关（R<sup>2</sup>=0.909）；白蚁科派生支系的基因组扩张与基因数增加，与食土习性的起源高度吻合 |
| 黑胸散白蚁 / *Reticulitermes chinensis* | 异白蚁科 Heterotermitidae；中国重要建筑与林木害虫 | Yue et al. (2026) / *Scientific Data*<sup>[25]</sup> | PacBio + Hi-C **染色体级**（21 条假染色体，94% 锚定）；1.02 Gb（N50 = 47.29 Mb） | 23,733（BUSCO 97.6%） | 散白蚁属高连续性染色体级参考基因组，重复序列占比 48.74% |
| 北美与亚洲隐尾蠊 / *Cryptocercus punctulatus* & *C. meridianus* | 隐尾蠊科 Cryptocercidae；白蚁姐妹群（双亲育幼食木蜚蠊） | Jones, Mikhailova et al. (2026) / *Genome Biology and Evolution*<sup>[26]</sup> | ONT + Hi-C 近染色体级；*C. punctulatus* 1.189 Gb，*C. meridianus* 0.820 Gb | 18,688 / 15,909（BUSCO >99.5%） | 证实基因组精简、离子型受体收缩、双峰基因体 CpG 甲基化与选择压力放松（高 dN/dS）均**早于白蚁真社会性起源**，在木蠊阶段即已启动 |

2014 年的内华达动白蚁与纳塔尔大白蚁基因组分别锚定了白蚁社会复杂性光谱的两端<sup>[1,2,20]</sup>；而 2025–2026 年大规模长读长染色体级基因组（47 个蜚蠊目基因组、两种隐尾蠊以及木蠊与白蚁的跨类群比较研究）修正了过去的许多推断：不少原先被归因于真社会性本身的基因组特征（如基因组缩小、化学感受器收缩、部分免疫基因丢失），实际上在食木亚社会性共同祖先（隐尾蠊阶段）就已发生；进入真社会性后的核心遗传创新，则更多聚焦于严格一夫一妻制锁定、品级调控网络重编程与串联基因重复<sup>[5,22,24,26]</sup>。

## 二、基因家族扩张、收缩与社会性演化 {#sec-2}

### 2.1 化学感受基因的收缩与定向特化：与膜翅目的趋异路径

化学通讯是社会昆虫维持庞大群体的命脉，但白蚁与膜翅目（蚂蚁、蜜蜂）在化学感受基因家族的演化路径上呈现截然相反的趋异格局：

- **蜚蠊—白蚁的离子型受体（IRs）格局**：在广食性独居蜚蠊德国小蠊（*Blattella germanica*）中，Robertson 等（2018）发现了节肢动物中迄今已知最庞大的化学感受基因库——味觉受体（GRs）高达 431 个基因，**离子型受体（Ionotropic Receptors, IRs）则进一步扩张至至少 897 个基因（604 个完整基因）**，而嗅觉受体（ORs）数量相对较少（123 个基因）<sup>[27]</sup>。相比之下，进入食木封闭生境的隐尾蠊与白蚁（如内华达动白蚁仅保留约 150 个 IRs）整体上经历了 IRs 与 GRs 的显著**收缩**，反映出从泛食性向专性木食与隐蔽巢居的生态转变<sup>[1,3,26,27]</sup>。

- **社会通讯基因的定向特化**：尽管总感受器数量少于德国小蠊，但白蚁在特定 **IR 亚家族**、**脂质运载蛋白（lipocalins）**、**气味结合蛋白（OBPs）**与信息素合成酶家族中受到强烈的正向选择，并表现出品级偏向表达，专门用于识别同巢表皮碳氢化合物（CHCs）、王室信息素与踪迹信息素<sup>[1,3,5]</sup>。这与蚂蚁通过大幅扩张 **嗅觉受体（ORs）**（特别是 9-外显子亚家族）来感知 CHCs 形成了鲜明的分子趋异演化对照<sup>[3,27]</sup>。

### 2.2 个体免疫基因收缩与社会免疫补偿

He 等（2021）比较了 18 种独居、亚社会性与真社会性蜚蠊和白蚁的基因组与转录组，发现白蚁真社会性演化的关键节点伴随着**个体免疫基因家族的多样性收缩**<sup>[21]</sup>。尽管核心免疫信号通路（IMD、Toll、JNK、JAK-STAT）整体保留，但效应抗菌肽种类明显减少——其中抗真菌肽 ***drosomycin*** 的丢失甚至可追溯至隐尾蠊与白蚁的共同祖先<sup>[21]</sup>。结合行为与表达谱分析，白蚁在演化中以群体级**社会免疫**部分替代了高耗能的个体先天免疫冗余（社会免疫的行为与效应机制详见客虫、共栖生物与天敌篇）<sup>[21]</sup>。

### 2.3 串联基因重复、无尾精子与严格一夫一妻制锁定

- **串联重复驱动品级功能创新**：Shigenobu 等（2022）对栖北散白蚁的精细分析揭示，大量在染色体上紧密排列的**串联重复旁系同源基因（tandem gene duplicates）**演化出高度分化的品级与组织表达谱，涵盖脂质运载蛋白（化学通讯）、内源纤维素酶（消化与交哺）、溶菌酶（卵识别与社会免疫）、香叶基香叶基焦磷酸合成酶（兵蚁额腺化学防卫）以及蚁后卵巢附属腺特异表达的白蚁特有新基因，证明串联重复后的亚功能化与新功能化是白蚁品级特化的重要引擎<sup>[5]</sup>。

- **精子鞭毛基因阶梯丢失与严格单配制**：Cui 等（2026）发表于 *Science*、跨越独居蜚蠊、木蠊与多种白蚁的大规模比较基因组学研究证明，在严格一夫一妻制消除精子竞争后，编码精子鞭毛组装与轴丝运动相关蛋白的基因发生了**阶梯式丢失**：最基部的达尔文澳白蚁（*Mastotermes darwiniensis*）仍保留部分相关基因并产生具约百条鞭毛的弱运动多鞭毛精子，而其余所有白蚁支系均彻底演化出**无尾不动精子**，从遗传与生理层面不可逆地锁定了严格一夫一妻制<sup>[22]</sup>。

### 2.4 长寿、DNA 修复与转座子防御基因

在长寿蚁王与蚁后的抗衰老基因组机制方面，除超氧化物歧化酶、过氧化氢酶与过氧化物还原酶等抗氧化系统高表达外，对勇猛大白蚁（*Macrotermes bellicosus*）等高等白蚁的研究表明，生殖蚁在体细胞中持续高表达 **piRNA 通路相关基因（如** ***piwi*****、*****ago3*****）**与 DNA 修复基因，从而在长达十余至二十余年的生命周期中强力遏制转座子（TEs）活化引发的基因组损伤；相比之下，短命外出觅食的大型工蚁随衰老出现显著的转座子去抑制与表达飙升<sup>[28,29]</sup>。

## 三、染色体核型与性染色体易位链 {#sec-3}

### 3.1 核型多样性与 XX/XY 性染色体更替

根据覆盖蜚蠊目 229 个物种、355 个种群（其中白蚁 **91 种、146 个种群**）的《蜚蠊目核型数据库》（*Blattodea Karyotype Database*，Jankásek 等 2021），白蚁的二倍体染色体数目变异极大，跨越 **2n = 22** 至基部类群澳白蚁属（*Mastotermes*）的 **2n = 96–98**<sup>[10]</sup>。总体上呈现出鲜明的**“低等变异、高等保守”**格局：木白蚁科（Kalotermitidae）等低等白蚁经历了频繁的罗伯逊融合/裂变与多重易位，核型在属内乃至种内高度多变；而异白蚁科/鼻白蚁科与白蚁科（Termitidae）的核型则极为保守，绝大多数物种稳定在 **2n = 42** 左右（以简单 XX/XY 或小型性连锁易位复合体为主）<sup>[9,10]</sup>。

在性别决定机制上，绝大多数独居蜚蠊与木蠊（*Cryptocercus*）保留祖先型的 **XX/X0** 性别决定系统，而白蚁则普遍演化为 **XX/XY** 及其衍生的多重性染色体体系<sup>[10,11]</sup>。Fraser 等（2024）的比较基因组与转录组研究发现，纳塔尔大白蚁（*Macrotermes natalensis*）的 X 染色体体积庞大、高度分化且具有典型的剂量补偿效应，但其 X 染色体与德国小蠊的 X 染色体**并非同源**，证明白蚁演化历程中发生过**性染色体更替（sex chromosome turnover）**事件；相比之下，部分其他白蚁物种的性染色体分化程度较低，可能属于演化上更年轻的新生性染色体<sup>[11]</sup>。

### 3.2 雄性减数分裂多重性染色体易位环/链与理论争论

白蚁细胞遗传学最具特色的现象，是雄性减数分裂中**永久性性连锁相互易位复合体**的广泛存在**（sex-linked translocation rings/chains，又称 permanent segmental interchange complexes）**。1977 年，Syren 与 Luykx 率先在施瓦茨楹白蚁（*Incisitermes schwarzi*）中发现这一结构<sup>[6]</sup>，随后在楹白蚁属（*Incisitermes*）、木白蚁属（*Kalotermes*）、新白蚁属（*Neotermes*）、散白蚁属（*Reticulitermes*）以及众多澳大利亚、欧洲与新热带白蚁类群中被反复证实，系多次独立演化产物<sup>[7,9,10]</sup>。

其细胞遗传学机制与遗传后果如下：

- **多重性染色体级联扩张**：当常染色体与 X 或 Y 染色体发生相互易位（reciprocal translocation）时，原本自由分离的常染色体被纳入性连锁体系，形成 X<sub>1</sub>X<sub>2</sub>Y 或 X<sub>1</sub>X<sub>2</sub>Y<sub>1</sub>Y<sub>2</sub> 等多重性染色体系统<sup>[10]</sup>。随多轮易位不断累积，在施瓦茨楹白蚁等极端物种的雄性减数分裂中期 I，参与易位的染色体不再两两配对形成二价体，而是首尾相连形成包含 **12 条、14 条乃至 16 条以上染色体**的巨大环状或链状多价体——意味着基因组中近半数染色体均被直接连锁至性别决定区<sup>[6,8]</sup>。

- **交替分离与“永久易位杂合性”**：雄性减数分裂时，易位环/链通过高度有序的**交替分离（alternate segregation）**，将全部 X 系列染色体与全部 Y 系列染色体分别整体拉向两极，产生两类平衡配子（仅含 X 组或仅含 Y 组）。Luykx（1981）通过性连锁酯酶位点直接验证了这种与易位杂合性绑定的遗传模式<sup>[8]</sup>，这种性连锁遗传机制在功能上高度类似植物月见草属（*Oenothera*）的永久易位杂合体。

- **理论争论：真社会性起源的驱动力还是近交副产物？** 易位链一经发现即引发了长达数十年的演化理论辩论。Luykx 与 Syren（1979）及 Lacy（1980）曾提出著名的**“性连锁亲缘不对称假说”**：由于大量常染色体连锁至性染色体，雄性将整套 Y 连锁基因传给所有儿子、将整套 X 连锁基因传给所有女儿，从而在二倍体白蚁中造成“同性手足亲缘度高于异性手足”（类似膜翅目单双倍体）的遗传不对称，可能促进了白蚁真社会性起源<sup>[7,30]</sup>。然而，后续系统发育与理论模型（如 Crozier & Luykx 1985; Roisin 2001）对这一假说提出了有力反驳：首先，大型易位链在系统发育树上呈零散分布，系多次独立派生的产物，并非所有基部白蚁的祖先状态；其次，即便存在同性高亲缘度，它也会同时降低对异性同胞的亲缘度，且在两性共同充当工蚁与兵蚁的白蚁群体中难以普遍驱动利他行为<sup>[31]</sup>。当前主流共识认为，性连锁易位链并非真社会性起源的初始推手，而更可能是白蚁群体经历频繁**同胞近交（通过补充生殖蚁）后的次生适应**——通过在雄性后代中跨代锁定大片段基因组的永久杂合状态，有效缓冲高强度近交带来的近交衰退<sup>[6,8,31]</sup>。

（注：除染色体易位外，白蚁还多次独立演化出条件性孤雌生殖继位体系 AQS，详见社会结构、品级与生活史篇<sup>[12]</sup>。）

## 四、表观遗传、非编码调控与 RNAi 功能验证 {#sec-4}

### 4.1 昆虫界罕见的高水平 CpG DNA 甲基化与可变剪接

昆虫纲中 DNA 甲基化系统的保留程度差异巨大。黑腹果蝇（*Drosophila melanogaster*）已丢失经典的 *Dnmt1* 与 *Dnmt3* 甲基转移酶，几乎不存在经典的基因体 CpG 甲基化；而白蚁完整保留了 *Dnmt1*/*Dnmt3* 酶系，并拥有昆虫中已知最高水平之一的**基因体内（intragenic）CpG DNA 甲基化**<sup>[13,14]</sup>：

- **广泛存在且功能保守**：Glastad 等（2013）在北美散白蚁（*Reticulitermes flavipes*）与台湾乳白蚁（*Coptotermes formosanus*）的表达基因中检测到强烈的 CpG 甲基化信号，且优先靶向普遍高表达、演化保守的管家基因<sup>[13]</sup>。2026 年对隐尾蠊的基因组分析表明，这种双峰式基因体 CpG 甲基化格局在白蚁的姐妹群（隐尾蠊）中即已确立<sup>[26]</sup>。

- **品级/性别特异性差异甲基化与可变剪接耦合**：在内华达动白蚁（*Zootermopsis nevadensis*）全基因组重亚硫酸盐测序中，Terrapon 等（2014）与 Glastad 等（2016）证实其基因体具极高甲基化水平，且不同品级与性别间存在显著的差异甲基化区域（DMR）<sup>[1,14]</sup>。更重要的是，品级差异甲基化基因显著更易发生**选择性剪接（alternative splicing）**，并在发育调控相关功能、转录因子结合位点与 microRNA 调控特征方面显著富集，表明 DNA 甲基化主要通过协同调控外显子可变剪接来精细塑造不同品级的转录本亚型<sup>[1,14]</sup>。

### 4.2 激素–营养调控轴与 RNAi 基因功能实证

随着显微注射与饲喂双链 RNA（dsRNA）技术在白蚁中的成熟，研究者已利用 **RNA 干扰（RNAi）** 直接敲降关键候选基因，从因果层面验证了保幼激素（JH）及其保守的 MEKRE93 变态调控通路<sup>[16,17]</sup>、蜕皮激素（20E）、营养感知与性别决定通路在品级分化中的核心作用：

| 目标基因/通路 | 研究物种 | 生理/调控角色 | RNAi 敲降表型与实证结论 | 参考文献 |
| --- | --- | --- | --- | --- |
| 六聚体贮藏蛋白（*Hex-1*, *Hex-2*） | 北美散白蚁（*Reticulitermes flavipes*） | 受 JH 诱导的贮藏蛋白，充当兵蚁分化的负调控制动 | 沉默 *Hex-1*/*Hex-2* 导致工蚁向兵蚁分化率显著飙升，证实其维持高比例工蚁劳动力的“维持现状”机制 | Zhou et al. (2006) *PNAS*<sup>[15]</sup> |
| JH 受体基因（*Methoprene-tolerant, Met*） | 内华达动白蚁（*Zootermopsis nevadensis*） | 保幼激素核受体（MEKRE93 通路起点） | 敲降 *Met* 显著抑制兵蚁特异性形态建成（大颚伸长与头壳膨大受阻），证实 JH 经由 *Met* 直接驱动兵蚁形态分化 | Masuoka et al. (2015) *Insect Biochem. Mol. Biol.*<sup>[32]</sup> |
| 蜕皮激素信号通路 | 内华达动白蚁（*Zootermopsis nevadensis*） | 20-羟基蜕皮酮（20E）下游调控 | 干扰蜕皮激素信号阻断兵蚁特有的头壳骨化与色素沉积，表明 JH 与 20E 协同完成兵蚁形态建成与表皮成熟 | Masuoka & Maekawa (2016) *FEBS Lett.*<sup>[33]</sup> |
| TGF-β 信号通路相关基因 | 内华达动白蚁（*Zootermopsis nevadensis*） | 营养与生长发育信号桥梁 | 前兵蚁蜕皮前头部高表达；RNAi 敲降导致高致死率或阻断 JH 诱导的前兵蚁蜕皮，证实其介导激素信号向品级蜕皮的转化 | Masuoka et al. (2018) *PLOS Genetics*<sup>[34]</sup> |
| 尿酸氧化酶基因（*RsUAOX*） | 栖北散白蚁（*Reticulitermes speratus*） | 王室特异性尿酸氮回收催化酶 | 敲降 *RsUAOX* 显著削弱成熟蚁后的产卵与繁殖能力，证实王室对氮素回收的代谢垄断支撑其高繁殖力 | Konishi et al. (2023) *Proc. R. Soc. B*<sup>[35]</sup> |
| 性别决定基因 *Doublesex*（*RsDsx*） | 栖北散白蚁（*Reticulitermes speratus*） | 雄性特异性表达的性别分化转录因子 | dsRNA 敲降与结合位点预测相结合，鉴定出受 *RsDsx* 调控的雄性精子发生与长寿相关靶基因（包括 *piwi* 等候选基因） | Fujiwara, Miyazaki & Maekawa (2024) *PLOS ONE*<sup>[36]</sup> |

此外，在**卵黄原蛋白（Vitellogenin, Vg）**演化上，Yaguchi 等（2023）发现栖北散白蚁的 4 个 *Vg* 基因分化为 *RsVg1–3* 与 *RsVg4* 两支：*RsVg1–3* 在高繁殖力蚁后中高表达，而 *RsVg4* 则特异高表达于不育工蚁、若虫与有翅成虫的头部及腹部脂肪体，显示基因重复后转向非繁殖品级功能的“新功能化”<sup>[19]</sup>；Korb 等（2021）则将跨社会昆虫解耦寿命与繁殖力的下游重塑模块概括为 **TI-J-LiFe 网络（TOR/IIS–JH–Lifespan and Fecundity）**<sup>[18]</sup>。

## 五、基因组大小演化、转座子动态与水平基因转移辨析 {#sec-5}

### 5.1 基因组精简与转座子（TEs）的爆发与清除

将独居蜚蠊（德国小蠊约 2.0 Gb、东方蜚蠊约 2.88 Gb）与现生白蚁（**0.48–1.71 Gb**，均值约 0.87 Gb）及姐妹群隐尾蠊（0.82–1.19 Gb）并置比较，可以清晰勾勒出两条截然不同的基因组大小演化规律<sup>[1,2,3,24,26]</sup>：

1. **向食木与社会性过渡时的整体精简**：白蚁与隐尾蠊的基因组普遍比独居杂食蜚蠊小一半以上，反映出食性特化与隐蔽巢居伴随的基因家族收缩与基因组精简<sup>[22,26]</sup>。

2. **白蚁内部由转座子驱动的双向波动**：白蚁内部基因组大小仍存在超过三倍的变异（从内华达动白蚁等 ~0.48–0.56 Gb 到部分高等食土白蚁超过 1.7 Gb）<sup>[24]</sup>。Liu 等（2025）对 47 个蜚蠊目基因组的回归分析证实，**转座子（TEs）占比解释了白蚁基因组大小变异的 90.9%（R**<sup>2</sup> **= 0.909, p < 10**<sup>-6</sup>**）**，且白蚁科派生支系（除去大白蚁亚科等基部亚科）伴随着食土习性的兴起发生了显著的基因组与基因数扩张<sup>[24]</sup>。同时，Post 等（2023）与 Qiu 等（2023）的高质量长读长研究表明，不同白蚁支系的转座子丰度与 DNA 甲基化水平呈负相关，并表现出支系特异性波动，暗示白蚁演化历程中持续存在转座子扩张与表观遗传抑制之间的“军备竞赛”<sup>[29,37]</sup>。

### 5.2 水平基因转移（HGT）的实证与辨析

在白蚁高度依赖微生物消化的背景下，学界曾长期关注**水平基因转移（Horizontal Gene Transfer, HGT）**在白蚁基因组演化中的角色。现有分子证据要求我们严格区分**白蚁宿主基因组**与**肠道共生原生生物/细菌基因组**两个完全不同的层面：

- **宿主内源 GHF9 纤维素酶并非细菌 HGT**：1998 年白蚁自身编码的 GHF9 内切-β-1,4-葡聚糖酶被发现时，曾有猜测认为其源自肠道细菌的水平基因转移。但 Lo、Watanabe 与 Sugimura（2003）跨两侧对称动物的系统发育分析明确证伪了这一猜测：白蚁、蜚蠊、甲壳类乃至软体动物的 GHF9 纤维素酶聚为单系且保留典型的真核内含子/外显子结构，证明其是**两侧对称动物共同祖先即已拥有的古老内源基因**，而非白蚁从肠道细菌捕获的 HGT 产物<sup>[38]</sup>。

- **肠道共生体系内部存在高频 HGT**：与白蚁宿主基因组的高度保守形成鲜明对比，白蚁后肠共生微生物内部确实存在丰富的水平基因转移。例如，低等白蚁后肠厌氧鞭毛虫（如副基体门）的纤维素酶基因中，部分糖苷水解酶家族（如 GHF5、GHF7 等相关谱系）提供了由原核生物向真核鞭毛虫转移、或在不同肠道细菌支系间转移的证据；而在木食性高等白蚁（高砂象白蚁 *Nasutitermes takasagoensis*）后肠中，Tokuda 等（2018）也证实负责木聚糖降解的螺旋体（*Treponema*）部分 GH11 木聚糖酶基因源自纤维杆菌门与厚壁菌门的水平基因转移<sup>[39]</sup>。因此，在讨论白蚁消化系统的水平基因转移时，核心发生舞台位于**后肠微生物群落（鞭毛虫与细菌）**而非白蚁宿主的核基因组本身。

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
