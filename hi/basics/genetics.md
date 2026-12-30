---
layout: default
title: दीमक के जीनोम, गुणसूत्र और एपिजेनेटिक्स
description: "दीमक जीनोम अनुक्रमण के मील के पत्थर और तुलनात्मक जीनोमिक्स का व्यापक अवलोकन, रसायनसंवेदी व प्रतिरक्षा जीन परिवारों का विकास, गुणसूत्र कैरियोटाइप और नर अर्धसूत्रीविभाजन में लिंग-संलग्न स्थानांतरण श्रृंखलाएँ, डीएनए मिथाइलेशन, जाति नियमन में RNAi के प्रायोगिक प्रमाण तथा ट्रांसपोज़ॉन व क्षैतिज जीन स्थानांतरण का विश्लेषण।"
lang: hi
author: 班奈特格林 (Bennet Green)
date: 2026-12-30
version: 2026.12.30
keywords: [दीमक, जीनोम, गुणसूत्र, स्थानांतरण श्रृंखला, एपिजेनेटिक्स, डीएनए मिथाइलेशन, RNAi, ट्रांसपोज़ॉन]
permalink: /hi/basics/genetics/
---

# दीमक आधारभूत ज्ञान: जीनोम, गुणसूत्र और एपिजेनेटिक्स

<p class="muted">← <a href="{{ site.base_url }}/hi/basics/">आधारभूत ज्ञान सूचकांक</a> पर लौटें।</p>

<ul class="basics-toc">
  <li><a href="#sec-1">1. जीनोम अनुक्रमण के मील के पत्थर और तुलनात्मक जीनोमिक्स का परिदृश्य</a></li>
  <li><a href="#sec-2">2. जीन परिवारों का विस्तार, संकुचन और सामाजिकता का विकास</a></li>
  <li><a href="#sec-3">3. गुणसूत्र कैरियोटाइप और लिंग-गुणसूत्र स्थानांतरण श्रृंखलाएँ</a></li>
  <li><a href="#sec-4">4. एपिजेनेटिक्स, नॉन-कोडिंग नियमन और RNAi कार्यात्मक सत्यापन</a></li>
  <li><a href="#sec-5">5. जीनोम आकार का विकास, ट्रांसपोज़ॉन गतिकी और क्षैतिज जीन स्थानांतरण का विश्लेषण</a></li>
  <li><a href="#sec-6">संदर्भ</a></li>
</ul>

## 1. जीनोम अनुक्रमण के मील के पत्थर और तुलनात्मक जीनोमिक्स का परिदृश्य {#sec-1}

वर्ष 2014 में प्रथम दीमक संदर्भ जीनोम के प्रकाशन के बाद से, दीमक जीनोमिक्स प्रारंभिक शॉर्ट-रीड ड्राफ़्ट से क्रमिक रूप से लॉन्ग-रीड गुणसूत्र-स्तरीय असेंबली और विभिन्न कुलों के बीच व्यापक तुलनाओं तक विकसित हो चुका है। ये मील के पत्थर वाले जीनोम एक-टुकड़ा घोंसला बनाने वाले (*one-piece nesters*) निम्न दीमकों, संक्रमणकालीन कुल Heterotermitidae, तथा कवक-पालक व मृदा-भक्षी उच्च दीमकों को समेटते हैं; अपनी सहोदर वंश *Cryptocercus* और एकाकी तिलचट्टों—जर्मन तिलचट्टा (*Blattella germanica*, लगभग 2.0 Gb) तथा पूर्वी तिलचट्टा (*Blatta orientalis*, लगभग 2.88 Gb)—के साथ मिलकर ये एक पूर्ण विकासात्मक तुलनात्मक श्रृंखला बनाते हैं<sup>[1,2,3,4,5,23,24,25,26]</sup>।

| प्रजाति / डेटासेट (सामान्य / वैज्ञानिक नाम) | कुल और विकासात्मक / सामाजिक स्थिति | प्रकाशन और शोध-पत्रिका | असेंबली स्तर और जीनोम आकार | अनुमानित प्रोटीन-कोडिंग जीन संख्या | मुख्य जीनोमिक निष्कर्ष |
| --- | --- | --- | --- | --- | --- |
| नेवादा नम-काष्ठ दीमक / *Zootermopsis nevadensis* | Archotermopsidae; निम्न दीमक, एक-टुकड़ा घोंसला, उच्च प्लास्टिसिटी वाले छद्म-श्रमिक | Terrapon et al. (2014) / *Nature Communications*<sup>[1]</sup> | शॉर्ट-रीड ड्राफ़्ट; अनुमानित ~562 Mb (असेंबल्ड ~491 Mb) | ~15,100 | **प्रथम दीमक संदर्भ जीनोम**; नर प्रजनन-संबंधी जीनों का विस्तार और राजा में उच्च अभिव्यक्ति; रसायनग्राही परिवारों का विभेदन; उच्च स्तरीय DNA मिथाइलेशन और जाति-पक्षपाती वैकल्पिक स्प्लाइसिंग |
| नटाल कवक-पालक दीमक / *Macrotermes natalensis* | Termitidae (Macrotermitinae); उच्च दीमक, कवक-पालक, अंततः बांझ वास्तविक श्रमिक | Poulsen et al. (2014) / *PNAS*<sup>[2]</sup> | शॉर्ट-रीड ड्राफ़्ट; अनुमानित ~1.3 Gb (असेंबल्ड ~1.17–1.31 Gb) | ~16,310 | **प्रथम उच्च दीमक जीनोम**; सहजीवी कवक *Termitomyces* और विभिन्न जातियों के आंत्र मेटाजीनोम के साथ संयुक्त विश्लेषण, जिसमें तीनों मिलकर 111/128 ज्ञात ग्लाइकोसाइड हाइड्रोलेज़ परिवारों को समाहित करते हैं |
| शुष्क-काष्ठ दीमक / *Cryptotermes secundus* | Kalotermitidae; शुष्क-काष्ठ एक-टुकड़ा घोंसला, सरल उपनिवेश | Harrison et al. (2018) / *Nature Ecology & Evolution*<sup>[3]</sup> | शॉर्ट-रीड (2023 में PacBio HiFi उन्नयन); ~1.0–1.3 Gb | ~13,170–18,036 | ~2.0 Gb *Blattella germanica* और 16 अन्य कीटों से तुलना में स्पष्ट हुआ कि दीमक सुसामाजिकता की उत्पत्ति के साथ फेरोमोन संश्लेषण/संवेदन जीनों का तीव्र अनुकूली विकास, जीन-नियमन पुनर्संरचना और ट्रांसपोज़ॉन गतिकी जुड़ी रही |
| फ़ॉर्मोसन भूमिगत दीमक / *Coptotermes formosanus* | Heterotermitidae; भूमिगत पृथक-घोंसला प्रकार, वैश्विक प्रमुख संरचनात्मक कीट | Itakura et al. (2020) / *Journal of Asia-Pacific Entomology*<sup>[4]</sup> | ड्राफ़्ट (CopFor1.0); ~876 Mb | ~12,983 | *C. formosanus* का पहला जीनोम ड्राफ़्ट, जिसमें पाइरूवेट डिहाइड्रोजनेज़ कॉम्प्लेक्स (PDC) और ऊर्जा चयापचय जीनों की विशेषताओं का विश्लेषण किया गया |
| जापानी भूमिगत दीमक / *Reticulitermes speratus* | Heterotermitidae; निम्न से उच्च दीमक संक्रमणकालीन समूह, AQS युक्त | Shigenobu et al. (2022) / *PNAS*<sup>[5]</sup> | उच्च-गुणवत्ता ड्राफ़्ट; असेंबल्ड ~881 Mb (फ़्लो साइटोमेट्री ~1.0 Gb) | ~15,591 | जीनोम, बहु-जाति ट्रांसक्रिप्टोम और मिथाइलोम के संयुक्त विश्लेषण से सिद्ध हुआ कि **टैंडेम जीन द्विगुणन** (लिपोकैलिन, सेल्युलेज़, लाइसोज़ाइम, GGPP सिंथेज़ और दीमक-विशिष्ट जीन) जाति विशेषीकरण को प्रेरित करते हैं |
| यूरोपीय भूमिगत दीमक / *Reticulitermes lucifugus* | Heterotermitidae; भूमिगत पृथक-घोंसला प्रकार, AQS युक्त | Martelossi et al. (2023) / *Insect Molecular Biology*<sup>[23]</sup> | Illumina शॉर्ट-रीड ड्राफ़्ट; 811 Mb (N50 = 0.04 Mb) | — | यूरोपीय *Reticulitermes* जीनोमिक संसाधन, जिसका *Cryptocercus* तथा लिंग-निर्धारण जीन *Doublesex* की अंतर-प्रजाति तुलनाओं में व्यापक उपयोग होता है |
| **47 Blattodea जीनोम डेटासेट** (45 दीमक प्रजातियाँ + *Cryptocercus* + *Blatta orientalis*) | 11/13 दीमक कुलों और 12/18 Termitidae उपकुलों का आवरण | Liu et al. (2025) / *Nature Communications*<sup>[24]</sup> | ONT लॉन्ग-रीड + Omni-C/Hi-C (22 लगभग गुणसूत्र-स्तरीय); दीमक 0.481–1.706 Gb | दीमक 13,939–26,016 (माध्यिका BUSCO 99.4%) | सिद्ध किया कि दीमक जीनोम आकार और ट्रांसपोज़ॉन अनुपात में प्रबल धनात्मक सहसंबंध है (R<sup>2</sup>=0.909); व्युत्पन्न Termitidae वंशों में जीनोम विस्तार और जीन संख्या वृद्धि मृदा-भक्षण की उत्पत्ति से घनिष्ठ रूप से मेल खाती है |
| चीनी भूमिगत दीमक / *Reticulitermes chinensis* | Heterotermitidae; चीन का प्रमुख भवन एवं वन कीट | Yue et al. (2026) / *Scientific Data*<sup>[25]</sup> | PacBio + Hi-C **गुणसूत्र-स्तरीय** (21 छद्म-गुणसूत्र, 94% एंकर्ड); 1.02 Gb (N50 = 47.29 Mb) | 23,733 (BUSCO 97.6%) | *Reticulitermes* वंश का उच्च-निरंतरता वाला गुणसूत्र-स्तरीय संदर्भ जीनोम, जिसमें पुनरावृत्त अनुक्रमों का अनुपात 48.74% है |
| उत्तरी अमेरिकी और एशियाई काष्ठ-तिलचट्टे / *Cryptocercus punctulatus* & *C. meridianus* | Cryptocercidae; दीमक की सहोदर श्रेणी (द्वि-अभिभावकीय देखभाल वाले काष्ठ-भक्षी तिलचट्टे) | Jones, Mikhailova et al. (2026) / *Genome Biology and Evolution*<sup>[26]</sup> | ONT + Hi-C लगभग गुणसूत्र-स्तरीय; *C. punctulatus* 1.189 Gb, *C. meridianus* 0.820 Gb | 18,688 / 15,909 (BUSCO >99.5%) | प्रमाणित किया कि जीनोम संक्षिप्तीकरण, आयनोट्रॉपिक ग्राही संकुचन, द्वि-शिखर जीन-बॉडी CpG मिथाइलेशन और चयन दबाव में शिथिलता (उच्च dN/dS) सभी **दीमक सुसामाजिकता की उत्पत्ति से पहले** काष्ठ-तिलचट्टा चरण में ही प्रारंभ हो चुके थे |

वर्ष 2014 के *Zootermopsis nevadensis* और *Macrotermes natalensis* जीनोम ने दीमक की सामाजिक जटिलता के दोनों छोरों को निर्धारित किया<sup>[1,2,20]</sup>। वहीं 2025–2026 में प्रकाशित विशाल लॉन्ग-रीड गुणसूत्र-स्तरीय जीनोम अध्ययनों (47 Blattodea जीनोम, दो *Cryptocercus* प्रजातियाँ और काष्ठ-तिलचट्टों व दीमकों की क्रॉस-टैक्सोन तुलनाएँ) ने अनेक पुराने निष्कर्षों को संशोधित किया है: कई जीनोमिक लक्षण जिन्हें पहले सीधे सुसामाजिकता से जोड़ा जाता था (जैसे जीनोम संकुचन, रसायनग्राही कमी और कुछ प्रतिरक्षा जीनों का ह्रास), वे वास्तव में काष्ठ-भक्षी उप-सामाजिक सामान्य पूर्वज (*Cryptocercus* चरण) में ही घटित हो चुके थे। सुसामाजिकता में प्रवेश के बाद मुख्य आनुवंशिक नवाचार कठोर एकपत्नीत्व के स्थायीकरण, जाति-नियमन नेटवर्क की पुनर्रचना और टैंडेम जीन द्विगुणन पर अधिक केंद्रित रहे<sup>[5,22,24,26]</sup>।

## 2. जीन परिवारों का विस्तार, संकुचन और सामाजिकता का विकास {#sec-2}

### 2.1 रसायनसंवेदी जीनों का संकुचन और लक्षित विशेषीकरण: हाइमेनोप्टेरा से विपरीत मार्ग

सामाजिक कीटों के विशाल उपनिवेशों को बनाए रखने के लिए रासायनिक संचार जीवनरेखा है, परंतु दीमक और हाइमेनोप्टेरा (चींटियाँ, मधुमक्खियाँ) ने अपने रसायनसंवेदी जीन परिवारों के विकास में बिल्कुल विपरीत मार्ग अपनाए:

- **तिलचट्टा–दीमक में आयनोट्रॉपिक ग्राही (IRs) प्रतिरूप**: सर्वभक्षी एकाकी तिलचट्टे *Blattella germanica* में Robertson आदि (2018) ने आर्थ्रोपोड्स का अब तक का सबसे विशाल रसायनसंवेदी जीन संग्रह खोजा—स्वाद ग्राही (GRs) 431 जीन तक पहुँचे और **आयनोट्रॉपिक ग्राही (Ionotropic Receptors, IRs) कम से कम 897 जीन (604 पूर्ण जीन)** तक विस्तृत हुए, जबकि घ्राण ग्राही (ORs) अपेक्षाकृत कम (123 जीन) रहे<sup>[27]</sup>। इसके विपरीत, बंद काष्ठ आवास में प्रवेश करने वाले *Cryptocercus* और दीमकों (उदाहरण के लिए *Zootermopsis nevadensis* में केवल लगभग 150 IRs शेष हैं) ने IRs और GRs में समग्र रूप से भारी **संकुचन** का अनुभव किया, जो सर्वभक्षिता से अनिवार्य काष्ठ-भक्षण और गुप्त घोंसला जीवन की ओर पारिस्थितिक संक्रमण को दर्शाता है<sup>[1,3,26,27]</sup>।

- **सामाजिक संचार जीनों का लक्षित विशेषीकरण**: यद्यपि कुल ग्राही संख्या *B. germanica* से कम है, फिर भी दीमकों में विशिष्ट **IR उपपरिवारों**, **लिपोकैलिन (lipocalins)**, **गंध-बंधक प्रोटीन (OBPs)** और फेरोमोन संश्लेषण एंजाइम परिवारों पर प्रबल धनात्मक चयन हुआ है और वे जाति-पक्षपाती अभिव्यक्ति दर्शाते हैं, जो सह-घोंसला क्यूटिकुलर हाइड्रोकार्बन (CHCs), शाही फेरोमोन और पथ-फेरोमोन की पहचान के लिए विशेषीकृत हैं<sup>[1,3,5]</sup>। यह चींटियों द्वारा CHCs को पहचानने हेतु **घ्राण ग्राही (ORs)** (विशेषतः 9-एक्सॉन उपपरिवार) के विशाल विस्तार के साथ स्पष्ट आणविक अपसारी विकास का उदाहरण प्रस्तुत करता है<sup>[3,27]</sup>।

### 2.2 व्यक्तिगत प्रतिरक्षा जीनों का संकुचन और सामाजिक प्रतिरक्षा द्वारा प्रतिपूर्ति

He आदि (2021) ने 18 एकाकी, उप-सामाजिक और सुसामाजिक तिलचट्टा व दीमक प्रजातियों के जीनोम और ट्रांसक्रिप्टोम की तुलना की और पाया कि दीमक सुसामाजिकता के निर्णायक मोड़ पर **व्यक्तिगत प्रतिरक्षा जीन परिवारों की विविधता में संकुचन** आया<sup>[21]</sup>। यद्यपि मुख्य प्रतिरक्षा सिग्नलिंग मार्ग (IMD, Toll, JNK, JAK-STAT) समग्र रूप से सुरक्षित रहे, प्रभावक रोगाणुरोधी पेप्टाइड्स की संख्या स्पष्ट रूप से घट गई—कवकरोधी पेप्टाइड ***drosomycin*** का ह्रास तो *Cryptocercus* और दीमक के सामान्य पूर्वज तक जाता है<sup>[21]</sup>। व्यवहार और अभिव्यक्ति विश्लेषण से स्पष्ट होता है कि दीमकों ने विकास के दौरान अधिक ऊर्जा खर्च करने वाली व्यक्तिगत सहज प्रतिरक्षा की अतिरेकता को आंशिक रूप से उपनिवेश-स्तरीय **सामाजिक प्रतिरक्षा** से प्रतिस्थापित कर दिया (सामाजिक प्रतिरक्षा के व्यावहारिक व प्रभावक तंत्र के लिए सहजीवी, अतिथि और प्राकृतिक शत्रु पृष्ठ देखें)<sup>[21]</sup>।

### 2.3 टैंडेम जीन द्विगुणन, कशाभ-रहित शुक्राणु और कठोर एकपत्नीत्व का स्थायीकरण

- **जाति कार्यात्मक नवाचार के चालक के रूप में टैंडेम द्विगुणन**: *Reticulitermes speratus* पर Shigenobu आदि (2022) के सूक्ष्म विश्लेषण से ज्ञात हुआ कि गुणसूत्रों पर पास-पास स्थित अनेक **टैंडेम द्विगुणित पैरालॉग जीन (*tandem gene duplicates*)** अत्यधिक विभेदित जाति और ऊतक अभिव्यक्ति प्रतिरूप विकसित कर चुके हैं। इनमें लिपोकैलिन (रासायनिक संचार), अंतर्जात सेल्युलेज़ (पाचन व ट्रोफैलैक्सिस), लाइसोज़ाइम (अंड-पहचान व सामाजिक प्रतिरक्षा), जेरानिलजेरानिल पाइरोफ़ॉस्फ़ेट सिंथेज़ (सैनिकों की ललाट ग्रंथि का रासायनिक बचाव) तथा रानी की अंडाशय सहायक ग्रंथि में विशिष्ट रूप से अभिव्यक्त होने वाले दीमक-विशिष्ट नए जीन शामिल हैं—जो सिद्ध करते हैं कि टैंडेम द्विगुणन के बाद उप-कार्यान्वयन और नव-कार्यान्वयन जाति विशेषीकरण का प्रमुख इंजन हैं<sup>[5]</sup>।

- **शुक्राणु कशाभ जीनों का क्रमिक ह्रास और कठोर एकपत्नीत्व**: Cui आदि (2026) द्वारा *Science* में प्रकाशित एकाकी तिलचट्टों, काष्ठ-तिलचट्टों और अनेक दीमक वंशों के व्यापक तुलनात्मक जीनोमिक अध्ययन ने सिद्ध किया कि कठोर एकपत्नीत्व से शुक्राणु प्रतिस्पर्धा समाप्त होने के बाद शुक्राणु कशाभ संयोजन और एक्सोनीम गतिशीलता से जुड़े प्रोटीन जीनों का **क्रमिक ह्रास** हुआ: सबसे आधारी प्रजाति *Mastotermes darwiniensis* अभी भी इन जीनों का कुछ भाग सुरक्षित रखती है और लगभग सौ कशाभों वाले मंद गतिशील बहु-कशाभी शुक्राणु बनाती है, जबकि शेष सभी दीमक वंश पूर्णतः **कशाभ-रहित अचल शुक्राणु** में विकसित हो चुके हैं, जिसने आनुवंशिक व शारीरिक स्तर पर कठोर एकपत्नीत्व को अपरिवर्तनीय रूप से स्थायी बना दिया<sup>[22]</sup>।

### 2.4 दीर्घायु, डीएनए मरम्मत और ट्रांसपोज़ॉन रक्षा जीन

दीर्घायु राजा और रानी के वृद्धावस्था-रोधी जीनोमिक तंत्र में सुपरऑक्साइड डिसम्यूटेज़, कैटालेज़ और पेरोक्सीरेडॉक्सिन जैसी एंटीऑक्सीडेंट प्रणालियों की उच्च अभिव्यक्ति के अतिरिक्त, *Macrotermes bellicosus* जैसे उच्च दीमकों पर अध्ययनों से पता चला है कि प्रजननकारी सदस्य अपने कायिक ऊतकों में **piRNA मार्ग से जुड़े जीनों (जैसे** ***piwi*** **और** ***ago3*****)** तथा DNA मरम्मत जीनों की निरंतर उच्च अभिव्यक्ति बनाए रखते हैं। इससे वे दस से बीस वर्ष से अधिक के जीवनकाल में ट्रांसपोज़ॉन (TEs) सक्रियण से होने वाली जीनोमिक क्षति को प्रभावी ढंग से दबाए रखते हैं; इसके विपरीत, बाहर चारा खोजने वाले अल्पजीवी बड़े श्रमिकों में उम्र बढ़ने के साथ ट्रांसपोज़ॉन का स्पष्ट वि-दमन और अभिव्यक्ति में तीव्र उछाल देखा जाता है<sup>[28,29]</sup>।

## 3. गुणसूत्र कैरियोटाइप और लिंग-गुणसूत्र स्थानांतरण श्रृंखलाएँ {#sec-3}

### 3.1 कैरियोटाइप विविधता और XX/XY लिंग-गुणसूत्र प्रतिस्थापन

Blattodea की 229 प्रजातियों और 355 आबादियों (जिनमें दीमक की **91 प्रजातियाँ और 146 आबादियाँ** शामिल हैं) को समेटने वाले *Blattodea Karyotype Database* (Jankásek आदि 2021) के अनुसार, दीमक की द्विगुणित गुणसूत्र संख्या में अत्यधिक विविधता है—जो **2n = 22** से लेकर आधारी वंश *Mastotermes* में **2n = 96–98** तक फैली है<sup>[10]</sup>। समग्र रूप से **"निम्न दीमकों में उच्च परिवर्तनशीलता और उच्च दीमकों में प्रबल संरक्षण"** का स्पष्ट प्रतिरूप दिखता है: Kalotermitidae जैसे निम्न दीमकों में बार-बार रॉबर्टसोनियन संलयन/विखंडन और बहु-स्थानांतरण हुए हैं, जिससे वंश और प्रजाति के भीतर भी कैरियोटाइप अत्यधिक परिवर्तनशील हैं; वहीं Heterotermitidae/Rhinotermitidae और Termitidae के कैरियोटाइप अत्यंत संरक्षित हैं और अधिकांश प्रजातियाँ **2n = 42** के आसपास स्थिर हैं (मुख्यतः सरल XX/XY या छोटे लिंग-संलग्न स्थानांतरण संकुल)<sup>[9,10]</sup>।

लिंग निर्धारण तंत्र में, अधिकांश एकाकी तिलचट्टे और *Cryptocercus* पूर्वज **XX/X0** प्रणाली बनाए रखते हैं, जबकि दीमक सामान्यतः **XX/XY** और उससे व्युत्पन्न बहु-लिंग-गुणसूत्र प्रणालियों में विकसित हो गए हैं<sup>[10,11]</sup>। Fraser आदि (2024) के तुलनात्मक जीनोम व ट्रांसक्रिप्टोम अध्ययन में पाया गया कि *Macrotermes natalensis* का X गुणसूत्र विशाल, अत्यधिक विभेदित और विशिष्ट मात्रा-क्षतिपूर्ति (dosage compensation) युक्त है, परंतु यह *Blattella germanica* के X गुणसूत्र का **समजात नहीं है**—जो दीमक के विकास में **लिंग-गुणसूत्र प्रतिस्थापन (*sex chromosome turnover*)** का प्रमाण है; इसके विपरीत, कुछ अन्य दीमक प्रजातियों में लिंग गुणसूत्रों का विभेदन कम है और वे विकासात्मक रूप से अधिक नवीन हो सकते हैं<sup>[11]</sup>।

### 3.2 नर अर्धसूत्रीविभाजन में बहु-लिंग-गुणसूत्र स्थानांतरण वलय/श्रृंखलाएँ और सैद्धांतिक बहस

दीमक कोशिकानुवंशिकी की सबसे विशिष्ट घटना नर अर्धसूत्रीविभाजन में **स्थायी लिंग-संलग्न पारस्परिक स्थानांतरण संकुलों** की व्यापक उपस्थिति है **(*sex-linked translocation rings/chains*, जिन्हें *permanent segmental interchange complexes* भी कहा जाता है)**। वर्ष 1977 में Syren और Luykx ने सबसे पहले *Incisitermes schwarzi* में इस संरचना की खोज की<sup>[6]</sup>, जिसके बाद *Incisitermes*, *Kalotermes*, *Neotermes*, *Reticulitermes* तथा अनेक ऑस्ट्रेलियाई, यूरोपीय और नव-उष्णकटिबंधीय दीमक समूहों में इसे बार-बार प्रमाणित किया गया; यह कई स्वतंत्र विकासात्मक उत्पत्तियों का परिणाम है<sup>[7,9,10]</sup>।

इसकी कोशिकानुवंशिक क्रियाविधि और आनुवंशिक परिणाम इस प्रकार हैं:

- **बहु-लिंग-गुणसूत्रों का क्रमिक विस्तार**: जब अलिंग गुणसूत्र (autosomes) X या Y गुणसूत्र के साथ पारस्परिक स्थानांतरण (*reciprocal translocation*) करते हैं, तो पहले स्वतंत्र रूप से पृथक होने वाले अलिंग गुणसूत्र लिंग-संलग्न प्रणाली में शामिल हो जाते हैं, जिससे X<sub>1</sub>X<sub>2</sub>Y या X<sub>1</sub>X<sub>2</sub>Y<sub>1</sub>Y<sub>2</sub> जैसी बहु-लिंग-गुणसूत्र प्रणालियाँ बनती हैं<sup>[10]</sup>। कई चक्रों के संचय के बाद, *Incisitermes schwarzi* जैसी चरम प्रजातियों के नर अर्धसूत्रीविभाजन के मेटाफ़ेज़ I में ये गुणसूत्र जोड़ों में द्विसंयोजी बनाने के बजाय सिरे से सिरा जुड़कर **12, 14 या 16 से अधिक गुणसूत्रों** वाले विशाल वलय या श्रृंखला बहुसंयोजी बनाते हैं—अर्थात् जीनोम के लगभग आधे गुणसूत्र सीधे लिंग-निर्धारण क्षेत्र से जुड़ जाते हैं<sup>[6,8]</sup>।

- **एकांतर पृथक्करण और "स्थायी स्थानांतरण विषमयुग्मजता"**: नर अर्धसूत्रीविभाजन में स्थानांतरण वलय/श्रृंखला अत्यंत सुव्यवस्थित **एकांतर पृथक्करण (*alternate segregation*)** द्वारा संपूर्ण X-समूह को एक ध्रुव और संपूर्ण Y-समूह को दूसरे ध्रुव पर खींचती है, जिससे केवल दो प्रकार के संतुलित युग्मक (केवल X या केवल Y समूह) बनते हैं। Luykx (1981) ने लिंग-संलग्न एस्टरेज़ लोकी द्वारा इस स्थानांतरण विषमयुग्मजता से जुड़े वंशानुक्रम को प्रत्यक्ष रूप से सत्यापित किया<sup>[8]</sup>, जो कार्यात्मक रूप से *Oenothera* पौधों के स्थायी स्थानांतरण विषमयुग्मजों के अत्यंत समान है।

- **सैद्धांतिक बहस: सुसामाजिकता की उत्पत्ति का प्रेरक या अंतःप्रजनन का उपोत्पाद?** स्थानांतरण श्रृंखलाओं की खोज के साथ ही दशकों लंबी विकासात्मक बहस छिड़ गई। Luykx व Syren (1979) तथा Lacy (1980) ने प्रसिद्ध **"लिंग-संलग्न बंधुता असमानता परिकल्पना"** प्रस्तुत की: चूँकि अनेक अलिंग गुणसूत्र लिंग गुणसूत्रों से जुड़े होते हैं, नर संपूर्ण Y-संलग्न जीन समूह सभी पुत्रों को और संपूर्ण X-संलग्न समूह सभी पुत्रियों को देता है, जिससे द्विगुणित दीमकों में "समान-लिंगी सहोदरों के बीच विषम-लिंगी सहोदरों से अधिक आनुवंशिक संबंध" (हाइमेनोप्टेरा की अगुणित-द्विगुणितता जैसा) उत्पन्न होता है, जिसने सुसामाजिकता की उत्पत्ति को बढ़ावा दिया हो सकता है<sup>[7,30]</sup>। किंतु बाद के जातिवृत्तीय और सैद्धांतिक मॉडलों (जैसे Crozier & Luykx 1985; Roisin 2001) ने इस परिकल्पना का प्रबल खंडन किया: प्रथम, बड़ी स्थानांतरण श्रृंखलाएँ जातिवृत्तीय वृक्ष पर बिखरी हुई अनेक स्वतंत्र व्युत्पन्न उत्पत्तियाँ हैं, न कि आधारी दीमकों की पूर्वज अवस्था; द्वितीय, समान-लिंगी सहोदरों से संबंध बढ़ने पर विषम-लिंगी सहोदरों से संबंध घटता है, और चूँकि दीमक उपनिवेशों में दोनों लिंग श्रमिक व सैनिक का कार्य करते हैं, यह परोपकारिता को सामान्य रूप से प्रेरित नहीं कर सकता<sup>[31]</sup>। वर्तमान मुख्यधारा की सहमति है कि लिंग-संलग्न स्थानांतरण श्रृंखलाएँ सुसामाजिकता की प्रारंभिक प्रेरक नहीं थीं, बल्कि पूरक प्रजननकारियों के माध्यम से होने वाले बार-बार के **सहोदर अंतःप्रजनन का द्वितीयक अनुकूलन** हैं—जो नर संतति में पीढ़ी दर पीढ़ी बड़े जीनोमिक खंडों को स्थायी विषमयुग्मज अवस्था में लॉक करके तीव्र अंतःप्रजनन अवनमन को कम करती हैं<sup>[6,8,31]</sup>।

(नोट: गुणसूत्र स्थानांतरण के अतिरिक्त, दीमकों ने कई बार स्वतंत्र रूप से सशर्त अनिषेकजनन उत्तराधिकार प्रणाली AQS भी विकसित की है; विवरण के लिए सामाजिक संरचना, जातियाँ और जीवन-चक्र पृष्ठ देखें<sup>[12]</sup>।)

## 4. एपिजेनेटिक्स, नॉन-कोडिंग नियमन और RNAi कार्यात्मक सत्यापन {#sec-4}

### 4.1 कीट जगत में दुर्लभ उच्च-स्तरीय CpG डीएनए मिथाइलेशन और वैकल्पिक स्प्लाइसिंग

कीट वर्ग में DNA मिथाइलेशन प्रणाली का संरक्षण अत्यधिक भिन्न होता है। *Drosophila melanogaster* ने पारंपरिक मिथाइलट्रांसफ़रेज़ *Dnmt1* और *Dnmt3* खो दिए हैं और उसमें जीन-बॉडी CpG मिथाइलेशन लगभग अनुपस्थित है; इसके विपरीत, दीमक *Dnmt1*/*Dnmt3* एंजाइम प्रणाली को पूर्णतः सुरक्षित रखते हैं और कीटों में ज्ञात उच्चतम स्तरों में से एक **अंतरा-जीन (*intragenic*) CpG DNA मिथाइलेशन** रखते हैं<sup>[13,14]</sup>:

- **व्यापक उपस्थिति और कार्यात्मक संरक्षण**: Glastad आदि (2013) ने *Reticulitermes flavipes* और *Coptotermes formosanus* के अभिव्यक्त जीनों में प्रबल CpG मिथाइलेशन संकेत पाए, जो मुख्यतः सर्वव्यापी उच्च-अभिव्यक्त एवं विकासात्मक रूप से संरक्षित हाउसकीपिंग जीनों को लक्षित करते हैं<sup>[13]</sup>। वर्ष 2026 में *Cryptocercus* के जीनोम विश्लेषण ने पुष्टि की कि जीन-बॉडी CpG मिथाइलेशन का यह द्वि-शिखर प्रतिरूप दीमक की सहोदर श्रेणी में ही स्थापित हो चुका था<sup>[26]</sup>।

- **जाति/लिंग-विशिष्ट विभेदक मिथाइलेशन और वैकल्पिक स्प्लाइसिंग का युग्मन**: *Zootermopsis nevadensis* के संपूर्ण-जीनोम बाइसल्फ़ाइट अनुक्रमण में Terrapon आदि (2014) और Glastad आदि (2016) ने अत्यंत उच्च जीन-बॉडी मिथाइलेशन तथा जातियों व लिंगों के बीच स्पष्ट विभेदक मिथाइलेशन क्षेत्रों (DMRs) की पुष्टि की<sup>[1,14]</sup>। इससे भी महत्वपूर्ण, जाति-विभेदक मिथाइलेटेड जीनों में **वैकल्पिक स्प्लाइसिंग (*alternative splicing*)** की प्रवृत्ति सार्थक रूप से अधिक होती है और वे विकासात्मक नियमन कार्यों, ट्रांसक्रिप्शन कारक बंधन स्थलों तथा microRNA नियमन लक्षणों में समृद्ध होते हैं—जो दर्शाता है कि DNA मिथाइलेशन मुख्यतः एक्सॉन वैकल्पिक स्प्लाइसिंग के साथ समन्वय करके विभिन्न जातियों के ट्रांसक्रिप्ट आइसोफ़ॉर्म को सूक्ष्म रूप से आकार देता है<sup>[1,14]</sup>।

### 4.2 हार्मोन–पोषण नियमन अक्ष और RNAi द्वारा जीन कार्य का प्रायोगिक सत्यापन

दीमकों में माइक्रोइंजेक्शन और द्विसूत्री आरएनए (dsRNA) खिलाने की तकनीकों के परिपक्व होने के साथ, शोधकर्ताओं ने **RNA हस्तक्षेप (RNAi)** द्वारा प्रमुख उम्मीदवार जीनों को सीधे शांत (knockdown) करके जाति विभेदन में जुवेनाइल हार्मोन (JH) और उसके संरक्षित MEKRE93 कायांतरण मार्ग<sup>[16,17]</sup>, एकडाइसोन (20E), पोषण संवेदन तथा लिंग-निर्धारण मार्गों की कारणात्मक भूमिका सिद्ध की है:

| लक्षित जीन / मार्ग | अध्ययन की गई प्रजाति | शारीरिक / नियामक भूमिका | RNAi नॉकडाउन लक्षणप्ररूप और प्रायोगिक निष्कर्ष | संदर्भ |
| --- | --- | --- | --- | --- |
| हेक्सामेरिन भंडारण प्रोटीन (*Hex-1*, *Hex-2*) | *Reticulitermes flavipes* | JH-प्रेरित भंडारण प्रोटीन, जो सैनिक विभेदन पर ऋणात्मक ब्रेक का कार्य करते हैं | *Hex-1*/*Hex-2* को शांत करने पर श्रमिकों से सैनिकों में रूपांतरण दर अत्यधिक बढ़ गई, जिससे उच्च श्रमिक अनुपात बनाए रखने वाले "यथास्थिति" तंत्र की पुष्टि हुई | Zhou et al. (2006) *PNAS*<sup>[15]</sup> |
| JH ग्राही जीन (*Methoprene-tolerant, Met*) | *Zootermopsis nevadensis* | जुवेनाइल हार्मोन नाभिकीय ग्राही (MEKRE93 मार्ग का आरंभ बिंदु) | *Met* के नॉकडाउन ने सैनिक-विशिष्ट आकारिकी विकास (जबड़ों का लंबा होना और सिर-कैप्सूल का विस्तार) को प्रबल रूप से रोका, जिससे सिद्ध हुआ कि JH सीधे *Met* के माध्यम से सैनिक रूप-रचना संचालित करता है | Masuoka et al. (2015) *Insect Biochem. Mol. Biol.*<sup>[32]</sup> |
| एकडाइसोन सिग्नलिंग मार्ग | *Zootermopsis nevadensis* | 20-हाइड्रॉक्सीएकडाइसोन (20E) अनुप्रवाह नियमन | एकडाइसोन सिग्नलिंग में हस्तक्षेप से सैनिक के विशिष्ट सिर-कैप्सूल का कठोरीकरण और वर्णक जमाव रुक गया, जिससे JH और 20E के समन्वित कार्य की पुष्टि हुई | Masuoka & Maekawa (2016) *FEBS Lett.*<sup>[33]</sup> |
| TGF-β सिग्नलिंग मार्ग जीन | *Zootermopsis nevadensis* | पोषण और वृद्धि/विकास संकेतों के बीच सेतु | पूर्व-सैनिक निर्मोचन से पहले सिर में उच्च अभिव्यक्ति; RNAi नॉकडाउन से उच्च मृत्यु-दर होती है या JH-प्रेरित पूर्व-सैनिक निर्मोचन अवरुद्ध होता है, जो हार्मोन संकेतों को जाति-निर्मोचन में बदलने की मध्यस्थता सिद्ध करता है | Masuoka et al. (2018) *PLOS Genetics*<sup>[34]</sup> |
| यूरेट ऑक्सीडेज़ जीन (*RsUAOX*) | *Reticulitermes speratus* | शाही-विशिष्ट यूरिक अम्ल नाइट्रोजन पुनर्चक्रण उत्प्रेरक एंजाइम | *RsUAOX* के नॉकडाउन से परिपक्व रानियों की अंडजनन और प्रजनन क्षमता स्पष्टतः घट गई, जिससे सिद्ध हुआ कि नाइट्रोजन पुनर्चक्रण पर शाही चयापचय एकाधिकार उनकी उच्च प्रजनन क्षमता को सहारा देता है | Konishi et al. (2023) *Proc. R. Soc. B*<sup>[35]</sup> |
| लिंग-निर्धारण जीन *Doublesex* (*RsDsx*) | *Reticulitermes speratus* | नर-विशिष्ट रूप से अभिव्यक्त लिंग-विभेदन ट्रांसक्रिप्शन कारक | dsRNA नॉकडाउन और बंधन-स्थल पूर्वानुमान के संयोजन से *RsDsx* द्वारा नियंत्रित नर शुक्राणुजनन और दीर्घायु से जुड़े लक्ष्य जीन (*piwi* आदि उम्मीदवार जीनों सहित) पहचाने गए | Fujiwara, Miyazaki & Maekawa (2024) *PLOS ONE*<sup>[36]</sup> |

इसके अतिरिक्त, **विटेलोजेनिन (Vitellogenin, Vg)** के विकास में Yaguchi आदि (2023) ने पाया कि *Reticulitermes speratus* के 4 *Vg* जीन दो शाखाओं—*RsVg1–3* और *RsVg4*—में विभक्त हो गए हैं: *RsVg1–3* उच्च प्रजनन क्षमता वाली रानियों में उच्च रूप से अभिव्यक्त होते हैं, जबकि *RsVg4* बांझ श्रमिकों, निम्फ़ और पंखदार प्रजननकारियों के सिर और उदरीय वसा-पिंड में विशिष्ट रूप से उच्च अभिव्यक्त होता है, जो जीन द्विगुणन के बाद गैर-प्रजननकारी जाति कार्यों की ओर "नव-कार्यान्वयन" दर्शाता है<sup>[19]</sup>। वहीं Korb आदि (2021) ने सामाजिक कीटों में आयु और प्रजनन क्षमता को पृथक करने वाले अनुप्रवाह मॉड्यूल को **TI-J-LiFe नेटवर्क (TOR/IIS–JH–Lifespan and Fecundity)** के रूप में संश्लेषित किया<sup>[18]</sup>।

## 5. जीनोम आकार का विकास, ट्रांसपोज़ॉन गतिकी और क्षैतिज जीन स्थानांतरण का विश्लेषण {#sec-5}

### 5.1 जीनोम संक्षिप्तीकरण और ट्रांसपोज़ॉन (TEs) का विस्तार व उन्मूलन

एकाकी तिलचट्टों (*Blattella germanica* ~2.0 Gb, *Blatta orientalis* ~2.88 Gb), वर्तमान दीमकों (**0.48–1.71 Gb**, औसत ~0.87 Gb) तथा सहोदर वंश *Cryptocercus* (0.82–1.19 Gb) की तुलना करने पर जीनोम आकार विकास के दो स्पष्ट नियम उभरते हैं<sup>[1,2,3,24,26]</sup>:

1. **काष्ठ-भक्षण और सामाजिकता की ओर संक्रमण पर समग्र संक्षिप्तीकरण**: दीमक और *Cryptocercus* के जीनोम सामान्यतः एकाकी सर्वभक्षी तिलचट्टों के आधे से भी छोटे हैं, जो आहार विशेषीकरण और गुप्त घोंसला जीवन के साथ जुड़े जीन परिवार संकुचन व जीनोम संक्षिप्तीकरण को दर्शाते हैं<sup>[22,26]</sup>।

2. **दीमकों के भीतर ट्रांसपोज़ॉन-चालित द्विदिशात्मक उतार-चढ़ाव**: दीमकों के भीतर भी जीनोम आकार में तीन गुना से अधिक विविधता है (*Zootermopsis nevadensis* आदि में ~0.48–0.56 Gb से लेकर कुछ मृदा-भक्षी उच्च दीमकों में 1.7 Gb से अधिक तक)<sup>[24]</sup>। Liu आदि (2025) द्वारा 47 Blattodea जीनोम के प्रतिगमन विश्लेषण ने प्रमाणित किया कि **ट्रांसपोज़ॉन (TEs) का अनुपात दीमक जीनोम आकार की 90.9% विविधता की व्याख्या करता है (R**<sup>2</sup> **= 0.909, p < 10**<sup>-6</sup>**)**, और व्युत्पन्न Termitidae वंशों (Macrotermitinae जैसे आधारी उपकुलों को छोड़कर) में मृदा-भक्षण के उदय के साथ जीनोम और जीन संख्या का उल्लेखनीय विस्तार हुआ<sup>[24]</sup>। साथ ही, Post आदि (2023) और Qiu आदि (2023) के उच्च-गुणवत्ता लॉन्ग-रीड अध्ययनों ने दिखाया कि विभिन्न दीमक वंशों में ट्रांसपोज़ॉन प्रचुरता और DNA मिथाइलेशन स्तर के बीच ऋणात्मक सहसंबंध है तथा वंश-विशिष्ट उतार-चढ़ाव दिखते हैं, जो ट्रांसपोज़ॉन विस्तार और एपिजेनेटिक दमन के बीच निरंतर विकासात्मक "शस्त्र दौड़" का संकेत देते हैं<sup>[29,37]</sup>।

### 5.2 क्षैतिज जीन स्थानांतरण (HGT) के प्रमाण और सूक्ष्म विभेदन

सूक्ष्मजीवी पाचन पर दीमक की गहरी निर्भरता के कारण, दीमक जीनोम विकास में **क्षैतिज जीन स्थानांतरण (Horizontal Gene Transfer, HGT)** की भूमिका पर लंबे समय से ध्यान दिया गया है। वर्तमान आणविक साक्ष्य दो पूर्णतः भिन्न स्तरों—**दीमक मेज़बान जीनोम** और **आंत्र सहजीवी प्रोटिस्ट/जीवाणु जीनोम**—को सख्ती से अलग करने की मांग करते हैं:

- **मेज़बान का अंतर्जात GHF9 सेल्युलेज़ जीवाणु HGT नहीं है**: जब 1998 में दीमक द्वारा स्वयं कोडित GHF9 एंडो-β-1,4-ग्लूकानेज़ की खोज हुई, तो अनुमान लगाया गया कि यह आंत्र जीवाणुओं से क्षैतिज जीन स्थानांतरण द्वारा आया होगा। किंतु Lo, Watanabe और Sugimura (2003) के द्विपार्श्व-सममित जंतुओं (Bilateria) पर आधारित जातिवृत्तीय विश्लेषण ने इस अनुमान का स्पष्ट खंडन किया: दीमक, तिलचट्टों, क्रस्टेशिया और यहाँ तक कि मोलस्क के GHF9 सेल्युलेज़ एक एकल-वंशीय समूह बनाते हैं और विशिष्ट यूकैरियोटिक इंट्रॉन/एक्सॉन संरचना बनाए रखते हैं—जो सिद्ध करता है कि यह आंत्र जीवाणुओं से पकड़ा गया HGT उत्पाद नहीं, बल्कि **Bilateria के सामान्य पूर्वज में ही मौजूद एक प्राचीन अंतर्जात जीन** है<sup>[38]</sup>।

- **आंत्र सहजीवी तंत्र के भीतर उच्च-आवृत्ति HGT**: मेज़बान जीनोम के उच्च संरक्षण के विपरीत, दीमक की पश्चांत्र (hindgut) सहजीवी सूक्ष्मजीव प्रणाली के भीतर वास्तव में व्यापक क्षैतिज जीन स्थानांतरण होता है। उदाहरण के लिए, निम्न दीमक की पश्चांत्र के अवायवीय कशाभी प्रोटिस्टों (जैसे Parabasalia) के सेल्युलेज़ जीनों में कुछ ग्लाइकोसाइड हाइड्रोलेज़ परिवार (जैसे GHF5, GHF7 की संबंधित शाखाएँ) प्रोकैरियोट्स से यूकैरियोटिक कशाभियों में या विभिन्न आंत्र जीवाणु वंशों के बीच स्थानांतरण के प्रमाण देते हैं; वहीं काष्ठ-भक्षी उच्च दीमक (*Nasutitermes takasagoensis*) की पश्चांत्र में Tokuda आदि (2018) ने प्रमाणित किया कि ज़ाइलन अपघटन करने वाले स्पाइरोकीट्स (*Treponema*) के कुछ GH11 ज़ाइलेनेज़ जीन Fibrobacteres और Firmicutes से HGT द्वारा प्राप्त हुए हैं<sup>[39]</sup>। अतः दीमक पाचन तंत्र में क्षैतिज जीन स्थानांतरण का वास्तविक मंच मेज़बान दीमक का नाभिकीय जीनोम नहीं, बल्कि **पश्चांत्र सूक्ष्मजीव समुदाय (कशाभी और जीवाणु)** है।

## संदर्भ {#sec-6}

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
