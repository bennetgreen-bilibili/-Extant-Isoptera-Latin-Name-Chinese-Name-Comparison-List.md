---
layout: default
title: "API v1 : JSON statique pour la liste"
description: "Consultez la liste des Isoptera actuels par nom latin, nom chinois, synonyme, genre ou famille : table de correspondance des noms, arbre de classification et 3 089 fiches d'espèces, servis en JSON statique avec CORS et sans clé."
lang: fr
author: 班奈特格林
date: 2026-11-26
version: 2026.12.11
keywords: [termites, Isoptera, API, JSON, taxonomie, nomenclature]
permalink: /fr/api/
single_lang: true
---

# API v1

Accès JSON en lecture seule à la liste par nom, rang taxonomique ou slug. Les fichiers sont générés lors de la compilation et servis directement par GitHub Pages ; aucun serveur applicatif n'est nécessaire.

- URL de base : `https://termite-extant-isoptera.org/api/v1/`
- Version : `{{ site.dataset.version }}`, identique aux données de la liste
- Licence : CC BY 4.0 ; citation ci-dessous
- Authentification : aucune. Les réponses incluent `Access-Control-Allow-Origin: *`, permettant la lecture inter-origines depuis un navigateur
- Mise en cache : CDN GitHub Pages, `Cache-Control: max-age=600`

## Points d'accès

| URL | Contenu |
| --- | --- |
| `/api/v1/index.json` | Version, licence, citation, liste des points d'accès et sémantique de correspondance |
| `/api/v1/names.json` | Table nom → taxon : noms acceptés, synonymes, noms chinois, genres, familles, sous-familles |
| `/api/v1/taxonomy.json` | Hiérarchie des clades, familles, sous-familles et genres avec effectifs ; sans le détail des espèces |
| `/api/v1/species/<slug>.json` | Fiche d'une espèce ou sous-espèce ; 3 089 fichiers |
| `/api/v1/genus/<slug>.json` | Membres d'un genre (espèces et sous-espèces) avec leur répartition ; 326 fichiers |
| `/api/v1/morphology/<trait>.json` | Espèces listées par caractère morphologique (13 caractères), avec phrases originales et `b` (`species` / `genus`) |
| `/data/name-issues.json` | Comparaisons des noms avec GBIF, Catalogue of Life et BSF, plus les décisions manuelles |

`<slug>` est dérivé du nom scientifique : genre, épithète spécifique et épithète subspécifique reliés par des tirets, en minuscules. Par exemple, `Coptotermes formosanus` donne `coptotermes-formosanus`, et `Zootermopsis nevadensis nevadensis` donne `zootermopsis-nevadensis-nevadensis`.

```bash
curl -s https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json
```

## Recherche par nom

`names.json` est la table de correspondance complète. Téléchargez-la une seule fois et interrogez-la localement. L'hébergement statique ne dispose pas d'un point d'accès serveur `?q=` ; ce fichier constitue la couche de requête.

Normalisation des clés, dans l'ordre : Unicode NFKC, suppression des espaces aux extrémités, réduction des espaces internes à un seul espace, conversion en minuscules. Les noms latins sont insensibles à la casse. Les noms chinois correspondent par caractères exacts, sans conversion simplifié/traditionnel.

```python
import re
import unicodedata

def normalize(name):
    text = unicodedata.normalize("NFKC", name)
    return re.sub(r"\s+", " ", text).strip().lower()
```

Chaque valeur possède un champ `match` :

| `match` | Signification | Champs clés |
| --- | --- | --- |
| `accepted` | Nom accepté (espèce ou sous-espèce) | `slug`, `rank`, `page` |
| `synonym` | Synonyme | `acceptedSlug`, `accepted` |
| `zh` | Nom chinois | `slug`, `latin` |
| `genus` | Genre | `slug`, `page` |
| `family` | Famille | `slug`, `page` |
| `subfamily` | Sous-famille | `slug`, `page` |
| `ambiguous` | La clé correspond à plusieurs taxons | `candidates` |

Une clé absente signifie que le nom ne figure pas dans la liste. `ambiguous` ne tranche jamais automatiquement : `candidates` énumère toutes les correspondances et laisse le choix à l'appelant. Le nom chinois 阿马尼 correspond à deux espèces du genre *Odontotermes* ; cet homonyme existe dans les données du site et est signalé sans être masqué.

La table contient également deux variantes orthographiques : le nom scientifique suivi de l'auteur (par exemple `coptotermes formosanus shiraki, 1909`), et le nom sans les parenthèses du sous-genre (de sorte que `coptotermes changtaiensis` renvoie à `Coptotermes (Polycrinitermes) changtaiensis`).

## Fiches d'espèces

`/api/v1/species/<slug>.json` contient tous les champs d'une espèce ou d'une sous-espèce :

| Champ | Description |
| --- | --- |
| `apiVersion`, `version` | Version de l'API et version des données |
| `latin`, `zh`, `rank` | Nom scientifique, nom chinois, rang (`species` ou `subspecies`) |
| `authorship` | Auteur et année |
| `isTypeSpecies` | Indique s'il s'agit de l'espèce type du genre |
| `typeLocality` | Localité type |
| `classification` | `clade`, `family`, `subfamily`, `genus`, chacun avec `id`, `latin` et `zh` ; `subfamily` vaut `null` lorsqu'elle est absente |
| `distribution` | Répartition en `zh`, `en` et `es` ; espèces uniquement. `es` localise les toponymes via `_data/place_names_es.yml` ; les autres termes restent en anglais |
| `morphology` | Morphologie structurée : `basis` (`species` / `genus`), `status`, `castes` (soldat/ouvrier/ailé/nymphe → phrases originales par caractère), `diagnosis`, `source` ; objet vide si aucune source n'est disponible |
| `synonyms` | Tableau avec `asPublished`, `name`, `authorship`, `reference`, `note`, `typeLocality`, `localityAlignment` |
| `subspecies` | Tableau des sous-espèces ; espèces uniquement |
| `parent` | `latin`, `zh`, `slug` de l'espèce parente ; sous-espèces uniquement |
| `authorityChecks` | Entrées de comparaison avec GBIF, CoL et BSF ; présentes uniquement en cas de divergence |
| `authorityReview` | Enregistrement de vérification manuelle ; présent uniquement s'il existe |
| `pageUrl`, `apiUrl` | URL de la page lisible par l'humain et URL de l'API |

`reference` indique la page dans la publication originale ; `asPublished` conserve l'orthographe originale figurant dans la liste. `localityAlignment` précise si la localité type du synonyme correspond à celle du nom accepté.

## Fiches de genres

`/api/v1/genus/<slug>.json` énumère les membres d'un genre ; le slug correspond au nom du genre en minuscules (`Amitermes` → `amitermes`).

| Champ | Signification |
| --- | --- |
| `latin`, `zh`, `slug` | Nom du genre, nom chinois du genre, slug |
| `classification` | `clade`, `family`, `subfamily`, `genus` |
| `counts` | Nombre d'espèces et de sous-espèces dans le genre |
| `members` | Tableau des membres avec `latin`, `zh`, `rank`, `authorship`, `distribution` (espèces uniquement), `slug`, `pageUrl` |
| `pageUrl`, `apiUrl` | URL de la page du genre et URL de l'API |

## Index de classification

`/api/v1/taxonomy.json` énumère les clades, familles, sous-familles et genres avec leurs effectifs. Il est adapté aux menus déroulants, filtres et tableaux récapitulatifs. Le détail des espèces reste dans les fiches individuelles et n'est pas dupliqué ici.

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

## Divergences nomenclaturales

`/data/name-issues.json` est la copie publique des comparaisons entre cette liste et GBIF, Catalogue of Life et Blattodea Species File. Chaque entrée comprend `source`, `group`, `kind`, `theirs`, `accepted`, `match` et `note` ; `synonym_pairs` liste les paires de synonymes inter-bases, et `species_authority` regroupe les synonymes entrants par nom accepté.

## Exemples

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

Récupérer une fiche par slug :

```text
let
    Source = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json")),
    Synonyms = Source[synonyms]
in
    Synonyms
```

Rechercher un nom : récupérer `names.json`, puis lire la clé avec `Record.Field`.

```text
let
    Names = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/names.json")),
    Hit = Record.Field(Names, "coptotermes formosanus")
in
    Hit
```

Pour un traitement par lots, téléchargez `names.json` une seule fois, convertissez-le en table et faites une jointure avec votre colonne de noms. Ne faites pas de requête par ligne.

### curl et jq

```bash
curl -s https://termite-extant-isoptera.org/api/v1/names.json \
  | jq '.["termes errabundus"]'
```

## Versionnage et citation

`apiVersion` vaut `1`. L'ajout de champs conserve la version ; la suppression de champs ou les changements de sémantique passeront sous `/api/v2/` tout en maintenant la v1 disponible. La version des données suit les publications de la liste ; `dateModified` dans `index.json` indique la dernière modification.

Citez l'API ou les données à l'aide du DOI de la version du jeu de données :

> Bennet Green. Checklist of extant Isoptera (termites): Latin scientific names with Chinese standard names, version {{ site.dataset.version }}. Zenodo. https://doi.org/{{ site.dataset.doi }}

{% if site.dataset.checklistbank_url %}<p>La liste est également hébergée sur ChecklistBank (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>), et ses métadonnées peuvent être interrogées via l'API standard de ChecklistBank : <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>. Le DOI de concept <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> pointe toujours vers la dernière version ; le DOI de cette version, <code>{{ site.dataset.checklistbank_version_doi }}</code>, correspond à l'instantané importé le {{ site.dataset.checklistbank_version_date }}.</p>{% endif %}

La licence est [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) : vous pouvez copier, redistribuer et adapter librement, sous réserve d'attribution.

## Erreurs et limites

- Un slug inconnu renvoie la page 404 de GitHub Pages (HTML), et non du JSON. Vérifiez le code de statut HTTP.
- Il n'y a ni correspondance floue, ni recherche pinyin, ni recherche en texte intégral ici ; la page de recherche du site assure ces fonctions.
- La correspondance des noms couvre les graphies enregistrées dans la liste. Elle ne corrige pas les fautes de frappe et n'ajoute pas les synonymes absents des données.
- `names.json` pèse environ 2,9 Mo non compressé ; le transfert HTTP est compressé en gzip. Téléchargez-le une seule fois pour les traitements par lots.
