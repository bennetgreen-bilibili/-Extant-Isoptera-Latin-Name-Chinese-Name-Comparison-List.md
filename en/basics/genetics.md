---
layout: default
title: Termite Genomics, Chromosomes and Epigenetics
description: "An overview of termite genome sequencing milestones and comparative genomics, evolution of chemosensory and immune gene families, karyotypes and male meiotic sex-chromosome translocation chains, DNA methylation and RNAi caste regulation, and transposable elements and horizontal gene transfer."
lang: en
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [termites, genomics, chromosomes, translocation chains, epigenetics, DNA methylation, RNAi, transposable elements]
permalink: /en/basics/genetics/
---

# Termite Basics: Genomics, Chromosomes and Epigenetics

<p class="muted">← Back to <a href="{{ site.base_url }}/en/basics/">Termite Basics Index</a>.</p>

<ul class="basics-toc">
  <li><a href="#sec-1">1. Genome Sequencing Milestones and Comparative Genomics Overview</a></li>
  <li><a href="#sec-2">2. Gene Family Expansion, Contraction and Social Evolution</a></li>
  <li><a href="#sec-3">3. Karyotypes and Sex-Chromosome Translocation Chains</a></li>
  <li><a href="#sec-4">4. Epigenetics, Non-Coding Regulation and RNAi Functional Validation</a></li>
  <li><a href="#sec-5">5. Genome Size Evolution, Transposable Element Dynamics and Horizontal Gene Transfer</a></li>
  <li><a href="#sec-6">References</a></li>
</ul>

## 1. Genome Sequencing Milestones and Comparative Genomics Overview {#sec-1}

Since the publication of the first termite reference genome in 2014, termite genomics has progressed from early short-read drafts to long-read chromosome-level assemblies and large-scale cross-family comparisons. These milestone genomes span one-piece lower termites, the transitional family Heterotermitidae, and fungus-growing and soil-feeding higher termites, forming a complete evolutionary comparative series alongside the sister woodroach genus *Cryptocercus* and solitary cockroaches such as the German cockroach (*Blattella germanica*, ~2.0 Gb) and the Oriental cockroach (*Blatta orientalis*, ~2.88 Gb)<sup>[1,2,3,4,5,23,24,25,26]</sup>.

| Species / Dataset | Family & Evolutionary / Social Position | Publication & Journal | Assembly Level & Genome Size | Predicted Protein-Coding Genes | Key Genomic Findings |
| --- | --- | --- | --- | --- | --- |
| Dampwood termite / *Zootermopsis nevadensis* | Archotermopsidae; lower termite, one-piece nester, highly plastic pseudergates | Terrapon et al. (2014) / *Nature Communications*<sup>[1]</sup> | Short-read draft; est. ~562 Mb (assembled ~491 Mb) | ~15,100 | **First termite reference genome**; expansion and king-upregulation of male reproductive genes; diversification of chemoreceptor families; high DNA methylation and caste-biased alternative splicing |
| Fungus-growing termite / *Macrotermes natalensis* | Termitidae (Macrotermitinae); higher termite, fungus-growing, terminally sterile true workers | Poulsen et al. (2014) / *PNAS*<sup>[2]</sup> | Short-read draft; est. ~1.3 Gb (assembled ~1.17–1.31 Gb) | ~16,310 | **First higher termite genome**; analyzed jointly with the symbiotic fungus *Termitomyces* and caste-specific gut metagenomes, together encompassing 111/128 known glycoside hydrolase families |
| Drywood termite / *Cryptotermes secundus* | Kalotermitidae; drywood one-piece nester, simple colonies | Harrison et al. (2018) / *Nature Ecology & Evolution*<sup>[3]</sup> | Short-read (upgraded to PacBio HiFi in 2023); ~1.0–1.3 Gb | ~13,170–18,036 | Compared with ~2.0 Gb *Blattella germanica* and 16 other insects, showing that the origin of termite eusociality involved rapid adaptive evolution of pheromone synthesis/perception genes, regulatory remodeling, and TE dynamics |
| Formosan subterranean termite / *Coptotermes formosanus* | Heterotermitidae; subterranean separate-piece nester, major global structural pest | Itakura et al. (2020) / *Journal of Asia-Pacific Entomology*<sup>[4]</sup> | Draft (CopFor1.0); ~876 Mb | ~12,983 | First *C. formosanus* draft genome, highlighting pyruvate dehydrogenase complex (PDC) and energy metabolism gene features |
| Japanese subterranean termite / *Reticulitermes speratus* | Heterotermitidae; transitional lower-to-higher lineage with AQS | Shigenobu et al. (2022) / *PNAS*<sup>[5]</sup> | High-quality draft; assembled ~881 Mb (flow cytometry est. ~1.0 Gb) | ~15,591 | Integrated genome, multi-caste transcriptomes, and methylomes revealing that **tandem gene duplicates** (lipocalins, cellulases, lysozymes, GGPP synthases, and termite-specific genes) drive caste specialization |
| European subterranean termite / *Reticulitermes lucifugus* | Heterotermitidae; subterranean separate-piece nester with AQS | Martelossi et al. (2023) / *Insect Molecular Biology*<sup>[23]</sup> | Illumina short-read draft; 811 Mb (N50 = 0.04 Mb) | — | European *Reticulitermes* genomic resource widely used in cross-species comparisons of *Cryptocercus* and the sex-determination gene *Doublesex* |
| **47 Blattodea genomes dataset** (45 termites + *Cryptocercus* + *Blatta orientalis*) | Covers 11/13 termite families and 12/18 Termitidae subfamilies | Liu et al. (2025) / *Nature Communications*<sup>[24]</sup> | ONT long-read + Omni-C/Hi-C (22 near-chromosome-level); termites 0.481–1.706 Gb | Termites 13,939–26,016 (median BUSCO 99.4%) | Demonstrated strong positive correlation between termite genome size and TE content (R<sup>2</sup>=0.909); genome and gene-number expansion in derived Termitidae clades closely coincides with the origin of soil feeding |
| Chinese subterranean termite / *Reticulitermes chinensis* | Heterotermitidae; major architectural and forestry pest in China | Yue et al. (2026) / *Scientific Data*<sup>[25]</sup> | PacBio + Hi-C **chromosome-level** (21 pseudochromosomes, 94% anchored); 1.02 Gb (N50 = 47.29 Mb) | 23,733 (BUSCO 97.6%) | High-continuity chromosome-level reference genome for *Reticulitermes*, with 48.74% repetitive sequence content |
| North American & Asian woodroaches / *Cryptocercus punctulatus* & *C. meridianus* | Cryptocercidae; sister group to termites (biparental wood-feeding cockroaches) | Jones, Mikhailova et al. (2026) / *Genome Biology and Evolution*<sup>[26]</sup> | ONT + Hi-C near-chromosome-level; *C. punctulatus* 1.189 Gb, *C. meridianus* 0.820 Gb | 18,688 / 15,909 (BUSCO >99.5%) | Confirmed that genome streamlining, ionotropic receptor contraction, bimodal gene-body CpG methylation, and relaxed selection (elevated dN/dS) all **predated termite eusociality**, beginning at the woodroach stage |

The 2014 *Zootermopsis nevadensis* and *Macrotermes natalensis* genomes anchored the two ends of the termite social complexity spectrum<sup>[1,2,20]</sup>. In 2025–2026, large-scale long-read chromosome-level assemblies (the 47 Blattodea genomes, two *Cryptocercus* species, and cross-lineage woodroach–termite comparisons) revised many earlier inferences: several genomic features previously attributed to eusociality itself (such as genome reduction, chemoreceptor contraction, and loss of certain immune genes) had already occurred in the subsocial wood-feeding common ancestor (*Cryptocercus* stage). The core genetic innovations following the transition to eusociality instead centered on locking in strict monogamy, reprogramming caste regulatory networks, and tandem gene duplication<sup>[5,22,24,26]</sup>.

## 2. Gene Family Expansion, Contraction and Social Evolution {#sec-2}

### 2.1 Chemosensory Gene Contraction and Targeted Specialization: Divergence from Hymenoptera

Chemical communication is the lifeblood of large insect societies, yet termites and social Hymenoptera (ants and bees) followed sharply divergent evolutionary trajectories in their chemosensory gene families:

- **The cockroach–termite Ionotropic Receptor (IR) pattern**: In the generalist solitary German cockroach (*Blattella germanica*), Robertson et al. (2018) uncovered the largest chemosensory gene repertoire known in arthropods—up to 431 gustatory receptors (GRs) and **at least 897 Ionotropic Receptors (IRs, including 604 intact genes)**, alongside a relatively modest 123 odorant receptors (ORs)<sup>[27]</sup>. By contrast, woodroaches and termites entering enclosed wood-feeding habitats (e.g., *Zootermopsis nevadensis* retaining only ~150 IRs) underwent marked overall **contraction** of IRs and GRs, reflecting the ecological shift from omnivory to obligate xylophagy and cryptic nesting<sup>[1,3,26,27]</sup>.

- **Targeted specialization of social communication genes**: Despite having fewer total chemoreceptors than *Blattella germanica*, termites show strong positive selection and caste-biased expression in specific **IR subfamilies**, **lipocalins**, **odorant-binding proteins (OBPs)**, and pheromone-biosynthesis enzymes dedicated to recognizing nestmate cuticular hydrocarbons (CHCs), royal pheromones, and trail pheromones<sup>[1,3,5]</sup>. This provides a striking contrast of molecular evolutionary divergence against ants, which detect CHCs through massive expansion of **odorant receptors (ORs)** (especially the 9-exon subfamily)<sup>[3,27]</sup>.

### 2.2 Contraction of Individual Immunity Genes and Social Immunity Compensation

He et al. (2021) compared genomes and transcriptomes across 18 solitary, subsocial, and eusocial cockroaches and termites, finding that key transitions in termite eusocial evolution were accompanied by **reduced diversity in individual immune gene families**<sup>[21]</sup>. While core immune signaling pathways (IMD, Toll, JNK, JAK-STAT) remain largely intact, effector antimicrobial peptides declined noticeably—the loss of the antifungal peptide ***drosomycin*** even traces back to the common ancestor of *Cryptocercus* and termites<sup>[21]</sup>. Combined with behavioral and expression analyses, this indicates that termites partially replaced costly individual innate immune redundancy with colony-level **social immunity** (see the Termitophiles, Symbionts and Natural Enemies chapter for behavioral and effector mechanisms)<sup>[21]</sup>.

### 2.3 Tandem Gene Duplication, Aflagellate Sperm and Strict Monogamy Lock-in

- **Tandem duplicates driving caste functional innovation**: Detailed analysis of *Reticulitermes speratus* by Shigenobu et al. (2022) revealed that numerous closely linked **tandem gene duplicates** evolved highly divergent caste- and tissue-specific expression profiles, encompassing lipocalins (chemical communication), endogenous cellulases (digestion and trophallaxis), lysozymes (egg recognition and social immunity), geranylgeranyl pyrophosphate (GGPP) synthases (soldier frontal gland chemical defense), and termite-specific novel genes expressed specifically in queen ovarian accessory glands—demonstrating that subfunctionalization and neofunctionalization following tandem duplication are major engines of caste specialization<sup>[5]</sup>.

- **Stepwise loss of sperm flagellar genes and strict monogamy**: A large-scale comparative genomic study published in *Science* by Cui et al. (2026), spanning solitary cockroaches, woodroaches, and diverse termites, demonstrated that once strict monogamy eliminated sperm competition, genes encoding sperm flagellar assembly and axonemal motility underwent **stepwise loss**: the most basal extant termite, *Mastotermes darwiniensis*, still retains a subset of these genes and produces weakly motile multiflagellate sperm bearing ~100 flagella, whereas all remaining termite lineages evolved completely **aflagellate, immotile sperm**, irreversibly locking in strict monogamy at the genetic and physiological levels<sup>[22]</sup>.

### 2.4 Longevity, DNA Repair and Transposon-Defense Genes

Regarding the anti-aging genomic mechanisms of long-lived kings and queens, beyond high expression of antioxidant systems such as superoxide dismutase, catalase, and peroxiredoxins, studies of higher termites such as *Macrotermes bellicosus* show that reproductives maintain high somatic expression of **piRNA pathway genes (such as** ***piwi*** **and** ***ago3*** **)** and DNA repair genes, strongly suppressing genomic damage from transposable element (TE) activation over lifespans exceeding one to two decades. By contrast, short-lived foraging major workers exhibit pronounced TE derepression and expression surges as they age<sup>[28,29]</sup>.

## 3. Karyotypes and Sex-Chromosome Translocation Chains {#sec-3}

### 3.1 Karyotype Diversity and XX/XY Sex-Chromosome Turnover

According to the *Blattodea Karyotype Database* (Jankásek et al., 2021), covering 229 Blattodea species and 355 populations (including **91 termite species and 146 populations**), termite diploid chromosome numbers vary dramatically from **2n = 22** up to **2n = 96–98** in the basal genus *Mastotermes*<sup>[10]</sup>. Overall, termites display a pronounced **"variable in lower, conserved in higher"** pattern: lower termites such as Kalotermitidae have undergone frequent Robertsonian fusions/fissions and multiple translocations, producing highly variable karyotypes even within genera and species; conversely, Heterotermitidae/Rhinotermitidae and Termitidae have highly conserved karyotypes, with most species stabilized around **2n = 42** (predominantly simple XX/XY or small sex-linked translocation complexes)<sup>[9,10]</sup>.

In sex determination, most solitary cockroaches and woodroaches (*Cryptocercus*) retain the ancestral **XX/X0** system, whereas termites generally evolved **XX/XY** and derived multiple sex-chromosome systems<sup>[10,11]</sup>. Comparative genomic and transcriptomic work by Fraser et al. (2024) revealed that the X chromosome of *Macrotermes natalensis* is large, highly differentiated, and exhibits classic dosage compensation, yet is **non-homologous** to the X chromosome of *Blattella germanica*, proving that **sex chromosome turnover** occurred during termite evolution; by contrast, some other termite species show lower sex-chromosome differentiation, likely representing evolutionarily younger neo-sex chromosomes<sup>[11]</sup>.

### 3.2 Male Meiotic Sex-Linked Translocation Rings/Chains and Theoretical Debates

The most distinctive cytogenetic feature of termites is the widespread occurrence in male meiosis of **permanent sex-linked reciprocal translocation complexes (sex-linked translocation rings/chains, or permanent segmental interchange complexes)**. First discovered in *Incisitermes schwarzi* by Syren and Luykx in 1977<sup>[6]</sup>, such structures have since been repeatedly confirmed across *Incisitermes*, *Kalotermes*, *Neotermes*, *Reticulitermes*, and numerous Australian, European, and Neotropical lineages as products of multiple independent evolutionary origins<sup>[7,9,10]</sup>.

Their cytogenetic mechanics and genetic consequences include:

- **Cascade expansion of multiple sex chromosomes**: When an autosome undergoes reciprocal translocation with an X or Y chromosome, previously independently assorting autosomes become incorporated into the sex-linked system, creating multiple sex-chromosome systems such as X<sub>1</sub>X<sub>2</sub>Y or X<sub>1</sub>X<sub>2</sub>Y<sub>1</sub>Y<sub>2</sub><sup>[10]</sup>. Through successive rounds of translocation, at male metaphase I in extreme species like *Incisitermes schwarzi*, chromosomes no longer pair as bivalents but link end-to-end into massive multivalent rings or chains of **12, 14, or even 16+ chromosomes**—directly linking nearly half of the genome to the sex-determining region<sup>[6,8]</sup>.

- **Alternate segregation and "permanent translocation heterozygosity"**: During male meiosis, translocation rings/chains undergo highly ordered **alternate segregation**, pulling all X-series chromosomes to one pole and all Y-series chromosomes to the other to yield two balanced gamete types (X-only or Y-only). Luykx (1981) directly verified this inheritance mode tied to translocation heterozygosity using sex-linked esterase loci<sup>[8]</sup>, functionally resembling the permanent translocation heterozygosity of evening primroses (*Oenothera*).

- **Theoretical debate: driver of eusociality or byproduct of inbreeding?** The discovery of translocation chains sparked decades of evolutionary debate. Luykx and Syren (1979) and Lacy (1980) proposed the famous **"sex-linked relatedness asymmetry hypothesis"**: because many autosomes are linked to sex chromosomes, a male transmits his entire Y-linked set to all sons and his entire X-linked set to all daughters, creating higher relatedness among same-sex siblings than opposite-sex siblings in diploid termites (analogous to hymenopteran haplodiploidy) and potentially promoting eusociality<sup>[7,30]</sup>. However, subsequent phylogenetic and theoretical analyses (e.g., Crozier & Luykx 1985; Roisin 2001) mounted strong refutations: first, large translocation chains are scattered across the phylogeny as multiple independent derivations rather than the ancestral state of all basal termites; second, heightened same-sex relatedness simultaneously lowers relatedness to opposite-sex siblings, making it difficult to drive altruism broadly in colonies where both sexes serve as workers and soldiers<sup>[31]</sup>. The prevailing consensus is that sex-linked translocation chains were not the initial trigger of eusociality, but rather a **secondary adaptation to frequent sibling inbreeding** (via secondary reproductives)—locking large genomic regions in permanent heterozygosity across generations in males to buffer inbreeding depression<sup>[6,8,31]</sup>.

(Note: Beyond chromosomal translocations, termites also repeatedly and independently evolved conditional asexual queen succession [AQS]; see the Colony Structure, Castes and Life History chapter<sup>[12]</sup>.)

## 4. Epigenetics, Non-Coding Regulation and RNAi Functional Validation {#sec-4}

### 4.1 Unusually High Intragenic CpG DNA Methylation and Alternative Splicing

Retention of DNA methylation machinery varies widely across Insecta. *Drosophila melanogaster* has lost the canonical *Dnmt1* and *Dnmt3* methyltransferases and virtually lacks classical gene-body CpG methylation, whereas termites retain the complete *Dnmt1*/*Dnmt3* enzymatic repertoire and possess among the highest levels of **intragenic (gene-body) CpG DNA methylation** known in insects<sup>[13,14]</sup>:

- **Widespread and evolutionarily conserved**: Glastad et al. (2013) detected strong CpG methylation signals in expressed genes of *Reticulitermes flavipes* and *Coptotermes formosanus*, preferentially targeting ubiquitously expressed, evolutionarily conserved housekeeping genes<sup>[13]</sup>. The 2026 *Cryptocercus* genome analyses demonstrated that this bimodal gene-body CpG methylation landscape was already established in the sister woodroach lineage<sup>[26]</sup>.

- **Caste-/sex-specific differential methylation coupled to alternative splicing**: Whole-genome bisulfite sequencing in *Zootermopsis nevadensis* by Terrapon et al. (2014) and Glastad et al. (2016) confirmed very high gene-body methylation and significant differentially methylated regions (DMRs) across castes and sexes<sup>[1,14]</sup>. Crucially, genes differentially methylated among castes are significantly more prone to **alternative splicing** and are enriched for developmental regulation functions, transcription-factor binding sites, and microRNA regulatory features, indicating that DNA methylation fine-tunes caste-specific transcript isoforms primarily by coordinating exon alternative splicing<sup>[1,14]</sup>.

### 4.2 Hormone–Nutrition Regulatory Axis and RNAi Functional Validation

With the maturation of microinjection and dsRNA feeding protocols in termites, researchers have used **RNA interference (RNAi)** to knock down key candidate genes directly, establishing causal roles for juvenile hormone (JH) and its conserved MEKRE93 metamorphic pathway<sup>[16,17]</sup>, ecdysone (20E), nutrient-sensing, and sex-determination pathways in caste differentiation:

| Target Gene / Pathway | Study Species | Physiological / Regulatory Role | RNAi Knockdown Phenotype & Empirical Conclusion | Reference |
| --- | --- | --- | --- | --- |
| Hexamerin storage proteins (*Hex-1*, *Hex-2*) | *Reticulitermes flavipes* | JH-induced storage proteins acting as negative regulators of soldier differentiation | Silencing *Hex-1*/*Hex-2* caused a dramatic surge in worker-to-soldier differentiation, confirming a "status quo" mechanism maintaining high worker ratios | Zhou et al. (2006) *PNAS*<sup>[15]</sup> |
| JH receptor (*Methoprene-tolerant, Met*) | *Zootermopsis nevadensis* | Juvenile hormone nuclear receptor (initiating the MEKRE93 pathway) | Knockdown of *Met* strongly suppressed soldier-specific morphogenesis (blocking mandible elongation and head capsule enlargement), proving JH acts directly via *Met* to drive soldier differentiation | Masuoka et al. (2015) *Insect Biochem. Mol. Biol.*<sup>[32]</sup> |
| Ecdysone signaling pathway | *Zootermopsis nevadensis* | Downstream regulation of 20-hydroxyecdysone (20E) | Disrupting ecdysone signaling blocked soldier-specific head capsule sclerotization and pigmentation, showing JH and 20E act synergistically for soldier morphogenesis and cuticle maturation | Masuoka & Maekawa (2016) *FEBS Lett.*<sup>[33]</sup> |
| TGF-β signaling pathway genes | *Zootermopsis nevadensis* | Bridge between nutritional and growth/developmental signaling | Highly expressed in the head prior to presoldier molt; RNAi knockdown caused high mortality or blocked JH-induced presoldier molting, confirming mediation of hormonal signals into caste-specific molts | Masuoka et al. (2018) *PLOS Genetics*<sup>[34]</sup> |
| Urate oxidase (*RsUAOX*) | *Reticulitermes speratus* | Royal-specific catalyst for uric acid nitrogen recycling | Knockdown of *RsUAOX* significantly impaired egg-laying and fecundity in mature queens, confirming that royal metabolic monopoly over nitrogen recycling underpins high fecundity | Konishi et al. (2023) *Proc. R. Soc. B*<sup>[35]</sup> |
| Sex-determination gene *Doublesex* (*RsDsx*) | *Reticulitermes speratus* | Male-specifically expressed sexual differentiation transcription factor | Combined dsRNA knockdown and binding-site prediction identified *RsDsx*-regulated male spermatogenesis and longevity-related target genes (including candidates such as *piwi*) | Fujiwara, Miyazaki & Maekawa (2024) *PLOS ONE*<sup>[36]</sup> |

Additionally, in **Vitellogenin (Vg)** evolution, Yaguchi et al. (2023) found that the four *Vg* genes of *Reticulitermes speratus* diverged into *RsVg1–3* and *RsVg4*: while *RsVg1–3* are highly expressed in fecund queens, *RsVg4* is specifically upregulated in the heads and abdominal fat bodies of sterile workers, nymphs, and alates, illustrating post-duplication neofunctionalization toward non-reproductive caste roles<sup>[19]</sup>. Korb et al. (2021) synthesized the downstream remodeling module that decouples lifespan from fecundity across social insects as the **TI-J-LiFe network (TOR/IIS–JH–Lifespan and Fecundity)**<sup>[18]</sup>.

## 5. Genome Size Evolution, Transposable Element Dynamics and Horizontal Gene Transfer {#sec-5}

### 5.1 Genome Streamlining and Transposable Element (TE) Bursts and Purging

Comparing solitary cockroaches (*Blattella germanica* ~2.0 Gb; *Blatta orientalis* ~2.88 Gb) against extant termites (**0.48–1.71 Gb**, mean ~0.87 Gb) and their sister woodroaches *Cryptocercus* (0.82–1.19 Gb) reveals two distinct laws of genome size evolution<sup>[1,2,3,24,26]</sup>:

1. **Overall streamlining during the transition to xylophagy and sociality**: Termite and *Cryptocercus* genomes are generally less than half the size of solitary omnivorous cockroaches, reflecting gene family contraction and genome streamlining accompanying dietary specialization and cryptic nesting<sup>[22,26]</sup>.

2. **Bidirectional TE-driven fluctuation within termites**: Within Isoptera, genome size still varies more than threefold (from ~0.48–0.56 Gb in species like *Zootermopsis nevadensis* to >1.7 Gb in some higher soil-feeding termites)<sup>[24]</sup>. Regression analysis of 47 Blattodea genomes by Liu et al. (2025) proved that **transposable element (TE) content explains 90.9% of genome size variation in termites (R**<sup>2</sup> **= 0.909, p < 10**<sup>-6</sup>**)**, and derived Termitidae lineages (excluding basal subfamilies such as Macrotermitinae) experienced pronounced genome and gene-count expansion coinciding with the rise of soil feeding<sup>[24]</sup>. Meanwhile, high-quality long-read studies by Post et al. (2023) and Qiu et al. (2023) showed that TE abundance negatively correlates with DNA methylation levels and exhibits lineage-specific fluctuations, hinting at an ongoing "arms race" between TE expansion and epigenetic silencing across termite evolution<sup>[29,37]</sup>.

### 5.2 Evidence and Distinctions Regarding Horizontal Gene Transfer (HGT)

Given termites' heavy reliance on microbial digestion, researchers have long investigated the role of **horizontal gene transfer (HGT)** in termite genome evolution. Current molecular evidence requires a strict distinction between the **termite host genome** and the **genomes of gut symbiotic protists and bacteria**:

- **Host endogenous GHF9 cellulases are NOT bacterial HGT**: When termites' own GHF9 endo-β-1,4-glucanase was discovered in 1998, it was initially hypothesized to derive from bacterial HGT. However, phylogenetic analysis across Bilateria by Lo, Watanabe, and Sugimura (2003) decisively refuted this: GHF9 cellulases from termites, cockroaches, crustaceans, and even mollusks form a monophyletic clade retaining typical eukaryotic intron/exon structures, proving they are **ancient endogenous genes inherited from the bilaterian common ancestor**, not HGT acquisitions from gut bacteria<sup>[38]</sup>.

- **Frequent HGT within the gut symbiotic consortium**: In sharp contrast to the conserved host genome, abundant HGT does occur among hindgut microbial symbionts. For instance, among cellulase genes of anaerobic hindgut flagellates (such as Parabasalia) in lower termites, certain glycoside hydrolase families (such as GHF5 and GHF7 lineages) show evidence of prokaryote-to-eukaryote transfer or transfers among gut bacterial clades; in the wood-feeding higher termite *Nasutitermes takasagoensis*, Tokuda et al. (2018) likewise demonstrated that some GH11 xylanase genes in xylan-degrading spirochetes (*Treponema*) originated via HGT from Fibrobacteres and Firmicutes<sup>[39]</sup>. Thus, when discussing HGT in termite digestion, the primary arena is the **hindgut microbial community (flagellates and bacteria)** rather than the termite host nuclear genome itself.

## 6. References {#sec-6}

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
