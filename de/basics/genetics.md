---
layout: default
title: Genome, Chromosomen und Epigenetik der Termiten
description: "Überblick über Meilensteine der Termiten-Genomsequenzierung und vergleichende Genomik, Evolution chemosensorischer und immunologischer Genfamilien, Karyotypen und geschlechtsgekoppelte Translokationsketten in der männlichen Meiose, DNA-Methylierung, RNAi-Funktionsnachweise zur Kastenregulation sowie Transposon-Dynamik und horizontalen Gentransfer."
lang: de
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [Termiten, Genom, Chromosomen, Translokationsketten, Epigenetik, DNA-Methylierung, RNAi, Transposons]
permalink: /de/basics/genetics/
---

# Termiten-Grundlagen: Genome, Chromosomen und Epigenetik

<p class="muted">← Zurück zur <a href="{{ site.base_url }}/de/basics/">Grundlagen-Übersicht</a>.</p>

<ul class="basics-toc">
  <li><a href="#sec-1">1. Meilensteine der Genomsequenzierung und vergleichende Genomik im Überblick</a></li>
  <li><a href="#sec-2">2. Expansion und Kontraktion von Genfamilien sowie Evolution der Sozialität</a></li>
  <li><a href="#sec-3">3. Chromosomen-Karyotypen und geschlechtsgekoppelte Translokationsketten</a></li>
  <li><a href="#sec-4">4. Epigenetik, nicht-codierende Regulation und funktionelle RNAi-Validierung</a></li>
  <li><a href="#sec-5">5. Evolution der Genomgröße, Transposon-Dynamik und horizontaler Gentransfer</a></li>
  <li><a href="#sec-6">Literatur</a></li>
</ul>

## 1. Meilensteine der Genomsequenzierung und vergleichende Genomik im Überblick {#sec-1}

Seit der Veröffentlichung des ersten Termiten-Referenzgenoms im Jahr 2014 hat sich die Termiten-Genomik schrittweise von frühen Short-Read-Entwürfen hin zu Long-Read-Assemblierungen auf Chromosomenebene und groß angelegten familienübergreifenden Vergleichen entwickelt. Diese Meilenstein-Genome umspannen Ein-Stück-Nister (*one-piece nesters*) unter den niederen Termiten, die Übergangsgruppe Heterotermitidae sowie pilzzüchtende und bodenfressende höhere Termiten; zusammen mit der Schwestergruppe *Cryptocercus* und den solitären Schaben *Blattella germanica* (~2,0 Gb) und *Blatta orientalis* (~2,88 Gb) bilden sie eine vollständige evolutionäre Vergleichsreihe<sup>[1,2,3,4,5,23,24,25,26]</sup>.

| Art / Datensatz (deutscher / wissenschaftlicher Name) | Familie und evolutionäre / soziale Stellung | Publikation und Zeitschrift | Assemblierungsebene und Genomgröße | Prognostizierte proteincodierende Gene | Zentrale genomische Befunde |
| --- | --- | --- | --- | --- | --- |
| Nevada-Feuchtholztermite / *Zootermopsis nevadensis* | Archotermopsidae; niedere Termite, Ein-Stück-Nister, hochplastische Pseudergaten | Terrapon et al. (2014) / *Nature Communications*<sup>[1]</sup> | Short-Read-Entwurf; geschätzt ~562 Mb (assembliert ~491 Mb) | ~15.100 | **Erstes Termiten-Referenzgenom**; Expansion männlicher Reproduktionsgene mit Hochregulation beim König; Differenzierung chemosensorischer Genfamilien; hohe DNA-Methylierung und kastenspezifisches alternatives Spleißen |
| Natal-Großtermite / *Macrotermes natalensis* | Termitidae (Macrotermitinae); höhere Termite, Pilzzüchter, terminal sterile echte Arbeiter | Poulsen et al. (2014) / *PNAS*<sup>[2]</sup> | Short-Read-Entwurf; geschätzt ~1,3 Gb (assembliert ~1,17–1,31 Gb) | ~16.310 | **Erstes Genom einer höheren Termite**; gemeinsam mit dem symbiontischen Pilz *Termitomyces* und Darm-Metagenomen verschiedener Kasten analysiert – alle drei zusammen decken 111/128 bekannte Glykosidhydrolase-Familien ab |
| Trockenholztermite / *Cryptotermes secundus* | Kalotermitidae; Trockenholz-Ein-Stück-Nister, einfache Kolonie | Harrison et al. (2018) / *Nature Ecology & Evolution*<sup>[3]</sup> | Short-Read (2023 PacBio-HiFi-Upgrade); ~1,0–1,3 Gb | ~13.170–18.036 | Im Vergleich mit *Blattella germanica* (~2,0 Gb) und 16 weiteren Insekten zeigte sich, dass der Ursprung der Eusozialität bei Termiten mit intensiver adaptiver Evolution von Pheromonsynthese-/-wahrnehmungsgenen, genregulatorischer Umprogrammierung und Transposon-Dynamik einherging |
| Formosa-Termite / *Coptotermes formosanus* | Heterotermitidae; unterirdischer Mehrnest-Typ, weltweit bedeutender Bauholzschädling | Itakura et al. (2020) / *Journal of Asia-Pacific Entomology*<sup>[4]</sup> | Entwurf (CopFor1.0); ~876 Mb | ~12.983 | Erster Genomentwurf von *C. formosanus* mit Schwerpunkt auf dem Pyruvatdehydrogenase-Komplex (PDC) und Genen des Energiestoffwechsels |
| Japanische Bodentermite / *Reticulitermes speratus* | Heterotermitidae; Übergangsgruppe zwischen niederen und höheren Termiten, mit AQS | Shigenobu et al. (2022) / *PNAS*<sup>[5]</sup> | Hochwertiger Entwurf; assembliert ~881 Mb (Durchflusszytometrie ~1,0 Gb) | ~15.591 | Gemeinsame Analyse von Genom, Mehrkasten-Transkriptomen und Methylom zeigte, dass **Tandem-Genduplikationen** (Lipocaline, Cellulasen, Lysozyme, GGPP-Synthase und termitenspezifische Gene) die Kastenspezialisierung antreiben |
| Europäische Bodentermite / *Reticulitermes lucifugus* | Heterotermitidae; unterirdischer Mehrnest-Typ, mit AQS | Martelossi et al. (2023) / *Insect Molecular Biology*<sup>[23]</sup> | Illumina-Short-Read-Entwurf; 811 Mb (N50 = 0,04 Mb) | — | Europäische *Reticulitermes*-Genomressource, vielfach genutzt für Vergleiche mit *Cryptocercus* und zum Geschlechtsdeterminationsgen *Doublesex* |
| **Datensatz aus 47 Blattodea-Genomen** (45 Termitenarten + *Cryptocercus* + *Blatta orientalis*) | Deckt 11/13 Termitenfamilien und 12/18 Termitidae-Unterfamilien ab | Liu et al. (2025) / *Nature Communications*<sup>[24]</sup> | ONT-Long-Reads + Omni-C/Hi-C (22 nahezu auf Chromosomenebene); Termiten 0,481–1,706 Gb | Termiten 13.939–26.016 (Median-BUSCO 99,4 %) | Zeigte eine starke positive Korrelation zwischen Genomgröße und Transposon-Anteil bei Termiten (R<sup>2</sup>=0,909); Genomexpansion und steigende Genzahl in abgeleiteten Termitidae-Linien fallen eng mit dem Ursprung der Bodenfresserei (Geophagie) zusammen |
| Chinesische Bodentermite / *Reticulitermes chinensis* | Heterotermitidae; bedeutender Bau- und Forstschädling in China | Yue et al. (2026) / *Scientific Data*<sup>[25]</sup> | PacBio + Hi-C **Chromosomenebene** (21 Pseudochromosomen, 94 % verankert); 1,02 Gb (N50 = 47,29 Mb) | 23.733 (BUSCO 97,6 %) | Hochkontinuierliches Referenzgenom auf Chromosomenebene für *Reticulitermes* mit 48,74 % repetitiven Sequenzen |
| Nordamerikanische und asiatische Holzschaben / *Cryptocercus punctulatus* & *C. meridianus* | Cryptocercidae; Schwestergruppe der Termiten (holzbewohnende Schaben mit biparentaler Brutpflege) | Jones, Mikhailova et al. (2026) / *Genome Biology and Evolution*<sup>[26]</sup> | ONT + Hi-C nahezu auf Chromosomenebene; *C. punctulatus* 1,189 Gb, *C. meridianus* 0,820 Gb | 18.688 / 15.909 (BUSCO >99,5 %) | Bestätigte, dass Genomreduktion, Kontraktion ionotroper Rezeptoren, bimodale Genkörper-CpG-Methylierung und gelockerter Selektionsdruck (hohes dN/dS) **dem Ursprung der Termiten-Eusozialität vorausgingen** und bereits im Holzschaben-Stadium einsetzten |

Die 2014 publizierten Genome von *Zootermopsis nevadensis* und *Macrotermes natalensis* markierten die beiden Extreme des sozialen Komplexitätsspektrums der Termiten<sup>[1,2,20]</sup>. Die großskaligen Long-Read-Genome auf Chromosomenebene der Jahre 2025–2026 (der Datensatz aus 47 Blattodea-Genomen, zwei *Cryptocercus*-Arten sowie gruppenübergreifende Vergleiche zwischen Holzschaben und Termiten) haben hingegen viele frühere Annahmen revidiert: Zahlreiche genomische Merkmale, die zuvor der Eusozialität selbst zugeschrieben wurden (etwa Genomverkleinerung, Kontraktion chemosensorischer Gene und teilweiser Verlust von Immungenen), traten tatsächlich bereits beim holzfressenden subsozialen Vorfahren (*Cryptocercus*-Stadium) auf. Die zentralen genetischen Innovationen nach dem Übergang zur Eusozialität konzentrierten sich vielmehr auf die Verfestigung strikter Monogamie, die Umprogrammierung der Kastenregulationsnetzwerke und Tandem-Genduplikationen<sup>[5,22,24,26]</sup>.

## 2. Expansion und Kontraktion von Genfamilien sowie Evolution der Sozialität {#sec-2}

### 2.1 Kontraktion und gerichtete Spezialisierung chemosensorischer Gene: Divergenz gegenüber Hymenoptera

Chemische Kommunikation ist für den Zusammenhalt großer Insektenstaaten unverzichtbar, doch Termiten und Hautflügler (Ameisen, Bienen) schlugen bei der Evolution ihrer chemosensorischen Genfamilien gegensätzliche Wege ein:

- **Das Muster ionotroper Rezeptoren (IRs) bei Schaben und Termiten**: Bei der generalistischen solitären Schabe *Blattella germanica* entdeckten Robertson et al. (2018) das bislang größte chemosensorische Genrepertoire unter Arthropoden — bis zu 431 Geschmackrezeptoren (GRs) und eine noch extremere Expansion der **ionotropen Rezeptoren (Ionotropic Receptors, IRs) auf mindestens 897 Gene (604 intakte Gene)**, während die Zahl der Geruchsrezeptoren (ORs) vergleichsweise gering blieb (123 Gene)<sup>[27]</sup>. Im Gegensatz dazu durchliefen *Cryptocercus* und Termiten beim Übergang in geschlossene Holzhabitate (so besitzt *Zootermopsis nevadensis* nur noch rund 150 IRs) insgesamt eine deutliche **Kontraktion** von IRs und GRs, was den ökologischen Wandel von der omnivoren Lebensweise hin zu obligater Xylophagie und kryptischer Lebensweise widerspiegelt<sup>[1,3,26,27]</sup>.

- **Gerichtete Spezialisierung sozialer Kommunikationsgene**: Trotz insgesamt geringerer Rezeptorzahl als bei *B. germanica* unterliegen bei Termiten bestimmte **IR-Unterfamilien**, **Lipocaline (*lipocalins*)**, **Geruchsstoff-bindende Proteine (OBPs)** und Pheromonsynthese-Enzyme starker positiver Selektion und zeigen kastenspezifische Expression — spezialisiert auf die Erkennung von kutikulären Kohlenwasserstoffen (CHCs) von Nestgenossen, Königinnen-/Königspheromonen und Spurpheromonen<sup>[1,3,5]</sup>. Dies steht in markantem Gegensatz zu Ameisen, die zur CHC-Wahrnehmung die **Geruchsrezeptoren (ORs)** (insbesondere die 9-Exon-Unterfamilie) massiv expandierten, und belegt eine ausgeprägte molekulare Divergenz<sup>[3,27]</sup>.

### 2.2 Kontraktion der individuellen Immungene und Kompensation durch soziale Immunität

He et al. (2021) verglichen Genome und Transkriptome von 18 solitären, subsozialen und eusozialen Schaben- und Termitenarten und stellten fest, dass der evolutionäre Übergang zur Termiten-Eusozialität mit einer **Kontraktion der Diversität individueller Immungenfamilien** einherging<sup>[21]</sup>. Zwar blieben die zentralen Immunsignalwege (IMD, Toll, JNK, JAK-STAT) insgesamt erhalten, doch nahm die Vielfalt antimikrobieller Effektorpeptide deutlich ab — der Verlust des antifungalen Peptids ***drosomycin*** lässt sich sogar bis zum gemeinsamen Vorfahren von *Cryptocercus* und Termiten zurückverfolgen<sup>[21]</sup>. Zusammen mit Verhaltens- und Expressionsdaten zeigt dies, dass Termiten die energieaufwendige Redundanz der individuellen angeborenen Immunität evolutionär teilweise durch **soziale Immunität** auf Kolonieebene ersetzten (Verhaltens- und Effektormechanismen der sozialen Immunität siehe im Kapitel zu Symbionten, Termitophilen und natürlichen Feinden)<sup>[21]</sup>.

### 2.3 Tandem-Genduplikationen, geißellose Spermien und Verfestigung strikter Monogamie

- **Tandem-Duplikationen als Motor funktioneller Kasten-Innovationen**: Die detaillierte Analyse von *Reticulitermes speratus* durch Shigenobu et al. (2022) enthüllte, dass zahlreiche eng benachbart auf den Chromosomen liegende **Tandem-Duplikate (*tandem gene duplicates*)** stark divergente Kasten- und Gewebeexpressionsmuster entwickelten. Dazu zählen Lipocaline (chemische Kommunikation), endogene Cellulasen (Verdauung und Trophallaxis), Lysozyme (Eierkennung und soziale Immunität), Geranylgeranylpyrophosphat-Synthase (chemische Verteidigung der Frontaldrüse von Soldaten) sowie termitenspezifische neue Gene, die exklusiv in den akzessorischen Ovarialdrüsen der Königin exprimiert werden — ein klarer Beleg dafür, dass Sub- und Neofunktionalisierung nach Tandem-Duplikation ein zentraler Motor der Kastenspezialisierung sind<sup>[5]</sup>.

- **Stufenweiser Verlust von Spermiengeißel-Genen und strikte Monogamie**: Die 2026 in *Science* veröffentlichte umfassende vergleichend-genomische Studie von Cui et al., die solitäre Schaben, Holzschaben und zahlreiche Termitenlinien einschloss, wies nach, dass nach dem Wegfall der Spermienkonkurrenz unter strikter Monogamie die Gene für den Aufbau von Spermiengeißeln und die axonemale Motilität einem **stufenweisen Verlust** unterlagen: Die basalste Art *Mastotermes darwiniensis* bewahrt noch einen Teil dieser Gene und bildet schwach bewegliche, multiflagellate Spermien mit rund hundert Geißeln, während alle übrigen Termitenlinien vollständig **geißellose, unbewegliche Spermien** entwickelten und damit strikte Monogamie genetisch wie physiologisch unumkehrbar fixierten<sup>[22]</sup>.

### 2.4 Langlebigkeit, DNA-Reparatur und Transposon-Abwehrgene

Hinsichtlich der genomischen Anti-Aging-Mechanismen langlebiger Könige und Königinnen zeigen Studien an höheren Termiten wie *Macrotermes bellicosus*, dass Geschlechtstiere neben einer hohen Expression antioxidativer Systeme (Superoxiddismutase, Katalase, Peroxiredoxin) auch in somatischen Geweben dauerhaft hohe Expressionsniveaus von **piRNA-Signalweg-Genen (wie** ***piwi*** **und** ***ago3*****)** sowie DNA-Reparaturgenen aufrechterhalten. Dadurch unterdrücken sie während ihrer zehn- bis über zwanzigjährigen Lebensspanne wirksam genomische Schäden durch aktivierte Transposons (TEs); im Gegensatz dazu kommt es bei kurzlebigen, außerhalb des Nests furagierenden Großarbeitern mit zunehmendem Alter zu einer ausgeprägten Derepression und sprunghaften Aktivierung von Transposons<sup>[28,29]</sup>.

## 3. Chromosomen-Karyotypen und geschlechtsgekoppelte Translokationsketten {#sec-3}

### 3.1 Karyotyp-Diversität und Austausch der XX/XY-Geschlechtschromosomen

Laut der *Blattodea Karyotype Database* (Jankásek et al. 2021), die 229 Arten und 355 Populationen der Blattodea (darunter **91 Arten und 146 Populationen** von Termiten) erfasst, variiert die diploide Chromosomenzahl der Termiten erheblich — von **2n = 22** bis hin zu **2n = 96–98** bei der basalen Gattung *Mastotermes*<sup>[10]</sup>. Insgesamt zeigt sich ein ausgeprägtes Muster von **„hoher Variabilität bei niederen und starker Konservierung bei höheren Termiten“**: Niedere Termiten wie Kalotermitidae erfuhren häufige Robertsonsche Fusionen/Fissionen und Mehrfachtranslokationen, weshalb ihre Karyotypen innerhalb von Gattungen und sogar Arten stark variieren; bei Heterotermitidae/Rhinotermitidae und Termitidae sind die Karyotypen hingegen äußerst konservativ, wobei sich die weitaus meisten Arten um **2n = 42** stabilisieren (überwiegend einfache XX/XY-Systeme oder kleine geschlechtsgekoppelte Translokationskomplexe)<sup>[9,10]</sup>.

Bei der Geschlechtsdetermination bewahren die meisten solitären Schaben und *Cryptocercus* das ursprüngliche **XX/X0**-System, während Termiten allgemein ein **XX/XY**-System sowie davon abgeleitete multiple Geschlechtschromosomensysteme entwickelten<sup>[10,11]</sup>. Vergleichende Genom- und Transkriptomanalysen von Fraser et al. (2024) zeigten, dass das X-Chromosom von *Macrotermes natalensis* groß und stark differenziert ist und eine typische Dosiskompensation aufweist, jedoch **nicht homolog** zum X-Chromosom von *Blattella germanica* ist — ein Nachweis für **Geschlechtschromosomen-Turnover (*sex chromosome turnover*)** im Verlauf der Termitenevolution; bei einigen anderen Termitenarten sind die Geschlechtschromosomen dagegen weniger stark differenziert und könnten evolutionär jüngere Neo-Geschlechtschromosomen darstellen<sup>[11]</sup>.

### 3.2 Multiple geschlechtsgekoppelte Translokationsringe/-ketten in der männlichen Meiose und theoretische Debatte

Das charakteristischste Phänomen der Termiten-Zytogenetik ist das weit verbreitete Auftreten **permanenter geschlechtsgekoppelter reziproker Translokationskomplexe** in der männlichen Meiose **(*sex-linked translocation rings/chains*, auch *permanent segmental interchange complexes*)**. Erstmals 1977 von Syren und Luykx bei *Incisitermes schwarzi* entdeckt<sup>[6]</sup>, wurde diese Struktur seither wiederholt bei *Incisitermes*, *Kalotermes*, *Neotermes*, *Reticulitermes* sowie zahlreichen australischen, europäischen und neotropischen Termitengruppen nachgewiesen und ist mehrfach unabhängig entstanden<sup>[7,9,10]</sup>.

Die zytogenetischen Mechanismen und genetischen Folgen umfassen:

- **Kaskadenartige Expansion multipler Geschlechtschromosomen**: Wenn Autosomen reziproke Translokationen mit X- oder Y-Chromosomen eingehen, werden zuvor frei segregierende Autosomen in das geschlechtsgekoppelte System eingebunden, wodurch multiple Systeme wie X<sub>1</sub>X<sub>2</sub>Y oder X<sub>1</sub>X<sub>2</sub>Y<sub>1</sub>Y<sub>2</sub> entstehen<sup>[10]</sup>. Akkumulieren sich mehrere Translokationsrunden, paaren sich die beteiligten Chromosomen in der Metaphase I der männlichen Meiose bei extremen Arten wie *Incisitermes schwarzi* nicht mehr paarweise zu Bivalenten, sondern verbinden sich Ende-an-Ende zu gewaltigen ring- oder kettenförmigen Multivalenten aus **12, 14 oder sogar mehr als 16 Chromosomen** — fast die Hälfte des gesamten Genoms ist damit direkt an die Geschlechtsdeterminationsregion gekoppelt<sup>[6,8]</sup>.

- **Alternierende Segregation und „permanente Translokationsheterozygotie“**: In der männlichen Meiose trennt eine hochgeordnete **alternierende Segregation (*alternate segregation*)** den gesamten X-Chromosomensatz und den gesamten Y-Chromosomensatz geschlossen zu entgegengesetzten Polen, sodass nur zwei Typen balancierter Gameten entstehen (nur X-Satz oder nur Y-Satz). Luykx (1981) wies dieses an Translokationsheterozygotie gekoppelte Vererbungsmuster direkt mithilfe geschlechtsgekoppelter Esterase-Loci nach<sup>[8]</sup> — funktionell stark vergleichbar mit der permanenten Translokationsheterozygotie bei Nachtkerzen (*Oenothera*).

- **Theoretische Debatte: Motor der Eusozialität oder Nebenprodukt von Inzucht?** Seit ihrer Entdeckung lösten Translokationsketten eine jahrzehntelange evolutionstheoretische Kontroverse aus. Luykx und Syren (1979) sowie Lacy (1980) formulierten die bekannte **„Hypothese der geschlechtsgekoppelten Verwandtschaftsasymmetrie“**: Da zahlreiche Autosomen an Geschlechtschromosomen gekoppelt sind, vererben Männchen den gesamten Y-gekoppelten Satz an alle Söhne und den gesamten X-gekoppelten Satz an alle Töchter, was bei diploiden Termiten eine höhere Verwandtschaft zwischen gleichgeschlechtlichen als zwischen gegengeschlechtlichen Geschwistern erzeugt (ähnlich der Haplodiploidie der Hymenoptera) und den Ursprung der Eusozialität hätte begünstigen können<sup>[7,30]</sup>. Nachfolgende phylogenetische Analysen und theoretische Modelle (z. B. Crozier & Luykx 1985; Roisin 2001) widerlegten diese Hypothese jedoch überzeugend: Erstens treten große Translokationsketten im Stammbaum nur verstreut als mehrfach unabhängig abgeleitete Merkmale auf und stellen keinen Urzustand basaler Termiten dar; zweitens senkt eine erhöhte Verwandtschaft zu gleichgeschlechtlichen Geschwistern zwangsläufig die Verwandtschaft zu gegengeschlechtlichen Geschwistern und kann Altruismus in Kolonien, in denen beide Geschlechter als Arbeiter und Soldaten dienen, kaum generell antreiben<sup>[31]</sup>. Nach heutigem Konsens waren geschlechtsgekoppelte Translokationsketten nicht der ursprüngliche Auslöser der Eusozialität, sondern vielmehr eine **sekundäre Anpassung an häufige Geschwisterinzucht** (über Ersatzgeschlechtstiere): Indem sie in männlichen Nachkommen große Genomabschnitte generationsübergreifend in permanenter Heterozygotie fixieren, puffern sie Inzuchtdepression unter starker Verwandtenpaarung wirksam ab<sup>[6,8,31]</sup>.

(Hinweis: Neben Chromosomentranslokationen entwickelten Termiten auch mehrfach unabhängig das fakultativ parthenogenetische Nachfolgesystem AQS; siehe das Kapitel zu Sozialstruktur, Kasten und Lebenszyklus<sup>[12]</sup>.)

## 4. Epigenetik, nicht-codierende Regulation und funktionelle RNAi-Validierung {#sec-4}

### 4.1 Unter Insekten außergewöhnlich hohe CpG-DNA-Methylierung und alternatives Spleißen

Die Erhaltung von DNA-Methylierungssystemen variiert innerhalb der Insekten drastisch. *Drosophila melanogaster* hat die klassischen Methyltransferasen *Dnmt1* und *Dnmt3* verloren und weist nahezu keine klassische intragene CpG-Methylierung auf; Termiten hingegen bewahren das vollständige *Dnmt1*/*Dnmt3*-Enzymsystem und besitzen eines der höchsten bekannten Niveaus **intragener (*intragenic*) CpG-DNA-Methylierung** unter allen Insekten<sup>[13,14]</sup>:

- **Weit verbreitet und funktionell konserviert**: Glastad et al. (2013) wiesen bei *Reticulitermes flavipes* und *Coptotermes formosanus* starke CpG-Methylierungssignale in exprimierten Genen nach, die bevorzugt ubiquitär stark exprimierte, evolutionär konservierte Housekeeping-Gene betreffen<sup>[13]</sup>. Die Genomanalyse von *Cryptocercus* im Jahr 2026 bestätigte, dass dieses bimodale Muster der Genkörper-CpG-Methylierung bereits in der Schwestergruppe der Termiten etabliert war<sup>[26]</sup>.

- **Kasten-/geschlechtsspezifische differenzielle Methylierung gekoppelt an alternatives Spleißen**: Mittels Gesamtgenom-Bisulfitsequenzierung von *Zootermopsis nevadensis* wiesen Terrapon et al. (2014) und Glastad et al. (2016) extrem hohe Genkörper-Methylierung sowie ausgeprägte differenziell methylierte Regionen (DMRs) zwischen Kasten und Geschlechtern nach<sup>[1,14]</sup>. Entscheidend ist, dass zwischen Kasten differenziell methylierte Gene signifikant häufiger **alternatives Spleißen (*alternative splicing*)** zeigen und stark für entwicklungsregulatorische Funktionen, Transkriptionsfaktor-Bindestellen sowie microRNA-Regulationsmerkmale angereichert sind — ein Hinweis darauf, dass DNA-Methylierung vor allem durch koordinierte Steuerung des alternativen Exon-Spleißens kastenspezifische Transkript-Isoformen feinjustiert<sup>[1,14]</sup>.

### 4.2 Hormon–Ernährungs-Regulationsachse und funktionelle Genvalidierung mittels RNAi

Mit der Etablierung von Mikroinjektion und Verfütterung doppelsträngiger RNA (dsRNA) bei Termiten können Forschende mithilfe von **RNA-Interferenz (RNAi)** zentrale Kandidatengene direkt ausschalten und kausal die Schlüsselrollen des Juvenilhormons (JH) samt seines konservierten MEKRE93-Metamorphose-Signalwegs<sup>[16,17]</sup>, von Ecdyson (20E), Nährstoffwahrnehmung und Geschlechtsdeterminationswegen bei der Kastendifferenzierung belegen:

| Zielgen / Signalweg | Untersuchte Art | Physiologische / regulatorische Rolle | RNAi-Knockdown-Phänotyp und empirische Schlussfolgerung | Literatur |
| --- | --- | --- | --- | --- |
| Hexamere Speicherproteine (*Hex-1*, *Hex-2*) | *Reticulitermes flavipes* | JH-induzierte Speicherproteine, die als negative Bremse der Soldatendifferenzierung wirken | Das Silencing von *Hex-1*/*Hex-2* lässt die Umwandlungsrate von Arbeitern zu Soldaten drastisch ansteigen und belegt einen „Status-quo“-Mechanismus zur Erhaltung eines hohen Arbeiteranteils | Zhou et al. (2006) *PNAS*<sup>[15]</sup> |
| JH-Rezeptorgen (*Methoprene-tolerant, Met*) | *Zootermopsis nevadensis* | Nukleärer Juvenilhormon-Rezeptor (Ausgangspunkt des MEKRE93-Signalwegs) | Knockdown von *Met* hemmt die soldatenspezifische Morphogenese erheblich (Mandibelverlängerung und Kopfkapselvergrößerung blockiert) und beweist, dass JH über *Met* direkt die Soldatenmorphologie steuert | Masuoka et al. (2015) *Insect Biochem. Mol. Biol.*<sup>[32]</sup> |
| Ecdyson-Signalweg | *Zootermopsis nevadensis* | Nachgeschaltete Regulation durch 20-Hydroxyecdyson (20E) | Störung der Ecdyson-Signalgebung blockiert die soldatentypische Sklerotisierung und Pigmentierung der Kopfkapsel und zeigt das Zusammenspiel von JH und 20E bei Morphogenese und Kutikulareifung | Masuoka & Maekawa (2016) *FEBS Lett.*<sup>[33]</sup> |
| Gene des TGF-β-Signalwegs | *Zootermopsis nevadensis* | Signalbrücke zwischen Ernährung und Wachstum/Entwicklung | Vor der Vorsoldaten-Häutung im Kopf stark exprimiert; RNAi-Knockdown verursacht hohe Mortalität oder blockiert die JH-induzierte Vorsoldaten-Häutung und belegt die Übersetzung hormoneller Signale in Kastenhäutungen | Masuoka et al. (2018) *PLOS Genetics*<sup>[34]</sup> |
| Uratoxidase-Gen (*RsUAOX*) | *Reticulitermes speratus* | Königsspezifisches Katalyseenzym der Harnsäure-Stickstoffrückgewinnung | Knockdown von *RsUAOX* schwächt Eiablage und Fruchtbarkeit reifer Königinnen deutlich und zeigt, dass das königliche Stoffwechselmonopol über das Stickstoffrecycling deren hohe Fekundität trägt | Konishi et al. (2023) *Proc. R. Soc. B*<sup>[35]</sup> |
| Geschlechtsdeterminationsgen *Doublesex* (*RsDsx*) | *Reticulitermes speratus* | Männchenspezifisch exprimierter Transkriptionsfaktor der Geschlechtsdifferenzierung | Kombination aus dsRNA-Knockdown und Bindestellen-Vorhersage identifizierte *RsDsx*-regulierte Zielgene für männliche Spermatogenese und Langlebigkeit (einschließlich Kandidaten wie *piwi*) | Fujiwara, Miyazaki & Maekawa (2024) *PLOS ONE*<sup>[36]</sup> |

Darüber hinaus zeigten Yaguchi et al. (2023) für die Evolution des **Vitellogenins (Vg)**, dass sich die vier *Vg*-Gene von *Reticulitermes speratus* in zwei Zweige — *RsVg1–3* und *RsVg4* — aufspalten: *RsVg1–3* werden in hochfruchtbaren Königinnen stark exprimiert, während *RsVg4* spezifisch im Kopf und abdominalen Fettkörper steriler Arbeiter, Nymphen und geflügelter Geschlechtstiere stark exprimiert wird, was auf eine Neofunktionalisierung nach Genduplikation hin zu nicht-reproduktiven Kastenfunktionen hinweist<sup>[19]</sup>. Korb et al. (2021) fassten die nachgeschalteten Module, die bei sozialen Insekten Lebensspanne und Fruchtbarkeit entkoppeln, als **TI-J-LiFe-Netzwerk (TOR/IIS–JH–Lifespan and Fecundity)** zusammen<sup>[18]</sup>.

## 5. Evolution der Genomgröße, Transposon-Dynamik und horizontaler Gentransfer {#sec-5}

### 5.1 Genomreduktion sowie Expansion und Beseitigung von Transposons (TEs)

Stellt man solitäre Schaben (*Blattella germanica* ~2,0 Gb, *Blatta orientalis* ~2,88 Gb), rezente Termiten (**0,48–1,71 Gb**, Mittelwert ~0,87 Gb) und die Schwestergruppe *Cryptocercus* (0,82–1,19 Gb) nebeneinander, treten zwei klar unterscheidbare Gesetzmäßigkeiten der Genomgrößenevolution hervor<sup>[1,2,3,24,26]</sup>:

1. **Übergreifende Reduktion beim Übergang zu Xylophagie und Sozialität**: Die Genome von Termiten und *Cryptocercus* sind durchweg mehr als halb so klein wie die solitärer omnivorer Schaben, was die mit Nahrungsspezialisierung und kryptischer Nestlebensweise verbundene Genfamilienkontraktion und Genomstraffung widerspiegelt<sup>[22,26]</sup>.

2. **Transposon-getriebene bidirektionale Schwankungen innerhalb der Termiten**: Innerhalb der Termiten variiert die Genomgröße dennoch um mehr als das Dreifache (von ~0,48–0,56 Gb bei Arten wie *Zootermopsis nevadensis* bis über 1,7 Gb bei manchen bodenfressenden höheren Termiten)<sup>[24]</sup>. Die Regressionsanalyse von Liu et al. (2025) an 47 Blattodea-Genomen bestätigte, dass der **Transposon-Anteil (TEs) 90,9 % der Genomgrößenvariation bei Termiten erklärt (R**<sup>2</sup> **= 0,909, p < 10**<sup>-6</sup>**)**, und dass abgeleitete Linien der Termitidae (abgesehen von basalen Unterfamilien wie Macrotermitinae) parallel zur Entstehung der Bodenfresserei eine deutliche Zunahme von Genomgröße und Genzahl erfuhren<sup>[24]</sup>. Zugleich zeigten hochwertige Long-Read-Studien von Post et al. (2023) und Qiu et al. (2023), dass die Transposon-Häufigkeit zwischen Termitenlinien negativ mit dem DNA-Methylierungsgrad korreliert und linienspezifisch schwankt, was auf ein fortwährendes evolutionäres „Wettrüsten“ zwischen Transposon-Expansion und epigenetischer Unterdrückung hindeutet<sup>[29,37]</sup>.

### 5.2 Empirische Befunde und Abgrenzung zum horizontalen Gentransfer (HGT)

Vor dem Hintergrund der starken Abhängigkeit der Termiten von mikrobieller Verdauung stand die Rolle des **horizontalen Gentransfers (Horizontal Gene Transfer, HGT)** in der Termiten-Genomevolution lange im Fokus der Forschung. Die heutigen molekularen Daten verlangen eine strikte Trennung zweier völlig unterschiedlicher Ebenen — des **Termiten-Wirtsgenoms** und der **Genome der symbiontischen Darmprotisten und -bakterien**:

- **Endogene GHF9-Cellulasen des Wirts stammen nicht aus bakteriellem HGT**: Als 1998 die von Termiten selbst codierte GHF9-Endo-β-1,4-Glucanase entdeckt wurde, vermutete man zunächst einen horizontalen Gentransfer aus Darmbakterien. Die Bilateria-übergreifende phylogenetische Analyse von Lo, Watanabe und Sugimura (2003) widerlegte diese Hypothese eindeutig: Die GHF9-Cellulasen von Termiten, Schaben, Krebstieren und sogar Weichtieren bilden eine monophyletische Gruppe und bewahren typische eukaryotische Intron-/Exon-Strukturen, was belegt, dass es sich um ein **uraltes endogenes Gen aus dem gemeinsamen Vorfahren der Bilateria** handelt und nicht um ein aus Darmbakterien erworbenes HGT-Produkt<sup>[38]</sup>.

- **Hohe HGT-Frequenz innerhalb des Darmsymbionten-Konsortiums**: Im deutlichen Gegensatz zur Konservierung des Wirtsgenoms findet innerhalb der Enddarm-Mikrobiota der Termiten tatsächlich häufiger horizontaler Gentransfer statt. So liefern bei anaeroben Enddarmflagellaten (wie Parabasalia) niederer Termiten bestimmte Glykosidhydrolase-Familien (etwa Linien von GHF5 und GHF7) Hinweise auf Transfers von Prokaryoten zu eukaryotischen Flagellaten oder zwischen verschiedenen Darmbakterien-Linien; im Enddarm der holzfressenden höheren Termite *Nasutitermes takasagoensis* belegten Tokuda et al. (2018) zudem, dass ein Teil der für den Xylanabbau zuständigen GH11-Xylanase-Gene von Spirochäten (*Treponema*) durch HGT aus Fibrobacteres und Firmicutes stammt<sup>[39]</sup>. Der eigentliche Schauplatz des horizontalen Gentransfers im Verdauungssystem der Termiten ist daher die **mikrobielle Gemeinschaft des Enddarms (Flagellaten und Bakterien)** und nicht das Kerngenom des Termitenwirts selbst.

## Literatur {#sec-6}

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
