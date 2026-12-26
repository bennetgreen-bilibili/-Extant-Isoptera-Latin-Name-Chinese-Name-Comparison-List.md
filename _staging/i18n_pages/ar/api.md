---
layout: default
title: "API v1: واجهة JSON الثابتة للقائمة المرجعية"
description: "واجهة JSON لقراءة قائمة متساوية الأجنحة الحية حسب الاسم العلمي اللاتيني أو الاسم الصيني الرسمي أو المرادف أو اسم الجنس أو الفصيلة: جدول بحث الأسماء والتسلسل التصنيفي و3089 سجل نوع؛ مستضافة بشكل ثابت وتدعم الطلبات عبر النطاقات دون الحاجة إلى مفتاح."
lang: ar
author: 班奈特格林
date: 2026-11-26
version: 2026.12.11
keywords: [النمل الأبيض, متساوية الأجنحة, Isoptera, API, JSON, اسم علمي, اسم صيني, تصنيف]
permalink: /ar/api/
single_lang: true
---

# API v1

واجهة JSON للقراءة فقط الخاصة بالقائمة المرجعية، تتيح جلب البيانات حسب الاسم أو التسلسل التصنيفي أو المُعرّف اللطيف (`slug`). تُنشأ الملفات وقت البناء وتُقدَّم مباشرةً عبر GitHub Pages دون المرور بخادم تطبيقات.

- عنوان الأساس: `https://termite-extant-isoptera.org/api/v1/`
- الإصدار: `{{ site.dataset.version }}`، مطابق لإصدار بيانات القائمة المرجعية
- الرخصة: CC BY 4.0، انظر صيغة الاستشهاد أدناه
- المصادقة: لا يلزم؛ تتضمن الاستجابات الترويسة `Access-Control-Allow-Origin: *` مما يسمح بالقراءة المباشرة عبر النطاقات من المتصفح
- التخزين المؤقت: عبر GitHub Pages CDN باستخدام `Cache-Control: max-age=600`

## نقاط النهاية

| URL | المحتوى |
| --- | --- |
| `/api/v1/index.json` | الإصدار والرخصة وصيغة الاستشهاد وقائمة نقاط النهاية ودلالات المطابقة |
| `/api/v1/names.json` | جدول البحث من الاسم ← الوحدة التصنيفية، ويشمل الأسماء المقبولة والمرادفات والأسماء الصينية والأجناس والفصائل والأُسر |
| `/api/v1/taxonomy.json` | التسلسل الهرمي والإحصاءات للفرع التطوري ← الفصيلة ← الأسرة / الجنس دون تفاصيل الأنواع |
| `/api/v1/species/<slug>.json` | السجل الكامل لنوع أو تحت نوع واحد، بإجمالي 3089 ملفاً |
| `/api/v1/genus/<slug>.json` | تفاصيل أعضاء جنس واحد (الأنواع وتحت الأنواع) مع توزيع كل منها، بإجمالي 326 ملفاً |
| `/api/v1/morphology/<trait>.json` | قوائم الأنواع المفهرسة حسب الصفات الشكلية (13 صفة)، تحتوي كل واحدة على الجملة الحرفية و`b` (`species` / `genus`) |
| `/data/name-issues.json` | نتائج مقارنة الأسماء مع GBIF وCatalogue of Life وBSF وقرارات المراجعة البشرية |

يُولَّد `<slug>` من الاسم العلمي بربط اسم الجنس والصفة النوعية وتحت النوعية بشرطات متتالية وبأحرف صغيرة بالكامل. فعلى سبيل المثال، يوافق `Coptotermes formosanus` المُعرّف `coptotermes-formosanus`، ويوافق `Zootermopsis nevadensis nevadensis` المُعرّف `zootermopsis-nevadensis-nevadensis`.

```bash
curl -s https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json
```

## البحث بالاسم

يمثّل `names.json` جدول البحث الكامل عن الأسماء: يُحمَّل مرة واحدة ثم يُبحث فيه محلياً باستخدام المفتاح المُطبَّع. وبما أن الاستضافة الثابتة لا تدعم استعلامات الخادم من نوع `?q=`، فإن هذا الملف يؤدّي دور طبقة الاستعلام.

ترتيب تطبيع المفتاح: Unicode NFKC ← إزالة الفراغات من البداية والنهاية ← طيّ الفراغات المتتالية إلى مسافة واحدة ← التحويل إلى أحرف صغيرة. الأسماء العلمية غير حساسة لحالة الأحرف، أمّا الأسماء الصينية فتُطابَق بأحرفها الأصلية دون تحويل بين المبسّط والتقليدي.

```python
import re
import unicodedata

def normalize(name):
    text = unicodedata.normalize("NFKC", name)
    return re.sub(r"\s+", " ", text).strip().lower()
```

تحمل كل قيمة الحقل `match` بالقيم الموضّحة أدناه:

| `match` | المعنى | الحقول الرئيسية |
| --- | --- | --- |
| `accepted` | اسم مقبول (نوع أو تحت نوع) | `slug` و`rank` و`page` |
| `synonym` | مرادف | `acceptedSlug` و`accepted` |
| `zh` | اسم صيني رسمي | `slug` و`latin` |
| `genus` | جنس | `slug` و`page` |
| `family` | فصيلة | `slug` و`page` |
| `subfamily` | أسرة (تحت فصيلة) | `slug` و`page` |
| `ambiguous` | مفتاح واحد يطابق أكثر من وحدة تصنيفية | `candidates` |

يعني غياب المفتاح أن الاسم غير مُدرج في القائمة المرجعية. وفي حالة `ambiguous` لا يُختار مرشّح واحد تلقائياً، بل تُسرد جميع الاحتمالات في `candidates` ليقرّر المستدعي. فعلى سبيل المثال، يقابل الاسم الصيني نفسه نوعين مختلفين من *Odontotermes* (*Odontotermes amanicus* و*Odontotermes amaniensis*) داخل الموقع.

يضم جدول البحث أيضاً نوعين من المتغيرات: الاسم العلمي مع اسم المؤلف (مثل `coptotermes formosanus shiraki, 1909`)، والصيغة دون أقواس تحت الجنس (مثل `coptotermes changtaiensis` لمطابقة `Coptotermes (Polycrinitermes) changtaiensis`).

## سجل النوع

يحتوي `/api/v1/species/<slug>.json` على جميع حقول النوع أو تحت النوع:

| الحقل | الوصف |
| --- | --- |
| `apiVersion` و`version` | إصدار الواجهة وإصدار البيانات |
| `latin` و`zh` و`rank` | الاسم العلمي اللاتيني والاسم الصيني الرسمي والمرتبة (`species` أو `subspecies`) |
| `authorship` | اسم الواصف والسنة |
| `isTypeSpecies` | ما إذا كان نوعاً نموذجياً |
| `typeLocality` | الموطن النموذجي |
| `classification` | المستويات الأربعة `clade` و`family` و`subfamily` و`genus`، يحتوي كل منها على `id` و`latin` و`zh`؛ وعند غياب الأسرة يكون `subfamily` مساوياً لـ `null` |
| `distribution` | التوزيع الجغرافي بثلاث لغات (`zh` و`en` و`es`)؛ متاح على مستوى النوع فقط. تُستبدَل أسماء المواقع في `es` بالإسبانية وفق `_data/place_names_es.yml` مع إبقاء بقية النص بالإنجليزية |
| `morphology` | الصفات الشكلية المهيكلة: `basis` (`species` / `genus`) و`status` و`castes` (الجندي/العامل/المجنّح/الحورية ← جمل حرفية للرأس وقرون الاستشعار وغيرها) و`diagnosis` و`source`؛ كائن فارغ عند غياب المصدر |
| `synonyms` | مصفوفة المرادفات وتشمل `asPublished` و`name` و`authorship` و`reference` و`note` و`typeLocality` و`localityAlignment` |
| `subspecies` | مصفوفة تحت الأنواع؛ متاحة على مستوى النوع فقط |
| `parent` | حقول `latin` و`zh` و`slug` للنوع الأصل؛ متاحة على مستوى تحت النوع فقط |
| `authorityChecks` | بنود الاختلاف بين هذا الاسم وGBIF / CoL / BSF؛ تظهر فقط عند وجود اختلاف |
| `authorityReview` | سجل القرار البشري؛ يظهر فقط عند وجود سجل |
| `pageUrl` و`apiUrl` | رابط الصفحة المقروءة بشرياً ورابط واجهة API المقابل |

يشير `reference` إلى رقم صفحة المرجع الأصلي، ويشير `asPublished` إلى الصيغة الأصلية في القائمة، بينما يوضّح `localityAlignment` ما إذا كان الموطن النموذجي للمرادف مطابقاً للاسم المقبول.

## سجل الجنس

يقدّم `/api/v1/genus/<slug>.json` تفاصيل أعضاء جنس واحد لاستعلامات مثل «ما الأنواع التي يضمّها هذا الجنس وأين تنتشر؟». يُشتقّ `slug` الجنس من اسم الجنس بأحرف صغيرة، مثل `Amitermes` ← `amitermes`.

| الحقل | الوصف |
| --- | --- |
| `latin` و`zh` و`slug` | اسم الجنس والاسم الصيني للجنس والمُعرّف اللطيف |
| `classification` | المستويات الأربعة `clade` و`family` و`subfamily` و`genus` |
| `counts` | عدد الأنواع وتحت الأنواع في هذا الجنس |
| `members` | مصفوفة الأعضاء، تتضمن `latin` و`zh` و`rank` و`authorship` و`distribution` (على مستوى النوع فقط) و`slug` و`pageUrl` |
| `pageUrl` و`apiUrl` | رابط صفحة الجنس ورابط واجهة API |

## فهرس التصنيف

يعرض `/api/v1/taxonomy.json` الأفرع التطورية والفصائل والأُسر والأجناس وإحصاءاتها، وهو مناسب لبناء القوائم المنسدلة والمرشّحات وجداول الإحصاء. ولا تُكرَّر تفاصيل مستوى النوع داخله إذ تقتصر على سجلات الأنواع المستقلة.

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

## اختلافات التسمية

يمثّل `/data/name-issues.json` النسخة العامة المنشورة في الموقع لنتائج المقارنة بين أسماء الموقع وGBIF وCatalogue of Life وBlattodea Species File؛ إذ يضم كل سجل حقولاً مثل `source` و`group` و`kind` و`theirs` و`accepted` و`match` و`note`؛ بينما يسجّل `synonym_pairs` أزواج المرادفات عبر قواعد البيانات، ويجمّع `species_authority` المرادفات الخارجية تحت كل اسم مقبول.

## أمثلة برمجية

### Python

```python
import json
import urllib.request

base = "https://termite-extant-isoptera.org/api/v1"
names = json.load(urllib.request.urlopen(base + "/names.json"))
hit = names.get("coptotermes formosanus")

if hit and hit["match"] == "accepted":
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

لجلب سجل واحد مباشرةً باستخدام `slug`:

```text
let
    Source = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json")),
    Synonyms = Source[synonyms]
in
    Synonyms
```

للبحث بالاسم: حمّل `names.json` أولاً ثم استخرج المفتاح عبر `Record.Field`.

```text
let
    Names = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/names.json")),
    Hit = Record.Field(Names, "coptotermes formosanus")
in
    Hit
```

عند تنظيف البيانات بالجملة يكفي تنزيل `names.json` مرة واحدة وتحويله محلياً إلى جدول لربطه بعمود الأسماء لديك، بدلاً من إرسال طلب لكل سجل على حدة.

### curl و jq

```bash
curl -s https://termite-extant-isoptera.org/api/v1/names.json \
  | jq '.["termes errabundus"]'
```

## الإصدارات والاستشهاد

قيمة `apiVersion` هي `1`. إضافة حقول جديدة لا تغيّر الإصدار؛ أمّا حذف الحقول أو تغيير الدلالات فيستدعي إطلاق `/api/v2/` مع الإبقاء على `v1`. يتحدّث إصدار البيانات مع كل إصدار للقائمة المرجعية، ويُبيّن `dateModified` في `index.json` تاريخ آخر تعديل.

عند الاستشهاد بهذه الواجهة أو بياناتها يُستخدم DOI إصدار مجموعة البيانات:

> 班奈特格林. قائمة مقارنة الأسماء العلمية اللاتينية والصينية الرسمية لتحت رتبة متساوية الأجنحة الحية (النمل الأبيض) (إصدار {{ site.dataset.version }}). Zenodo. https://doi.org/{{ site.dataset.doi }}

{% if site.dataset.checklistbank_url %}<p>هذه القائمة مستضافة بالتزامن على ChecklistBank (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>)، ويمكن أيضاً الاستعلام عن بياناتها الوصفية عبر واجهة ChecklistBank API القياسية: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>. يشير مُعرّف المفهوم DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> دائماً إلى أحدث إصدار، ويوافق DOI هذا الإصدار <code>{{ site.dataset.checklistbank_version_doi }}</code> لقطة الاستيراد بتاريخ {{ site.dataset.checklistbank_version_date }}.</p>{% endif %}

الرخصة هي [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): يُسمح بالنسخ والتوزيع والتعديل مع ذكر المؤلف والمصدر.

## الأخطاء والقيود

- يُعيد الـ `slug` غير الموجود صفحة 404 الخاصة بـ GitHub Pages (بصيغة HTML) وليست JSON؛ لذا يجب التحقّق عبر رمز حالة HTTP.
- لا توفّر الواجهة بحثاً تقريبياً أو بحثاً بنظام Pinyin أو بحثاً نصياً شاملاً؛ بل تُجرى هذه العمليات في صفحة البحث داخل الموقع.
- تغطي مطابقة الأسماء التهجئات المُدرجة في القائمة فقط دون تصحيح إملائي أو توسيع تلقائي لقواعد المرادفات.
- يبلغ حجم `names.json` غير المضغوط نحو 2.9 MB ويُنقل مضغوطاً عبر gzip؛ يُنصَح بتحميله مرة واحدة فقط في مهام المعالجة المجمّعة.
