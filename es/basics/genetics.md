---
layout: default
title: Genómica, cromosomas y epigenética de las termitas
description: "Revisión de los hitos de secuenciación genómica y genómica comparada de termitas, evolución de familias génicas quimiosensoriales e inmunitarias, cariotipos y cadenas de translocación de cromosomas sexuales en la meiosis masculina, metilación del ADN y regulación de castas por ARNi, así como transposones y transferencia génica horizontal."
lang: es
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [termitas, genómica, cromosomas, cadenas de translocación, epigenética, metilación del ADN, ARNi, transposones]
permalink: /es/basics/genetics/
---

# Fundamentos sobre termitas: genómica, cromosomas y epigenética

<p class="muted">← Volver al <a href="{{ site.base_url }}/es/basics/">índice de fundamentos</a>.</p>

<ul class="basics-toc">
  <li><a href="#sec-1">1. Hitos de secuenciación genómica y panorama de genómica comparada</a></li>
  <li><a href="#sec-2">2. Expansión y contracción de familias génicas y evolución social</a></li>
  <li><a href="#sec-3">3. Cariotipos y cadenas de translocación de cromosomas sexuales</a></li>
  <li><a href="#sec-4">4. Epigenética, regulación no codificante y validación funcional por ARNi</a></li>
  <li><a href="#sec-5">5. Evolución del tamaño genómico, dinámica de transposones y transferencia génica horizontal</a></li>
  <li><a href="#sec-6">Referencias</a></li>
</ul>

## 1. Hitos de secuenciación genómica y panorama de genómica comparada {#sec-1}

Desde la publicación del primer genoma de referencia de una termita en 2014, la genómica de termitas ha avanzado desde borradores tempranos de lecturas cortas hasta ensamblajes a escala cromosómica de lecturas largas y comparaciones masivas entre familias. Estos genomas emblemáticos abarcan termitas inferiores de tipo «una sola pieza», la familia de transición Heterotermitidae y termitas superiores fungicultoras y humívoras, conformando una serie evolutiva comparada completa junto con el género hermano de cucarachas xilófagas *Cryptocercus* y cucarachas solitarias como la cucaracha alemana (*Blattella germanica*, ~2,0 Gb) y la cucaracha oriental (*Blatta orientalis*, ~2,88 Gb)<sup>[1,2,3,4,5,23,24,25,26]</sup>.

| Especie / Conjunto de datos | Familia y posición evolutiva / social | Publicación y revista | Nivel de ensamblaje y tamaño genómico | Genes codificantes predichos | Hallazgos genómicos clave |
| --- | --- | --- | --- | --- | --- |
| Termita de madera húmeda / *Zootermopsis nevadensis* | Archotermopsidae; termita inferior, nido de una pieza, pseudergados altamente plásticos | Terrapon et al. (2014) / *Nature Communications*<sup>[1]</sup> | Borrador de lecturas cortas; est. ~562 Mb (ensamblado ~491 Mb) | ~15.100 | **Primer genoma de referencia de termita**; expansión y sobreexpresión en el rey de genes reproductivos masculinos; diversificación de quimiorreceptores; alta metilación del ADN y empalme alternativo sesgado por casta |
| Termita fungicultora / *Macrotermes natalensis* | Termitidae (Macrotermitinae); termita superior, fungicultora, obreras verdaderas estériles terminales | Poulsen et al. (2014) / *PNAS*<sup>[2]</sup> | Borrador de lecturas cortas; est. ~1,3 Gb (ensamblado ~1,17–1,31 Gb) | ~16.310 | **Primer genoma de termita superior**; analizado junto con el hongo simbiótico *Termitomyces* y metagenomas intestinales por casta, abarcando en conjunto 111/128 familias conocidas de glucósido hidrolasas |
| Termita de madera seca / *Cryptotermes secundus* | Kalotermitidae; madera seca de una pieza, colonias simples | Harrison et al. (2018) / *Nature Ecology & Evolution*<sup>[3]</sup> | Lecturas cortas (actualizado a PacBio HiFi en 2023); ~1,0–1,3 Gb | ~13.170–18.036 | Comparado con *Blattella germanica* (~2,0 Gb) y otros 16 insectos, reveló que el origen de la eusocialidad en termitas conllevó intensa evolución adaptativa de genes de síntesis/percepción de feromonas, remodelación reguladora y dinámica de transposones |
| Termita subterránea de Formosa / *Coptotermes formosanus* | Heterotermitidae; subterránea de piezas separadas, plaga estructural global | Itakura et al. (2020) / *Journal of Asia-Pacific Entomology*<sup>[4]</sup> | Borrador (CopFor1.0); ~876 Mb | ~12.983 | Primer borrador genómico de *C. formosanus*, centrado en el complejo piruvato deshidrogenasa (PDC) y genes del metabolismo energético |
| Termita subterránea japonesa / *Reticulitermes speratus* | Heterotermitidae; linaje de transición con sucesión asexual de reinas (AQS) | Shigenobu et al. (2022) / *PNAS*<sup>[5]</sup> | Borrador de alta calidad; ensamblado ~881 Mb (citometría de flujo ~1,0 Gb) | ~15.591 | Integración de genoma, transcriptomas multicasta y metilomas, revelando que las **duplicaciones génicas en tándem** (lipocalinas, celulasas, lisozimas, sintasas de GGPP y genes exclusivos de termitas) impulsan la especialización de castas |
| Termita subterránea europea / *Reticulitermes lucifugus* | Heterotermitidae; subterránea de piezas separadas con AQS | Martelossi et al. (2023) / *Insect Molecular Biology*<sup>[23]</sup> | Borrador Illumina de lecturas cortas; 811 Mb (N50 = 0,04 Mb) | — | Recurso genómico europeo de *Reticulitermes*, ampliamente utilizado en comparaciones entre *Cryptocercus* y el gen de determinación sexual *Doublesex* |
| **Conjunto de 47 genomas de Blattodea** (45 termitas + *Cryptocercus* + *Blatta orientalis*) | Cubre 11/13 familias de termitas y 12/18 subfamilias de Termitidae | Liu et al. (2025) / *Nature Communications*<sup>[24]</sup> | Lecturas largas ONT + Omni-C/Hi-C (22 casi a nivel cromosómico); termitas 0,481–1,706 Gb | Termitas 13.939–26.016 (BUSCO mediano 99,4%) | Demostró fuerte correlación positiva entre tamaño genómico y proporción de transposones (R<sup>2</sup>=0,909); la expansión genómica y génica en clados derivados de Termitidae coincide con el origen de la humivoría |
| Termita subterránea china / *Reticulitermes chinensis* | Heterotermitidae; plaga arquitectónica y forestal clave en China | Yue et al. (2026) / *Scientific Data*<sup>[25]</sup> | PacBio + Hi-C **a nivel cromosómico** (21 pseudocromosomas, 94% anclado); 1,02 Gb (N50 = 47,29 Mb) | 23.733 (BUSCO 97,6%) | Genoma de referencia cromosómico de alta continuidad para *Reticulitermes*, con un 48,74% de secuencias repetitivas |
| Cucarachas xilófagas norteamericana y asiática / *Cryptocercus punctulatus* y *C. meridianus* | Cryptocercidae; grupo hermano de las termitas (cucarachas xilófagas biparentales) | Jones, Mikhailova et al. (2026) / *Genome Biology and Evolution*<sup>[26]</sup> | ONT + Hi-C casi a nivel cromosómico; *C. punctulatus* 1,189 Gb, *C. meridianus* 0,820 Gb | 18.688 / 15.909 (BUSCO >99,5%) | Confirmó que la reducción genómica, la contracción de receptores ionotrópicos, la metilación CpG bimodal en cuerpos génicos y la relajación selectiva (dN/dS elevado) **precedieron a la eusocialidad**, iniciándose en la etapa de cucaracha xilófaga |

Los genomas de 2014 de *Zootermopsis nevadensis* y *Macrotermes natalensis* fijaron los dos extremos del espectro de complejidad social en termitas<sup>[1,2,20]</sup>. En 2025–2026, los ensamblajes masivos de lecturas largas a escala cromosómica (los 47 genomas de Blattodea, dos especies de *Cryptocercus* y comparaciones entre cucarachas xilófagas y termitas) corrigieron numerosas inferencias previas: rasgos genómicos antes atribuidos a la eusocialidad (reducción del tamaño genómico, contracción de quimiorreceptores y pérdida de ciertos genes inmunitarios) ya habían ocurrido en el ancestro común subsocial xilófago (etapa *Cryptocercus*). Las innovaciones genéticas esenciales tras la transición a la eusocialidad se centraron en fijar la monogamia estricta, reprogramar las redes reguladoras de castas y las duplicaciones génicas en tándem<sup>[5,22,24,26]</sup>.

## 2. Expansión y contracción de familias génicas y evolución social {#sec-2}

### 2.1 Contracción y especialización dirigida de genes quimiosensoriales: divergencia frente a Hymenoptera

La comunicación química es vital para las grandes sociedades de insectos, pero termitas e himenópteros sociales (hormigas y abejas) siguieron trayectorias evolutivas opuestas en sus familias génicas quimiosensoriales:

- **El patrón de receptores ionotrópicos (IR) en cucarachas y termitas**: En la cucaracha alemana solitaria y generalista (*Blattella germanica*), Robertson et al. (2018) descubrieron el mayor repertorio quimiosensorial conocido en artrópodos: 431 receptores gustativos (GR) y **al menos 897 receptores ionotrópicos (IR, 604 genes intactos)**, frente a un número relativamente modesto de 123 receptores olfativos (OR)<sup>[27]</sup>. En cambio, al pasar a hábitats xilófagos cerrados, *Cryptocercus* y las termitas (p. ej., *Zootermopsis nevadensis* con ~150 IR) experimentaron una marcada **contracción** global de IR y GR, reflejo de la transición ecológica desde el omnivorismo hacia la xilofagia obligada y la nidificación críptica<sup>[1,3,26,27]</sup>.

- **Especialización dirigida en genes de comunicación social**: Pese a tener menos receptores totales que *Blattella germanica*, las termitas muestran intensa selección positiva y expresión sesgada por casta en **subfamilias específicas de IR**, **lipocalinas**, **proteínas de unión a odorantes (OBP)** y enzimas de síntesis de feromonas, especializadas en reconocer hidrocarburos cuticulares (CHC) de compañeras de nido, feromonas reales y feromonas de rastro<sup>[1,3,5]</sup>. Ello contrasta nítidamente con las hormigas, que detectan los CHC mediante una gran expansión de **receptores olfativos (OR)** (especialmente la subfamilia de 9 exones)<sup>[3,27]</sup>.

### 2.2 Contracción de genes de inmunidad individual y compensación por inmunidad social

He et al. (2021) compararon genomas y transcriptomas de 18 especies de cucarachas y termitas solitarias, subsociales y eusociales, hallando que los hitos clave de la eusocialidad en termitas se acompañaron de una **contracción en la diversidad de genes de inmunidad individual**<sup>[21]</sup>. Aunque las vías de señalización inmunitaria centrales (IMD, Toll, JNK, JAK-STAT) se conservan en gran medida, los péptidos antimicrobianos efectores disminuyeron notablemente —la pérdida del péptido antifúngico ***drosomycin*** se remonta incluso al ancestro común de *Cryptocercus* y las termitas<sup>[21]</sup>. Junto con análisis conductuales y de expresión, esto indica que las termitas sustituyeron parcialmente la costosa redundancia inmunitaria innata individual por una **inmunidad social** a nivel de colonia (véase el capítulo de termitófilos, simbiontes y enemigos naturales)<sup>[21]</sup>.

### 2.3 Duplicación génica en tándem, espermatozoides aflagelados y bloqueo de la monogamia estricta

- **Duplicaciones en tándem como motor de innovación funcional de castas**: El análisis detallado de *Reticulitermes speratus* por Shigenobu et al. (2022) demostró que numerosos **parálogos duplicados en tándem** estrechamente dispuestos en los cromosomas desarrollaron perfiles de expresión altamente divergentes por casta y tejido, abarcando lipocalinas (comunicación química), celulasas endógenas (digestión y trofalaxis), lisozimas (reconocimiento de huevos e inmunidad social), sintasas de GGPP (defensa química de la glándula frontal de los soldados) y genes nuevos exclusivos de termitas expresados en las glándulas accesorias ováricas de la reina, demostrando que la subfuncionalización y neofuncionalización tras duplicaciones en tándem impulsan la especialización de castas<sup>[5]</sup>.

- **Pérdida escalonada de genes flagelares espermáticos y monogamia estricta**: Un amplio estudio de genómica comparada publicado en *Science* por Cui et al. (2026), abarcando cucarachas solitarias, cucarachas xilófagas y diversas termitas, demostró que al desaparecer la competencia espermática bajo monogamia estricta, los genes de ensamblaje del flagelo y motilidad axonémica sufrieron una **pérdida escalonada**: la termita más basal, *Mastotermes darwiniensis*, conserva parte de estos genes y produce espermatozoides multiflagelados (~100 flagelos) débilmente móviles, mientras que todos los demás linajes evolucionaron hacia **espermatozoides aflagelados e inmóviles**, bloqueando irreversiblemente la monogamia estricta a nivel genético y fisiológico<sup>[22]</sup>.

### 2.4 Genes de longevidad, reparación del ADN y defensa frente a transposones

En los mecanismos genómicos antienvejecimiento de reyes y reinas longevos, además de la alta expresión de sistemas antioxidantes (superóxido dismutasa, catalasa, peroxirredoxinas), estudios en termitas superiores como *Macrotermes bellicosus* muestran que los reproductores mantienen una elevada expresión somática de **genes de la vía piRNA (como** ***piwi*** **y** ***ago3*** **)** y de reparación del ADN, suprimiendo eficazmente el daño genómico causado por la activación de transposones (TE) durante vidas de más de una o dos décadas; en contraste, las obreras mayores forrajeras de vida corta sufren una acusada desrepresión y repunte de transposones al envejecer<sup>[28,29]</sup>.

## 3. Cariotipos y cadenas de translocación de cromosomas sexuales {#sec-3}

### 3.1 Diversidad cariotípica y recambio de cromosomas sexuales XX/XY

Según la *Blattodea Karyotype Database* (Jankásek et al., 2021), que cubre 229 especies y 355 poblaciones de Blattodea (incluidas **91 especies y 146 poblaciones** de termitas), el número cromosómico diploide varía ampliamente desde **2n = 22** hasta **2n = 96–98** en el género basal *Mastotermes*<sup>[10]</sup>. En conjunto se observa un patrón claro de **«variabilidad en inferiores, conservación en superiores»**: termitas inferiores como Kalotermitidae han sufrido frecuentes fusiones/fisiones robertsonianas y translocaciones múltiples con cariotipos muy variables incluso dentro del mismo género o especie; por el contrario, Heterotermitidae/Rhinotermitidae y Termitidae muestran cariotipos muy conservados, estabilizados en su mayoría en torno a **2n = 42** (predominantemente XX/XY simples o pequeños complejos de translocación ligados al sexo)<sup>[9,10]</sup>.

En la determinación sexual, la mayoría de cucarachas solitarias y *Cryptocercus* conservan el sistema ancestral **XX/X0**, mientras que las termitas evolucionaron generalmente hacia **XX/XY** y sistemas múltiples derivados<sup>[10,11]</sup>. Fraser et al. (2024) hallaron que el cromosoma X de *Macrotermes natalensis* es grande, altamente diferenciado y presenta compensación de dosis clásica, pero **no es homólogo** al cromosoma X de *Blattella germanica*, demostrando un **recambio de cromosomas sexuales (sex chromosome turnover)** en la evolución de las termitas; en cambio, otras especies muestran menor diferenciación, sugiriendo neocromosomas sexuales evolutivamente más jóvenes<sup>[11]</sup>.

### 3.2 Anillos/cadenas de translocación ligadas al sexo en la meiosis masculina y debate teórico

El rasgo citogenético más distintivo de las termitas es la presencia generalizada en la meiosis masculina de **complejos permanentes de translocación recíproca ligados al sexo (sex-linked translocation rings/chains o permanent segmental interchange complexes)**. Descubiertos en *Incisitermes schwarzi* por Syren y Luykx en 1977<sup>[6]</sup>, han sido confirmados repetidamente en *Incisitermes*, *Kalotermes*, *Neotermes*, *Reticulitermes* y múltiples linajes australianos, europeos y neotropicales como resultado de orígenes evolutivos independientes<sup>[7,9,10]</sup>.

Sus mecanismos citogenéticos y consecuencias genéticas son:

- **Expansión en cascada de cromosomas sexuales múltiples**: Cuando un autosoma sufre translocación recíproca con un cromosoma X o Y, los autosomas antes independientes se incorporan al sistema ligado al sexo, formando sistemas múltiples como X<sub>1</sub>X<sub>2</sub>Y o X<sub>1</sub>X<sub>2</sub>Y<sub>1</sub>Y<sub>2</sub><sup>[10]</sup>. Tras rondas sucesivas, en la metafase I masculina de especies extremas como *Incisitermes schwarzi*, los cromosomas ya no forman bivalentes sino multivalentes en anillo o cadena de **12, 14 o más de 16 cromosomas**, ligando casi la mitad del genoma a la región determinante del sexo<sup>[6,8]</sup>.

- **Segregación alterna y «heterocigosidad permanente por translocación»**: En la meiosis masculina, los anillos/cadenas experimentan una **segregación alterna** altamente ordenada que arrastra toda la serie X hacia un polo y toda la serie Y hacia el opuesto, produciendo dos tipos equilibrados de gametos (solo X o solo Y). Luykx (1981) verificó este patrón hereditario mediante loci de esterasas ligados al sexo<sup>[8]</sup>, funcionalmente análogo a la heterocigosidad permanente por translocación de las plantas del género *Oenothera*.

- **Debate teórico: ¿motor de la eusocialidad o subproducto de la endogamia?** Su hallazgo desencadenó décadas de debate. Luykx y Syren (1979) y Lacy (1980) propusieron la **«hipótesis de asimetría de parentesco ligada al sexo»**: al transmitirse en bloque los genes ligados a Y a todos los hijos y los ligados a X a todas las hijas, se generaría en termitas diploides un mayor parentesco entre hermanos del mismo sexo que de sexo opuesto (análogo a la haplodiploidía de himenópteros), favoreciendo la eusocialidad<sup>[7,30]</sup>. Sin embargo, análisis filogenéticos y teóricos posteriores (Crozier & Luykx 1985; Roisin 2001) la refutaron sólidamente: primero, las grandes cadenas aparecen dispersas en la filogenia como derivaciones independientes y no como estado ancestral basal; segundo, elevar el parentesco con hermanos del mismo sexo reduce simultáneamente el parentesco con los del sexo opuesto, dificultando impulsar el altruismo en colonias donde ambos sexos son obreros y soldados<sup>[31]</sup>. El consenso actual sostiene que no fueron el detonante inicial de la eusocialidad, sino una **adaptación secundaria a la endogamia frecuente entre hermanos** (mediante reproductores secundarios), fijando en los machos una heterocigosidad permanente en amplios segmentos genómicos para amortiguar la depresión endogámica<sup>[6,8,31]</sup>.

(Nota: Además de las translocaciones cromosómicas, las termitas también evolucionaron repetida e independientemente sistemas de sucesión asexual condicional de reinas [AQS]; véase el capítulo sobre estructura colonial, castas y ciclo de vida<sup>[12]</sup>.)

## 4. Epigenética, regulación no codificante y validación funcional por ARNi {#sec-4}

### 4.1 Metilación CpG intragénica excepcionalmente alta y empalme alternativo

La conservación del sistema de metilación del ADN varía enormemente en Insecta. *Drosophila melanogaster* perdió las metiltransferasas clásicas *Dnmt1* y *Dnmt3* y carece prácticamente de metilación CpG en cuerpos génicos; en cambio, las termitas conservan íntegramente *Dnmt1*/*Dnmt3* y presentan algunos de los niveles más altos conocidos en insectos de **metilación CpG intragénica (en el cuerpo génico)**<sup>[13,14]</sup>:

- **Amplia distribución y conservación funcional**: Glastad et al. (2013) detectaron intensas señales de metilación CpG en genes expresados de *Reticulitermes flavipes* y *Coptotermes formosanus*, dirigidas preferentemente a genes constitutivos altamente expresados y evolutivamente conservados<sup>[13]</sup>. Los genomas de *Cryptocercus* de 2026 demostraron que este patrón bimodal de metilación CpG ya estaba establecido en el linaje hermano<sup>[26]</sup>.

- **Metilación diferencial específica de casta/sexo acoplada al empalme alternativo**: La secuenciación por bisulfito del genoma completo en *Zootermopsis nevadensis* (Terrapon et al., 2014; Glastad et al., 2016) confirmó niveles muy altos de metilación en cuerpos génicos y regiones diferencialmente metiladas (DMR) entre castas y sexos<sup>[1,14]</sup>. Más aún, los genes con metilación diferencial entre castas presentan una propensión significativamente mayor al **empalme alternativo (alternative splicing)** y están enriquecidos en funciones reguladoras del desarrollo, sitios de unión de factores de transcripción y regulación por microARN, indicando que la metilación del ADN moldea finamente las isoformas de transcritos por casta principalmente coordinando el empalme alternativo de exones<sup>[1,14]</sup>.

### 4.2 Eje hormonal–nutricional y validación funcional mediante ARNi

Con la maduración de la microinyección y la alimentación con ARN bicatenario (dsRNA) en termitas, el **ARN de interferencia (ARNi)** ha permitido silenciar genes candidatos clave y validar causalmente el papel de la hormona juvenil (JH) y su vía metamórfica conservada MEKRE93<sup>[16,17]</sup>, la ecdisona (20E), la detección nutricional y la determinación sexual en la diferenciación de castas:

| Gen / Vía objetivo | Especie estudiada | Papel fisiológico / regulador | Fenotipo de silenciamiento por ARNi y conclusión empírica | Referencia |
| --- | --- | --- | --- | --- |
| Proteínas de almacenamiento hexamerinas (*Hex-1*, *Hex-2*) | *Reticulitermes flavipes* | Proteínas inducidas por JH que actúan como freno negativo de la diferenciación de soldados | El silenciamiento de *Hex-1*/*Hex-2* disparó la diferenciación de obreras en soldados, confirmando un mecanismo de «statu quo» que mantiene alta proporción de obreras | Zhou et al. (2006) *PNAS*<sup>[15]</sup> |
| Receptor de JH (*Methoprene-tolerant, Met*) | *Zootermopsis nevadensis* | Receptor nuclear de hormona juvenil (inicio de la vía MEKRE93) | El silenciamiento de *Met* suprimió notablemente la morfogénesis de soldados (bloqueando el alargamiento mandibular y el agrandamiento de la cápsula cefálica), probando que la JH actúa vía *Met* | Masuoka et al. (2015) *Insect Biochem. Mol. Biol.*<sup>[32]</sup> |
| Vía de señalización de ecdisona | *Zootermopsis nevadensis* | Regulación aguas abajo de la 20-hidroxiecdisona (20E) | Interferir con la señalización de ecdisona bloqueó la esclerotización y pigmentación cefálica de los soldados, mostrando la acción sinérgica de JH y 20E en la morfogénesis y maduración cuticular | Masuoka & Maekawa (2016) *FEBS Lett.*<sup>[33]</sup> |
| Genes de la vía TGF-β | *Zootermopsis nevadensis* | Puente entre señalización nutricional y crecimiento/desarrollo | Alta expresión cefálica antes de la muda a presoldado; el ARNi causó alta mortalidad o bloqueó la muda a presoldado inducida por JH, confirmando su mediación hacia la muda de casta | Masuoka et al. (2018) *PLOS Genetics*<sup>[34]</sup> |
| Gen urato oxidasa (*RsUAOX*) | *Reticulitermes speratus* | Enzima catalítica específica real para el reciclaje de nitrógeno del ácido úrico | El silenciamiento de *RsUAOX* redujo significativamente la oviposición y fecundidad en reinas maduras, confirmando que el monopolio metabólico real del nitrógeno sustenta su alta fecundidad | Konishi et al. (2023) *Proc. R. Soc. B*<sup>[35]</sup> |
| Gen de determinación sexual *Doublesex* (*RsDsx*) | *Reticulitermes speratus* | Factor de transcripción de diferenciación sexual expresado específicamente en machos | El silenciamiento con dsRNA y la predicción de sitios de unión identificaron genes diana masculinos de espermatogénesis y longevidad regulados por *RsDsx* (incluidos candidatos como *piwi*) | Fujiwara, Miyazaki & Maekawa (2024) *PLOS ONE*<sup>[36]</sup> |

Además, en la evolución de la **vitelogenina (Vg)**, Yaguchi et al. (2023) hallaron que los cuatro genes *Vg* de *Reticulitermes speratus* divergieron en *RsVg1–3* y *RsVg4*: mientras *RsVg1–3* se expresan intensamente en reinas fecundas, *RsVg4* se expresa específicamente en la cabeza y el cuerpo graso abdominal de obreras estériles, ninfas y alados, evidenciando neofuncionalización tras duplicación hacia roles de castas no reproductoras<sup>[19]</sup>. Por su parte, Korb et al. (2021) sintetizaron el módulo regulador que desacopla longevidad y fecundidad en insectos sociales como la **red TI-J-LiFe (TOR/IIS–JH–Lifespan and Fecundity)**<sup>[18]</sup>.

## 5. Evolución del tamaño genómico, dinámica de transposones y transferencia génica horizontal {#sec-5}

### 5.1 Reducción genómica y explosiones y depuración de transposones (TE)

Al comparar cucarachas solitarias (*Blattella germanica* ~2,0 Gb; *Blatta orientalis* ~2,88 Gb) con las termitas actuales (**0,48–1,71 Gb**, media ~0,87 Gb) y el género hermano *Cryptocercus* (0,82–1,19 Gb), se delinean dos pautas distintas en la evolución del tamaño genómico<sup>[1,2,3,24,26]</sup>:

1. **Reducción general en la transición hacia la xilofagia y la socialidad**: Los genomas de termitas y *Cryptocercus* suelen ser menos de la mitad que los de cucarachas solitarias omnívoras, reflejando la contracción de familias génicas y la compactación genómica asociadas a la especialización alimentaria y la nidificación críptica<sup>[22,26]</sup>.

2. **Fluctuación bidireccional impulsada por transposones dentro de las termitas**: Dentro de Isoptera el tamaño genómico aún varía más de tres veces (desde ~0,48–0,56 Gb en *Zootermopsis nevadensis* hasta >1,7 Gb en algunas termitas superiores humívoras)<sup>[24]</sup>. El análisis de regresión de 47 genomas de Blattodea por Liu et al. (2025) demostró que **la proporción de transposones (TE) explica el 90,9% de la variación del tamaño genómico en termitas (R**<sup>2</sup> **= 0,909, p < 10**<sup>-6</sup>**)**, y que los clados derivados de Termitidae (excluyendo subfamilias basales como Macrotermitinae) experimentaron una marcada expansión genómica y génica coincidente con el surgimiento de la humivoría<sup>[24]</sup>. Paralelamente, estudios de lecturas largas de Post et al. (2023) y Qiu et al. (2023) mostraron que la abundancia de TE correlaciona negativamente con la metilación del ADN y presenta fluctuaciones específicas de linaje, sugiriendo una «carrera armamentística» continua entre la expansión de transposones y el silenciamiento epigenético<sup>[29,37]</sup>.

### 5.2 Evidencias y distinciones sobre la transferencia génica horizontal (HGT)

Dada la fuerte dependencia de las termitas respecto a la digestión microbiana, el papel de la **transferencia génica horizontal (HGT)** ha sido objeto de intensa atención. La evidencia molecular actual exige distinguir estrictamente entre el **genoma del hospedador termita** y los **genomas de protistas y bacterias simbiontes intestinales**:

- **Las celulasas endógenas GHF9 del hospedador NO proceden de HGT bacteriana**: Cuando se descubrió en 1998 la endo-β-1,4-glucanasa GHF9 codificada por las propias termitas, se especuló que derivaba de HGT bacteriana. Sin embargo, el análisis filogenético de bilaterales por Lo, Watanabe y Sugimura (2003) refutó tajantemente esa hipótesis: las celulasas GHF9 de termitas, cucarachas, crustáceos e incluso moluscos forman un clado monofilético con estructura eucariota típica de intrones y exones, demostrando que son **genes endógenos ancestrales heredados del ancestro común de los bilaterales**, no adquisiciones por HGT desde bacterias intestinales<sup>[38]</sup>.

- **Alta frecuencia de HGT dentro del consorcio simbiótico intestinal**: En marcado contraste con el genoma conservado del hospedador, la HGT es abundante entre los simbiontes del intestino posterior. Por ejemplo, entre los genes de celulasas de los flagelados anaerobios del intestino posterior (como Parabasalia) de termitas inferiores, ciertas familias de glucósido hidrolasas (como linajes GHF5 y GHF7) aportan evidencia de transferencia de procariotas a flagelados eucariotas o entre clados bacterianos intestinales; y en la termita superior xilófaga *Nasutitermes takasagoensis*, Tokuda et al. (2018) demostraron que algunos genes de xilanasas GH11 en espiroquetas degradadoras de xilano (*Treponema*) proceden de HGT desde Fibrobacteres y Firmicutes<sup>[39]</sup>. Por tanto, el escenario principal de la HGT en la digestión de las termitas es la **comunidad microbiana del intestino posterior (flagelados y bacterias)** y no el genoma nuclear del hospedador.

## 6. Referencias {#sec-6}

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
