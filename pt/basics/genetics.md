---
layout: default
title: Genomas, cromossomos e epigenética de cupins
description: "Revisão dos marcos de sequenciamento genômico e genômica comparativa de cupins, evolução das famílias gênicas quimiossensoriais e imunes, cariótipos e cadeias de translocação de cromossomos sexuais na meiose masculina, metilação do DNA, evidências de RNAi na regulação de castas e análise crítica de transposons e transferência horizontal de genes."
lang: pt
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [cupins, genoma, cromossomos, cadeias de translocação, epigenética, metilação do DNA, RNAi, transposons]
permalink: /pt/basics/genetics/
---

# Fundamentos sobre cupins: genomas, cromossomos e epigenética

<p class="muted">← Voltar ao <a href="{{ site.base_url }}/pt/basics/">Índice de fundamentos</a>.</p>

<ul class="basics-toc">
  <li><a href="#sec-1">1. Marcos do sequenciamento genômico e panorama da genômica comparativa</a></li>
  <li><a href="#sec-2">2. Expansão, contração de famílias gênicas e evolução da socialidade</a></li>
  <li><a href="#sec-3">3. Cariótipos cromossômicos e cadeias de translocação ligadas ao sexo</a></li>
  <li><a href="#sec-4">4. Epigenética, regulação não codificante e validação funcional por RNAi</a></li>
  <li><a href="#sec-5">5. Evolução do tamanho do genoma, dinâmica de transposons e transferência horizontal de genes</a></li>
  <li><a href="#sec-6">Referências</a></li>
</ul>

## 1. Marcos do sequenciamento genômico e panorama da genômica comparativa {#sec-1}

Desde a publicação do primeiro genoma de referência de cupim em 2014, a genômica de térmitas avançou gradualmente de rascunhos iniciais de leituras curtas para montagens em nível cromossômico de leituras longas e comparações em larga escala entre famílias. Esses genomas de referência abrangem cupins inferiores de peça única (*one-piece nesters*), o grupo transicional Heterotermitidae e cupins superiores cultivadores de fungos e geófagos; em conjunto com o grupo-irmão *Cryptocercus* e as baratas solitárias *Blattella germanica* (~2,0 Gb) e *Blatta orientalis* (~2,88 Gb), eles formam uma sequência comparativa evolutiva completa<sup>[1,2,3,4,5,23,24,25,26]</sup>.

| Espécie / conjunto de dados (nome comum / científico) | Família e posição evolutiva / social | Publicação e periódico | Nível de montagem e tamanho do genoma | Genes codificadores de proteínas previstos | Principais descobertas genômicas |
| --- | --- | --- | --- | --- | --- |
| Cupim-de-madeira-úmida-de-Nevada / *Zootermopsis nevadensis* | Archotermopsidae; cupim inferior, peça única, pseudoergates altamente plásticos | Terrapon et al. (2014) / *Nature Communications*<sup>[1]</sup> | Rascunho de leituras curtas; estimado ~562 Mb (montado ~491 Mb) | ~15.100 | **Primeiro genoma de referência de cupim**; expansão de genes ligados à reprodução masculina com expressão elevada no rei; diferenciação de famílias quimiossensoriais; altos níveis de metilação do DNA e *splicing* alternativo enviesado por casta |
| Cupim-cultivador-de-fungos / *Macrotermes natalensis* | Termitidae (Macrotermitinae); cupim superior, cultivador de fungos, operários verdadeiros terminalmente estéreis | Poulsen et al. (2014) / *PNAS*<sup>[2]</sup> | Rascunho de leituras curtas; estimado ~1,3 Gb (montado ~1,17–1,31 Gb) | ~16.310 | **Primeiro genoma de cupim superior**; analisado em conjunto com o fungo simbionte *Termitomyces* e metagenomas intestinais de várias castas, cobrindo em conjunto 111/128 famílias conhecidas de glicosil-hidrolases |
| Cupim-de-madeira-seca / *Cryptotermes secundus* | Kalotermitidae; madeira seca, peça única, colônia simples | Harrison et al. (2018) / *Nature Ecology & Evolution*<sup>[3]</sup> | Leituras curtas (atualização PacBio HiFi em 2023); ~1,0–1,3 Gb | ~13.170–18.036 | Comparado com *Blattella germanica* (~2,0 Gb) e outros 16 insetos, revelou que a origem da eussocialidade nos cupins acompanhou evolução adaptativa intensa em genes de síntese/percepção de feromônios, remodelação regulatória e dinâmica de elementos transponíveis |
| Cupim-subterrâneo-de-Formosa / *Coptotermes formosanus* | Heterotermitidae; subterrâneo de ninho separado, praga estrutural global de grande impacto | Itakura et al. (2020) / *Journal of Asia-Pacific Entomology*<sup>[4]</sup> | Rascunho (CopFor1.0); ~876 Mb | ~12.983 | Primeiro rascunho genômico de *C. formosanus*, com foco no complexo piruvato desidrogenase (PDC) e em características de genes do metabolismo energético |
| Cupim-subterrâneo-japonês / *Reticulitermes speratus* | Heterotermitidae; grupo transicional entre cupins inferiores e superiores, com AQS | Shigenobu et al. (2022) / *PNAS*<sup>[5]</sup> | Rascunho de alta qualidade; montado ~881 Mb (citometria de fluxo ~1,0 Gb) | ~15.591 | Integração de genoma, transcriptomas de múltiplas castas e metiloma revelou que **duplicações gênicas em tandem** (lipocalinas, celulases, lisozimas, GGPP sintase e genes exclusivos de cupins) impulsionam a especialização de castas |
| Cupim-subterrâneo-europeu / *Reticulitermes lucifugus* | Heterotermitidae; subterrâneo de ninho separado, com AQS | Martelossi et al. (2023) / *Insect Molecular Biology*<sup>[23]</sup> | Rascunho de leituras curtas Illumina; 811 Mb (N50 = 0,04 Mb) | — | Recurso genômico de *Reticulitermes* europeu amplamente empregado em comparações interespecíficas com *Cryptocercus* e do gene de determinação sexual *Doublesex* |
| **Conjunto de 47 genomas de Blattodea** (45 espécies de cupins + *Cryptocercus* + *Blatta orientalis*) | Abrange 11/13 famílias de cupins e 12/18 subfamílias de Termitidae | Liu et al. (2025) / *Nature Communications*<sup>[24]</sup> | Leituras longas ONT + Omni-C/Hi-C (22 em nível quase cromossômico); cupins 0,481–1,706 Gb | Cupins 13.939–26.016 (BUSCO mediano 99,4%) | Demonstrou forte correlação positiva entre tamanho do genoma e proporção de transposons nos cupins (R<sup>2</sup>=0,909); expansão genômica e aumento do número de genes em linhagens derivadas de Termitidae coincidem estreitamente com a origem da geofagia |
| Cupim-subterrâneo-chinês / *Reticulitermes chinensis* | Heterotermitidae; importante praga estrutural e florestal na China | Yue et al. (2026) / *Scientific Data*<sup>[25]</sup> | PacBio + Hi-C **nível cromossômico** (21 pseudocromossomos, 94% ancorados); 1,02 Gb (N50 = 47,29 Mb) | 23.733 (BUSCO 97,6%) | Genoma de referência de alta contiguidade em nível cromossômico para *Reticulitermes*, com 48,74% de sequências repetitivas |
| Baratas-da-madeira norte-americana e asiática / *Cryptocercus punctulatus* & *C. meridianus* | Cryptocercidae; grupo-irmão dos cupins (baratas xilófagas com cuidado biparental) | Jones, Mikhailova et al. (2026) / *Genome Biology and Evolution*<sup>[26]</sup> | ONT + Hi-C quase cromossômico; *C. punctulatus* 1,189 Gb, *C. meridianus* 0,820 Gb | 18.688 / 15.909 (BUSCO >99,5%) | Confirmou que a redução do genoma, a contração de receptores ionotrópicos, a metilação bimodal de CpG em corpos gênicos e o relaxamento da seleção (dN/dS elevado) **precederam a origem da eussocialidade dos cupins**, iniciando-se já na fase das baratas-da-madeira |

Os genomas de *Zootermopsis nevadensis* e *Macrotermes natalensis* de 2014 ancoraram os dois extremos do espectro de complexidade social dos cupins<sup>[1,2,20]</sup>. Já os genomas em nível cromossômico de leituras longas publicados em 2025–2026 (o conjunto de 47 genomas de Blattodea, duas espécies de *Cryptocercus* e análises comparativas abrangendo baratas-da-madeira e cupins) revisaram diversas inferências anteriores: muitas características genômicas antes atribuídas à própria eussocialidade (como redução do tamanho do genoma, contração quimiossensorial e perda parcial de genes imunes) ocorreram, na verdade, já no ancestral comum subsocial xilófago (estágio *Cryptocercus*). Após a transição para a eussocialidade, as inovações genéticas centrais concentraram-se no travamento da monogamia estrita, na reprogramação das redes regulatórias de castas e nas duplicações gênicas em tandem<sup>[5,22,24,26]</sup>.

## 2. Expansão, contração de famílias gênicas e evolução da socialidade {#sec-2}

### 2.1 Contração e especialização direcionada de genes quimiossensoriais: divergência em relação a Hymenoptera

A comunicação química é vital para manter colônias numerosas de insetos sociais, mas cupins e himenópteros (formigas e abelhas) seguiram trajetórias evolutivas opostas em suas famílias gênicas quimiossensoriais:

- **Padrão de receptores ionotrópicos (IRs) em baratas e cupins**: Na barata solitária generalista *Blattella germanica*, Robertson et al. (2018) identificaram o maior repertório quimiossensorial conhecido em artrópodes — até 431 genes de receptores gustativos (GRs) e uma expansão ainda maior de **receptores ionotrópicos (Ionotropic Receptors, IRs) para pelo menos 897 genes (604 genes intactos)**, enquanto os receptores olfativos (ORs) permaneceram relativamente modestos (123 genes)<sup>[27]</sup>. Em contraste, *Cryptocercus* e os cupins, ao ocuparem hábitats xilófagos fechados (por exemplo, *Zootermopsis nevadensis* retém apenas cerca de 150 IRs), sofreram uma **contração** acentuada de IRs e GRs, refletindo a transição ecológica da onivoria generalista para a xilofagia obrigatória e a nidificação críptica<sup>[1,3,26,27]</sup>.

- **Especialização direcionada em genes de comunicação social**: Apesar do menor número total de receptores em relação a *B. germanica*, os cupins exibem forte seleção positiva e expressão enviesada por casta em subfamílias específicas de **IRs**, **lipocalinas (lipocalins)**, **proteínas ligantes de odorantes (OBPs)** e enzimas de síntese de feromônios, dedicadas ao reconhecimento de hidrocarbonetos cuticulares (CHCs) de companheiros de ninho, feromônios reais e feromônios de trilha<sup>[1,3,5]</sup>. Isso contrasta nitidamente com as formigas, que expandiram massivamente os **receptores olfativos (ORs)** — em especial a subfamília de 9 éxons — para perceber CHCs, ilustrando uma clara evolução molecular divergente<sup>[3,27]</sup>.

### 2.2 Contração da imunidade individual e compensação pela imunidade social

He et al. (2021) compararam genomas e transcriptomas de 18 espécies de baratas e cupins solitários, subsociais e eussociais, revelando que a transição-chave para a eussocialidade nos cupins coincidiu com uma **contração na diversidade das famílias gênicas de imunidade individual**<sup>[21]</sup>. Embora as vias centrais de sinalização imune (IMD, Toll, JNK, JAK-STAT) sejam preservadas em conjunto, o repertório de peptídeos antimicrobianos efetores diminui acentuadamente — a perda do peptídeo antifúngico ***drosomycin***, inclusive, remonta ao ancestral comum de *Cryptocercus* e dos cupins<sup>[21]</sup>. Integrando dados comportamentais e perfis de expressão, constata-se que os cupins substituíram parcialmente a redundância energeticamente custosa da imunidade inata individual pela **imunidade social** em nível de colônia (para os mecanismos comportamentais e efetores da imunidade social, veja a página sobre simbiontes, termitófilos e inimigos naturais)<sup>[21]</sup>.

### 2.3 Duplicações gênicas em tandem, espermatozoides aflagelados e travamento da monogamia estrita

- **Duplicações em tandem impulsionando inovações funcionais de castas**: A análise detalhada de *Reticulitermes speratus* por Shigenobu et al. (2022) demonstrou que numerosos **genes parálogos duplicados em tandem (*tandem gene duplicates*)**, agrupados lado a lado nos cromossomos, evoluíram perfis de expressão altamente divergentes entre castas e tecidos. Esses agrupamentos incluem lipocalinas (comunicação química), celulases endógenas (digestão e trofalaxia), lisozimas (reconhecimento de ovos e imunidade social), geranilgeranil pirofosfato sintase (defesa química da glândula frontal de soldados) e genes novos exclusivos de cupins expressos especificamente nas glândulas acessórias ovarianas da rainha, provando que a subfuncionalização e a neofuncionalização após duplicação em tandem constituem um motor central da especialização de castas<sup>[5]</sup>.

- **Perda em etapas de genes flagelares espermáticos e monogamia estrita**: O amplo estudo de genômica comparativa publicado por Cui et al. (2026) na *Science*, abrangendo baratas solitárias, baratas-da-madeira e múltiplas linhagens de cupins, demonstrou que, uma vez eliminada a competição espermática pela monogamia estrita, os genes codificadores de proteínas de montagem do flagelo espermático e motilidade axonemal sofreram uma **perda gradual em etapas**: a espécie mais basal, *Mastotermes darwiniensis*, ainda conserva parte desses genes e produz espermatozoides multiflagelados fracamente móveis com cerca de uma centena de flagelos, enquanto todas as demais linhagens de cupins evoluíram completamente para **espermatozoides aflagelados e imóveis**, travando irreversivelmente a monogamia estrita em nível genético e fisiológico<sup>[22]</sup>.

### 2.4 Longevidade, reparo de DNA e defesa contra transposons

Quanto aos mecanismos genômicos antienvelhecimento dos reis e rainhas longevos, além da elevada expressão de sistemas antioxidantes como superóxido dismutase, catalase e peroxirredoxina, estudos em cupins superiores como *Macrotermes bellicosus* mostram que os reprodutores mantêm continuamente alta expressão somática de **genes da via de piRNA (como** ***piwi*** **e** ***ago3*****)** e de genes de reparo de DNA, suprimindo de modo eficaz os danos genômicos causados pela ativação de transposons (TEs) ao longo de vidas que duram de uma a mais de duas décadas; em contrapartida, operários maiores de vida curta que forrageiam no exterior apresentam desrepressão acentuada e disparo na expressão de transposons com o envelhecimento<sup>[28,29]</sup>.

## 3. Cariótipos cromossômicos e cadeias de translocação ligadas ao sexo {#sec-3}

### 3.1 Diversidade cariotípica e renovação dos cromossomos sexuais XX/XY

De acordo com o *Blattodea Karyotype Database* (Jankásek et al. 2021), que abrange 229 espécies e 355 populações de Blattodea (incluindo **91 espécies e 146 populações** de cupins), o número cromossômico diploide dos cupins varia amplamente, de **2n = 22** até **2n = 96–98** no gênero basal *Mastotermes*<sup>[10]</sup>. No geral, observa-se um padrão marcante de **"alta variabilidade nos cupins inferiores e conservação nos cupins superiores"**: cupins inferiores como Kalotermitidae passaram por frequentes fusões/fissões robertsonianas e múltiplas translocações, resultando em cariótipos altamente variáveis dentro de gêneros e até dentro de espécies; já em Heterotermitidae/Rhinotermitidae e Termitidae os cariótipos são extremamente conservados, com a grande maioria das espécies estabilizada em torno de **2n = 42** (predominantemente sistemas XX/XY simples ou pequenos complexos de translocação ligados ao sexo)<sup>[9,10]</sup>.

No mecanismo de determinação sexual, a maioria das baratas solitárias e *Cryptocercus* mantém o sistema ancestral **XX/X0**, ao passo que os cupins evoluíram amplamente para o sistema **XX/XY** e seus derivados de cromossomos sexuais múltiplos<sup>[10,11]</sup>. Análises genômicas e transcriptômicas comparativas de Fraser et al. (2024) mostraram que o cromossomo X de *Macrotermes natalensis* é grande, altamente diferenciado e exibe compensação de dose típica, porém **não é homólogo** ao cromossomo X de *Blattella germanica*, comprovando eventos de **renovação de cromossomos sexuais (*sex chromosome turnover*)** na história evolutiva dos cupins; em contrapartida, outras espécies de cupins apresentam menor diferenciação entre os cromossomos sexuais, podendo representar cromossomos sexuais evolutivamente mais jovens<sup>[11]</sup>.

### 3.2 Anéis/cadeias de translocação de cromossomos sexuais múltiplos na meiose masculina e debates teóricos

O fenômeno mais distintivo da citogenética de cupins é a ampla ocorrência de **complexos permanentes de translocação recíproca ligados ao sexo** na meiose masculina **(*sex-linked translocation rings/chains*, também chamados de *permanent segmental interchange complexes*)**. Descoberta inicialmente por Syren e Luykx em 1977 em *Incisitermes schwarzi*<sup>[6]</sup>, essa estrutura foi confirmada repetidamente em *Incisitermes*, *Kalotermes*, *Neotermes*, *Reticulitermes* e numerosos grupos australianos, europeus e neotropicais, tendo evoluído independentemente várias vezes<sup>[7,9,10]</sup>.

Seus mecanismos citogenéticos e consequências genéticas são:

- **Expansão em cascata de cromossomos sexuais múltiplos**: Quando autossomos sofrem translocação recíproca com os cromossomos X ou Y, autossomos antes de segregação livre passam a integrar o sistema ligado ao sexo, formando sistemas múltiplos como X<sub>1</sub>X<sub>2</sub>Y ou X<sub>1</sub>X<sub>2</sub>Y<sub>1</sub>Y<sub>2</sub><sup>[10]</sup>. Com o acúmulo de sucessivas rodadas de translocação, na metáfase I da meiose masculina de espécies extremas como *Incisitermes schwarzi*, os cromossomos envolvidos deixam de parear em bivalentes e se ligam extremidade a extremidade, formando enormes multivalentes em anel ou cadeia com **12, 14 ou até mais de 16 cromossomos** — o que significa que quase metade do genoma fica diretamente ligada à região determinante do sexo<sup>[6,8]</sup>.

- **Segregação alternada e "heterozigosidade permanente por translocação"**: Durante a meiose masculina, o anel ou cadeia de translocação passa por **segregação alternada (*alternate segregation*)** altamente ordenada, puxando todo o conjunto de cromossomos X para um polo e todo o conjunto Y para o outro, gerando apenas dois tipos de gametas balanceados (somente X ou somente Y). Luykx (1981) comprovou diretamente esse padrão de herança ligado à heterozigosidade de translocação por meio de loci de esterases ligados ao sexo<sup>[8]</sup>, num mecanismo funcionalmente muito semelhante aos heterozigotos permanentes por translocação das plantas do gênero *Oenothera*.

- **Debate teórico: motor da origem da eussocialidade ou subproduto da endogamia?** Logo após sua descoberta, as cadeias de translocação desencadearam décadas de debate evolutivo. Luykx e Syren (1979) e Lacy (1980) propuseram a célebre **"hipótese da assimetria de parentesco ligada ao sexo"**: com tantos autossomos ligados aos cromossomos sexuais, o macho transmite o conjunto inteiro ligado ao Y a todos os filhos e o conjunto inteiro ligado ao X a todas as filhas, criando nos cupins diploides uma assimetria genética na qual o parentesco entre irmãos do mesmo sexo supera o entre irmãos de sexos opostos (de modo análogo à haplodiploidia dos himenópteros), o que poderia ter favorecido a origem da eussocialidade<sup>[7,30]</sup>. Contudo, estudos filogenéticos e modelos teóricos subsequentes (como Crozier & Luykx 1985; Roisin 2001) refutaram fortemente essa hipótese: primeiro, grandes cadeias de translocação aparecem dispersas na filogenia como origens independentes derivadas, não sendo o estado ancestral dos cupins basais; segundo, o aumento do parentesco entre irmãos do mesmo sexo reduz simultaneamente o parentesco com irmãos do sexo oposto, dificultando a promoção geral do altruísmo em colônias onde ambos os sexos atuam como operários e soldados<sup>[31]</sup>. O consenso atual considera que as cadeias de translocação ligadas ao sexo não foram o motor inicial da eussocialidade, mas sim uma **adaptação secundária à endogamia frequente entre irmãos** (via reprodutores suplementares): ao fixar permanentemente a heterozigosidade de grandes blocos genômicos na linhagem masculina ao longo das gerações, elas amortecem eficazmente a depressão endogâmica sob forte consanguinidade<sup>[6,8,31]</sup>.

(Nota: além das translocações cromossômicas, os cupins evoluíram independentemente várias vezes o sistema de sucessão por partenogênese condicional AQS; veja a página sobre estrutura social, castas e ciclo de vida<sup>[12]</sup>.)

## 4. Epigenética, regulação não codificante e validação funcional por RNAi {#sec-4}

### 4.1 Metilação do DNA em CpG excepcionalmente alta entre insetos e *splicing* alternativo

A conservação dos sistemas de metilação do DNA varia enormemente em Insecta. *Drosophila melanogaster* perdeu as metiltransferases clássicas *Dnmt1* e *Dnmt3* e praticamente não apresenta metilação CpG intragênica clássica; os cupins, por outro lado, preservam integralmente o sistema *Dnmt1*/*Dnmt3* e exibem um dos níveis mais altos conhecidos entre os insetos de **metilação do DNA em CpG intragênica (*intragenic*)**<sup>[13,14]</sup>:

- **Ampla ocorrência e conservação funcional**: Glastad et al. (2013) detectaram fortes sinais de metilação CpG em genes expressos de *Reticulitermes flavipes* e *Coptotermes formosanus*, direcionados preferencialmente a genes constitutivos (*housekeeping*) altamente expressos e evolutivamente conservados<sup>[13]</sup>. A análise genômica de *Cryptocercus* em 2026 confirmou que esse padrão bimodal de metilação CpG em corpos gênicos já estava estabelecido no grupo-irmão dos cupins<sup>[26]</sup>.

- **Metilação diferencial específica de casta/sexo acoplada ao *splicing* alternativo**: Por meio de sequenciamento por bissulfito do genoma completo de *Zootermopsis nevadensis*, Terrapon et al. (2014) e Glastad et al. (2016) demonstraram níveis altíssimos de metilação intragênica e regiões diferencialmente metiladas (DMRs) marcantes entre castas e sexos<sup>[1,14]</sup>. Mais importante ainda, genes com metilação diferencial entre castas têm propensão significativamente maior ao ***splicing* alternativo (*alternative splicing*)** e são enriquecidos em funções regulatórias do desenvolvimento, sítios de ligação de fatores de transcrição e características de regulação por microRNA, indicando que a metilação do DNA atua sobretudo coordenando o *splicing* alternativo de éxons para moldar finamente as isoformas de transcritos de cada casta<sup>[1,14]</sup>.

### 4.2 Eixo regulatório hormônio–nutrição e validação funcional de genes por RNAi

Com o amadurecimento das técnicas de microinjeção e alimentação com RNA de fita dupla (dsRNA) em cupins, os pesquisadores passaram a usar a **interferência por RNA (RNAi)** para silenciar diretamente genes candidatos-chave, validando causalmente o papel central do hormônio juvenil (JH) e sua via conservada de metamorfose MEKRE93<sup>[16,17]</sup>, da ecdisona (20E), da percepção nutricional e das vias de determinação sexual na diferenciação de castas:

| Gene / via alvo | Espécie estudada | Papel fisiológico / regulatório | Fenótipo de silenciamento por RNAi e conclusão empírica | Referência |
| --- | --- | --- | --- | --- |
| Proteínas hexaméricas de reserva (*Hex-1*, *Hex-2*) | *Reticulitermes flavipes* | Proteínas de reserva induzidas por JH que atuam como freio negativo à diferenciação de soldados | O silenciamento de *Hex-1*/*Hex-2* eleva drasticamente a taxa de transformação de operários em soldados, confirmando um mecanismo de "manutenção do *status quo*" que preserva a alta proporção de força de trabalho operária | Zhou et al. (2006) *PNAS*<sup>[15]</sup> |
| Gene do receptor de JH (*Methoprene-tolerant, Met*) | *Zootermopsis nevadensis* | Receptor nuclear de hormônio juvenil (ponto de partida da via MEKRE93) | O silenciamento de *Met* inibe significativamente a morfogênese específica de soldados (bloqueando o alongamento das mandíbulas e a expansão da cápsula cefálica), provando que o JH atua via *Met* para induzir diretamente a morfologia do soldado | Masuoka et al. (2015) *Insect Biochem. Mol. Biol.*<sup>[32]</sup> |
| Via de sinalização de ecdisona | *Zootermopsis nevadensis* | Regulação a jusante de 20-hidroxiecdisona (20E) | A interferência na sinalização de ecdisona bloqueia a esclerotização e a pigmentação típicas da cápsula cefálica do soldado, demonstrando que JH e 20E cooperam na morfogênese e maturação cuticular do soldado | Masuoka & Maekawa (2016) *FEBS Lett.*<sup>[33]</sup> |
| Genes da via de sinalização TGF-β | *Zootermopsis nevadensis* | Ponte de sinalização entre nutrição e crescimento/desenvolvimento | Altamente expressos na cabeça antes da muda para pré-soldado; o silenciamento por RNAi causa alta mortalidade ou bloqueia a muda para pré-soldado induzida por JH, confirmando a mediação da conversão de sinais hormonais em muda de casta | Masuoka et al. (2018) *PLOS Genetics*<sup>[34]</sup> |
| Gene da urato oxidase (*RsUAOX*) | *Reticulitermes speratus* | Enzima catalítica de reciclagem de nitrogênio do ácido úrico específica da realeza | O silenciamento de *RsUAOX* reduz significativamente a oviposição e a capacidade reprodutiva de rainhas maduras, comprovando que o monopólio metabólico real da reciclagem de nitrogênio sustenta sua alta fecundidade | Konishi et al. (2023) *Proc. R. Soc. B*<sup>[35]</sup> |
| Gene de determinação sexual *Doublesex* (*RsDsx*) | *Reticulitermes speratus* | Fator de transcrição de diferenciação sexual de expressão específica masculina | A combinação de silenciamento por dsRNA e predição de sítios de ligação identificou genes-alvo regulados por *RsDsx* ligados à espermatogênese masculina e à longevidade (incluindo candidatos como *piwi*) | Fujiwara, Miyazaki & Maekawa (2024) *PLOS ONE*<sup>[36]</sup> |

Além disso, na evolução da **vitelogenina (Vitellogenin, Vg)**, Yaguchi et al. (2023) descobriram que os 4 genes *Vg* de *Reticulitermes speratus* divergiram em dois ramos, *RsVg1–3* e *RsVg4*: *RsVg1–3* apresentam alta expressão em rainhas altamente fecundas, enquanto *RsVg4* é especificamente superexpresso na cabeça e no corpo gorduroso abdominal de operários estéreis, ninfas e alados, evidenciando "neofuncionalização" após duplicação gênica voltada a funções de castas não reprodutivas<sup>[19]</sup>. Korb et al. (2021) sintetizaram os módulos a jusante que desacoplam longevidade e fecundidade nos insetos sociais sob o conceito da **rede TI-J-LiFe (TOR/IIS–JH–Lifespan and Fecundity)**<sup>[18]</sup>.

## 5. Evolução do tamanho do genoma, dinâmica de transposons e transferência horizontal de genes {#sec-5}

### 5.1 Redução genômica e ciclos de expansão e eliminação de transposons (TEs)

A comparação conjunta de baratas solitárias (*Blattella germanica* ~2,0 Gb, *Blatta orientalis* ~2,88 Gb), cupins atuais (**0,48–1,71 Gb**, média ~0,87 Gb) e o grupo-irmão *Cryptocercus* (0,82–1,19 Gb) delineia claramente duas leis distintas na evolução do tamanho do genoma<sup>[1,2,3,24,26]</sup>:

1. **Redução global na transição para a xilofagia e a socialidade**: Os genomas de cupins e de *Cryptocercus* são em geral menos da metade dos de baratas onívoras solitárias, refletindo a contração de famílias gênicas e o enxugamento genômico associados à especialização alimentar e à nidificação críptica<sup>[22,26]</sup>.

2. **Flutuações bidirecionais internas aos cupins impulsionadas por transposons**: Dentro dos próprios cupins, o tamanho do genoma ainda varia mais de três vezes (de ~0,48–0,56 Gb em espécies como *Zootermopsis nevadensis* a mais de 1,7 Gb em alguns cupins superiores geófagos)<sup>[24]</sup>. A análise de regressão de Liu et al. (2025) sobre 47 genomas de Blattodea confirmou que a **proporção de transposons (TEs) explica 90,9% da variação do tamanho do genoma nos cupins (R**<sup>2</sup> **= 0,909, p < 10**<sup>-6</sup>**)**, e que as linhagens derivadas de Termitidae (excluindo subfamílias basais como Macrotermitinae) passaram por expansão marcante do genoma e do número de genes paralelamente ao surgimento da geofagia<sup>[24]</sup>. Simultaneamente, estudos de leituras longas de alta qualidade de Post et al. (2023) e Qiu et al. (2023) mostraram que a abundância de transposons correlaciona-se negativamente com os níveis de metilação do DNA e exibe flutuações específicas de linhagem, sugerindo uma contínua "corrida armamentista" evolutiva entre a expansão de transposons e a repressão epigenética<sup>[29,37]</sup>.

### 5.2 Evidências e distinção crítica sobre transferência horizontal de genes (HGT)

Como os cupins dependem intensamente da digestão microbiana, debateu-se por muito tempo o papel da **transferência horizontal de genes (Horizontal Gene Transfer, HGT)** na evolução de seus genomas. As evidências moleculares atuais exigem distinguir rigorosamente dois níveis completamente separados: o **genoma do hospedeiro cupim** e os **genomas dos protistas e bactérias simbiontes intestinais**:

- **As celulases endógenas GHF9 do hospedeiro não resultam de HGT bacteriana**: Quando a endo-β-1,4-glucanase GHF9 codificada pelo próprio cupim foi descoberta em 1998, cogitou-se que ela tivesse origem por transferência horizontal a partir de bactérias intestinais. Contudo, a análise filogenética em Bilateria conduzida por Lo, Watanabe e Sugimura (2003) refutou claramente essa hipótese: as celulases GHF9 de cupins, baratas, crustáceos e moluscos formam um clado monofilético e conservam uma estrutura típica eucariótica de íntrons e éxons, demonstrando tratar-se de um **gene endógeno ancestral já presente no ancestral comum de Bilateria**, e não de um produto de HGT capturado de bactérias intestinais<sup>[38]</sup>.

- **Alta frequência de HGT no interior do consórcio simbionte intestinal**: Em nítido contraste com a conservação do genoma hospedeiro, a transferência horizontal de genes ocorre de fato em alta frequência no interior da microbiota do intestino posterior dos cupins. Por exemplo, entre os genes de celulases dos flagelados anaeróbios (como Parabasalia) do intestino posterior de cupins inferiores, certas famílias de glicosil-hidrolases (como linhagens de GHF5 e GHF7) apresentam evidências de transferência de procariotos para flagelados eucarióticos ou entre diferentes linhagens bacterianas intestinais; já no intestino posterior do cupim superior xilófago *Nasutitermes takasagoensis*, Tokuda et al. (2018) comprovaram que parte dos genes de xilanase GH11 de espiroquetas (*Treponema*) responsáveis pela degradação de xilana originou-se por HGT a partir de Fibrobacteres e Firmicutes<sup>[39]</sup>. Assim, ao discutir a transferência horizontal de genes no sistema digestório dos cupins, o palco principal é a **comunidade microbiana do intestino posterior (flagelados e bactérias)**, e não o genoma nuclear do hospedeiro cupim.

## Referências {#sec-6}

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
