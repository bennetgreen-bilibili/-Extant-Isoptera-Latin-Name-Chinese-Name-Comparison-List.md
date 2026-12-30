---
layout: default
title: Arquitectura de nidos y mecanismos de defensa de las termitas
description: "Resumen de los tres tipos de vida nidificadora de las termitas, construcción autoorganizada por estigmergia, espectro completo de nidos y redes policálicas, ventilación pulmonar y homeostasis microclimática en montículos, así como defensa mecánica de soldados, guerra química de la glándula frontal, autólisis suicida y coordinación de alarma colonial."
lang: es
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [termitas, arquitectura de nidos, termiteros, ventilación, soldados, defensa química, defensa mecánica, autoorganización]
permalink: /es/basics/nests-defense/
---

# Fundamentos sobre termitas: arquitectura de nidos y mecanismos de defensa

<p class="muted">← Volver al <a href="{{ site.base_url }}/es/basics/">Índice de fundamentos</a>.</p>

> Mediante una cooperación colectiva sin mando central, las termitas (Blattodea: Isoptera) construyen desde sencillas galerías internas en la madera hasta montículos epigeos de varios metros de altura, y han desarrollado sistemas de defensa multicapa que abarcan barreras físicas, comunicación de alarma, golpes mecánicos, proyección química y ruptura suicida de la pared corporal. El cerramiento físico del nido, la regulación microclimática y la división defensiva del trabajo entre soldados y obreras operan de manera acoplada para sostener colonias eusociales de miles a millones de individuos.

<ul class="basics-toc">
  <li><a href="#sec-1">1. Los tres tipos de vida nidificadora</a></li>
  <li><a href="#sec-2">2. Mecanismos de construcción autoorganizada y materiales</a></li>
  <li><a href="#sec-3">3. Espectro completo de tipos de nidos, zonación interna y redes policálicas</a></li>
  <li><a href="#sec-4">4. Microclima de los montículos, ventilación y reparación dinámica</a></li>
  <li><a href="#sec-5">5. Polimorfismo de soldados y defensa mecánica</a></li>
  <li><a href="#sec-6">6. Defensa química, evolución glandular y autólisis suicida</a></li>
  <li><a href="#sec-7">7. Coordinación defensiva colonial, comunicación de alarma y equilibrios de inversión</a></li>
  <li><a href="#sec-8">8. Referencias</a></li>
</ul>

## 1. Los tres tipos de vida nidificadora {#sec-1}

Según la relación espacial entre el lugar de nidificación y la fuente de alimento, el ecólogo japonés Takuya Abe (1987) clasificó a las termitas en tres tipos de vida: **de una sola pieza** (*one-piece*), **intermedio** (*intermediate*) y **de piezas separadas** (*separate-piece*). Este marco sintetiza el gradiente evolutivo de la ecología de nidificación y se correlaciona estrechamente con el tamaño colonial, la diferenciación de castas trabajadoras y el riesgo de parasitismo social<sup>[13,14]</sup>.

| Tipo de vida | Nombre en inglés | Relación nido–alimento | Forrajeo externo | Tamaño y longevidad colonial | Características de la casta trabajadora | Taxones representativos |
| --- | --- | --- | --- | --- | --- | --- |
| Una sola pieza | One-piece | Nido y alimento coinciden; viven y se alimentan toda su vida dentro de una misma pieza de madera | Ninguno | Pequeño (cientos a pocos miles); termina al agotarse la madera | Sin obreras verdaderas permanentes; pseudoergates de alta plasticidad asumen el trabajo | Mayoría de Kalotermitidae, Archotermopsidae, Hodotermopsidae, Stolotermitidae |
| Intermedio | Intermediate | Anidan en una pieza de madera, pero extienden galerías o túneles de barro hacia maderas cercanas | Forrajeo local de corto alcance | Mediano; persiste a través de múltiples piezas de madera | Suele presentar linajes de obreras de divergencia temprana o semifija; algunos taxones retienen plasticidad | Parte de Heterotermitidae (algunas *Reticulitermes*), Psammotermitidae (p. ej., *Prorhinotermes*) (ambas tradicionalmente en Rhinotermitidae) |
| Piezas separadas | Separate-piece | Construyen un nido central fijo y estructurado (subterráneo, montículo epigeo o arbóreo) separado espacialmente del alimento | Forrajeo sistemático a larga distancia | Enorme (decenas de miles a millones); longevidad de una a varias décadas | Obreras verdaderas permanentes y estériles que divergen temprano de la línea reproductora alada | Mastotermitidae, Hodotermitidae, mayoría de Heterotermitidae (p. ej., *Coptotermes*), parte de Rhinotermitidae *s.s.* y casi toda Termitidae |

Evolutivamente, el tipo de una sola pieza representa el nicho más próximo al ancestro cucaracha xilófaga (*Cryptocercus*). La transición hacia los tipos intermedio y separado impulsó la aparición de galerías cerradas de barro, grandes nidos fijos y castas irreversibles de obreras verdaderas<sup>[14]</sup>. El esquema de Abe (1987) describe un gradiente continuo con excepciones notables: el género más basal existente (*Mastotermes*) ya practica forrajeo separado; *Prorhinotermes* (Psammotermitidae) ocupa la transición entre una pieza e intermedio; aunque Kalotermitidae es mayoritariamente de una pieza abarcando madera seca, húmeda y troncos muertos, la mayoría de *Neotermes* y *Glyptotermes* habitan madera muerta, húmeda o partes muertas de árboles vivos, solo algunas especies invaden tejido vivo y unas pocas (como *Paraneotermes*) excavan en suelos desérticos en busca de raíces y madera enterrada. Salir a forrajear también elevó drásticamente el riesgo de parasitismo social: alrededor del 99,6% de los estafilínidos termitófilos conocidos se asocian a termitas forrajeadoras (separadas o intermedias) frente a solo el 0,4% en termitas cerradas de una sola pieza<sup>[13]</sup>.

## 2. Mecanismos de construcción autoorganizada y materiales {#sec-2}

### 1. Estigmergia (*Stigmergy*) y retroalimentación ambiental multimodal

La escala macroscópica de los termiteros supera en cientos de veces la longitud corporal de una obrera, sin que exista ningún «director» con planos globales. Al observar la reparación de nidos en *Macrotermes* y *Cubitermes* africanas, el zoólogo francés Grassé (1959) formuló la hipótesis de la **estigmergia (*stigmergy*)**: las obreras no coordinan la obra mediante comunicación directa, sino respondiendo a modificaciones físicas locales dejadas por individuos previos (como bolitas de tierra o pilares incipientes), haciendo emerger arquitecturas tridimensionales complejas en un ciclo autoorganizado de acción individual → cambio ambiental → respuesta posterior<sup>[6]</sup>.

Experimentos y modelos físicos modernos demuestran que la construcción autoorganizada combina señales físicas y químicas multimodales:

- **Curvatura superficial y plantillas geométricas**: Calovi et al. (2019), mediante seguimiento cuantitativo tridimensional de la fase inicial de construcción en *Macrotermes*, descubrieron que el depósito de suelo se correlaciona sólidamente con la **curvatura superficial (*surface curvature*)** local más que con la pendiente o la altura absoluta; esta geometría topográfica ofrece una «memoria física» mucho más duradera que las feromonas volátiles, bastando para iniciar espontáneamente pilares y muros interconectados<sup>[3]</sup>. Facchini et al. (2020) aplicaron un modelo de crecimiento de campo de fase basado en curvatura media local junto a micro-TC de nidos arbóreos de cartón de *Nasutitermes*, reproduciendo con éxito las cámaras laminares regulares con topología de silla de montar<sup>[5]</sup>.

- **Humedad local, flujo de evaporación y gradientes de aire**: Las obreras son sumamente sensibles a la humedad y a la tasa de evaporación. Las brechas o salientes en la pared del nido generan mayor flujo local de evaporación por efecto del viento y la superficie, atrayendo a las obreras a depositar tierra húmeda hasta sellar la abertura y anular el gradiente; mientras tanto, microcorrientes de aire y gradientes de CO₂ guían el trazado y calibre de los conductos de ventilación<sup>[11,22]</sup>.

- **Plantilla química y ubicación de la cámara real**: Las feromonas volátiles emitidas por el abdomen de la reina forman un gradiente estable que actúa como «plantilla arquitectónica» natural, induciendo a las obreras a levantar las gruesas paredes de la cámara real a un radio fijo que evita tocar su abdomen fisogástrico y se amplía al ritmo de su crecimiento<sup>[14]</sup>.

### 2. Funciones fisicoquímicas y biológicas de los materiales de construcción

Las termitas no apilan suelo crudo sin más, sino que seleccionan partículas y las procesan con aglutinantes biológicos para conferir resistencia mecánica, amortiguación higrotérmica y acción antimicrobiana<sup>[11,14]</sup>:

- **Selección granulométrica y enriquecimiento en arcilla**: Muchas constructoras de montículos (p. ej., *Macrotermes*, *Odontotermes*) extraen subsuelo profundo rico en arcilla (*clay*) y limo (*silt*), evitando arenas gruesas, por lo que sus montículos contienen mucha más arcilla que el suelo superficial circundante<sup>[11,14]</sup>. Mezclada con mucinas y polisacáridos salivales, la tierra seca forma matrices microporosas densas con gran resistencia a la compresión y excelente regulación capilar de humedad.

- **Mortero fecal (*Faecal mortar*)**: La mayoría de las termitas no cultivadoras de hongos (p. ej., Heterotermitidae, Nasutitermitinae, *Cubitermes*) emplean heces semifluídas como cemento y revestimiento principal. Rico en residuos de lignina y minerales, al secarse endurece en una película hidrófoba o semipermeable que refuerza los túneles contra derrumbes y, gracias a antimicrobianos endógenos y metabolitos de actinomicetos simbiontes, inhibe la colonización por hongos patógenos del suelo<sup>[4,14]</sup>.

- **Cartón (*Carton*)**: Material central de nidos arbóreos y algunos subterráneos, elaborado con fibras vegetales masticadas, excrementos ricos en lignina, saliva y una pequeña fracción mineral<sup>[14]</sup>. Su baja densidad y conductividad térmica lo hacen ligero, aislante e impermeable: su corteza externa dura resiste lluvias torrenciales y su interior alveolar aligera el peso sobre las ramas<sup>[14]</sup>.

## 3. Espectro completo de tipos de nidos, zonación interna y redes policálicas {#sec-3}

### 1. Cuatro grandes categorías de nidos y subtipos

La ubicación, morfología y materiales de los nidos varían enormemente según familia, dieta y hábitat (Noirot & Darlington, 2000; Korb, 2011)<sup>[11,14]</sup>:

| Categoría principal | Subtipo | Características estructurales y de material | Taxones representativos |
| --- | --- | --- | --- |
| **Galerías en madera** (*Wood galleries*) | Galerías en madera seca / húmeda / viva | Excavadas directamente en la madera como cámaras planas y galerías estrechas sin cáscara externa; las de madera seca apilan bolitas fecales hexagonales en cámaras abandonadas o las expulsan por orificios sellados con saliva y heces<sup>[14]</sup> | *Cryptotermes*, *Incisitermes* (madera seca); *Zootermopsis* (madera húmeda); *Neotermes* y *Glyptotermes* (mayoría en madera muerta/húmeda o partes muertas de troncos vivos; algunas en tejido vivo) |
| **Nidos subterráneos** (*Subterranean nests*) | Nidos subterráneos difusos | Sin cuerpo central único; red subterránea de galerías y cámaras dispersas de alimentación y cría, con túneles y costras de barro cerradas (*shelter tubes*) al exterior<sup>[14]</sup> | *Reticulitermes*, *Heterotermes* |
|  | Nidos subterráneos concentrados | Nido principal esférico, ovoide o esponjoso bien delimitado bajo tierra (núcleo de cartón, cámaras de hongos o elaboradas cámaras de tierra), a veces con cavidad periférica y nidos satélite | *Coptotermes* (núcleo de cartón en varias especies), *Hodotermes* (nidos esféricos profundos con graneros de pasto), *Apicotermes* (nidos con rampas helicoidales) |
| **Nidos arbóreos e inquilinos** (*Arboreal & inquiline nests*) | Nidos arbóreos de cartón | Esféricos, elipsoides o globosos adosados a horquillas o ramas; capa externa impermeable e interior alveolar conectados al suelo y dosel por pistas de cartón<sup>[14]</sup> | *Nasutitermes*, *Microcerotermes*, *Constrictotermes* |
|  | Nidos en duramen de árbol vivo | Ubicados en el interior hueco de troncos vivos, rellenos de cartón y conectados al subsuelo por las raíces | Especies tropicales y australianas de *Coptotermes* |
|  | Nidos inquilinos y ocupación secundaria | Habitan paredes externas o cámaras abandonadas de grandes montículos de otras termitas (p. ej., *Cornitermes*, *Macrotermes*) | *Inquilinitermes*, *Termes*, algunas *Microcerotermes* y Apicotermitinae |
| **Montículos epigeos** (*Epigeal mounds*) | Montículos de chimenea abierta | Con amplias chimeneas abiertas al exterior en la cima o costados, aprovechando empuje térmico y gradientes de viento (efecto Venturi) bajo vientos fuertes para el intercambio gaseoso<sup>[11,14]</sup> | *Macrotermes subhyalinus*, varias especies de *Odontotermes* |
|  | Montículos cerrados tipo catedral / aguja | Pared externa totalmente cerrada pero microporosa, de 2–5 m (extremos de 5–9 m), con amplios conductos periféricos y chimenea central para ventilación convectiva diurna «pulmonar»<sup>[10,11,15]</sup> | *Macrotermes bellicosus*, *M. michaelseni*, *M. natalensis*, *Odontotermes obesus* |
|  | Montículos compuestos de arcilla y cartón (no fungicultores) | Corteza externa de arcilla dura e interior denso de cámaras de cartón; altura variable según especie, llegando a 5–7 m en la australiana *Nasutitermes triodiae* frente a ~1–2 m habituales en la neotropical *Cornitermes cumulans* | *Nasutitermes triodiae*, *Cornitermes cumulans* |
|  | Montículos en forma de seta y pagoda | Construidos con suelo digerido rico en materia orgánica por geófagas de selva y sabana húmeda; decenas de centímetros con aleros simples o escalonados para desviar lluvias intensas<sup>[14]</sup> | *Cubitermes* (seta), *Thoracotermes*, *Procubitermes* |
|  | Montículos brújula (magnéticos) | Cuñas planas y delgadas de hasta 3–4 m orientadas en eje norte–sur, combinando termorregulación solar en estación seca y refugio contra inundaciones en estación lluviosa<sup>[9]</sup> | *Amitermes meridionalis*, *A. laurensis* |
|  | Montículos cosechadores de zonas áridas | Montículos bajos y duros en cúpula o cono con abundantes graneros de semillas y pasto seco | *Tumulitermes*, *Drepanotermes* (Australia) |

### 2. Zonación funcional interna y microarquitectura clásica

Los nidos maduros de piezas separadas no son cavidades homogéneas. Según la topología clásica de Noirot, se estructuran en tres zonas concéntricas<sup>[14]</sup>:

- **Endoecia (*Endoecie*)**: Núcleo habitacional y reproductivo que aloja la **cámara real (*royal cell*)**, la **cámara de cría (*nursery*)** y, en las fungicultoras, las **cámaras de jardines fúngicos (*fungus comb chambers*)**. La cámara real posee paredes gruesas de arcilla endurecida o cartón denso con pasajes estrechos que permiten el paso de obreras y soldados pero impiden la salida de la reina fisogástrica y bloquean depredadores; la cámara de cría ocupa el núcleo térmicamente estable; las cosechadoras áridas (*Hodotermes*, *Drepanotermes*) disponen **graneros (*granaries*)** secos de semillas alrededor del núcleo<sup>[14]</sup>.

- **Paraecia (*Paraecie*)**: Espacio vacío continuo entre la pared externa de la endoecia y el suelo circundante o la envoltura externa. Aporta aislamiento térmico, drenaje contra anegamientos y un foso físico que dificulta a depredadores subterráneos perforar el núcleo<sup>[14]</sup>.

- **Exoecia (*Exoecie*)**: Estructuras accesorias exteriores al cuerpo principal, como chimeneas de ventilación, túneles radiales subterráneos, recubrimientos de barro superficiales y las **rendijas de vuelo (*flight slits*)** y plataformas construidas temporalmente antes del enjambrazón.

Además, ciertos linajes han desarrollado microarquitecturas notables:

- **Nidos subterráneos helicoidales de *Apicotermes***: Aunque enterrados a gran profundidad, estas geófagas africanas construyen nidos ovoides o fusiformes de múltiples pisos horizontales equidistantes comunicados por **rampas helicoidales (*helical ramps*)** regulares, con paredes externas perforadas por anillos ordenados de **poros murales (*wall pores*)** o hendiduras de ventilación para el intercambio gaseoso profundo<sup>[14]</sup>.

- **Microarquitectura pluvial en troncos de selva tropical**: Algunas termitas arbóreas lluviosas (como *Procubitermes*) construyen sobre la corteza por encima del nido hileras de **crestas en chevrón (*chevron ridges*)** inclinadas hacia abajo que desvían a ambos lados el agua que escurre por el tronco, evitando que inunde el nido inferior<sup>[14]</sup>.

### 3. Policalismo (*Polycalism*) y redes de nidos satélite

Numerosas termitas grandes de piezas separadas (*Coptotermes*, *Nasutitermes*, *Macrotermes*, *Microcerotermes*) practican el **policalismo (*polycalism*)**: una sola colonia mantiene, conectados por túneles subterráneos o galerías arbóreas, un nido principal con la pareja real primaria y varios nidos satélite (*calies*)<sup>[14]</sup>. Estos reducen los costos de transporte hacia recursos lejanos y amortiguan fluctuaciones microclimáticas; ante la destrucción del nido principal o una infección localizada, los miembros de los satélites sellan las conexiones e incluso diferencian reproductores suplementarios (*neoténicos*) para perpetuar la colonia.

## 4. Microclima de los montículos, ventilación y reparación dinámica {#sec-4}

### 1. Ventilación «pulmonar» de los montículos y montículos brújula de Australia

El metabolismo conjunto de una gran colonia fungicultora y sus jardines fúngicos consume O₂ sin cesar y libera grandes cantidades de CO₂ y calor metabólico; sin intercambio gaseoso eficaz, las cámaras subterráneas se asfixiarían rápidamente. Más de veinte años de mediciones de flujo y trazadores demuestran que el montículo funciona fisiológicamente mucho más como un **«pulmón» externo (*respiratory organ*)** que como un simple aire acondicionado termostático<sup>[22]</sup>.

- **Ventilación convectiva «pulmonar» impulsada por el ciclo térmico diario**: En estudios pioneros con trazadores en montículos cerrados de *Macrotermes michaelseni* en Namibia, Turner (2001) demostró que las fluctuaciones transitorias del viento penetran las paredes porosas generando intercambio aéreo alternante acoplado a la flotabilidad metabólica<sup>[22]</sup>. Turner y Soar (2008) corrigieron luego la interpretación errónea de la arquitectura biomimética del montículo como chimenea unidireccional. En 2015, King, Ocko y Mahadevan publicaron en *PNAS* mediciones directas *in situ* dentro de montículos de *Odontotermes obesus* en India<sup>[10]</sup>: de día, las delgadas acanaladuras periféricas (*flutes*) de baja inercia térmica se calientan rápido, haciendo ascender el aire cálido por la periferia y descender aire más frío por la chimenea central (*chimney*) en un bucle cerrado que lleva el CO₂ profundo hacia la superficie; de noche, la periferia se enfría más rápido y el flujo se invierte, completando cada 24 horas un ciclo respiratorio completo<sup>[10]</sup>. Ocko et al. (2017) confirmaron este mismo motor convectivo solar diurno en *M. michaelseni* africanas, observando asimetrías espaciotemporales ligadas al recorrido solar<sup>[15]</sup>. En montículos de chimenea abierta (como *Macrotermes subhyalinus*), los vientos fuertes sobre la cima generan además un **efecto Venturi (*Venturi effect*)** que extrae aire viciado por presión negativa<sup>[11]</sup>.

- **Montículos brújula (magnéticos) de Australia**: En llanuras estacionalmente inundables del norte australiano, *Amitermes meridionalis* y *A. laurensis* edifican **montículos brújula** (*compass mounds* o *magnetic mounds*) planos en cuña de hasta 3–4 m con eje mayor orientado consistentemente norte–sur y caras anchas hacia el este y el oeste<sup>[9]</sup>. En estación seca, las caras anchas captan el sol matutino y vespertino para calentarse rápido mientras la arista estrecha evita el sobrecalentamiento al mediodía; Jacklyn (1992) demostró mediante modelos de radiación solar, rotación de montículos y análisis térmico que las sutiles desviaciones geográficas de orientación se ajustan al viento y sombreado locales para mantener una meseta térmica estable en la pared oriental<sup>[9]</sup>. Durante las inundaciones de la estación húmeda, la elevada cuña permite refugiar a toda la colonia en cámaras superiores secas.

### 2. Homeostasis higrotérmica, adaptación a hábitats extremos y reparación dinámica

- **Alta humedad y excavación profunda en desiertos**: Con cutículas muy delgadas, muchas termitas subterráneas y constructoras de montículos requieren humedades relativas internas muy altas (a menudo >95%) para evitar la desecación<sup>[14]</sup>. Además de paredes selladas y agua metabólica, géneros de desiertos y sabanas semiáridas (*Psammotermes*, *Anacanthotermes*, ciertos *Macrotermes*) excavan pozos verticales de decenas de metros —a veces hasta el nivel freático— para acarrear suelo húmedo y agua que hidratan y refrigeran el nido por evaporación<sup>[11,14]</sup>.

- **Migración vertical estacional en climas templados**: Muchas termitas subterráneas templadas (como *Reticulitermes*) carecen de montículos aislantes; al congelarse el suelo superficial en invierno descienden por sus galerías hacia capas profundas sin helar y regresan a la superficie en primavera.

- **Reparación rápida y equilibrio dinámico de remodelación**: Ante cualquier brecha en el montículo o túnel de barro, la irrupción de aire, luz y sequedad moviliza de inmediato a los soldados hacia la abertura mientras multitudes de obreras sellan el hueco con bolitas de tierra húmeda y saliva en minutos u horas. A escalas mayores, los grandes montículos existen en equilibrio dinámico entre erosión pluvial y remodelación continua acorde con el crecimiento colonial y las estaciones<sup>[11,22]</sup>.

## 5. Polimorfismo de soldados y defensa mecánica {#sec-5}

Las hormigas son los principales depredadores de las termitas. Frente a sus ataques continuos, las termitas desarrollaron una casta estéril de **soldados** dedicada a la defensa. Debido a la extrema especialización armamentística de cabeza y mandíbulas, casi todos los soldados pierden la capacidad de alimentarse por sí mismos y dependen de por vida de las obreras.

### 1. Polimorfismo de la casta soldado

Según el nicho ecológico y la complejidad defensiva, los soldados se dividen en tres categorías:

- **Soldados monomórficos (*Monomorphic*)**: La gran mayoría de las termitas (Kalotermitidae, *Reticulitermes*, *Coptotermes*, mayoría de geófagas) poseen una sola forma de soldado.

- **Soldados dimórficos (*Dimorphic*)**: Comunes en *Macrotermes*, *Odontotermes*, *Schedorhinotermes*, *Rhinotermes* y parte de Nasutitermitinae. Soldados mayores y menores difieren en tamaño, anatomía y táctica: en *Macrotermes*, los menores, abundantes y ágiles, escoltan a las obreras en pistas de forrajeo, mientras los mayores, fuertemente acorazados, custodian el núcleo y arterias principales además de patrullar perímetros de forrajeo en muchas especies; en *Rhinotermes*, los mayores poseen robustas mandíbulas mordedoras y los menores mandíbulas atrofiadas con un labro bífido en cepillo para untar veneno frontal<sup>[21]</sup>.

- **Soldados trimórficos (*Trimorphic*)**: Algunas fungicultoras africanas (como *Acanthotermes acanthothorax*) diferencian tres formas —mayor, mediana y menor— para una defensa escalonada del núcleo, galerías troncales y líneas periféricas.

### 2. Espectro morfológico y biomecánico de la defensa mecánica

Según la clasificación de Prestwich (1984) y la reevaluación morfométrica de cápsulas cefálicas y mandíbulas por Scholtz, MacLeod y Eggleton (2008), la defensa mecánica se agrupa en tres clases principales<sup>[17,18]</sup>:

| Clase de defensa mecánica | Subtipo morfológico | Características biomecánicas y morfológicas | Taxones representativos |
| --- | --- | --- | --- |
| **Mordedura, perforación y aplastamiento** (*Biting & crushing*) | Aplastamiento pesado / mordedura aserrada | Cápsula cefálica muy esclerotizada, mandíbulas gruesas con dientes afilados; potentes músculos aductores amputan extremidades o trituran cutículas<sup>[17]</sup> | *Mastotermes*, *Zootermopsis*, Kalotermitidae, *Microcerotermes* |
|  | Perforación en hoz / ganchuda | Mandíbulas esbeltas lisas en hoz o con dientes ganchudos que perforan y cortan pecíolos o cuellos (algunas como *Coptotermes* añaden pegamento frontal) | *Macrotermes*, *Syntermes*, *Coptotermes*, *Drepanotermes* |
| **Mandíbulas de chasquido** (*Snapping mandibles*) | Chasquido simétrico (*Symmetric*) | Mandíbulas largas y simétricas presionan entre sí acumulando energía elástica y liberan un golpe ultrarrápido; *Termes panamaensis* alcanza ~67 m/s (~241 km/h)<sup>[19]</sup> | *Termes*, *Cavitermes*, *Inquilinitermes* |
|  | Chasquido asimétrico (*Asymmetric*) | Mandíbulas fuertemente retorcidas y asimétricas; la izquierda se traba contra la derecha y dispara violentamente hacia adelante-izquierda; *Pericapritermes nitobei* alcanza 89,7–132,4 m/s en 8,68 μs con fuerza de 105,8–156,2 mN, matando al 90–100% de hormigas generalistas de un solo golpe —entre los movimientos más rápidos del reino animal (superando a *Odontomachus* con 35–64 m/s y *Mystrium camillae* con ~90 m/s)<sup>[12]</sup> | Mirocapritermitinae (*Pericapritermes*), Neocapritermitinae (*Neocapritermes*, *Planicapritermes*, de cabeza aplanada para grietas), Termitinae (*Capritermes*) |
| **Fragmosis** (*Phragmosis*) | Soldados «cabeza de tapón» (*Plug-headed*) | Cápsula cefálica cilíndrica corta y robusta con frente truncada, plana o cóncava y cutícula muy gruesa y rugosa; mandíbulas cortas ocultas bajo la frente para taponar galerías de madera como un «corcho viviente»<sup>[17,18]</sup> | *Cryptotermes*, *Calcaritermes*, algunas especies de *Glyptotermes* |

## 6. Defensa química, evolución glandular y autólisis suicida {#sec-6}

### 1. Evolución anatómica de las glándulas defensivas y principales compuestos

Además de armas mecánicas, las termitas desarrollaron diversas glándulas exocrinas defensivas. La pieza central es la **glándula frontal (*frontal gland*)** cefálica exclusiva de Neoisoptera (que, según la revisión genómica de Hellemans et al., 2024, comprende 7 familias: Heterotermitidae, Rhinotermitidae *s.s.*, Psammotermitidae, Termitogetonidae, Stylotermitidae, Serritermitidae y Termitidae<sup>[8]</sup>), la cual secreta por la **fontanela (*fontanelle*)** dorsal. Evolutivamente pasó de un pequeño saco cefálico (*Reticulitermes*) a un enorme reservorio que invade gran parte del tórax y abdomen (*Coptotermes*, *Prorhinotermes*, *Globitermes*), hasta convertirse en un órgano inyector acoplado a una nariz cónica (Nasutitermitinae)<sup>[21]</sup>. Por su parte, las basales Mastotermitidae (sin glándula frontal) y varias Macrotermitinae con glándula frontal reducida emplean **glándulas salivales (labiales)** hipertrofiadas que secretan quinonas corrosivas o fluidos proteicos pegajosos<sup>[21]</sup>.

Revisando 126 estudios originales, Šobotník, Jirošová y Hanus (2010) agruparon la química defensiva en tres familias principales<sup>[17,21]</sup>:

- **Terpenos (*Terpenes*)**: Monoterpenos volátiles (α-pineno, limoneno —solventes, irritantes y feromonas de alarma), sesquiterpenos y resinas diterpénicas viscosas, especialmente abundantes en Nasutitermitinae.

- **Quinonas (*Quinones*)**: Compuestos citotóxicos reticulantes de proteínas que queman la cutícula enemiga y se oscurecen y endurecen al contacto, presentes en Mastotermitidae, algunas Macrotermitinae (glándulas salivales) y secreciones frontales de ciertas Termitidae.

- **Toxinas alifáticas y mucopolisacáridos**: Las glándulas frontales de *Prorhinotermes* (Psammotermitidae) y *Schedorhinotermes* (Rhinotermitidae *s.s.*) producen nitroalquenos o vinilcetonas de fuerte toxicidad de contacto; los soldados de *Coptotermes* (Heterotermitidae) proyectan por su amplia fontanela una emulsión lechosa de mucopolisacáridos y lípidos que coagula al aire enredando mandíbulas y patas de hormigas<sup>[21]</sup>.

### 2. Sinergia mecánico-química y soldados nasutos (*Nasute soldiers*)

En muchas Rhinotermitidae *s.s.* (*Rhinotermes*, *Schedorhinotermes*), los soldados combinan mandíbulas funcionales con un labro alargado en cepillo que aplica veneno frontal sobre heridas o cutículas<sup>[21]</sup>. En Syntermitinae neotropicales (*Cornitermes*, *Armitermes*), evolucionó convergentemente un proceso frontal tubular acompañado de mandíbulas funcionales («nasutos mandibulados», *mandibulate nasutes*) que muerden y untan secreción frontal simultáneamente.

La proyección química a distancia alcanza su cúspide en los verdaderos **soldados nasutos** de Nasutitermitinae. Sus mandíbulas están casi atrofiadas, mientras la frente se alarga en un **rostro o nasus** cónico conectado a una inmensa glándula frontal que ocupa casi toda la cápsula cefálica y comprime el cerebro<sup>[18,21]</sup>. Ante amenazas, disparan con precisión filamentos pegajosos de monoterpenos y resinas diterpénicas a varias longitudes corporales de distancia, inmovilizando antenas y patas de hormigas mientras los monoterpenos evaporados reclutan más soldados<sup>[17,21]</sup>. Scholtz et al. (2008) confirmaron morfométricamente que nasutos y chasqueadores asimétricos representan los dos extremos de máxima especialización cefálica entre todos los soldados<sup>[18]</sup>.

### 3. Autólisis suicida y linajes sin soldados

Al carecer de reproducción directa los soldados y obreras estériles, las termitas han desarrollado de manera independiente múltiples veces la **autólisis suicida (*suicidal autothysis / dehiscence*)** en defensa extrema<sup>[21]</sup>:

- **Dehiscencia de la glándula frontal en soldados de *Globitermes sulphureus***: Al verse rodeados por hormigas, estos soldados del Sudeste Asiático contraen violentamente el abdomen hasta romper una zona débil de la cutícula torácica ventral (delante de las coxas anteriores), liberando un líquido amarillo brillante muy viscoso que solidifica al aire pegando mortalmente a los atacantes. Bordereau et al. (1997) corrigieron la antigua atribución a glándulas salivales y demostraron que el enorme saco toraco-abdominal es una glándula frontal hiperespecializada sin abertura externa funcional que solo descarga por **dehiscencia**<sup>[2]</sup>.

- **La «mochila azul» de las obreras viejas de *Neocapritermes taracua***: Šobotník et al. (2012) publicaron en *Science* que las obreras de esta termita amazónica, al envejecer y desgastarse sus mandíbulas, acumulan cristales proteicos azules con cobre (la proteína tipo lacasa BP76, apodada «mochila azul») en un par de bolsas dorsales externas entre tórax y abdomen<sup>[20]</sup>. Al ser atacadas, las viejas obreras rompen su pared corporal mezclando al instante BP76 con precursores inocuos de hidroquinona de sus glándulas salivales internas, generando gotas tóxicas, corrosivas y pegajosas de **benzoquinonas** —una asignación de tareas suicidas basada en el menor valor forrajero residual<sup>[20]</sup>.

- **Ruptura corporal de obreras en Apicotermitinae sin soldados**: Varios linajes de Apicotermitinae (como *Ruptitermes* en el Neotrópico y varios taxones geófagos africanos) perdieron secundariamente la casta soldado; sus obreras rompen el abdomen o la unión toraco-abdominal para liberar contenido intestinal pegajoso o secreciones hemocélicas<sup>[16]</sup>. Poiani y Costa-Leonardo (2016) demostraron en *Ruptitermes reconditus*, *R. xanthochiton* y *R. pitan* que esas estructuras dorsales pareadas no son glándulas exocrinas típicas, sino **órganos dehiscentes (*dehiscent organs*)** derivados de células del cuerpo graso que estallan liberando secreciones adhesivas ricas en proteínas<sup>[16]</sup>.

## 7. Coordinación defensiva colonial, comunicación de alarma y equilibrios de inversión {#sec-7}

### 1. Alarmas vibratorias de sustrato y feromonas químicas de alarma

Ante intrusos, las termitas coordinan una rápida movilización en redes oscuras y cerradas mediante señales vibratorias y químicas acopladas:

- **Alarma vibratoria de sustrato**: Muchas especies (*Zootermopsis*, *Macrotermes*, *Cryptotermes*) golpean las paredes con la cabeza (*head-banging / drumming*) o vibran rápidamente el cuerpo (*tremulation*), emitiendo pulsos de baja frecuencia por madera o suelo que viajan largas distancias con poca atenuación, ordenando la retirada de obreras y guiando soldados hacia el foco.

- **Feromonas químicas de alarma y respuesta diferenciada por casta**: Monoterpenos volátiles de la glándula frontal de neoisópteros y **feromonas de rastro (*trail pheromones*)** de la glándula esternal conforman un sistema dual<sup>[21]</sup>. En el punto de ataque provocan respuestas opuestas: los **soldados** muestran quimiotaxis positiva y agresividad reforzando el frente, mientras las **obreras** muestran quimiotaxis negativa o retirada defensiva trasladando huevos y larvas a salvo y sellando el túnel<sup>[21]</sup>.

### 2. Geometría arquitectónica, tácticas de obreras y formaciones de forrajeo al aire libre

- **Geometría de galerías y tapiado defensivo (*walling-off / entombment*)**: Entradas y túneles troncales forman cuellos estrechos, laberintos y pasajes ciegos que anulan la superioridad numérica de hormigas invasoras y multiplican la eficacia de unos pocos soldados<sup>[14]</sup>. Si un sector cae o sufre una infección grave, las obreras ejecutan un rápido **tapiado defensivo** con barro y heces en minutos, aislando incluso a soldados propios en combate o cámaras enfermas para salvar el núcleo<sup>[14]</sup>. Algunas geófagas (*Cubitermes* y Apicotermitinae sin soldados) curvan además el abdomen para untar heces pegajosas o repelentes sobre antenas y mandíbulas de invasores (**defensa fecal**).

- **Evasión críptica frente a columnas al aire libre**: La mayoría forrajea de noche bajo cubiertas cerradas de barro. En contraste, unas pocas forrajeadoras al aire libre (*Hospitalitermes* y *Longipeditermes* en el Sudeste Asiático; *Hodotermes* y algunas *Macrotermes* en África) marchan largas distancias a la intemperie con obreras densas en el centro y filas de soldados flanqueando ambos lados mirando hacia afuera como una «barandilla viviente» móvil<sup>[14,17]</sup>.

- **Defensa fronteriza intraespecífica**: Las termitas de piezas separadas reconocen a sus compañeras de nido mediante perfiles de **hidrocarburos cuticulares (CHCs)**; el encuentro con vecinas conesperíficas de perfil distinto desencadena combates intensos y el rápido sellado de túneles fronterizos.

### 3. Proporción de soldados y equilibrios macroevolutivos de inversión

Al ser estériles e incapaces de alimentarse solos en su mayoría, demasiados soldados sobrecargan la economía colonial y muy pocos dejan expuesta la colonia. Sus proporciones varían ampliamente entre especies (generalmente entre 1% y 30%, algo más altas en ciertas *Hospitalitermes* o Kalotermitidae, y 0% en Apicotermitinae sin soldados)<sup>[7]</sup> y se ajustan plásticamente según depredación, nutrición y tamaño colonial.

A escala macroevolutiva existen claros compromisos entre **fortificación física, armamento mecánico y armamento químico**:

- **Xilófagas de una sola pieza**: Apoyadas en la sólida barrera de la madera, favorecen **soldados tapón fragmóticos** o mordedores robustos de bajo costo numérico, sin apenas proyección química;

- **Forrajeadoras externas de piezas separadas**: Expuestas a depredación en superficie y dosel, radiaron hacia **nasutos proyectores de pegamento** de bajo costo individual (Nasutitermitinae) o **soldados dimórficos/trimórficos** de ataque mixto;

- **Geófagas subterráneas**: Resguardadas por el suelo y túneles estrechos, se especializaron en **chasqueadores asimétricos** letales de un golpe o, en varias Apicotermitinae, prescindieron por completo de soldados confiando en la **autólisis suicida**, defensa fecal y tapiado por obreras<sup>[12,16,18,21]</sup>.

## 8. Referencias {#sec-8}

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
