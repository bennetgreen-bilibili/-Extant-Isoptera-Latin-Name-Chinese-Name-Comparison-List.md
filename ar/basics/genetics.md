---
layout: default
title: جينومات النمل الأبيض والكروموسومات وعلم التخلق
description: "مراجعة شاملة لمحطات تسلسل جينوم النمل الأبيض والجينوميات المقارنة، وتطور عائلات جينات الاستشعار الكيميائي والمناعة، والأنماط الكروموسومية وسلاسل الانتقال المرتبطة بالجنس في الانقسام المنصف الذكري، ومثيلة الحمض النووي وأدلة تداخل الرنا (RNAi) في تنظيم الطبقات، وتحليل الترانسبوزونات والنقل الجيني الأفقي."
lang: ar
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [النمل الأبيض, الجينوم, الكروموسومات, سلاسل الانتقال, علم التخلق, مثيلة الحمض النووي, RNAi, الترانسبوزونات]
permalink: /ar/basics/genetics/
---

# أساسيات النمل الأبيض: الجينومات والكروموسومات وعلم التخلق

<p class="muted">← العودة إلى <a href="{{ site.base_url }}/ar/basics/">فهرس الأساسيات</a>.</p>

<ul class="basics-toc">
  <li><a href="#sec-1">1. محطات تسلسل الجينوم والبانوراما الجينومية المقارنة</a></li>
  <li><a href="#sec-2">2. توسع وتقلص العائلات الجينية وتطور الاجتماعية</a></li>
  <li><a href="#sec-3">3. الأنماط الكروموسومية وسلاسل انتقال الكروموسومات الجنسية</a></li>
  <li><a href="#sec-4">4. علم التخلق والتنظيم غير المشفر والتحقق الوظيفي عبر RNAi</a></li>
  <li><a href="#sec-5">5. تطور حجم الجينوم وديناميكية الترانسبوزونات والنقل الجيني الأفقي</a></li>
  <li><a href="#sec-6">المراجع</a></li>
</ul>

## 1. محطات تسلسل الجينوم والبانوراما الجينومية المقارنة {#sec-1}

منذ نشر أول جينوم مرجعي للنمل الأبيض عام 2014، تقدمت جينوميات النمل الأبيض تدريجيًا من المسودات المبكرة ذات القراءات القصيرة إلى تجميعات على مستوى الكروموسومات بالقراءات الطويلة ومقارنات واسعة النطاق عبر الفصائل. تغطي هذه الجينومات المرجعية النمل الأبيض الأدنى ذا العش الواحد (*one-piece nesters*)، والمجموعة الانتقالية Heterotermitidae، والنمل الأبيض الأعلى الزراعي للفطريات وآكل التربة؛ وتشكل مع المجموعة الشقيقة *Cryptocercus* والصراصير الانفرادية مثل الصرصور الألماني (*Blattella germanica*، نحو 2.0 Gb) والصرصور الشرقي (*Blatta orientalis*، نحو 2.88 Gb) سلسلة مقارنة تطورية متكاملة<sup>[1,2,3,4,5,23,24,25,26]</sup>.

| النوع / مجموعة البيانات (الاسم الشائع / العلمي) | الفصيلة والموقع التطوري / الاجتماعي | الدراسة والدورية العلمية | مستوى التجميع وحجم الجينوم | عدد الجينات المشفرة للبروتين المتوقعة | أبرز الاكتشافات الجينومية |
| --- | --- | --- | --- | --- | --- |
| نمل الخشب الرطب النيفادي / *Zootermopsis nevadensis* | Archotermopsidae؛ نمل أبيض أدنى، عش واحد، أشباه عاملات عالية اللدونة | Terrapon et al. (2014) / *Nature Communications*<sup>[1]</sup> | مسودة قراءات قصيرة؛ مقدّر ~562 Mb (مجمّع ~491 Mb) | ~15,100 | **أول جينوم مرجعي للنمل الأبيض**؛ توسع جينات التكاثر الذكري وارتفاع تعبيرها في الملك؛ تمايز عائلات المستقبلات الكيميائية؛ مستويات عالية من مثيلة DNA وتضفير بديل منحاز للطبقات |
| النمل الأبيض الكبير الناتالي / *Macrotermes natalensis* | Termitidae (Macrotermitinae)؛ نمل أبيض أعلى، مزارع للفطريات، عاملات حقيقية عقيمة نهائيًا | Poulsen et al. (2014) / *PNAS*<sup>[2]</sup> | مسودة قراءات قصيرة؛ مقدّر ~1.3 Gb (مجمّع ~1.17–1.31 Gb) | ~16,310 | **أول جينوم لنمل أبيض أعلى**؛ حُلّل بالتكامل مع الفطر التكافلي *Termitomyces* وميتاجينومات أمعاء الطبقات المختلفة، فغطت الأطراف الثلاثة معًا 111/128 عائلة معروفة من هيدرولازات الغليكوسيد |
| نمل الخشب الجاف / *Cryptotermes secundus* | Kalotermitidae؛ خشب جاف، عش واحد، مستعمرة بسيطة | Harrison et al. (2018) / *Nature Ecology & Evolution*<sup>[3]</sup> | قراءات قصيرة (ترقية PacBio HiFi في 2023)؛ ~1.0–1.3 Gb | ~13,170–18,036 | بالمقارنة مع *Blattella germanica* (~2.0 Gb) و16 حشرة أخرى، كشف أن نشوء الاجتماعية الحقيقية في النمل الأبيض رافقه تطور تكيفي حاد في جينات تصنيع/إدراك الفيرومونات وإعادة برمجة تنظيمية وديناميكية للعناصر القابلة للانتقال |
| النمل الأبيض التحت أرضي الفورموزي / *Coptotermes formosanus* | Heterotermitidae؛ تحت أرضي منفصل الأعشاش، آفة إنشائية عالمية كبرى | Itakura et al. (2020) / *Journal of Asia-Pacific Entomology*<sup>[4]</sup> | مسودة (CopFor1.0)؛ ~876 Mb | ~12,983 | أول مسودة جينومية لنوع *C. formosanus*، ركزت على معقد نازعة هيدروجين البيروفات (PDC) وخصائص جينات أيض الطاقة |
| النمل الأبيض الياباني تحت الأرض / *Reticulitermes speratus* | Heterotermitidae؛ مجموعة انتقالية بين النمل الأبيض الأدنى والأعلى، يمتلك AQS | Shigenobu et al. (2022) / *PNAS*<sup>[5]</sup> | مسودة عالية الجودة؛ مجمّع ~881 Mb (تقدير التدفق الخلوي ~1.0 Gb) | ~15,591 | كشف التحليل المشترك للجينوم والترانسكربتومات متعددة الطبقات والمثيلوم أن **التضاعفات الجينية المترادفة** (الليبوكالينات، السليولازات، الليزوزيمات، سينثاز GGPP وجينات خاصة بالنمل الأبيض) تقود تخصص الطبقات |
| النمل الأبيض الأوروبي تحت الأرض / *Reticulitermes lucifugus* | Heterotermitidae؛ تحت أرضي منفصل الأعشاش، يمتلك AQS | Martelossi et al. (2023) / *Insect Molecular Biology*<sup>[23]</sup> | مسودة قراءات قصيرة Illumina؛ 811 Mb (N50 = 0.04 Mb) | — | مورد جينومي أوروبي لجنس *Reticulitermes* يُستخدم على نطاق واسع في المقارنات مع *Cryptocercus* وجين تحديد الجنس *Doublesex* |
| **مجموعة بيانات 47 جينومًا من Blattodea** (45 نوعًا من النمل الأبيض + *Cryptocercus* + *Blatta orientalis*) | تغطي 11/13 فصيلة من النمل الأبيض و12/18 تحت فصيلة من Termitidae | Liu et al. (2025) / *Nature Communications*<sup>[24]</sup> | قراءات طويلة ONT + Omni-C/Hi-C (22 بمستوى شبه كروموسومي)؛ النمل الأبيض 0.481–1.706 Gb | النمل الأبيض 13,939–26,016 (وسيط BUSCO 99.4%) | أثبتت ارتباطًا إيجابيًا قويًا بين حجم جينوم النمل الأبيض ونسبة الترانسبوزونات (R<sup>2</sup>=0.909)؛ ويتطابق توسع الجينوم وزيادة عدد الجينات في السلالات المشتقة من Termitidae بشدة مع نشوء أكل التربة |
| النمل الأبيض الصيني تحت الأرض / *Reticulitermes chinensis* | Heterotermitidae؛ آفة إنشائية وحرجية مهمة في الصين | Yue et al. (2026) / *Scientific Data*<sup>[25]</sup> | PacBio + Hi-C **مستوى كروموسومي** (21 كروموسومًا زائفًا، 94% مثبتة)؛ 1.02 Gb (N50 = 47.29 Mb) | 23,733 (BUSCO 97.6%) | جينوم مرجعي عالي الاستمرارية على مستوى الكروموسومات لجنس *Reticulitermes*، بنسبة تسلسلات متكررة تبلغ 48.74% |
| صراصير الخشب الأمريكية والآسيوية / *Cryptocercus punctulatus* & *C. meridianus* | Cryptocercidae؛ المجموعة الشقيقة للنمل الأبيض (صراصير آكلة للخشب ذات رعاية أبوية مزدوجة) | Jones, Mikhailova et al. (2026) / *Genome Biology and Evolution*<sup>[26]</sup> | ONT + Hi-C شبه كروموسومي؛ *C. punctulatus* 1.189 Gb، *C. meridianus* 0.820 Gb | 18,688 / 15,909 (BUSCO >99.5%) | أكدت أن تقليص الجينوم، وتقلص المستقبلات الأيونوتروبية، ومثيلة CpG ثنائية النمط في أجسام الجينات، وتراخي ضغط الانتخاب (ارتفاع dN/dS) **سبقت كلها نشوء الاجتماعية الحقيقية للنمل الأبيض** وبدأت بالفعل في مرحلة صراصير الخشب |

رسّخ جينوما *Zootermopsis nevadensis* و*Macrotermes natalensis* عام 2014 طرفَي طيف التعقيد الاجتماعي لدى النمل الأبيض<sup>[1,2,20]</sup>. غير أن الجينومات الكروموسومية واسعة النطاق بالقراءات الطويلة الصادرة في 2025–2026 (مجموعة 47 جينومًا من Blattodea، ونوعا *Cryptocercus*، والدراسات المقارنة بين صراصير الخشب والنمل الأبيض) عدّلت كثيرًا من الاستنتاجات السابقة: فالعديد من السمات الجينومية التي كانت تُنسب سابقًا إلى الاجتماعية الحقيقية ذاتها (مثل تقلص حجم الجينوم، وتقلص المستقبلات الكيميائية، وفقدان بعض الجينات المناعية) حدثت فعليًا لدى السلف المشترك شبه الاجتماعي آكل الخشب (مرحلة *Cryptocercus*). أما الابتكارات الجينية الجوهرية بعد الانتقال إلى الاجتماعية الحقيقية فقد تركزت أكثر حول تثبيت الزواج الأحادي الصارم، وإعادة برمجة شبكات تنظيم الطبقات، والتضاعفات الجينية المترادفة<sup>[5,22,24,26]</sup>.

## 2. توسع وتقلص العائلات الجينية وتطور الاجتماعية {#sec-2}

### 2.1 تقلص جينات الاستشعار الكيميائي وتخصصها الموجه: مسار متباعد عن غشائيات الأجنحة

يمثل التواصل الكيميائي شريان الحياة للحفاظ على مستعمرات الحشرات الاجتماعية الضخمة، لكن النمل الأبيض وغشائيات الأجنحة (النمل والنحل) سلكا مسارين تطوريين متعاكسين تمامًا في عائلات جينات الاستشعار الكيميائي:

- **نمط المستقبلات الأيونوتروبية (IRs) في الصراصير والنمل الأبيض**: في الصرصور الانفرادي واسع التغذية *Blattella germanica*، اكتشف Robertson وآخرون (2018) أضخم ذخيرة معروفة من جينات الاستشعار الكيميائي بين المفصليات — إذ وصلت مستقبلات التذوق (GRs) إلى 431 جينًا، وتوسعت **المستقبلات الأيونوتروبية (Ionotropic Receptors, IRs) إلى ما لا يقل عن 897 جينًا (604 جينات سليمة)**، بينما بقي عدد مستقبلات الشم (ORs) محدودًا نسبيًا (123 جينًا)<sup>[27]</sup>. وعلى النقيض من ذلك، شهدت *Cryptocercus* والنمل الأبيض عند انتقالها إلى بيئات الخشب المغلقة (فنوع *Zootermopsis nevadensis* يحتفظ بنحو 150 جينًا فقط من IRs) **تقلصًا** ملحوظًا في IRs وGRs، مما يعكس التحول البيئي من التغذية العامة إلى التغذية الخشبية الإلزامية والتعشيش الخفي<sup>[1,3,26,27]</sup>.

- **التخصص الموجه في جينات التواصل الاجتماعي**: رغم انخفاض العدد الإجمالي للمستقبلات مقارنة بـ *B. germanica*، تخضع تحت عائلات محددة من **IRs** و**الليبوكالينات (lipocalins)** و**بروتينات ربط الروائح (OBPs)** وإنزيمات تصنيع الفيرومونات في النمل الأبيض لانتخاب إيجابي قوي وتُظهر تعبيرًا منحازًا للطبقات، مخصصًا للتعرف على الهيدروكربونات الجليدية (CHCs) لأفراد العش الواحد، والفيرومونات الملكية، وفيرومونات المسار<sup>[1,3,5]</sup>. ويشكل ذلك تباينًا تطوريًا جزيئيًا حادًا مع النمل الذي وسّع **مستقبلات الشم (ORs)** بشكل هائل (ولا سيما تحت العائلة ذات 9 إكسونات) لإدراك CHCs<sup>[3,27]</sup>.

### 2.2 تقلص جينات المناعة الفردية والتعويض بالمناعة الاجتماعية

قارن He وآخرون (2021) جينومات وترانسكربتومات 18 نوعًا من الصراصير والنمل الأبيض الانفرادية وشبه الاجتماعية وحقيقية الاجتماعية، فوجدوا أن نقطة التحول المحورية نحو الاجتماعية الحقيقية في النمل الأبيض ترافقت مع **تقلص تنوع عائلات جينات المناعة الفردية**<sup>[21]</sup>. ورغم الاحتفاظ بمسارات الإشارة المناعية الأساسية (IMD وToll وJNK وJAK-STAT) عمومًا، فإن تنوع الببتيدات المضادة للميكروبات المؤثرة انخفض بوضوح — بل إن فقدان الببتيد المضاد للفطريات ***drosomycin*** يرجع إلى السلف المشترك لـ *Cryptocercus* والنمل الأبيض<sup>[21]</sup>. وبالجمع بين التحليل السلوكي وأنماط التعبير، يتضح أن النمل الأبيض استعاض تطوريًا عن الفائض العالي التكلفة للطاقة في المناعة الفطرية الفردية بـ **المناعة الاجتماعية** على مستوى المستعمرة (للتفاصيل حول الآليات السلوكية والفعالة للمناعة الاجتماعية، انظر صفحة المتكافلات والضيوف والأعداء الطبيعيين)<sup>[21]</sup>.

### 2.3 التضاعفات الجينية المترادفة والحيوانات المنوية عديمة السوط وتثبيت الزواج الأحادي الصارم

- **التضاعفات المترادفة محركًا لابتكار وظائف الطبقات**: كشف التحليل الدقيق الذي أجراه Shigenobu وآخرون (2022) على *Reticulitermes speratus* أن عددًا كبيرًا من **الجينات المتماثلة المتضاعفة ترادفيًا (*tandem gene duplicates*)** المتجاورة على الكروموسومات طوّرت أنماط تعبير متمايزة بشدة بين الطبقات والأنسجة، وشملت الليبوكالينات (التواصل الكيميائي)، والسليولازات الذاتية (الهضم والتبادل الغذائي)، والليزوزيمات (التعرف على البيض والمناعة الاجتماعية)، وسينثاز بيروفوسفات الجيرانيل-جيرانيل (الدفاع الكيميائي للغدة الجبهية لدى الجنود)، وجينات جديدة حصرية للنمل الأبيض تُعبَّر خصيصًا في الغدد المبيضية الإضافية للملكة، مما يثبت أن التخصص الفرعي والابتكار الوظيفي عقب التضاعف المترادف يمثلان محركًا رئيسيًا لتخصص الطبقات<sup>[5]</sup>.

- **الفقدان التدريجي لجينات سوط الحيوانات المنوية والزواج الأحادي الصارم**: أثبتت الدراسة الجينومية المقارنة الواسعة التي نشرها Cui وآخرون (2026) في *Science* عبر الصراصير الانفرادية وصراصير الخشب وسلالات متعددة من النمل الأبيض أن القضاء على تنافس الحيوانات المنوية بفعل الزواج الأحادي الصارم أدى إلى **فقدان تدريجي مرحلي** للجينات المشفرة لبروتينات تجميع سوط الحيوان المنوي وحركة المحور السوطي: فبينما يحتفظ النوع القاعدي *Mastotermes darwiniensis* بجزء من هذه الجينات وينتج حيوانات منوية متعددة الأسواط ضعيفة الحركة تحوي نحو مئة سوط، تطورت جميع سلالات النمل الأبيض الأخرى بالكامل نحو **حيوانات منوية عديمة السوط وغير متحركة**، مما ثبّت الزواج الأحادي الصارم بشكل لا رجعة فيه على المستويين الوراثي والفسيولوجي<sup>[22]</sup>.

### 2.4 طول العمر وإصلاح الحمض النووي وجينات الدفاع ضد الترانسبوزونات

فيما يتعلق بالآليات الجينومية المضادة للشيخوخة لدى الملوك والملكات المعمرين، فإلى جانب التعبير المرتفع لأنظمة مضادات الأكسدة مثل سوبر أكسيد ديسموتاز والكاتالاز والبيروكسيريدوكسين، تُظهر الدراسات على النمل الأبيض الأعلى مثل *Macrotermes bellicosus* أن الأفراد المتكاثرة تحافظ باستمرار على تعبير جسدي مرتفع لـ **جينات مسار piRNA (مثل** ***piwi*** **و*****ago3*****)** وجينات إصلاح DNA، مما يكبح بقوة الضرر الجينومي الناجم عن تنشيط الترانسبوزونات (TEs) طوال عمر يمتد من عشر سنوات إلى أكثر من عشرين سنة؛ في المقابل، تعاني العاملات الكبرى قصيرة العمر التي تبحث عن الغذاء خارج العش من زوال كبح الترانسبوزونات وارتفاع حاد في تعبيرها مع التقدم في السن<sup>[28,29]</sup>.

## 3. الأنماط الكروموسومية وسلاسل انتقال الكروموسومات الجنسية {#sec-3}

### 3.1 تنوع الأنماط الكروموسومية وتبدل الكروموسومات الجنسية XX/XY

وفقًا لقاعدة بيانات الأنماط الكروموسومية لرتبة الصراصير (*Blattodea Karyotype Database*، Jankásek وآخرون 2021) التي تغطي 229 نوعًا و355 جماعة من Blattodea (منها **91 نوعًا و146 جماعة** من النمل الأبيض)، يتباين العدد الكروموسومي الثنائي لدى النمل الأبيض تباينًا هائلاً من **2n = 22** حتى **2n = 96–98** في الجنس القاعدي *Mastotermes*<sup>[10]</sup>. ويظهر عمومًا نمط واضح يتمثل في **«تباين عالٍ لدى الأدنى ومحافظة شديدة لدى الأعلى»**: فالنمل الأبيض الأدنى مثل Kalotermitidae شهد اندماجات وانشطارات روبرتسونية متكررة وانتقالات متعددة، فجاءت أنماطه الكروموسومية شديدة التغير داخل الجنس بل وداخل النوع الواحد؛ بينما تتسم الأنماط الكروموسومية في Heterotermitidae/Rhinotermitidae وTermitidae بمحافظة شديدة، إذ تستقر الغالبية العظمى من الأنواع حول **2n = 42** (تغلب عليها أنظمة XX/XY بسيطة أو معقدات انتقال صغيرة مرتبطة بالجنس)<sup>[9,10]</sup>.

وعلى صعيد آلية تحديد الجنس، تحتفظ معظم الصراصير الانفرادية وجنس *Cryptocercus* بنظام **XX/X0** السلفي، في حين تطور النمل الأبيض عمومًا إلى نظام **XX/XY** وأنظمة الكروموسومات الجنسية المتعددة المشتقة منه<sup>[10,11]</sup>. وقد أظهرت أبحاث Fraser وآخرين (2024) الجينومية والترانسكربتومية المقارنة أن الكروموسوم X في *Macrotermes natalensis* ضخم وعالي التمايز ويتمتع بتعويض جرعي نموذجي، إلا أنه **غير متماثل تطوريًا** مع الكروموسوم X في *Blattella germanica*، مما يثبت حدوث **تبدل في الكروموسومات الجنسية (*sex chromosome turnover*)** خلال تاريخ تطور النمل الأبيض؛ وفي المقابل، تُظهر بعض أنواع النمل الأبيض الأخرى تمايزًا أقل في كروموسوماتها الجنسية، ما قد يشير إلى كروموسومات جنسية حديثة النشأة تطوريًا<sup>[11]</sup>.

### 3.2 حلقات/سلاسل انتقال الكروموسومات الجنسية المتعددة في الانقسام المنصف الذكري والجدل النظري

تُعد أبرز ظاهرة في علم الوراثة الخلوية للنمل الأبيض هي الانتشار الواسع لـ **معقدات الانتقال المتبادل الدائمة المرتبطة بالجنس** في الانقسام المنصف الذكري **(*sex-linked translocation rings/chains*، وتُعرف أيضًا بـ *permanent segmental interchange complexes*)**. وقد اكتشف Syren وLuykx هذه البنية لأول مرة عام 1977 في *Incisitermes schwarzi*<sup>[6]</sup>، ثم تأكد وجودها مرارًا في *Incisitermes* و*Kalotermes* و*Neotermes* و*Reticulitermes* وفي مجموعات كثيرة من النمل الأبيض الأسترالي والأوروبي والاستوائي الجديد، بوصفها نتاجًا لعدة نشوءات تطورية مستقلة<sup>[7,9,10]</sup>.

وتتلخص آليتها الخلوية الوراثية وعواقبها الوراثية فيما يلي:

- **التوسع المتسلسل للكروموسومات الجنسية المتعددة**: عندما يحدث انتقال متبادل (*reciprocal translocation*) بين كروموسوم جسمي والكروموسوم X أو Y، يُدمج الكروموسوم الجسمي الذي كان ينفصل بحرية داخل المنظومة المرتبطة بالجنس، فتتشكل أنظمة متعددة مثل X<sub>1</sub>X<sub>2</sub>Y أو X<sub>1</sub>X<sub>2</sub>Y<sub>1</sub>Y<sub>2</sub><sup>[10]</sup>. ومع تراكم عدة جولات من الانتقال، في الطور الاستوائي الأول من الانقسام المنصف الذكري لأنواع متطرفة مثل *Incisitermes schwarzi*، لم تعد الكروموسومات المشاركة تقترن مثنى مثنى في ثنائيات، بل تتصل طرفًا بطرف لتشكل متعددات تكافؤ هائلة حلقية أو سلسلية تضم **12 أو 14 أو حتى أكثر من 16 كروموسومًا** — أي أن ما يقرب من نصف كروموسومات الجينوم يصبح مرتبطًا مباشرة بمنطقة تحديد الجنس<sup>[6,8]</sup>.

- **الانفصال المتناوب و«التغاير الزيجوتي الدائم للانتقال»**: أثناء الانقسام المنصف الذكري، يخضع طوق أو سلسلة الانتقال لعملية **انفصال متناوب (*alternate segregation*)** شديدة الانتظام تسحب مجموعة كروموسومات X كاملة نحو قطب ومجموعة Y كاملة نحو القطب المقابل، منتجة نوعين فقط من الأمشاج المتوازنة (مجموعة X فقط أو مجموعة Y فقط). وقد أثبت Luykx (1981) هذا النمط الوراثي المرتبط بالتغاير الزيجوتي للانتقال مباشرة عبر مواقع إنزيمات الإستيراز المرتبطة بالجنس<sup>[8]</sup>، وهي آلية تشبه وظيفيًا إلى حد كبير التغاير الزيجوتي الدائم للانتقال في نباتات جنس *Oenothera*.

- **الجدل النظري: محرك لنشوء الاجتماعية الحقيقية أم ناتج ثانوي لزواج الأقارب؟** أثار اكتشاف سلاسل الانتقال جدلاً نظريًا تطوريًا امتد لعقود. فقد طرح Luykx وSyren (1979) وLacy (1980) **«فرضية عدم تماثل القرابة المرتبط بالجنس»** الشهيرة: نظرًا لارتباط عدد كبير من الكروموسومات الجسمية بالكروموسومات الجنسية، ينقل الذكر كامل المجموعة المرتبطة بـ Y إلى جميع أبنائه وكامل المجموعة المرتبطة بـ X إلى جميع بناته، مما يولّد في النمل الأبيض الثنائي الصيغة الصبغية عدم تماثل وراثيًا تكون فيه القرابة بين الأشقاء من نفس الجنس أعلى منها بين الأشقاء من جنسين مختلفين (على نحو يشبه الفردانية-الثنائية في غشائيات الأجنحة)، وربما عزز ذلك نشوء الاجتماعية الحقيقية<sup>[7,30]</sup>. غير أن الدراسات التطورية والنماذج النظرية اللاحقة (مثل Crozier & Luykx 1985 وRoisin 2001) دحضت هذه الفرضية بقوة: أولاً، تتوزع سلاسل الانتقال الضخمة بصورة متفرقة على الشجرة التطورية بوصفها سمات مشتقة نشأت مرارًا بشكل مستقل وليست الحالة السلفية للنمل الأبيض القاعدي؛ ثانيًا، حتى مع ارتفاع القرابة بين أشقاء الجنس الواحد، فإن ذلك يخفض بالتوازي القرابة تجاه الأشقاء من الجنس الآخر، مما يصعب معه تفسير الإيثار العام في مستعمرات يعمل فيها كلا الجنسين كعاملات وجنود<sup>[31]</sup>. ويميل الإجماع العلمي الراهن إلى أن سلاسل الانتقال المرتبطة بالجنس لم تكن المحرك الأولي للنشوء الاجتماعي، بل هي على الأرجح **تكيف ثانوي لتكرار التزاوج الداخلي بين الأشقاء** (عبر الأفراد المتكاثرة التكميلية) — إذ تخفف بفاعلية من تدهور التزاوج الداخلي عبر تثبيت حالة التغاير الزيجوتي الدائم لقطاعات جينومية واسعة في النسل الذكري عبر الأجيال<sup>[6,8,31]</sup>.

(ملاحظة: بالإضافة إلى الانتقالات الكروموسومية، طوّر النمل الأبيض أيضًا بشكل مستقل ومتكرر نظام التكاثر العذري الشرطي لتعاقب الملكات AQS؛ انظر صفحة البنية الاجتماعية والطبقات ودورة الحياة<sup>[12]</sup>.)

## 4. علم التخلق والتنظيم غير المشفر والتحقق الوظيفي عبر RNAi {#sec-4}

### 4.1 مثيلة الحمض النووي في مواقع CpG بمستويات نادرة بين الحشرات والتضفير البديل

تتفاوت درجة الاحتفاظ بأنظمة مثيلة DNA تفاوتًا كبيرًا ضمن طائفة الحشرات. فقد فقدت ذبابة الفاكهة (*Drosophila melanogaster*) إنزيمي الميثيل ترانسفيراز الكلاسيكيين *Dnmt1* و*Dnmt3* وتكاد تخلو من مثيلة CpG الكلاسيكية داخل أجسام الجينات؛ أما النمل الأبيض فيحتفظ تمامًا بمنظومة *Dnmt1*/*Dnmt3* ويمتلك واحدًا من أعلى المستويات المعروفة بين الحشرات لـ **مثيلة CpG داخل الجينات (*intragenic*)**<sup>[13,14]</sup>:

- **انتشار واسع ومحافظة وظيفية**: رصد Glastad وآخرون (2013) إشارات قوية لمثيلة CpG في الجينات المعبَّر عنها في *Reticulitermes flavipes* و*Coptotermes formosanus*، تستهدف تفضيليًا الجينات المنزلية (*housekeeping*) عالية التعبير والمحفوظة تطوريًا<sup>[13]</sup>. كما أكد التحليل الجينومي لجنس *Cryptocercus* عام 2026 أن هذا النمط ثنائي القمة لمثيلة CpG داخل أجسام الجينات كان قد ترسخ بالفعل في المجموعة الشقيقة للنمل الأبيض<sup>[26]</sup>.

- **اقتران المثيلة التفاضلية الخاصة بالطبقة/الجنس بالتضفير البديل**: عبر تسلسل البيسلفيت للجينوم الكامل لنوع *Zootermopsis nevadensis*، أثبت Terrapon وآخرون (2014) وGlastad وآخرون (2016) مستويات بالغة الارتفاع من مثيلة أجسام الجينات مع مناطق ذات مثيلة تفاضلية (DMRs) واضحة بين الطبقات والأجناس<sup>[1,14]</sup>. والأهم من ذلك أن الجينات ذات المثيلة التفاضلية بين الطبقات أكثر عرضة بدرجة دالة إحصائيًا لحدوث **التضفير البديل (*alternative splicing*)**، وتغتني بوظائف تنظيم النمو ومواقع ارتباط عوامل النسخ وسمات تنظيم microRNA، مما يشير إلى أن مثيلة DNA تعمل أساسًا بالتآزر مع التضفير البديل للإكسونات لنحت النظائر النسخية الخاصة بكل طبقة بدقة<sup>[1,14]</sup>.

### 4.2 محور التنظيم الهرموني–الغذائي والتحقق الوظيفي من الجينات عبر RNAi

مع نضج تقنيات الحقن المجهري والتغذية بالرنا ثنائي السلسلة (dsRNA) في النمل الأبيض، استخدم الباحثون **تداخل الرنا (RNAi)** لإسكات الجينات المرشحة الرئيسية مباشرةً، مما أثبت سببيًا الدور المحوري لهرمون الشباب (JH) ومسار التحول المحفوظ MEKRE93<sup>[16,17]</sup>، وهرمون الانسلاخ (20E)، واستشعار التغذية، ومسارات تحديد الجنس في تمايز الطبقات:

| الجين / المسار المستهدف | النوع المدروس | الدور الفسيولوجي / التنظيمي | النمط الظاهري لإسكات RNAi والاستنتاج التجريبي | المرجع |
| --- | --- | --- | --- | --- |
| بروتينات التخزين السداسية (*Hex-1*, *Hex-2*) | *Reticulitermes flavipes* | بروتينات تخزين محفَّزة بـ JH تعمل ككابح سلبي لتمايز الجنود | أدى إسكات *Hex-1*/*Hex-2* إلى قفزة كبيرة في معدل تحول العاملات إلى جنود، مما أكد آلية «الحفاظ على الوضع القائم» لصون النسبة العالية من القوة العاملة | Zhou et al. (2006) *PNAS*<sup>[15]</sup> |
| جين مستقبل هرمون الشباب (*Methoprene-tolerant, Met*) | *Zootermopsis nevadensis* | المستقبل النووي لهرمون الشباب (نقطة انطلاق مسار MEKRE93) | ثبّط إسكات *Met* بقوة التشكل المورفولوجي الخاص بالجنود (تعطل استطالة الفكوك العلوية وتضخم كبسولة الرأس)، مما أثبت أن JH يقود تمايز شكل الجندي مباشرة عبر *Met* | Masuoka et al. (2015) *Insect Biochem. Mol. Biol.*<sup>[32]</sup> |
| مسار إشارة هرمون الانسلاخ | *Zootermopsis nevadensis* | التنظيم اللاحق لـ 20-هيدروكسي إكديسون (20E) | منع تعطيل إشارة الإكديسون تصلب كبسولة رأس الجندي وتصبغها المميز، مما أظهر تآزر JH و20E لإتمام التشكل الشكلي ونضج الجليد لدى الجندي | Masuoka & Maekawa (2016) *FEBS Lett.*<sup>[33]</sup> |
| جينات مسار إشارة TGF-β | *Zootermopsis nevadensis* | جسر الإشارة بين التغذية والنمو والتطور | تعبير مرتفع في الرأس قبل انسلاخ ما قبل الجندي؛ وتسبب إسكات RNAi في نفوق مرتفع أو منع انسلاخ ما قبل الجندي المحفَّز بـ JH، مؤكداً وساطته في تحويل الإشارات الهرمونية إلى انسلاخ طبقي | Masuoka et al. (2018) *PLOS Genetics*<sup>[34]</sup> |
| جين أكسيداز اليورات (*RsUAOX*) | *Reticulitermes speratus* | إنزيم تحفيزي خاص بالملوك والملكات لإعادة تدوير نيتروجين حمض اليوريك | أضعف إسكات *RsUAOX* بوضوح وضع البيض والقدرة التكاثرية للملكات الناضجات، مثبتًا أن الاحتكار الأيضي الملكي لإعادة تدوير النيتروجين يدعم خصوبتهن العالية | Konishi et al. (2023) *Proc. R. Soc. B*<sup>[35]</sup> |
| جين تحديد الجنس *Doublesex* (*RsDsx*) | *Reticulitermes speratus* | عامل نسخ للتمايز الجنسي ذو تعبير خاص بالذكور | حدد الجمع بين إسكات dsRNA والتنبؤ بمواقع الارتباط جينات مستهدفة ينظمها *RsDsx* مرتبطة بتكوين الحيوانات المنوية الذكرية وطول العمر (بما في ذلك جينات مرشحة مثل *piwi*) | Fujiwara, Miyazaki & Maekawa (2024) *PLOS ONE*<sup>[36]</sup> |

علاوة على ذلك، وفي تطور **الفيتلوجينين (Vitellogenin, Vg)**، وجد Yaguchi وآخرون (2023) أن جينات *Vg* الأربعة في *Reticulitermes speratus* تفرعت إلى فرعين هما *RsVg1–3* و*RsVg4*: يُعبَّر عن *RsVg1–3* بمستوى عالٍ في الملكات عالية الخصوبة، بينما يُعبَّر عن *RsVg4* تحديدًا بمستوى عالٍ في الرأس والجسم الدهني البطني للعاملات العقيمات والحوريات والأفراد المجنحة، مما يوضح «ابتكارًا وظيفيًا جديدًا» بعد التضاعف الجيني باتجاه وظائف الطبقات غير المتكاثرة<sup>[19]</sup>. ولخّص Korb وآخرون (2021) الوحدات التنظيمية اللاحقة التي تفصل طول العمر عن الخصوبة عبر الحشرات الاجتماعية تحت مفهوم **شبكة TI-J-LiFe (TOR/IIS–JH–Lifespan and Fecundity)**<sup>[18]</sup>.

## 5. تطور حجم الجينوم وديناميكية الترانسبوزونات والنقل الجيني الأفقي {#sec-5}

### 5.1 تقليص الجينوم ودورات توسع الترانسبوزونات (TEs) وإزالتها

يكشف وضع الصراصير الانفرادية (*Blattella germanica* ~2.0 Gb، *Blatta orientalis* ~2.88 Gb) جنبًا إلى جنب مع النمل الأبيض المعاصر (**0.48–1.71 Gb**، بمتوسط ~0.87 Gb) والمجموعة الشقيقة *Cryptocercus* (0.82–1.19 Gb) بوضوح عن قاعدتين متمايزتين في تطور حجم الجينوم<sup>[1,2,3,24,26]</sup>:

1. **تقليص شامل عند الانتقال إلى أكل الخشب والاجتماعية**: تكون جينومات النمل الأبيض و*Cryptocercus* أصغر عمومًا بأكثر من النصف مقارنة بالصراصير الانفرادية القارتة، مما يعكس تقلص العائلات الجينية وتبسيط الجينوم المرافق للتخصص الغذائي والتعشيش الخفي<sup>[22,26]</sup>.

2. **تقلبات ثنائية الاتجاه داخل النمل الأبيض تقودها الترانسبوزونات**: لا يزال حجم الجينوم داخل النمل الأبيض يتفاوت بأكثر من ثلاثة أضعاف (من ~0.48–0.56 Gb في أنواع مثل *Zootermopsis nevadensis* إلى أكثر من 1.7 Gb في بعض أنواع النمل الأبيض الأعلى آكل التربة)<sup>[24]</sup>. وقد أكد تحليل الانحدار الذي أجراه Liu وآخرون (2025) على 47 جينومًا من Blattodea أن **نسبة الترانسبوزونات (TEs) تفسر 90.9% من تباين حجم الجينوم في النمل الأبيض (R**<sup>2</sup> **= 0.909, p < 10**<sup>-6</sup>**)**، وأن السلالات المشتقة من Termitidae (باستثناء تحت الفصائل القاعدية مثل Macrotermitinae) شهدت توسعًا ملحوظًا في الجينوم وعدد الجينات بالتزامن مع نشوء أكل التربة<sup>[24]</sup>. وفي الوقت نفسه، أظهرت دراسات القراءات الطويلة عالية الجودة التي أجراها Post وآخرون (2023) وQiu وآخرون (2023) أن وفرة الترانسبوزونات ترتبط عكسيًا بمستويات مثيلة DNA وتتقلب تبعًا للسلالة، مما يوحي بوجود «سباق تسلح» تطوري متواصل بين توسع الترانسبوزونات والكبح فوق الجيني<sup>[29,37]</sup>.

### 5.2 الأدلة والتمييز الدقيق بشأن النقل الجيني الأفقي (HGT)

في ضوء اعتماد النمل الأبيض الشديد على الهضم الميكروبي، اهتم الباحثون طويلاً بدور **النقل الجيني الأفقي (Horizontal Gene Transfer, HGT)** في تطور جينوم النمل الأبيض. وتفرض الأدلة الجزيئية الراهنة التمييز الصارم بين مستويين منفصلين تمامًا: **جينوم العائل (النمل الأبيض)** و**جينومات الأوليات والبكتيريا المتكافلة في الأمعاء**:

- **سليولازات GHF9 الذاتية في العائل ليست ناتجة عن HGT بكتيري**: عندما اكتُشف إنزيم إندو-β-1,4-غلوكاناز من عائلة GHF9 المشفر ذاتيًا في النمل الأبيض عام 1998، ثار افتراض بأنه مُكتسب عبر نقل جيني أفقي من بكتيريا الأمعاء. إلا أن التحليل التطوري عبر ثنائيات التناظر (Bilateria) الذي أجراه Lo وWatanabe وSugimura (2003) دحض ذلك بوضوح: إذ تتجمع سليولازات GHF9 في النمل الأبيض والصراصير والقشريات وحتى الرخويات في فرع أحادي الأصل وتحتفظ ببنية إنترونات وإكسونات حقيقية النوى نموذجية، مما يثبت أنها **جين ذاتي قديم وُجد بالفعل في السلف المشترك لثنائيات التناظر** وليست ناتج HGT التقطه النمل الأبيض من بكتيريا الأمعاء<sup>[38]</sup>.

- **نقل جيني أفقي عالي التواتر داخل منظومة التكافل المعوي**: على النقيض الحاد من محافظة جينوم العائل، يحدث النقل الجيني الأفقي بالفعل بوتيرة عالية داخل الميكروبيوتا المتكافلة في المعي الخلفي للنمل الأبيض. فعلى سبيل المثال، تقدم بعض عائلات هيدرولازات الغليكوسيد (مثل سلالات GHF5 وGHF7) ضمن جينات السليولاز لدى السوطيات اللاهوائية (مثل Parabasalia) في المعي الخلفي للنمل الأبيض الأدنى أدلة على النقل من بدائيات النوى إلى السوطيات حقيقية النوى أو بين سلالات بكتيرية معوية مختلفة؛ كما أثبت Tokuda وآخرون (2018) في المعي الخلفي للنمل الأبيض الأعلى آكل الخشب (*Nasutitermes takasagoensis*) أن جزءًا من جينات زيلاناز GH11 لدى اللولبيات (*Treponema*) المسؤولة عن تفكيك الزيلان نشأ عبر HGT من شعبتَي Fibrobacteres وFirmicutes<sup>[39]</sup>. ولذلك فإن المسرح الرئيسي للنقل الجيني الأفقي في الجهاز الهضمي للنمل الأبيض هو **المجتمع الميكروبي في المعي الخلفي (السوطيات والبكتيريا)** وليس الجينوم النووي للعائل نفسه.

## المراجع {#sec-6}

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
