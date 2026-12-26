---
layout: default
title: "API v1: सूची का स्थैतिक JSON इंटरफ़ेस"
description: "लैटिन वैज्ञानिक नाम, चीनी नाम, पर्याय, वंश नाम या कुल नाम के अनुसार जीवित Isoptera सूची पढ़ने हेतु JSON इंटरफ़ेस: नाम खोज तालिका, वर्गीकरण पदानुक्रम और 3089 प्रजाति रिकॉर्ड; स्थैतिक होस्टिंग, CORS समर्थित, बिना कुंजी।"
lang: hi
author: 班奈特格林 (Bennet Green)
date: 2026-11-26
version: 2026.12.11
keywords: [दीमक, Isoptera, API, JSON, वैज्ञानिक नाम, वर्गीकरण]
permalink: /hi/api/
single_lang: true
---

# API v1

नाम, वर्गीकरण पदानुक्रम या slug के अनुसार डेटा पढ़ने हेतु सूची का केवल-पठनीय JSON इंटरफ़ेस। फ़ाइलें निर्माण के समय उत्पन्न होती हैं और GitHub Pages द्वारा सीधे बिना किसी एप्लिकेशन सर्वर के वितरित की जाती हैं।

- आधार URL: `https://termite-extant-isoptera.org/api/v1/`
- संस्करण: `{{ site.dataset.version }}`, सूची डेटा संस्करण के अनुरूप
- लाइसेंस: CC BY 4.0, उद्धरण विधि नीचे देखें
- प्रमाणीकरण: नहीं; प्रतिक्रिया में `Access-Control-Allow-Origin: *` शामिल है, ब्राउज़र सीधे क्रॉस-ओरिजिन पढ़ सकता है
- कैशिंग: GitHub Pages CDN द्वारा प्रदान किया जाता है, `Cache-Control: max-age=600`

## एंडपॉइंट

| URL | सामग्री |
| --- | --- |
| `/api/v1/index.json` | संस्करण, लाइसेंस, उद्धरण प्रारूप, एंडपॉइंट सूची और मिलान अर्थविज्ञान |
| `/api/v1/names.json` | नाम → वर्गक खोज तालिका, स्वीकृत नाम, पर्याय, चीनी नाम, वंश, कुल व उपकुल सहित |
| `/api/v1/taxonomy.json` | शाखा → कुल → उपकुल / वंश पदानुक्रम व गणनाएँ, प्रजाति-स्तरीय विवरण बिना |
| `/api/v1/species/<slug>.json` | एकल प्रजाति या उपप्रजाति का पूर्ण रिकॉर्ड, कुल 3089 |
| `/api/v1/genus/<slug>.json` | एकल वंश के सदस्य विवरण (प्रजातियाँ और उपप्रजातियाँ), प्रत्येक के वितरण सहित, कुल 326 |
| `/api/v1/morphology/<trait>.json` | आकारिकीय लक्षण के अनुसार अनुक्रमित प्रजाति सूची (13 लक्षण), प्रत्येक में अक्षरशः वाक्य और `b` (`species` / `genus`) |
| `/data/name-issues.json` | GBIF, Catalogue of Life और BSF के साथ नाम तुलना व मानवीय निर्णय |

`<slug>` वैज्ञानिक नाम से उत्पन्न होता है: वंश नाम, प्रजाति संकेत और उपप्रजाति संकेत को हाइफ़न से जोड़ा जाता है, सभी छोटे अक्षरों में। उदाहरण के लिए `Coptotermes formosanus` का slug `coptotermes-formosanus` और `Zootermopsis nevadensis nevadensis` का `zootermopsis-nevadensis-nevadensis` है।

```bash
curl -s https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json
```

## नाम खोज

`names.json` पूर्ण नाम खोज तालिका है: इसे एक बार डाउनलोड करें और सामान्यीकृत कुंजी से स्थानीय रूप से खोजें। स्थैतिक होस्टिंग में `?q=` जैसा सर्वर-साइड क्वेरी पैरामीटर नहीं होता; यही फ़ाइल क्वेरी परत का कार्य करती है।

कुंजी सामान्यीकरण क्रम: Unicode NFKC → अग्र व पश्च रिक्त स्थान हटाना → लगातार रिक्त स्थानों को एक स्पेस में बदलना → लोअरकेस में बदलना। वैज्ञानिक नाम केस-इनसेंसिटिव हैं। चीनी नाम मूल अक्षरों से मेल खाते हैं (पारंपरिक/सरलीकृत रूपांतरण के बिना)।

```python
import re
import unicodedata

def normalize(name):
    text = unicodedata.normalize("NFKC", name)
    return re.sub(r"\s+", " ", text).strip().lower()
```

प्रत्येक मान में `match` फ़ील्ड होता है, जिसके संभव मान हैं:

| `match` | अर्थ | मुख्य फ़ील्ड |
| --- | --- | --- |
| `accepted` | स्वीकृत नाम (प्रजाति या उपप्रजाति) | `slug`, `rank`, `page` |
| `synonym` | पर्याय (synonym) | `acceptedSlug`, `accepted` |
| `zh` | चीनी मानक नाम | `slug`, `latin` |
| `genus` | वंश | `slug`, `page` |
| `family` | कुल | `slug`, `page` |
| `subfamily` | उपकुल | `slug`, `page` |
| `ambiguous` | एक ही कुंजी अनेक वर्गकों से मेल खाती है | `candidates` |

कुंजी अनुपस्थित होने का अर्थ है कि नाम सूची में दर्ज नहीं है। `ambiguous` स्थिति में स्वेच्छा से एक का चयन नहीं किया जाता: `candidates` सभी विकल्पों की सूची देता है ताकि कॉल करने वाला निर्णय ले सके। उदाहरण के लिए चीनी नाम '阿马尼' एक साथ दो प्रजातियों (*Odontotermes amanicus* और *Odontotermes amaniensis*) से मेल खाता है।

खोज तालिका में दो प्रकार के रूप भी शामिल हैं: लेखक नाम सहित वैज्ञानिक नाम (जैसे `coptotermes formosanus shiraki, 1909`) और उपवंश कोष्ठक के बिना रूप (जैसे `coptotermes changtaiensis` से `Coptotermes (Polycrinitermes) changtaiensis` मिल जाता है)।

## प्रजाति रिकॉर्ड

`/api/v1/species/<slug>.json` में किसी एक प्रजाति या उपप्रजाति के सभी फ़ील्ड शामिल हैं:

| फ़ील्ड | विवरण |
| --- | --- |
| `apiVersion`, `version` | इंटरफ़ेस संस्करण और डेटा संस्करण |
| `latin`, `zh`, `rank` | वैज्ञानिक नाम, चीनी नाम, स्तरक्रम (`species` या `subspecies`) |
| `authorship` | लेखक और वर्ष |
| `isTypeSpecies` | क्या यह प्रारूप प्रजाति है |
| `typeLocality` | प्रारूप स्थान |
| `classification` | चार स्तर: `clade`, `family`, `subfamily`, `genus`; प्रत्येक में `id`, `latin`, `zh` (उपकुल न होने पर `subfamily` मान `null`) |
| `distribution` | `zh`, `en`, `es` तीन भाषाओं में वितरण; केवल प्रजाति स्तर पर उपलब्ध |
| `morphology` | संरचित आकारिकीय लक्षण: `basis` (`species` / `genus`), `status`, `castes`, `diagnosis`, `source`; स्रोत न होने पर रिक्त ऑब्जेक्ट |
| `synonyms` | पर्याय सरणी, जिसमें `asPublished`, `name`, `authorship`, `reference`, `note`, `typeLocality`, `localityAlignment` शामिल हैं |
| `subspecies` | उपप्रजाति सरणी, केवल प्रजाति स्तर पर |
| `parent` | मूल प्रजाति का `latin`, `zh`, `slug`; केवल उपप्रजाति पर |
| `authorityChecks` | GBIF / CoL / BSF के साथ नाम के अंतर; केवल अंतर होने पर उपस्थित |
| `authorityReview` | मानवीय समीक्षा रिकॉर्ड; केवल रिकॉर्ड होने पर उपस्थित |
| `pageUrl`, `apiUrl` | संबंधित मानव-पठनीय पृष्ठ और API पता |

`reference` मूल साहित्य पृष्ठ संख्या है, `asPublished` सूची में मूल लेखन है। `localityAlignment` दर्शाता है कि पर्याय का प्रारूप स्थान स्वीकृत नाम से मेल खाता है या नहीं।

## वंश रिकॉर्ड

`/api/v1/genus/<slug>.json` किसी वंश के सदस्यों का विवरण प्रदान करता है। वंश का slug छोटे अक्षरों में वंश नाम होता है, जैसे `Amitermes` के लिए `amitermes`।

| फ़ील्ड | विवरण |
| --- | --- |
| `latin`, `zh`, `slug` | वंश नाम, चीनी वंश नाम, slug |
| `classification` | `clade`, `family`, `subfamily`, `genus` चार स्तर |
| `counts` | उस वंश की प्रजाति और उपप्रजाति संख्या |
| `members` | सदस्य सरणी, प्रत्येक में `latin`, `zh`, `rank`, `authorship`, `distribution` (केवल प्रजाति स्तर), `slug`, `pageUrl` |
| `pageUrl`, `apiUrl` | वंश पृष्ठ और API पता |

## वर्गीकरण अनुक्रमणिका

`/api/v1/taxonomy.json` शाखाओं, कुलों, उपकुलों, वंशों और उनकी गणनाओं को प्रदान करता है, जो ड्रॉपडाउन, फ़िल्टर या सांख्यिकी तालिका बनाने के लिए उपयुक्त है। प्रजाति-स्तरीय विवरण केवल उनके व्यक्तिगत रिकॉर्ड में रखे जाते हैं।

```json
{
  "apiVersion": "1",
  "version": "2026.12.11",
  "counts": {"clades": 6, "families": 13, "subfamilies": 18, "genera": 326, "species": 3021, "subspecies": 68},
  "clades": [{"id": "isoptera", "latin": "Extant Isoptera", "zh": "现存等翅下目", "parentId": ""}],
  "families": [
    {
      "id": "mastotermitidae",
      "latin": "Mastotermitidae",
      "zh": "澳白蚁科",
      "cladeId": "isoptera",
      "subfamilies": [],
      "genera": [
        {
          "id": "mastotermes",
          "latin": "Mastotermes",
          "zh": "澳白蚁属",
          "subfamilyId": "",
          "typeSpecies": "Mastotermes darwiniensis",
          "counts": {"species": 1, "subspecies": 0}
        }
      ]
    }
  ]
}
```

## नामकरण अंतर

`/data/name-issues.json` इस साइट की सार्वजनिक प्रति है जिसमें GBIF, Catalogue of Life और Blattodea Species File के साथ तुलना के परिणाम दर्ज हैं: प्रत्येक प्रविष्टि में `source`, `group`, `kind`, `theirs`, `accepted`, `match`, `note` आदि फ़ील्ड शामिल हैं; `synonym_pairs` क्रॉस-डेटाबेस पर्याय युग्म दर्ज करता है और `species_authority` स्वीकृत नाम के अनुसार बाहरी पर्यायों को समेकित करता है।

## कोड उदाहरण

### Python

```python
import json
import urllib.request

base = "https://termite-extant-isoptera.org/api/v1"
names = json.load(urllib.request.urlopen(base + "/names.json"))
hit = names.get("台湾乳白蚁")

if hit and hit["match"] == "zh":
    record = json.load(urllib.request.urlopen(base + "/species/" + hit["slug"] + ".json"))
    print(record["latin"], record["classification"]["family"]["latin"])
```

### R

```r
library(jsonlite)
x <- fromJSON("https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json")
x$classification$family$latin
x$synonyms$name
```

### Excel Power Query

slug द्वारा सीधे एक रिकॉर्ड प्राप्त करें:

```text
let
    Source = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json")),
    Synonyms = Source[synonyms]
in
    Synonyms
```

नाम से खोजने के लिए पहले `names.json` लें, फिर `Record.Field` से कुंजी निकालें:

```text
let
    Names = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/names.json")),
    Hit = Record.Field(Names, "coptotermes formosanus")
in
    Hit
```

थोक डेटा सफ़ाई के लिए `names.json` को केवल एक बार डाउनलोड करें और स्थानीय रूप से अपनी नाम सूची से जोड़ें; प्रत्येक नाम के लिए अलग-अलग अनुरोध न भेजें।

### curl और jq

```bash
curl -s https://termite-extant-isoptera.org/api/v1/names.json \
  | jq '.["termes errabundus"]'
```

## संस्करण और उद्धरण

`apiVersion` का मान `1` है। नए फ़ील्ड जोड़ने से संस्करण नहीं बदलता; फ़ील्ड हटाने या अर्थ बदलने पर `/api/v2/` प्रारंभ किया जाएगा और v1 बना रहेगा। डेटा संस्करण सूची प्रकाशन के साथ अद्यतन होता है, और `index.json` का `dateModified` अंतिम संशोधन तिथि दर्शाता है।

इस इंटरफ़ेस या डेटा का उद्धरण देते समय डेटासेट संस्करण DOI का उपयोग करें:

> 班奈特格林. Extant Isoptera (Termites) Latin–Chinese Name Comparison List ({{ site.dataset.version }}). Zenodo. https://doi.org/{{ site.dataset.doi }}

{% if site.dataset.checklistbank_url %}<p>यह सूची ChecklistBank (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>) पर भी होस्ट की गई है, और इसका मेटाडेटा मानक ChecklistBank API द्वारा भी प्राप्त किया जा सकता है: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>। अवधारणा DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> सदैव नवीनतम संस्करण की ओर इंगित करता है, और इस संस्करण का DOI <code>{{ site.dataset.checklistbank_version_doi }}</code>, {{ site.dataset.checklistbank_version_date }} के आयात स्नैपशॉट से मेल खाता है।</p>{% endif %}

लाइसेंस [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) है: लेखक और स्रोत के उल्लेख के साथ प्रतिलिपि, वितरण और अनुकूलन की अनुमति है।

## त्रुटियाँ और सीमाएँ

- अमान्य slug के लिए GitHub Pages का 404 पृष्ठ (HTML) लौटाया जाता है, JSON नहीं; कॉल करने वाले को HTTP स्टेटस कोड की जाँच करनी चाहिए।
- यह इंटरफ़ेस फ़ज़ी खोज, पिनयिन खोज या पूर्ण-पाठ खोज प्रदान नहीं करता; ये सुविधाएँ साइट खोज पृष्ठ पर उपलब्ध हैं।
- नाम मिलान केवल सूची में दर्ज वर्तनी तक सीमित है; कोई स्वचालित वर्तनी सुधार या बाहरी पर्याय विस्तार नहीं किया जाता।
- असंपीड़ित `names.json` लगभग 2.9 MB का है; HTTP ट्रांसफ़र में यह gzip संपीड़ित होता है। थोक उपयोग में इसे केवल एक बार डाउनलोड करें।
