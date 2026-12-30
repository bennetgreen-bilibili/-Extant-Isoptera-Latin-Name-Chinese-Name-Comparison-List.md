---
layout: default
title: Génomique, chromosomes et épigénétique des termites
description: "Synthèse des jalons du séquençage génomique et de la génomique comparée des termites, de l'évolution des familles géniques chimiosensorielles et immunitaires, des caryotypes et chaînes de translocations des chromosomes sexuels lors de la méiose mâle, de la méthylation de l'ADN, de la régulation des castes par ARNi, ainsi que des éléments transposables et du transfert horizontal de gènes."
lang: fr
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [termites, génomique, chromosomes, chaînes de translocations, épigénétique, méthylation de l'ADN, ARNi, éléments transposables]
permalink: /fr/basics/genetics/
---

# Fondamentaux sur les termites : génomique, chromosomes et épigénétique

<p class="muted">← Retour au <a href="{{ site.base_url }}/fr/basics/">sommaire des fondamentaux</a>.</p>

<ul class="basics-toc">
  <li><a href="#sec-1">1. Jalons du séquençage génomique et panorama de la génomique comparée</a></li>
  <li><a href="#sec-2">2. Expansion, contraction des familles géniques et évolution sociale</a></li>
  <li><a href="#sec-3">3. Caryotypes et chaînes de translocations des chromosomes sexuels</a></li>
  <li><a href="#sec-4">4. Épigénétique, régulation non codante et validation fonctionnelle par ARNi</a></li>
  <li><a href="#sec-5">5. Évolution de la taille du génome, dynamique des transposons et transfert horizontal de gènes</a></li>
  <li><a href="#sec-6">Références</a></li>
</ul>

## 1. Jalons du séquençage génomique et panorama de la génomique comparée {#sec-1}

Depuis la publication du premier génome de référence d'un termite en 2014, la génomique des termites est passée d'ébauches précoces à lectures courtes à des assemblages à l'échelle chromosomique par lectures longues et à des comparaisons interfamiliales massives. Ces génomes jalons couvrent les termites inférieurs de type « monobloc », la famille de transition Heterotermitidae ainsi que les termites supérieurs champignonnistes et humivores, formant une série comparative évolutive complète aux côtés du genre frère de blattes xylophages *Cryptocercus* et de blattes solitaires telles que la blatte germanique (*Blattella germanica*, ~2,0 Gb) et la blatte orientale (*Blatta orientalis*, ~2,88 Gb)<sup>[1,2,3,4,5,23,24,25,26]</sup>.

| Espèce / Jeu de données | Famille et position évolutive / sociale | Publication et revue | Niveau d'assemblage et taille du génome | Gènes codants prédits | Découvertes génomiques clés |
| --- | --- | --- | --- | --- | --- |
| Termite de bois humide / *Zootermopsis nevadensis* | Archotermopsidae ; termite inférieur monobloc, pseudergates très plastiques | Terrapon et al. (2014) / *Nature Communications*<sup>[1]</sup> | Ébauche lectures courtes ; est. ~562 Mb (assemblé ~491 Mb) | ~15 100 | **Premier génome de référence d'un termite** ; expansion et surexpression chez le roi de gènes reproductifs mâles ; diversification des chimiorécepteurs ; forte méthylation de l'ADN et épissage alternatif biaisé selon la caste |
| Termite champignonniste / *Macrotermes natalensis* | Termitidae (Macrotermitinae) ; termite supérieur champignonniste, vrais ouvriers stériles | Poulsen et al. (2014) / *PNAS*<sup>[2]</sup> | Ébauche lectures courtes ; est. ~1,3 Gb (assemblé ~1,17–1,31 Gb) | ~16 310 | **Premier génome de termite supérieur** ; analysé conjointement avec le champignon symbiotique *Termitomyces* et les métagénomes intestinaux par caste, couvrant ensemble 111/128 familles connues de glycoside hydrolases |
| Termite de bois sec / *Cryptotermes secundus* | Kalotermitidae ; bois sec monobloc, colonies simples | Harrison et al. (2018) / *Nature Ecology & Evolution*<sup>[3]</sup> | Lectures courtes (mise à niveau PacBio HiFi en 2023) ; ~1,0–1,3 Gb | ~13 170–18 036 | Comparé à *Blattella germanica* (~2,0 Gb) et 16 autres insectes, montrant que l'origine de l'eusocialité s'accompagne d'une évolution adaptative rapide des gènes de synthèse/perception des phéromones, d'un remodelage régulateur et d'une dynamique des transposons |
| Termite souterrain de Formose / *Coptotermes formosanus* | Heterotermitidae ; souterrain à nid séparé, nuisible structurel mondial majeur | Itakura et al. (2020) / *Journal of Asia-Pacific Entomology*<sup>[4]</sup> | Ébauche (CopFor1.0) ; ~876 Mb | ~12 983 | Première ébauche génomique de *C. formosanus*, axée sur le complexe pyruvate déshydrogénase (PDC) et les gènes du métabolisme énergétique |
| Termite souterrain japonais / *Reticulitermes speratus* | Heterotermitidae ; lignée de transition avec succession asexuée de la reine (AQS) | Shigenobu et al. (2022) / *PNAS*<sup>[5]</sup> | Ébauche haute qualité ; assemblé ~881 Mb (cytométrie en flux ~1,0 Gb) | ~15 591 | Intégration du génome, de transcriptomes multicaste et de méthylomes révélant que les **duplications géniques en tandem** (lipocalines, cellulases, lysozymes, GGPP synthases et gènes propres aux termites) pilotent la spécialisation des castes |
| Termite souterrain européen / *Reticulitermes lucifugus* | Heterotermitidae ; souterrain à nid séparé avec AQS | Martelossi et al. (2023) / *Insect Molecular Biology*<sup>[23]</sup> | Ébauche Illumina lectures courtes ; 811 Mb (N50 = 0,04 Mb) | — | Ressource génomique européenne de *Reticulitermes*, largement utilisée pour les comparaisons avec *Cryptocercus* et le gène de détermination sexuelle *Doublesex* |
| **Jeu de 47 génomes de Blattodea** (45 termites + *Cryptocercus* + *Blatta orientalis*) | Couvre 11/13 familles de termites et 12/18 sous-familles de Termitidae | Liu et al. (2025) / *Nature Communications*<sup>[24]</sup> | Lectures longues ONT + Omni-C/Hi-C (22 quasi-chromosomiques) ; termites 0,481–1,706 Gb | Termites 13 939–26 016 (BUSCO médian 99,4 %) | Forte corrélation positive entre taille du génome et proportion de transposons (R<sup>2</sup>=0,909) ; l'expansion génomique et génique des clades dérivés de Termitidae coïncide étroitement avec l'origine de l'humivorie |
| Termite souterrain chinois / *Reticulitermes chinensis* | Heterotermitidae ; ravageur majeur du bâti et des forêts en Chine | Yue et al. (2026) / *Scientific Data*<sup>[25]</sup> | PacBio + Hi-C **niveau chromosomique** (21 pseudochromosomes, 94 % ancrés) ; 1,02 Gb (N50 = 47,29 Mb) | 23 733 (BUSCO 97,6 %) | Génome de référence chromosomique à haute continuité pour *Reticulitermes*, avec 48,74 % de séquences répétées |
| Blattes xylophages nord-américaine et asiatique / *Cryptocercus punctulatus* & *C. meridianus* | Cryptocercidae ; groupe frère des termites (blattes xylophages à soins biparentaux) | Jones, Mikhailova et al. (2026) / *Genome Biology and Evolution*<sup>[26]</sup> | ONT + Hi-C quasi-chromosomique ; *C. punctulatus* 1,189 Gb, *C. meridianus* 0,820 Gb | 18 688 / 15 909 (BUSCO >99,5 %) | Confirme que la réduction du génome, la contraction des récepteurs ionotropes, la méthylation CpG bimodale des corps géniques et le relâchement sélectif (dN/dS élevé) ont **précédé l'eusocialité**, dès le stade *Cryptocercus* |

Les génomes de 2014 de *Zootermopsis nevadensis* et *Macrotermes natalensis* avaient ancré les deux extrémités du spectre de complexité sociale des termites<sup>[1,2,20]</sup>. En 2025–2026, les assemblages massifs à lectures longues à l'échelle chromosomique (les 47 génomes de Blattodea, deux espèces de *Cryptocercus* et les comparaisons inter-lignées) ont révisé maintes interprétations antérieures : plusieurs traits autrefois attribués à l'eusocialité elle-même (réduction génomique, contraction des chimiorécepteurs, perte de certains gènes immunitaires) s'étaient en réalité déjà produits chez l'ancêtre commun subsocial xylophage (stade *Cryptocercus*). Les innovations génétiques majeures liées à l'eusocialité se sont plutôt concentrées sur le verrouillage de la monogamie stricte, la reprogrammation des réseaux régulateurs de castes et les duplications géniques en tandem<sup>[5,22,24,26]</sup>.

## 2. Expansion, contraction des familles géniques et évolution sociale {#sec-2}

### 2.1 Contraction et spécialisation ciblée des gènes chimiosensoriels : divergence avec les Hyménoptères

La communication chimique est vitale pour les grandes sociétés d'insectes, mais termites et Hyménoptères sociaux (fourmis, abeilles) ont suivi des trajectoires évolutives radicalement opposées pour leurs familles géniques chimiosensorielles :

- **Le schéma des récepteurs ionotropes (IR) chez blattes et termites** : Chez la blatte germanique solitaire et généraliste (*Blattella germanica*), Robertson et al. (2018) ont mis au jour le plus vaste répertoire chimiosensoriel connu chez les arthropodes — 431 récepteurs gustatifs (GR) et **au moins 897 récepteurs ionotropes (IR, dont 604 gènes intacts)**, contre seulement 123 récepteurs olfactifs (OR)<sup>[27]</sup>. À l'inverse, en colonisant des habitats xylophages clos, *Cryptocercus* et les termites (ex. *Zootermopsis nevadensis* ne conservant qu'environ 150 IR) ont subi une nette **contraction** globale des IR et GR, reflet du passage de l'omnivorie à la xylophagie stricte et à la nidification cryptique<sup>[1,3,26,27]</sup>.

- **Spécialisation ciblée des gènes de communication sociale** : Malgré un nombre total de récepteurs inférieur à celui de *Blattella germanica*, les termites présentent une forte sélection positive et une expression biaisée par caste dans certaines **sous-familles d'IR**, les **lipocalines**, les **protéines de liaison aux odorants (OBP)** et les enzymes de biosynthèse des phéromones, dédiées à la reconnaissance des hydrocarbures cuticulaires (CHC) coloniaux, des phéromones royales et des phéromones de piste<sup>[1,3,5]</sup>. Cela contraste nettement avec les fourmis, qui perçoivent les CHC grâce à une expansion massive des **récepteurs olfactifs (OR)** (notamment la sous-famille à 9 exons)<sup>[3,27]</sup>.

### 2.2 Contraction des gènes d'immunité individuelle et compensation par l'immunité sociale

He et al. (2021) ont comparé les génomes et transcriptomes de 18 espèces de blattes et termites solitaires, subsociaux et eusociaux, montrant que les étapes clés de l'eusocialité chez les termites se sont accompagnées d'une **contraction de la diversité des gènes d'immunité individuelle**<sup>[21]</sup>. Si les voies de signalisation immunitaires centrales (IMD, Toll, JNK, JAK-STAT) restent conservées, les peptides antimicrobiens effecteurs ont nettement diminué — la perte du peptide antifongique ***drosomycin*** remonte même à l'ancêtre commun de *Cryptocercus* et des termites<sup>[21]</sup>. Combinées aux analyses comportementales et transcriptionnelles, ces données indiquent que les termites ont partiellement remplacé la redondance coûteuse de l'immunité innée individuelle par une **immunité sociale** à l'échelle de la colonie (voir le chapitre Termitophiles, symbiotes et ennemis naturels)<sup>[21]</sup>.

### 2.3 Duplications en tandem, spermatozoïdes aflagellés et verrouillage de la monogamie stricte

- **Les duplications en tandem, moteurs d'innovation fonctionnelle des castes** : L'analyse fine de *Reticulitermes speratus* par Shigenobu et al. (2022) révèle que de nombreux **paralogues dupliqués en tandem** étroitement groupés sur les chromosomes ont acquis des profils d'expression fortement différenciés selon la caste et le tissu — lipocalines (communication chimique), cellulases endogènes (digestion et trophallaxie), lysozymes (reconnaissance des œufs et immunité sociale), GGPP synthases (défense chimique de la glande frontale des soldats) et gènes nouveaux propres aux termites exprimés dans les glandes accessoires ovariennes de la reine — prouvant que la sous-fonctionnalisation et la néofonctionnalisation après duplication en tandem alimentent la spécialisation des castes<sup>[5]</sup>.

- **Perte par paliers des gènes flagellaires spermatiques et monogamie stricte** : L'étude comparative publiée dans *Science* par Cui et al. (2026), couvrant blattes solitaires, blattes xylophages et divers termites, démontre qu'après la disparition de la compétition spermatique sous monogamie stricte, les gènes d'assemblage du flagelle et de motilité axonémale ont subi une **perte par paliers** : l'espèce la plus basale, *Mastotermes darwiniensis*, conserve encore une partie de ces gènes et produit des spermatozoïdes multiflagellés (~100 flagelles) faiblement mobiles, tandis que toutes les autres lignées ont évolué vers des **spermatozoïdes aflagellés et immobiles**, verrouillant de manière irréversible la monogamie stricte sur les plans génétique et physiologique<sup>[22]</sup>.

### 2.4 Gènes de longévité, de réparation de l'ADN et de défense contre les transposons

Concernant les mécanismes génomiques anti-vieillissement des rois et reines longévifs, outre la forte expression des systèmes antioxydants (superoxyde dismutase, catalase, peroxyrédoxines), les travaux sur des termites supérieurs tels que *Macrotermes bellicosus* montrent que les reproducteurs maintiennent une expression somatique élevée des **gènes de la voie piRNA (tels que** ***piwi*** **et** ***ago3*** **)** et de réparation de l'ADN, réprimant efficacement les dommages génomiques liés à l'activation des éléments transposables (TE) durant des vies dépassant une à deux décennies ; à l'inverse, les grands ouvriers fourrageurs à vie courte subissent une dérépression marquée et une flambée d'expression des TE avec l'âge<sup>[28,29]</sup>.

## 3. Caryotypes et chaînes de translocations des chromosomes sexuels {#sec-3}

### 3.1 Diversité caryotypique et renouvellement des chromosomes sexuels XX/XY

Selon la *Blattodea Karyotype Database* (Jankásek et al., 2021), qui recense 229 espèces et 355 populations de Blattodea (dont **91 espèces et 146 populations** de termites), le nombre diploïde de chromosomes varie considérablement, de **2n = 22** jusqu'à **2n = 96–98** chez le genre basal *Mastotermes*<sup>[10]</sup>. Un contraste net **« variable chez les inférieurs, conservé chez les supérieurs »** se dégage : les termites inférieurs (comme les Kalotermitidae) ont subi de fréquentes fusions/fissions robertsoniennes et translocations multiples, engendrant des caryotypes très variables au sein même d'un genre ou d'une espèce ; à l'inverse, les Heterotermitidae/Rhinotermitidae et les Termitidae sont remarquablement conservés, la majorité des espèces se stabilisant autour de **2n = 42** (principalement XX/XY simples ou petits complexes de translocations liés au sexe)<sup>[9,10]</sup>.

Pour la détermination du sexe, la plupart des blattes solitaires et *Cryptocercus* conservent le système ancestral **XX/X0**, tandis que les termites ont généralement évolué vers **XX/XY** et des systèmes multiples dérivés<sup>[10,11]</sup>. Fraser et al. (2024) ont montré que le chromosome X de *Macrotermes natalensis* est volumineux, fortement différencié et doté d'une compensation de dosage classique, mais **non homologue** au chromosome X de *Blattella germanica*, prouvant un **renouvellement des chromosomes sexuels (sex chromosome turnover)** au cours de l'évolution des termites ; d'autres espèces présentent en revanche une différenciation moindre, suggérant des néochromosomes sexuels plus récents<sup>[11]</sup>.

### 3.2 Anneaux/chaînes de translocations liés au sexe lors de la méiose mâle et débats théoriques

La particularité cytogénétique la plus remarquable des termites est la présence répandue, lors de la méiose mâle, de **complexes permanents de translocations réciproques liés au sexe (sex-linked translocation rings/chains ou permanent segmental interchange complexes)**. Découverts chez *Incisitermes schwarzi* par Syren et Luykx en 1977<sup>[6]</sup>, ils ont été confirmés à maintes reprises chez *Incisitermes*, *Kalotermes*, *Neotermes*, *Reticulitermes* et de nombreuses lignées australiennes, européennes et néotropicales, fruit d'origines évolutives indépendantes<sup>[7,9,10]</sup>.

Leurs mécanismes cytogénétiques et conséquences génétiques comprennent :

- **Expansion en cascade de chromosomes sexuels multiples** : Lorsqu'un autosome subit une translocation réciproque avec un chromosome X ou Y, il est intégré au système lié au sexe, créant des systèmes multiples tels que X<sub>1</sub>X<sub>2</sub>Y ou X<sub>1</sub>X<sub>2</sub>Y<sub>1</sub>Y<sub>2</sub><sup>[10]</sup>. Par accumulation successive, à la métaphase I mâle d'espèces extrêmes comme *Incisitermes schwarzi*, les chromosomes ne forment plus de bivalents mais s'assemblent bout à bout en gigantesques multivalents en anneau ou en chaîne de **12, 14, voire plus de 16 chromosomes**, reliant près de la moitié du génome à la région déterminant le sexe<sup>[6,8]</sup>.

- **Ségrégation alternée et « hétérozygotie permanente par translocation »** : Lors de la méiose mâle, ces anneaux/chaînes subissent une **ségrégation alternée** très ordonnée tirant l'ensemble de la série X vers un pôle et toute la série Y vers l'autre, produisant deux types équilibrés de gamètes (uniquement X ou uniquement Y). Luykx (1981) a vérifié ce mode de transmission à l'aide de locus d'estérases liés au sexe<sup>[8]</sup>, rappelant fonctionnellement l'hétérozygotie permanente par translocation des onagres (*Oenothera*).

- **Débat théorique : moteur de l'eusocialité ou sous-produit de la consanguinité ?** Leur découverte a alimenté des décennies de débat. Luykx et Syren (1979) ainsi que Lacy (1980) ont formulé l'**« hypothèse d'asymétrie d'apparentement liée au sexe »** : le mâle transmettant en bloc ses gènes liés à Y à tous ses fils et ceux liés à X à toutes ses filles, il en résulterait chez les termites diploïdes un apparentement plus élevé entre germains de même sexe que de sexe opposé (à l'image de l'haplodiploïdie des Hyménoptères), favorisant l'eusocialité<sup>[7,30]</sup>. Toutefois, les analyses phylogénétiques et théoriques ultérieures (Crozier & Luykx 1985 ; Roisin 2001) ont solidement réfuté cette thèse : d'une part, les grandes chaînes apparaissent de façon dispersée sur l'arbre comme dérivations indépendantes et non comme état ancestral basal ; d'autre part, accroître l'apparentement avec les germains de même sexe diminue symétriquement celui envers le sexe opposé, peinant à promouvoir l'altruisme dans des colonies où les deux sexes fournissent ouvriers et soldats<sup>[31]</sup>. Le consensus actuel y voit non le déclencheur initial de l'eusocialité, mais une **adaptation secondaire à une consanguinité fréquente entre germains** (via les reproducteurs secondaires), verrouillant chez les mâles une hétérozygotie permanente sur de vastes régions génomiques afin de tamponner la dépression de consanguinité<sup>[6,8,31]</sup>.

(Note : Outre les translocations chromosomiques, les termites ont également développé de façon répétée et indépendante des systèmes de succession asexuée conditionnelle de la reine [AQS] ; voir le chapitre Structure coloniale, castes et cycle de vie<sup>[12]</sup>.)

## 4. Épigénétique, régulation non codante et validation fonctionnelle par ARNi {#sec-4}

### 4.1 Méthylation CpG intragénique exceptionnellement élevée et épissage alternatif

La conservation de la machinerie de méthylation de l'ADN varie fortement chez les insectes. *Drosophila melanogaster* a perdu les méthyltransférases canoniques *Dnmt1* et *Dnmt3* et est quasi dépourvue de méthylation CpG intragénique, tandis que les termites conservent intégralement *Dnmt1*/*Dnmt3* et présentent l'un des plus hauts niveaux connus chez les insectes de **méthylation CpG intragénique (dans le corps des gènes)**<sup>[13,14]</sup> :

- **Large distribution et conservation fonctionnelle** : Glastad et al. (2013) ont détecté de forts signaux de méthylation CpG dans les gènes exprimés de *Reticulitermes flavipes* et *Coptotermes formosanus*, ciblant préférentiellement des gènes domestiques fortement exprimés et évolutivement conservés<sup>[13]</sup>. Les analyses génomiques de *Cryptocercus* en 2026 ont établi que ce profil bimodal de méthylation CpG était déjà en place dans la lignée sœur<sup>[26]</sup>.

- **Méthylation différentielle par caste/sexe couplée à l'épissage alternatif** : Le séquençage au bisulfite du génome entier chez *Zootermopsis nevadensis* (Terrapon et al., 2014 ; Glastad et al., 2016) a confirmé une très forte méthylation intragénique et des régions différentiellement méthylées (DMR) entre castes et sexes<sup>[1,14]</sup>. Surtout, les gènes différentiellement méthylés entre castes sont significativement plus sujets à l'**épissage alternatif (alternative splicing)** et enrichis en fonctions de régulation du développement, sites de liaison de facteurs de transcription et signatures de régulation par microARN, indiquant que la méthylation de l'ADN façonne finement les isoformes transcriptionnelles des castes principalement en coordonnant l'épissage alternatif des exons<sup>[1,14]</sup>.

### 4.2 Axe hormones–nutrition et validation fonctionnelle par ARNi

Avec la maîtrise de la micro-injection et de l'ingestion d'ARN double brin (dsRNA) chez les termites, l'**interférence par ARN (ARNi)** permet d'éteindre directement des gènes candidats clés et de démontrer causalement le rôle de l'hormone juvénile (JH) et de sa voie métamorphique conservée MEKRE93<sup>[16,17]</sup>, de l'ecdysone (20E), de la détection nutritionnelle et de la détermination sexuelle dans la différenciation des castes :

| Gène / Voie cible | Espèce étudiée | Rôle physiologique / régulateur | Phénotype d'extinction par ARNi et conclusion empirique | Référence |
| --- | --- | --- | --- | --- |
| Protéines de réserve hexamérines (*Hex-1*, *Hex-2*) | *Reticulitermes flavipes* | Protéines induites par la JH servant de frein négatif à la différenciation en soldat | L'extinction de *Hex-1*/*Hex-2* provoque une forte hausse de la différenciation ouvrier→soldat, confirmant un mécanisme de « statu quo » maintenant une forte proportion d'ouvriers | Zhou et al. (2006) *PNAS*<sup>[15]</sup> |
| Récepteur de la JH (*Methoprene-tolerant, Met*) | *Zootermopsis nevadensis* | Récepteur nucléaire de l'hormone juvénile (point de départ de la voie MEKRE93) | L'extinction de *Met* réprime fortement la morphogenèse propre aux soldats (blocage de l'allongement mandibulaire et de l'élargissement de la capsule céphalique), prouvant l'action directe de la JH via *Met* | Masuoka et al. (2015) *Insect Biochem. Mol. Biol.*<sup>[32]</sup> |
| Voie de signalisation de l'ecdysone | *Zootermopsis nevadensis* | Régulation en aval de la 20-hydroxyecdysone (20E) | Perturber la signalisation de l'ecdysone bloque la sclérification et la pigmentation céphaliques des soldats, démontrant la synergie JH/20E dans la morphogenèse et la maturation cuticulaire | Masuoka & Maekawa (2016) *FEBS Lett.*<sup>[33]</sup> |
| Gènes de la voie TGF-β | *Zootermopsis nevadensis* | Passerelle entre signalisation nutritionnelle et croissance/développement | Forte expression céphalique avant la mue en présoldat ; l'ARNi cause une mortalité élevée ou bloque la mue en présoldat induite par la JH, confirmant son rôle de médiateur vers la mue de caste | Masuoka et al. (2018) *PLOS Genetics*<sup>[34]</sup> |
| Gène urate oxydase (*RsUAOX*) | *Reticulitermes speratus* | Enzyme royale catalysant le recyclage de l'azote de l'acide urique | L'extinction de *RsUAOX* réduit fortement la ponte et la fécondité des reines matures, confirmant que le monopole métabolique royal sur le recyclage de l'azote soutient leur haute fécondité | Konishi et al. (2023) *Proc. R. Soc. B*<sup>[35]</sup> |
| Gène de détermination sexuelle *Doublesex* (*RsDsx*) | *Reticulitermes speratus* | Facteur de transcription de différenciation sexuelle à expression spécifique mâle | L'extinction par dsRNA combinée à la prédiction de sites de liaison a identifié des gènes cibles mâles liés à la spermatogenèse et à la longévité régulés par *RsDsx* (dont des candidats tels que *piwi*) | Fujiwara, Miyazaki & Maekawa (2024) *PLOS ONE*<sup>[36]</sup> |

En outre, concernant l'évolution de la **vitellogénine (Vg)**, Yaguchi et al. (2023) ont montré que les quatre gènes *Vg* de *Reticulitermes speratus* se divisent en *RsVg1–3* et *RsVg4* : *RsVg1–3* sont fortement exprimés chez les reines fécondes, tandis que *RsVg4* est surexprimé spécifiquement dans la tête et le corps gras abdominal des ouvriers stériles, nymphes et ailés, illustrant une néofonctionnalisation post-duplication vers des rôles de castes non reproductrices<sup>[19]</sup>. Korb et al. (2021) ont quant à eux synthétisé le module aval qui découple longévité et fécondité chez les insectes sociaux sous le nom de **réseau TI-J-LiFe (TOR/IIS–JH–Lifespan and Fecundity)**<sup>[18]</sup>.

## 5. Évolution de la taille du génome, dynamique des transposons et transfert horizontal de gènes {#sec-5}

### 5.1 Compaction génomique, explosions et purge des éléments transposables (TE)

La comparaison des blattes solitaires (*Blattella germanica* ~2,0 Gb ; *Blatta orientalis* ~2,88 Gb) avec les termites actuels (**0,48–1,71 Gb**, moyenne ~0,87 Gb) et le groupe frère *Cryptocercus* (0,82–1,19 Gb) met en lumière deux lois distinctes d'évolution de la taille du génome<sup>[1,2,3,24,26]</sup> :

1. **Compaction globale lors de la transition vers la xylophagie et la socialité** : Les génomes des termites et de *Cryptocercus* font généralement moins de la moitié de ceux des blattes solitaires omnivores, reflétant la contraction des familles géniques et la simplification génomique associées à la spécialisation alimentaire et à la nidification cryptique<sup>[22,26]</sup>.

2. **Fluctuations bidirectionnelles pilotées par les transposons au sein des termites** : Au sein d'Isoptera, la taille du génome varie encore d'un facteur supérieur à trois (d'environ 0,48–0,56 Gb chez *Zootermopsis nevadensis* à >1,7 Gb chez certains termites supérieurs humivores)<sup>[24]</sup>. La régression menée par Liu et al. (2025) sur 47 génomes de Blattodea établit que **la proportion d'éléments transposables (TE) explique 90,9 % de la variation de taille du génome chez les termites (R**<sup>2</sup> **= 0,909, p < 10**<sup>-6</sup>**)**, et que les lignées dérivées de Termitidae (hors sous-familles basales comme Macrotermitinae) ont connu une expansion marquée du génome et du nombre de gènes coïncidant avec l'essor de l'humivorie<sup>[24]</sup>. Parallèlement, les études par lectures longues de Post et al. (2023) et Qiu et al. (2023) ont montré que l'abondance des TE est corrélée négativement à la méthylation de l'ADN et varie selon les lignées, suggérant une « course aux armements » continue entre prolifération des transposons et répression épigénétique<sup>[29,37]</sup>.

### 5.2 Preuves et distinctions relatives au transfert horizontal de gènes (HGT)

Compte tenu de la forte dépendance des termites à la digestion microbienne, le rôle du **transfert horizontal de gènes (HGT)** dans l'évolution génomique des termites a suscité un vif intérêt. Les preuves moléculaires actuelles imposent de distinguer rigoureusement le **génome de l'hôte termite** des **génomes des protistes et bactéries symbiotiques intestinaux** :

- **Les cellulases endogènes GHF9 de l'hôte ne proviennent PAS d'un HGT bactérien** : Lors de la découverte en 1998 de l'endo-β-1,4-glucanase GHF9 codée par les termites eux-mêmes, une origine par HGT bactérien avait été envisagée. L'analyse phylogénétique à l'échelle des Bilatériens menée par Lo, Watanabe et Sugimura (2003) a nettement réfuté cette hypothèse : les cellulases GHF9 des termites, blattes, crustacés et même mollusques forment un clade monophylétique doté d'une structure eucaryote typique en introns et exons, prouvant qu'il s'agit de **gènes endogènes anciens hérités de l'ancêtre commun des Bilatériens**, et non d'acquisitions par HGT depuis les bactéries intestinales<sup>[38]</sup>.

- **HGT fréquents au sein du consortium symbiotique intestinal** : En fort contraste avec le génome conservé de l'hôte, les HGT abondent parmi les symbiotes de l'intestin postérieur. Par exemple, parmi les gènes de cellulases des flagellés anaérobies (comme les Parabasalia) de l'intestin postérieur des termites inférieurs, certaines familles de glycoside hydrolases (lignées GHF5 et GHF7 notamment) témoignent de transferts de procaryotes vers des flagellés eucaryotes ou entre clades bactériens intestinaux ; chez le termite supérieur xylophage *Nasutitermes takasagoensis*, Tokuda et al. (2018) ont également démontré qu'une partie des gènes de xylanases GH11 chez les spirochètes xylanolytiques (*Treponema*) proviennent de HGT issus des Fibrobacteres et des Firmicutes<sup>[39]</sup>. Le théâtre principal du HGT dans la digestion des termites est donc la **communauté microbienne de l'intestin postérieur (flagellés et bactéries)** plutôt que le génome nucléaire de l'hôte.

## 6. Références {#sec-6}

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
