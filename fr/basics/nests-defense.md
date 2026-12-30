---
layout: default
title: Architecture des nids et mécanismes de défense des termites
description: "Présentation des trois types de vie nidificatrice des termites, construction auto-organisée par stigmergie, spectre complet des nids et réseaux polycaliques, ventilation « pulmonaire » et homéostasie microclimatique des termitières, ainsi que défense mécanique des soldats, défense chimique de la glande frontale, autothyse suicidaire et coordination d'alarme."
lang: fr
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [termites, architecture des nids, termitières, ventilation, soldats, défense chimique, défense mécanique, auto-organisation]
permalink: /fr/basics/nests-defense/
---

# Fondamentaux sur les termites : architecture des nids et mécanismes de défense

<p class="muted">← Retour à l'<a href="{{ site.base_url }}/fr/basics/">Index des fondamentaux</a>.</p>

> Grâce à une coopération collective sans commandement central, les termites (Blattodea : Isoptera) bâtissent des nids allant de simples galeries internes dans le bois jusqu'à des monticules épigés de plusieurs mètres de haut, et ont développé des systèmes de défense multiniveaux mêlant barrières physiques, communication d'alarme, frappes mécaniques, projections chimiques et rupture suicidaire de la paroi corporelle. L'étanchéité physique du nid, la régulation microclimatique et la division défensive du travail entre soldats et ouvriers sont étroitement couplées pour soutenir des colonies eusociales comptant de quelques milliers à plusieurs millions d'individus.

<ul class="basics-toc">
  <li><a href="#sec-1">1. Les trois types de vie nidificatrice</a></li>
  <li><a href="#sec-2">2. Mécanismes de construction auto-organisée et matériaux</a></li>
  <li><a href="#sec-3">3. Spectre complet des nids, zonation fonctionnelle interne et réseaux polycaliques</a></li>
  <li><a href="#sec-4">4. Microclimat des termitières, ventilation et réparation dynamique</a></li>
  <li><a href="#sec-5">5. Polymorphisme des soldats et défense mécanique</a></li>
  <li><a href="#sec-6">6. Défense chimique, évolution glandulaire et autothyse suicidaire</a></li>
  <li><a href="#sec-7">7. Coordination défensive coloniale, signaux d'alarme et compromis d'investissement</a></li>
  <li><a href="#sec-8">8. Références</a></li>
</ul>

## 1. Les trois types de vie nidificatrice {#sec-1}

En s'appuyant sur la relation spatiale entre le site du nid et la source de nourriture, l'écologue japonais Takuya Abe (1987) a classé les termites en trois types de vie : **monoxyle / en une seule pièce** (*one-piece*), **intermédiaire** (*intermediate*) et **à pièces séparées** (*separate-piece*). Ce cadre résume le gradient évolutif de l'écologie de nidification et corrèle étroitement avec la taille coloniale, la différenciation des castes ouvrières et le risque de parasitisme social<sup>[13,14]</sup>.

| Type de vie | Terme anglais | Relation nid–nourriture | Fourragement hors du nid | Taille et longévité coloniales | Caractéristiques de la caste travailleuse | Taxons représentatifs |
| --- | --- | --- | --- | --- | --- | --- |
| Une seule pièce | One-piece | Nid et nourriture ne font qu'un ; vie et alimentation entières dans une même pièce de bois | Aucun | Petite (centaines à quelques milliers) ; s'achève à l'épuisement du bois | Pas de vrais ouvriers permanents ; des pseudergates très plastiques assurent le travail | Majorité des Kalotermitidae, Archotermopsidae, Hodotermopsidae, Stolotermitidae |
| Intermédiaire | Intermediate | Nidification dans une pièce de bois avec galeries ou placages de terre vers des bois voisins | Fourragement local à courte distance | Moyenne ; peut perdurer sur plusieurs pièces de bois | Lignées ouvrières souvent précoces ou semi-fixées ; certains taxons gardent une plasticité | Partie des Heterotermitidae (certains *Reticulitermes*), Psammotermitidae (p. ex. *Prorhinotermes*) (tous deux traditionnellement placés dans les Rhinotermitidae) |
| Pièces séparées | Separate-piece | Nid central fixe et structuré (souterrain, monticule épigé ou arboricole), totalement séparé des sources alimentaires | Fourragement systématique à longue distance | Immense (dizaines de milliers à millions) ; longévité de dix à plusieurs décennies | Vrais ouvriers (*true workers*) permanents et stériles divergeant précocement de la lignée ailée | Mastotermitidae, Hodotermitidae, majorité des Heterotermitidae (p. ex. *Coptotermes*), partie des Rhinotermitidae *s.s.* et quasi-totalité des Termitidae |

Sur le plan évolutif, le type en une seule pièce représente la niche la plus proche de l'ancêtre blatte xylophage (*Cryptocercus*). Le passage aux types intermédiaire et séparé a favorisé l'apparition de galeries couvertes de terre, de grands nids permanents et de castes ouvrières irréversibles<sup>[14]</sup>. Le schéma d'Abe (1987) décrit un gradient continu comportant quelques exceptions : le genre le plus basal actuel (*Mastotermes*) pratique déjà le fourragement séparé ; *Prorhinotermes* (Psammotermitidae) se situe en transition entre une pièce et intermédiaire ; bien que les Kalotermitidae soient majoritairement en une pièce (bois sec, bois humide, troncs morts), la plupart des *Neotermes* et *Glyptotermes* occupent le bois mort, humide ou des parties mortes d'arbres vivants, seules quelques espèces envahissent les tissus vivants et de rares membres (comme *Paraneotermes*) creusent le sol désertique pour chercher bois enfoui et racines. L'extension du fourragement a aussi fortement accru le risque de parasitisme social : environ 99,6 % des staphylins termitophiles connus sont associés aux termites fourrageurs (séparés ou intermédiaires), contre 0,4 % seulement chez les termites clos en une pièce<sup>[13]</sup>.

## 2. Mécanismes de construction auto-organisée et matériaux {#sec-2}

### 1. Stigmergie (*Stigmergy*) et rétroactions environnementales multimodales

L'échelle macroscopique d'une termitière dépasse souvent de plusieurs centaines de fois la taille d'un ouvrier, sans aucun « chef de chantier » détenant un plan global. En observant la réparation des nids chez *Macrotermes* et *Cubitermes* africains, le zoologiste français Grassé (1959) a formulé l'hypothèse de la **stigmergie (*stigmergy*)** : les ouvriers ne coordonnent pas l'ouvrage par communication directe, mais réagissent aux modifications physiques locales laissées par leurs prédécesseurs (boulettes de terre, amorces de piliers), faisant émerger des architectures tridimensionnelles complexes dans une boucle auto-organisée action individuelle → modification du milieu → réponse ultérieure<sup>[6]</sup>.

Les expériences et modèles physiques modernes montrent que cette auto-organisation repose sur des signaux physiques et chimiques multimodaux couplés :

- **Courbure de surface et gabarits géométriques** : En suivant quantitativement en 3D les débuts de construction chez *Macrotermes*, Calovi et al. (2019) ont découvert que le dépôt de terre corrèle de façon robuste avec la **courbure de surface (*surface curvature*)** locale plutôt qu'avec la pente ou la hauteur absolue ; cette géométrie offre une « mémoire physique » bien plus durable que des phéromones volatiles, suffisante pour amorcer spontanément piliers et parois interconnectées<sup>[3]</sup>. Facchini et al. (2020) ont associé un modèle de croissance à champ de phase fondé sur la courbure moyenne locale à la micro-tomographie de nids arboricoles en carton de *Nasutitermes*, reproduisant fidèlement leurs chambres stratifiées régulières à topologie en selle<sup>[5]</sup>.

- **Humidité locale, flux d'évaporation et gradients d'air** : Très sensibles à l'humidité et à l'évaporation, les ouvriers répondent aux brèches ou saillies qui subissent un flux évaporatif accru en y déposant des boulettes humides jusqu'à colmatage complet et disparition du gradient ; parallèlement, micro-courants d'air et gradients de CO₂ orientent et calibrent dynamiquement les conduits de ventilation<sup>[11,22]</sup>.

- **Gabarit chimique et positionnement de la cellule royale** : Les phéromones volatiles émises par l'abdomen de la reine créent un gradient stable faisant office de gabarit naturel, guidant les ouvriers pour maçonner la paroi épaisse de la cellule royale à un rayon fixe sans toucher son abdomen physogastre, tout en l'élargissant à mesure qu'elle croît<sup>[14]</sup>.

### 2. Fonctions physico-chimiques et biologiques des matériaux de construction

Loin d'empiler passivement la terre brute, les termites trient les grains et les lient par des adhésifs biologiques conférant résistance mécanique, tampon hygrothermique et protection antimicrobienne<sup>[11,14]</sup> :

- **Tri granulométrique et enrichissement en argile** : Nombreux bâtisseurs de monticules (*Macrotermes*, *Odontotermes*) prélèvent en profondeur un sous-sol fin riche en argile (*clay*) et limon (*silt*), écartant le sable grossier, ce qui rend la termitière bien plus argileuse que le sol superficiel voisin<sup>[11,14]</sup>. Associée aux mucines et polysaccharides salivaires, la terre séchée forme une matrice microporeuse dense à forte résistance en compression et excellente rétention hydrique capillaire.

- **Mortier fécal (*Faecal mortar*)** : La plupart des termites non champignonnistes (Heterotermitidae, Nasutitermitinae, *Cubitermes*) emploient des fèces semi-fluides comme ciment et enduit. Riche en résidus de lignine et minéraux, ce mortier durcit en un film hydrophobe ou semi-perméable qui stabilise les galeries et, grâce à des antimicrobiens endogènes et métabolites d'actinomycètes symbiotiques, inhibe les champignons entomopathogènes du sol<sup>[4,14]</sup>.

- **Carton (*Carton*)** : Matériau central des nids arboricoles et de certains nids souterrains, composé de fibres végétales mâchées, d'excréments riches en lignine, de salive et d'une faible fraction minérale<sup>[14]</sup>. Léger, isolant et imperméable, il combine une croûte externe dure résistant aux pluies torrentielles et un cœur alvéolaire allégeant la charge sur les branches<sup>[14]</sup>.

## 3. Spectre complet des nids, zonation fonctionnelle interne et réseaux polycaliques {#sec-3}

### 1. Quatre grandes catégories de nids et sous-types

L'emplacement, la morphologie et les matériaux des nids varient considérablement selon les taxons, régimes et habitats (Noirot & Darlington, 2000 ; Korb, 2011)<sup>[11,14]</sup> :

| Grande catégorie | Sous-type | Caractéristiques structurales et matérielles | Taxons représentatifs |
| --- | --- | --- | --- |
| **Galeries dans le bois** (*Wood galleries*) | Galeries de bois sec / humide / vivant | Creusées directement dans le bois en chambres plates et galeries étroites sans enveloppe externe ; les termites de bois sec entassent des pelotes fécales hexagonales dans des chambres abandonnées ou les expulsent par des orifices rebouchés de salive et fèces<sup>[14]</sup> | *Cryptotermes*, *Incisitermes* (bois sec) ; *Zootermopsis* (bois humide) ; *Neotermes* et *Glyptotermes* (surtout bois mort/humide ou parties mortes de troncs vivants ; quelques espèces en tissu vivant) |
| **Nids souterrains** (*Subterranean nests*) | Nids souterrains diffus | Sans corps central unique ; réseau souterrain de galeries et chambres dispersées, prolongé à l'extérieur par placages de terre et tunnels-abris fermés (*shelter tubes*)<sup>[14]</sup> | *Reticulitermes*, *Heterotermes* |
|  | Nids souterrains concentrés | Nid principal sphérique, ovoïde ou spongieux bien délimité (cœur en carton, chambres à meules ou chambres en terre élaborées), parfois entouré d'une paraécie et de nids satellites | *Coptotermes* (cœur en carton chez certaines espèces), *Hodotermes* (nids sphériques profonds à greniers d'herbes), *Apicotermes* (nids à rampes hélicoïdales) |
| **Nids arboricoles et inquilins** (*Arboreal & inquiline nests*) | Nids arboricoles en carton | Sphériques, ellipsoïdes ou bulbeux fixés aux fourches ou branches ; enveloppe externe étanche, cœur alvéolaire relié au sol et à la canopée par des pistes en carton<sup>[14]</sup> | *Nasutitermes*, *Microcerotermes*, *Constrictotermes* |
|  | Nids dans le cœur d'arbres vivants | Logés dans le tronc creux d'arbres vivants, garnis de carton et reliés au sol par les racines | Espèces tropicales et australiennes de *Coptotermes* |
|  | Nids inquilins et occupations secondaires | Installés dans les parois externes ou chambres abandonnées de grands monticules d'autres termites (*Cornitermes*, *Macrotermes*) | *Inquilinitermes*, *Termes*, certains *Microcerotermes* et Apicotermitinae |
| **Monticules épigés** (*Epigeal mounds*) | Monticules à cheminée ouverte | Munis de larges cheminées débouchant directement au sommet ou sur les flancs, utilisant poussée thermique et gradients de vent (effet Venturi) par vent fort pour l'échange gazeux<sup>[11,14]</sup> | *Macrotermes subhyalinus*, plusieurs espèces d'*Odontotermes* |
|  | Monticules fermés cathédrales / flèches | Enveloppe entièrement close mais microporeuse de 2–5 m (extrêmes 5–9 m), avec larges conduits périphériques et cheminée centrale pour une ventilation convective diurne « pulmonaire »<sup>[10,11,15]</sup> | *Macrotermes bellicosus*, *M. michaelseni*, *M. natalensis*, *Odontotermes obesus* |
|  | Monticules composites argile/carton (non champignonnistes) | Coque externe en argile dure et intérieur dense en chambres de carton ; hauteur variable selon l'espèce, jusqu'à 5–7 m chez l'australien *Nasutitermes triodiae* contre ~1–2 m habituellement chez le néotropical *Cornitermes cumulans* | *Nasutitermes triodiae*, *Cornitermes cumulans* |
|  | Monticules champignons et pagodes | Bâtis en terre digérée riche en matière organique par des humivores de forêt et savane humide ; hauts de quelques dizaines de cm avec auvents simples ou étagés déviant les fortes pluies<sup>[14]</sup> | *Cubitermes* (champignon), *Thoracotermes*, *Procubitermes* |
|  | Monticules boussoles (magnétiques) | Coins plats et minces jusqu'à 3–4 m orientés nord–sud, alliant thermorégulation solaire en saison sèche et refuge contre les inondations en saison des pluies<sup>[9]</sup> | *Amitermes meridionalis*, *A. laurensis* |
|  | Monticules moissonneurs arides | Dômes ou cônes bas et durs renfermant de vastes greniers de graines et d'herbes sèches | *Tumulitermes*, *Drepanotermes* (Australie) |

### 2. Zonation fonctionnelle interne et micro-architectures classiques

Un nid mature à pièces séparées n'est pas une cavité homogène. Selon la topologie classique de Noirot, il s'organise de l'intérieur vers l'extérieur en trois zones<sup>[14]</sup> :

- **Endoécie (*Endoecie*)** : Noyau résidentiel et reproducteur abritant la **cellule royale (*royal cell*)**, la **nurserie (*nursery*)** et, chez les champignonnistes, les **chambres à meules (*fungus comb chambers*)**. La cellule royale aux parois très épaisses d'argile dure ou de carton dense ne laisse passer que des ouvriers et soldats par d'étroits orifices, confinant la reine physogastre hors d'atteinte des prédateurs ; la nurserie occupe la zone centrale thermiquement stable ; les moissonneurs arides (*Hodotermes*, *Drepanotermes*) aménagent des **greniers (*granaries*)** secs autour du noyau<sup>[14]</sup>.

- **Paraécie (*Paraecie*)** : Espace vide continu séparant la paroi externe de l'endoécie du sol environnant ou de l'enveloppe externe, assurant isolation thermique, drainage contre l'ennoyage et fossé physique freinant les prédateurs fouisseurs<sup>[14]</sup>.

- **Exoécie (*Exoecie*)** : Structures périphériques externes telles que cheminées de ventilation, galeries radiales souterraines, placages de terre et **fentes d'essaimage (*flight slits*)** aménagées temporairement avant les vols nuptiaux.

Certaines lignées présentent des micro-architectures spectaculaires :

- **Nids souterrains hélicoïdaux d'*Apicotermes*** : Bien qu'enfouis profondément, ces humivores africains bâtissent des nids ovoïdes ou fusiformes à étages horizontaux équidistants reliés par des **rampes hélicoïdales (*helical ramps*)** régulières, entourés d'une paroi percée d'anneaux ordonnés de **pores muraux (*wall pores*)** assurant la diffusion gazeuse en profondeur<sup>[14]</sup>.

- **Micro-architecture anti-pluie sur troncs de forêt tropicale** : Certains termites arboricoles pluviaux (comme *Procubitermes*) construisent au-dessus du nid des rangées de **crêtes en chevron (*chevron ridges*)** inclinées vers le bas qui dévient de part et d'autre l'eau ruisselant le long du tronc<sup>[14]</sup>.

### 3. Polycalisme (*Polycalism*) et réseaux de nids satellites

De nombreux grands termites à pièces séparées (*Coptotermes*, *Nasutitermes*, *Macrotermes*, *Microcerotermes*) pratiquent le **polycalisme (*polycalism*)** : une même colonie entretient un nid principal contenant le couple royal primaire et plusieurs nids satellites (*calies*) reliés par des galeries souterraines ou arboricoles<sup>[14]</sup>. Les satellites réduisent les coûts de transport vers les ressources éloignées et tamponnent les fluctuations locales ; en cas de destruction du nid principal ou d'infection localisée, les occupants des satellites isolent rapidement les liaisons et peuvent différencier des reproducteurs secondaires (*néoténiques*) pour assurer la pérennité coloniale.

## 4. Microclimat des termitières, ventilation et réparation dynamique {#sec-4}

### 1. Ventilation « pulmonaire » des termitières et monticules boussoles d'Australie

Le métabolisme combiné d'une colonie champignonniste géante et de ses meules consomme constamment de l'O₂ tout en libérant beaucoup de CO₂ et de chaleur ; sans renouvellement gazeux efficace, les chambres souterraines closes s'asphyxieraient vite. Plus de vingt ans de mesures de flux et de traceurs montrent que la termitière opère physiologiquement bien davantage comme un **« poumon » externe (*respiratory organ*)** que comme un simple climatiseur thermostatique<sup>[22]</sup>.

- **Ventilation convective « pulmonaire » par cycle thermique diurne** : Dans ses travaux pionniers par traceurs sur les monticules clos de *Macrotermes michaelseni* en Namibie, Turner (2001) a montré que les fluctuations transitoires du vent traversent les parois poreuses et induisent un échange d'air alternatif couplé à la poussée métabolique<sup>[22]</sup>. Turner et Soar (2008) ont corrigé l'erreur d'interprétation architecturale de la « cheminée thermique unidirectionnelle ». En 2015, King, Ocko et Mahadevan ont publié dans *PNAS* des mesures directes *in situ* dans les termitières indiennes d'*Odontotermes obesus*<sup>[10]</sup> : le jour, les cannelures périphériques fines (*flutes*) de faible inertie thermique chauffent vite, faisant monter l'air chaud en périphérie et descendre l'air plus frais par la cheminée centrale (*chimney*) en une boucle fermée évacuant le CO₂ profond vers la surface ; la nuit, la périphérie refroidit plus vite et la circulation s'inverse, achevant en 24 heures un cycle respiratoire complet<sup>[10]</sup>. Ocko et al. (2017) ont confirmé ce mécanisme solaire diurne chez *M. michaelseni* en Afrique, avec des asymétries liées à la course solaire<sup>[15]</sup>. Dans les monticules à cheminée ouverte (*Macrotermes subhyalinus*), les vents forts au sommet génèrent en outre un **effet Venturi (*Venturi effect*)** aspirant l'air vicié par dépression<sup>[11]</sup>.

- **Monticules boussoles (magnétiques) d'Australie** : Dans les plaines inondables du nord de l'Australie, *Amitermes meridionalis* et *A. laurensis* érigent des **monticules boussoles** (*compass mounds* / *magnetic mounds*) en coin plat atteignant 3–4 m, dont le grand axe s'aligne uniformément nord–sud et les larges faces regardent plein est et plein ouest<sup>[9]</sup>. En saison sèche, les larges faces captent le soleil rasant du matin et du soir pour un réchauffement rapide tandis que l'arête étroite limite la surchauffe de midi ; Jacklyn (1992) a démontré par modélisation solaire, rotation expérimentale et transferts thermiques que les légères déviations géographiques d'orientation s'accordent aux vents et à l'ombrage locaux pour stabiliser la température de la paroi orientale<sup>[9]</sup>. En saison humide, la haute lame permet à toute la colonie de se réfugier hors d'eau.

### 2. Homéostasie hygrothermique, habitats extrêmes et réparation dynamique

- **Forte humidité et forage profond en milieu désertique** : Dotés d'une cuticule très mince, de nombreux termites souterrains et bâtisseurs de monticules maintiennent une humidité interne très élevée (souvent >95 %) contre la dessiccation<sup>[14]</sup>. Dans les déserts et savanes semi-arides, des genres tels que *Psammotermes*, *Anacanthotermes* et certains *Macrotermes* forent des puits verticaux de plusieurs dizaines de mètres — parfois jusqu'à la nappe phréatique — pour remonter terre humide et eau assurant hydratation et refroidissement évaporatif<sup>[11,14]</sup>.

- **Migration verticale saisonnière en zone tempérée** : Nombre de termites souterrains tempérés (*Reticulitermes*) dépourvus de monticules isolants descendent en hiver par leurs galeries sous la couche gelée et remontent au printemps.

- **Colmatage rapide et équilibre dynamique** : Toute brèche provoque un afflux d'air, de lumière et de sécheresse qui mobilise aussitôt les soldats en barrage tandis que les ouvriers scellent l'ouverture avec terre humide et salive en quelques minutes à heures. À long terme, les grands monticules restent en équilibre dynamique entre érosion pluviale et remodelage continu au fil de la croissance coloniale et des saisons<sup>[11,22]</sup>.

## 5. Polymorphisme des soldats et défense mécanique {#sec-5}

Les fourmis sont les principaux prédateurs des termites. Face à leurs assauts répétés, les termites ont développé une caste stérile de **soldats** dédiée à la défense. Leur tête et leurs mandibules étant hautement transformées en armes, la grande majorité des soldats ne peut plus se nourrir seule et dépend à vie de la trophallaxie des ouvriers.

### 1. Polymorphisme de la caste soldat

Selon la niche écologique et la complexité défensive, on distingue trois catégories :

- **Soldats monomorphes (*Monomorphic*)** : La grande majorité des termites (Kalotermitidae, *Reticulitermes*, *Coptotermes*, plupart des humivores) ne possède qu'un seul type de soldat.

- **Soldats dimorphes (*Dimorphic*)** : Fréquents chez *Macrotermes*, *Odontotermes*, *Schedorhinotermes*, *Rhinotermes* et une partie des Nasutitermitinae. Grands et petits soldats diffèrent par taille, morphologie et tactique : chez *Macrotermes*, les petits soldats, nombreux et agiles, accompagnent les ouvriers sur les pistes de fourragement, tandis que les grands soldats cuirassés gardent le cœur du nid et les artères tout en patrouillant les périmètres chez nombre d'espèces ; chez *Rhinotermes*, les grands soldats portent de fortes mandibules mordeuses tandis que les petits ont des mandibules très réduites et un labre bifide en pinceau pour badigeonner le venin frontal<sup>[21]</sup>.

- **Soldats trimorphes (*Trimorphic*)** : Quelques champignonnistes africains (tel *Acanthotermes acanthothorax*) différencient trois morphes — grand, moyen, petit — assurant une défense étagée du cœur aux pistes périphériques.

### 2. Spectre morphologique et biomécanique de la défense mécanique

D'après Prestwich (1984) et la réévaluation morphométrique de Scholtz, MacLeod et Eggleton (2008), la défense mécanique comprend trois grandes classes<sup>[17,18]</sup> :

| Classe de défense mécanique | Sous-type morphologique | Caractéristiques biomécaniques et morphologiques | Taxons représentatifs |
| --- | --- | --- | --- |
| **Morsure, perforation et broyage** (*Biting & crushing*) | Broyage lourd / morsure dentelée | Capsule céphalique très sclérifiée, mandibules robustes pluridentées ; puissants muscles adducteurs sectionnant les appendices ou écrasant la cuticule<sup>[17]</sup> | *Mastotermes*, *Zootermopsis*, Kalotermitidae, *Microcerotermes* |
|  | Perforation en faux / crochue | Mandibules effilées en faux ou crochues tranchant pétioles et cous (certains comme *Coptotermes* associent colle frontale) | *Macrotermes*, *Syntermes*, *Coptotermes*, *Drepanotermes* |
| **Mandibules claquantes** (*Snapping mandibles*) | Claquement symétrique (*Symmetric*) | Mandibules longues symétriques pressées l'une contre l'autre accumulant de l'énergie élastique avant un relâchement ultrarapide ; *Termes panamaensis* atteint ~67 m/s (~241 km/h)<sup>[19]</sup> | *Termes*, *Cavitermes*, *Inquilinitermes* |
|  | Claquement asymétrique (*Asymmetric*) | Mandibules fortement tordues et asymétriques ; la gauche se bloque contre la droite puis détend violemment vers l'avant-gauche ; *Pericapritermes nitobei* atteint 89,7–132,4 m/s en 8,68 μs avec une force de 105,8–156,2 mN, tuant 90–100 % des fourmis généralistes en un coup — parmi les mouvements les plus rapides du règne animal (devant *Odontomachus* 35–64 m/s et *Mystrium camillae* ~90 m/s)<sup>[12]</sup> | Mirocapritermitinae (*Pericapritermes*), Neocapritermitinae (*Neocapritermes*, *Planicapritermes* à tête aplatie pour fentes), Termitinae (*Capritermes*) |
| **Phragmose** (*Phragmosis*) | Soldats « tête-bouchon » (*Plug-headed*) | Capsule céphalique cylindrique courte et trapue, front tronqué plat ou concave à cuticule très épaisse et rugueuse ; mandibules courtes cachées sous le front, obturant hermétiquement les galeries comme un « bouchon vivant »<sup>[17,18]</sup> | *Cryptotermes*, *Calcaritermes*, certaines espèces de *Glyptotermes* |

## 6. Défense chimique, évolution glandulaire et autothyse suicidaire {#sec-6}

### 1. Évolution anatomique des glandes défensives et principaux composés

Outre les armes mécaniques, les termites ont développé diverses glandes exocrines défensives. L'élément central est la **glande frontale (*frontal gland*)** céphalique propre aux Neoisoptera (qui, selon la révision génomique d'Hellemans et al., 2024, réunissent 7 familles : Heterotermitidae, Rhinotermitidae *s.s.*, Psammotermitidae, Termitogetonidae, Stylotermitidae, Serritermitidae et Termitidae<sup>[8]</sup>), s'ouvrant par la **fontanelle (*fontanelle*)** dorsale. Elle a évolué d'un petit sac céphalique (*Reticulitermes*) à un énorme réservoir envahissant thorax et abdomen (*Coptotermes*, *Prorhinotermes*, *Globitermes*), jusqu'à un organe pulvérisateur couplé à un nasus conique (Nasutitermitinae)<sup>[21]</sup>. Les Mastotermitidae basaux (sans glande frontale) et plusieurs Macrotermitinae à glande frontale régressée utilisent quant à eux des **glandes salivaires (labiales)** hypertrophiées sécrétant des quinones corrosives ou des fluides protéiques visqueux<sup>[21]</sup>.

En synthétisant 126 études originales, Šobotník, Jirošová et Hanus (2010) ont regroupé ces substances en trois familles clés<sup>[17,21]</sup> :

- **Terpènes (*Terpenes*)** : Monoterpènes volatils (α-pinène, limonène — solvants, irritants et phéromones d'alarme), sesquiterpènes et résines diterpéniques visqueuses, très abondants chez les Nasutitermitinae.

- **Quinones (*Quinones*)** : Composés cytotoxiques réticulant les protéines, brûlant la cuticule ennemie puis noircissant et durcissant au contact ; présents chez les Mastotermitidae, certains Macrotermitinae (glandes salivaires) et sécrétions frontales de divers Termitidae.

- **Toxines aliphatiques et mucopolysaccharides** : Les glandes frontales de *Prorhinotermes* (Psammotermitidae) et *Schedorhinotermes* (Rhinotermitidae *s.s.*) produisent des nitroalcènes ou vinylcétones très toxiques par contact ; les soldats de *Coptotermes* (Heterotermitidae) projettent par une large fontanelle une émulsion laiteuse de mucopolysaccharides et lipides qui coagule à l'air en engluant pièces buccales et pattes des fourmis<sup>[21]</sup>.

### 2. Synergie mécano-chimique et soldats nasutes (*Nasute soldiers*)

Chez nombre de Rhinotermitidae *s.s.* (*Rhinotermes*, *Schedorhinotermes*), les soldats allient mandibules fonctionnelles et labre allongé en pinceau pour appliquer le venin frontal sur les plaies ou la cuticule<sup>[21]</sup>. Chez les Syntermitinae néotropicaux (*Cornitermes*, *Armitermes*), un processus frontal tubulaire a évolué de manière convergente aux côtés de mandibules fonctionnelles (« nasutes mandibulés », *mandibulate nasutes*) pour mordre et enduire simultanément.

La projection chimique à distance culmine chez les vrais **soldats nasutes** des Nasutitermitinae. Leurs mandibules sont vestigiales, tandis que le front s'allonge en un **rostre (nasus)** conique relié à une immense glande frontale occupant presque toute la capsule céphalique et comprimant le cerveau<sup>[18,21]</sup>. Menacés, ils projettent avec précision des filaments gluants de monoterpènes et résines diterpéniques à plusieurs longueurs de corps, immobilisant antennes et pattes des fourmis tandis que les monoterpènes évaporés rallient d'autres soldats<sup>[17,21]</sup>. Scholtz et al. (2008) ont confirmé que nasutes et claqueurs asymétriques forment les deux pics les plus extrêmes et disjoints de spécialisation céphalique<sup>[18]</sup>.

### 3. Autothyse suicidaire et lignées sans soldats

Comme soldats et ouvriers stériles n'ont aucun gain reproductif direct, les termites ont fait évoluer indépendamment à plusieurs reprises l'**autothyse suicidaire (*suicidal autothysis / dehiscence*)** en défense ultime<sup>[21]</sup> :

- **Déhiscence de la glande frontale chez les soldats de *Globitermes sulphureus*** : Encerclés par des fourmis, ces soldats d'Asie du Sud-Est contractent violemment l'abdomen pour rompre une zone fragile de la cuticule thoracique ventrale (devant les hanches antérieures), libérant un fluide jaune vif très visqueux qui durcit à l'air et englue mortellement les assaillants. Bordereau et al. (1997) ont réfuté l'origine salivaire anciennement supposée, démontrant que ce gigantesque réservoir thoraco-abdominal est une glande frontale hyper-spécialisée dépourvue d'ouverture externe fonctionnelle, ne pouvant se vider que par **déhiscence**<sup>[2]</sup>.

- **Le « sac à dos bleu » des vieux ouvriers de *Neocapritermes taracua*** : Šobotník et al. (2012) ont révélé dans *Science* qu'en vieillissant — à mesure que leurs mandibules s'usent et que leur efficacité de fourragement décline — les ouvriers de ce termite amazonien accumulent des cristaux protéiques bleus riches en cuivre (protéine de type laccase BP76, surnommée « sac à dos bleu ») dans deux poches dorsales externes à la jonction thoraco-abdominale<sup>[20]</sup>. Lors d'une attaque, la rupture corporelle mélange instantanément BP76 aux précurseurs inoffensifs d'hydroquinone des glandes salivaires internes, produisant des gouttelettes toxiques, corrosives et collantes de **benzoquinones** — illustrant l'allocation des tâches suicidaires selon la valeur résiduelle de fourragement<sup>[20]</sup>.

- **Rupture corporelle d'ouvriers chez les Apicotermitinae sans soldats** : Plusieurs lignées d'Apicotermitinae (tels *Ruptitermes* néotropicaux et divers humivores africains) ont perdu secondairement la caste soldat ; leurs ouvriers rompent l'abdomen ou la jonction thoraco-abdominale pour libérer un contenu intestinal visqueux ou des sécrétions hémocœliennes<sup>[16]</sup>. Poiani et Costa-Leonardo (2016) ont démontré chez *Ruptitermes reconditus*, *R. xanthochiton* et *R. pitan* que ces structures dorsales paires ne sont pas des glandes exocrines typiques, mais des **organes déhiscents (*dehiscent organs*)** issus de cellules du corps gras qui éclatent en libérant des sécrétions adhésives riches en protéines<sup>[16]</sup>.

## 7. Coordination défensive coloniale, signaux d'alarme et compromis d'investissement {#sec-7}

### 1. Alarmes vibratoires de substrat et phéromones d'alarme chimiques

En cas d'intrusion, les termites mobilisent rapidement toute la colonie dans l'obscurité des galeries grâce à des signaux vibratoires et chimiques couplés :

- **Alarme vibratoire de substrat** : De nombreuses espèces (*Zootermopsis*, *Macrotermes*, *Cryptotermes*) frappent les parois de la tête (*head-banging / drumming*) ou vibrent à haute fréquence (*tremulation*), émettant dans le bois ou le sol des impulsions basse fréquence à faible atténuation qui ordonnent le repli des ouvriers et guident les soldats vers la source.

- **Phéromones d'alarme chimiques et réponses divergentes par caste** : Les monoterpènes volatils de la glande frontale et les **phéromones de piste (*trail pheromones*)** de la glande sternale forment un système double<sup>[21]</sup>. Sur le point d'attaque, les **soldats** manifestent une chimiotaxie positive et une agressivité accrue en affluant en renfort, tandis que les **ouvriers** adoptent une chimiotaxie négative ou un repli défensif pour évacuer œufs et larves et murer la brèche<sup>[21]</sup>.

### 2. Géométrie architecturale, tactiques des ouvriers et colonnes de fourragement à l'air libre

- **Géométrie des galeries et emmurement défensif (*walling-off / entombment*)** : Entrées et galeries troncales forment des goulots étroits, labyrinthes et impasses qui neutralisent la supériorité numérique des fourmis et démultiplient l'efficacité de quelques soldats<sup>[14]</sup>. Si une ligne cède ou qu'une chambre est infectée, les ouvriers exécutent en quelques minutes un **emmurement défensif** de terre et de fèces, allant si nécessaire jusqu'à isoler dehors leurs propres soldats engagés ou les chambres malades pour sauver le cœur colonial<sup>[14]</sup>. Chez certains humivores (*Cubitermes* et Apicotermitinae sans soldats), les ouvriers courbent aussi l'abdomen pour enduire d'excréments collants ou répulsifs les antennes et mandibules des intrus (**défense fécale**).

- **Évitement cryptique contre colonnes à découvert** : La majorité fourrage de nuit sous galeries couvertes. À l'inverse, quelques lignées fourrageant à l'air libre (*Hospitalitermes*, *Longipeditermes* en Asie du Sud-Est ; *Hodotermes* et certains *Macrotermes* en Afrique) marchent à découvert sur de longues distances : les ouvriers désarmés défilent au centre, encadrés de chaque côté par des rangées de soldats tournés vers l'extérieur formant un « garde-corps vivant » mobile<sup>[14,17]</sup>.

- **Défense frontalière intraspécifique** : Les termites à pièces séparées reconnaissent leurs compagnons de nid via les profils d'**hydrocarbures cuticulaires (CHCs)** ; toute rencontre avec des voisins conspécifiques au profil distinct déclenche de vifs combats suivis du murage rapide des galeries frontalières.

### 3. Proportions de soldats et compromis macroévolutifs d'investissement

Stériles et incapables de se nourrir seuls pour la plupart, trop de soldats grèvent le budget nutritif, trop peu exposent la colonie. Leur proportion varie donc fortement selon les espèces (généralement entre 1 % et 30 %, parfois davantage chez certains *Hospitalitermes* ou Kalotermitidae, et 0 % chez les Apicotermitinae sans soldats)<sup>[7]</sup> et s'ajuste plastiquement selon prédation, ressources et taille coloniale.

À l'échelle macroévolutive s'observent des compromis nets entre **fortification du nid, armement mécanique et armement chimique** :

- **Xylophages en une seule pièce** : Protégés par le bois massif, ils privilégient des **soldats tête-bouchon phragmotiques** ou mordeurs robustes à faible coût numérique, sans guère de projection chimique ;

- **Fourrageurs externes à pièces séparées** : Exposés en surface et en canopée, ils ont massivement radié vers des **nasutes projeteurs de colle** peu coûteux individuellement (Nasutitermitinae) ou des **soldats dimorphes/trimorphes** combinant frappes mécanique et chimique ;

- **Humivores souterrains** : Abrités par le sol et les galeries étroites, ils se sont spécialisés en **claqueurs asymétriques** létaux d'un seul coup, ou ont — chez plusieurs Apicotermitinae — abandonné la caste soldat au profit d'une défense ouvrière peu coûteuse fondée sur l'**autothyse suicidaire**, la défense fécale et l'emmurement<sup>[12,16,18,21]</sup>.

## 8. Références {#sec-8}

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
