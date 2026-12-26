---
layout: default
title: "API v1: Statische JSON-Schnittstelle der Checkliste"
description: "JSON-Schnittstelle für die Checkliste der rezenten Isoptera nach wissenschaftlichem Namen, chinesischem Namen, Synonym, Gattungs- oder Familienname: Nachschlagetabelle, Taxonomie-Hierarchie und 3089 Artendatensätze; statisch gehostet, CORS-fähig, ohne API-Schlüssel."
lang: de
author: 班奈特格林
date: 2026-11-26
version: 2026.12.11
keywords: [Termiten, Isoptera, API, JSON, wissenschaftlicher Name, chinesischer Name, Taxonomie]
permalink: /de/api/
single_lang: true
---

# API v1

Schreibgeschützte JSON-Schnittstelle der Checkliste zum Abruf von Daten nach Name, taxonomischer Hierarchie oder Slug. Die Dateien werden zur Build-Zeit erzeugt und direkt über GitHub Pages ohne Anwendungsserver ausgeliefert.

- Basis-URL: `https://termite-extant-isoptera.org/api/v1/`
- Version: `{{ site.dataset.version }}`, identisch mit der Datensatzversion der Checkliste
- Lizenz: CC BY 4.0, Zitierweise siehe unten
- Authentifizierung: keine; Antworten enthalten `Access-Control-Allow-Origin: *` und können direkt aus dem Browser abgefragt werden
- Caching: über GitHub Pages CDN mit `Cache-Control: max-age=600`

## Endpunkte

| URL | Inhalt |
| --- | --- |
| `/api/v1/index.json` | Version, Lizenz, Zitierformat, Liste der Endpunkte und Zuordnungssemantik |
| `/api/v1/names.json` | Nachschlagetabelle Name → Taxon mit akzeptierten Namen, Synonymen, chinesischen Namen, Gattungen, Familien und Unterfamilien |
| `/api/v1/taxonomy.json` | Hierarchie und Anzahlen (Klade → Familie → Unterfamilie / Gattung), ohne Arteinträge |
| `/api/v1/species/<slug>.json` | Vollständiger Datensatz einer einzelnen Art oder Unterart, insgesamt 3089 Dateien |
| `/api/v1/genus/<slug>.json` | Mitglieder einer einzelnen Gattung (Arten und Unterarten) inkl. Verbreitung, insgesamt 326 Dateien |
| `/api/v1/morphology/<trait>.json` | Nach morphologischen Merkmalen indizierte Artenliste (13 Merkmale), jeweils mit Originaltext und `b` (`species` / `genus`) |
| `/data/name-issues.json` | Namensabgleich mit GBIF, Catalogue of Life und BSF inkl. manueller Entscheidungen |

`<slug>` wird aus dem wissenschaftlichen Namen gebildet: Gattungsname, Art- und ggf. Unterartepitheton in Kleinbuchstaben, durch Bindestriche verbunden. Beispiel: `Coptotermes formosanus` → `coptotermes-formosanus`, `Zootermopsis nevadensis nevadensis` → `zootermopsis-nevadensis-nevadensis`.

```bash
curl -s https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json
```

## Namenssuche

`names.json` ist die vollständige Nachschlagetabelle: einmal herunterladen und lokal anhand des normalisierten Schlüssels abfragen. Da beim statischen Hosting keine serverseitigen `?q=`-Abfragen möglich sind, übernimmt diese Datei die Rolle der Suchschicht.

Normalisierungsreihenfolge der Schlüssel: Unicode NFKC → führende und abschließende Leerzeichen entfernen → aufeinanderfolgende Leerzeichen zu einem einzelnen Leerzeichen zusammenfassen → Kleinschreibung. Wissenschaftliche Namen sind nicht groß-/kleinschreibungssensitiv. Chinesische Namen werden exakt zeichenweise abgeglichen (keine Umwandlung zwischen Kurz- und Langzeichen).

```python
import re
import unicodedata

def normalize(name):
    text = unicodedata.normalize("NFKC", name)
    return re.sub(r"\s+", " ", text).strip().lower()
```

Jeder Wert enthält das Feld `match` mit folgenden möglichen Werten:

| `match` | Bedeutung | Wichtige Felder |
| --- | --- | --- |
| `accepted` | Akzeptierter Name (Art oder Unterart) | `slug`, `rank`, `page` |
| `synonym` | Synonym | `acceptedSlug`, `accepted` |
| `zh` | Chinesischer Standardname | `slug`, `latin` |
| `genus` | Gattung | `slug`, `page` |
| `family` | Familie | `slug`, `page` |
| `subfamily` | Unterfamilie | `slug`, `page` |
| `ambiguous` | Derselbe Schlüssel trifft mehrere Taxa | `candidates` |

Fehlt ein Schlüssel, ist der Name in der Checkliste nicht enthalten. Bei `ambiguous` wird nicht eigenmächtig ausgewählt: `candidates` listet alle Treffer auf, sodass der Aufrufer entscheiden kann. Der chinesische Name „阿马尼“ entspricht beispielsweise zwei verschiedenen *Odontotermes*-Arten (*Odontotermes amanicus* und *Odontotermes amaniensis*) und ist eine tatsächlich vorhandene Mehrdeutigkeit auf der Website.

Die Nachschlagetabelle enthält zudem zwei Varianten: wissenschaftliche Namen mit Autor (z. B. `coptotermes formosanus shiraki, 1909`) sowie Schreibweisen ohne Untergattungsklammern (z. B. trifft `coptotermes changtaiensis` auf `Coptotermes (Polycrinitermes) changtaiensis`).

## Artendatensatz

`/api/v1/species/<slug>.json` enthält alle Felder einer Art oder Unterart:

| Feld | Beschreibung |
| --- | --- |
| `apiVersion`, `version` | Schnittstellen- und Datensatzversion |
| `latin`, `zh`, `rank` | Wissenschaftlicher Name, chinesischer Standardname, Rang (`species` oder `subspecies`) |
| `authorship` | Autor und Jahr |
| `isTypeSpecies` | Ob es sich um die Typusart handelt |
| `typeLocality` | Typusfundort |
| `classification` | Vier Ebenen (`clade`, `family`, `subfamily`, `genus`), jeweils mit `id`, `latin`, `zh`; ohne Unterfamilie ist `subfamily` gleich `null` |
| `distribution` | Verbreitung in drei Sprachen (`zh`, `en`, `es`); nur auf Artebene vorhanden. In `es` werden Ortsnamen über `_data/place_names_es.yml` ins Spanische übertragen, übrige Textteile bleiben englisch |
| `morphology` | Strukturierte morphologische Merkmale: `basis` (`species` / `genus`), `status`, `castes` (Soldat/Arbeiter/Geflügelter/Nymphe → wörtliche Sätze zu Kopf, Fühlern usw.), `diagnosis`, `source`; ohne Quelle ein leeres Objekt |
| `synonyms` | Array der Synonyme mit `asPublished`, `name`, `authorship`, `reference`, `note`, `typeLocality`, `localityAlignment` |
| `subspecies` | Array der Unterarten, nur auf Artebene vorhanden |
| `parent` | `latin`, `zh`, `slug` der übergeordneten Art; nur bei Unterarten vorhanden |
| `authorityChecks` | Abweichungen gegenüber GBIF / CoL / BSF; nur vorhanden, wenn Abweichungen bestehen |
| `authorityReview` | Manuelle Prüfentscheidungen; nur vorhanden, wenn ein Eintrag vorliegt |
| `pageUrl`, `apiUrl` | Zugehörige HTML-Seite und API-URL |

`reference` gibt die Seitenzahl der Originalpublikation an, `asPublished` die ursprüngliche Schreibweise in der Checkliste. `localityAlignment` zeigt an, ob der Typusfundort des Synonyms mit dem des akzeptierten Namens übereinstimmt.

## Gattungsdatensatz

`/api/v1/genus/<slug>.json` enthält die Mitglieder einer Gattung für Abfragen wie „Welche Arten gehören zu einer Gattung und wo kommen sie vor?“. Der Gattungs-Slug ist der Gattungsname in Kleinbuchstaben, z. B. `Amitermes` → `amitermes`.

| Feld | Beschreibung |
| --- | --- |
| `latin`, `zh`, `slug` | Gattungsname, chinesischer Gattungsname, Slug |
| `classification` | Vier Ebenen: `clade`, `family`, `subfamily`, `genus` |
| `counts` | Anzahl der Arten und Unterarten in dieser Gattung |
| `members` | Array der Mitglieder mit jeweils `latin`, `zh`, `rank`, `authorship`, `distribution` (nur Artebene), `slug`, `pageUrl` |
| `pageUrl`, `apiUrl` | Gattungsseite und API-URL |

## Taxonomie-Index

`/api/v1/taxonomy.json` liefert Kladen, Familien, Unterfamilien und Gattungen samt Anzahlen – geeignet für Dropdowns, Filter oder Übersichtstabellen. Arteinträge stehen nur in den jeweiligen Artendatensätzen und werden hier nicht wiederholt.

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

## Namensabweichungen

`/data/name-issues.json` ist die öffentliche Kopie des Abgleichs der Website-Namen mit GBIF, Catalogue of Life und Blattodea Species File: Jeder Eintrag enthält Felder wie `source`, `group`, `kind`, `theirs`, `accepted`, `match`, `note`; `synonym_pairs` erfasst datenbankübergreifende Synonympaare und `species_authority` bündelt externe Synonyme pro akzeptiertem Namen.

## Codebeispiele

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

Einen einzelnen Datensatz direkt per Slug abrufen:

```text
let
    Source = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json")),
    Synonyms = Source[synonyms]
in
    Synonyms
```

Nach Namen suchen: Zuerst `names.json` laden und dann per `Record.Field` auf den Schlüssel zugreifen.

```text
let
    Names = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/names.json")),
    Hit = Record.Field(Names, "coptotermes formosanus")
in
    Hit
```

Für Stapelverarbeitungen sollte `names.json` nur einmal heruntergeladen, lokal in eine Tabelle umgewandelt und mit der eigenen Namensspalte verknüpft werden – bitte nicht einzeln abfragen.

### curl und jq

```bash
curl -s https://termite-extant-isoptera.org/api/v1/names.json \
  | jq '.["termes errabundus"]'
```

## Versionierung und Zitierweise

`apiVersion` ist `1`. Neue Felder ändern die Version nicht; beim Entfernen von Feldern oder bei Bedeutungsänderungen wird `/api/v2/` eingeführt und v1 bleibt erhalten. Die Datensatzversion wird bei jeder Veröffentlichung der Checkliste aktualisiert; `dateModified` in `index.json` nennt das Datum der letzten Änderung.

Zitieren Sie diese Schnittstelle oder die Daten mit der DOI der Datensatzversion:

> 班奈特格林. 现存等翅下目（白蚁）拉丁学名—中文正名对照名录（{{ site.dataset.version }} 版）. Zenodo. https://doi.org/{{ site.dataset.doi }}

{% if site.dataset.checklistbank_url %}<p>Diese Checkliste wird zeitgleich auf ChecklistBank gehostet (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>); ihre Metadaten sind auch über die Standard-API von ChecklistBank abrufbar: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>. Die Konzept-DOI <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> verweist stets auf die neueste Version, die Versions-DOI <code>{{ site.dataset.checklistbank_version_doi }}</code> auf den Import-Snapshot vom {{ site.dataset.checklistbank_version_date }}.</p>{% endif %}

Lizenz: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — Vervielfältigung, Verbreitung und Bearbeitung sind mit Nennung von Autor und Quelle zulässig.

## Fehler und Einschränkungen

- Nicht vorhandene Slugs liefern die HTML-404-Seite von GitHub Pages statt JSON; Aufrufer sollten den HTTP-Statuscode prüfen.
- Die Schnittstelle bietet keine unscharfe Suche, Pinyin-Suche oder Volltextsuche; diese stehen auf der Suchseite der Website zur Verfügung.
- Der Namensabgleich deckt nur die in der Checkliste geführten Schreibweisen ab; es erfolgt keine Rechtschreibkorrektur und keine automatische Erweiterung über Synonymdatenbanken.
- `names.json` ist unkomprimiert etwa 2,9 MB groß; per HTTP wird es gzip-komprimiert ausgeliefert. Bei Massenabfragen bitte nur einmal laden.
