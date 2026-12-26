---
layout: default
title: "API v1: interface JSON estática da lista"
description: "Interface JSON para consultar a lista de Isoptera viventes por nome científico em latim, nome em chinês, sinônimo, gênero ou família: tabela de consulta de nomes, hierarquia taxonômica e 3089 registros de espécies; hospedagem estática, CORS habilitado, sem necessidade de chave."
lang: pt
author: 班奈特格林
date: 2026-11-26
version: 2026.12.11
keywords: [térmitas, Isoptera, API, JSON, nome científico, taxonomia]
permalink: /pt/api/
single_lang: true
---

# API v1

Interface JSON somente leitura da lista taxonômica, permitindo consultar dados por nome, hierarquia taxonômica ou slug. Os arquivos são gerados em tempo de compilação e servidos diretamente pelo GitHub Pages, sem servidor de aplicação.

- URL base: `https://termite-extant-isoptera.org/api/v1/`
- Versão: `{{ site.dataset.version }}`, idêntica à versão dos dados da lista
- Licença: CC BY 4.0 (formato de citação abaixo)
- Autenticação: nenhuma; as respostas incluem `Access-Control-Allow-Origin: *`, permitindo leitura direta entre domínios pelo navegador
- Cache: servido pela CDN do GitHub Pages com `Cache-Control: max-age=600`

## Endpoints

| URL | Conteúdo |
| --- | --- |
| `/api/v1/index.json` | Versão, licença, formato de citação, lista de endpoints e semântica de correspondência |
| `/api/v1/names.json` | Tabela de consulta nome → táxon, incluindo nomes aceitos, sinônimos, nomes em chinês, gêneros, famílias e subfamílias |
| `/api/v1/taxonomy.json` | Hierarquia e contagens clado → família → subfamília / gênero, sem detalhes em nível de espécie |
| `/api/v1/species/<slug>.json` | Registro completo de uma única espécie ou subespécie (3089 arquivos) |
| `/api/v1/genus/<slug>.json` | Lista de membros (espécies e subespécies) de um único gênero com suas distribuições (326 arquivos) |
| `/api/v1/morphology/<trait>.json` | Lista de espécies indexadas por característica morfológica (13 características), cada item com frase literal e `b` (species / genus) |
| `/data/name-issues.json` | Comparação de nomes com GBIF, Catalogue of Life e BSF, além de revisões manuais |

O `<slug>` é gerado a partir do nome científico: gênero, epíteto específico e epíteto subespecífico unidos por hífen em letras minúsculas. Por exemplo, `Coptotermes formosanus` corresponde a `coptotermes-formosanus`, e `Zootermopsis nevadensis nevadensis` a `zootermopsis-nevadensis-nevadensis`.

```bash
curl -s https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json
```

## Consulta de nomes

`names.json` é a tabela completa de consulta de nomes: baixe-a uma vez e consulte localmente usando a chave normalizada. Como a hospedagem estática não oferece consulta no servidor via `?q=`, este arquivo atua como camada de busca.

Ordem de normalização da chave: Unicode NFKC → remoção de espaços iniciais/finais → colapso de espaços consecutivos em um único espaço → conversão para minúsculas. Nomes científicos não diferenciam maiúsculas de minúsculas. Nomes em chinês são comparados exatamente pelos caracteres originais, sem conversão entre simplificado e tradicional.

```python
import re
import unicodedata

def normalize(name):
    text = unicodedata.normalize("NFKC", name)
    return re.sub(r"\s+", " ", text).strip().lower()
```

Cada valor possui o campo `match`, com os seguintes valores possíveis:

| `match` | Significado | Campos principais |
| --- | --- | --- |
| `accepted` | Nome aceito (espécie ou subespécie) | `slug`, `rank`, `page` |
| `synonym` | Sinônimo | `acceptedSlug`, `accepted` |
| `zh` | Nome padrão em chinês | `slug`, `latin` |
| `genus` | Gênero | `slug`, `page` |
| `family` | Família | `slug`, `page` |
| `subfamily` | Subfamília | `slug`, `page` |
| `ambiguous` | A mesma chave corresponde a mais de um táxon | `candidates` |

A ausência da chave indica que o nome não consta na lista. `ambiguous` não escolhe automaticamente um resultado: `candidates` lista todos os candidatos para que o chamador decida. O nome em chinês «阿马尼» corresponde simultaneamente a duas espécies (*Odontotermes amanicus* e *Odontotermes amaniensis*), sendo um homônimo real no site.

A tabela também inclui duas variantes: nome científico com autoria (ex.: `coptotermes formosanus shiraki, 1909`) e forma sem parênteses de subgênero (ex.: `coptotermes changtaiensis` encontra `Coptotermes (Polycrinitermes) changtaiensis`).

## Registro de espécie

`/api/v1/species/<slug>.json` contém todos os campos de uma espécie ou subespécie:

| Campo | Descrição |
| --- | --- |
| `apiVersion`, `version` | Versão da interface e versão dos dados |
| `latin`, `zh`, `rank` | Nome científico, nome em chinês e categoria taxonômica (`species` ou `subspecies`) |
| `authorship` | Autor e ano |
| `isTypeSpecies` | Indica se é espécie-tipo |
| `typeLocality` | Localidade-tipo |
| `classification` | Quatro níveis (`clade`, `family`, `subfamily`, `genus`), cada um com `id`, `latin` e `zh`; `subfamily` é `null` quando não há subfamília |
| `distribution` | Distribuição em três idiomas (`zh`, `en`, `es`), presente apenas em nível de espécie. Em `es`, os topônimos são traduzidos conforme `_data/place_names_es.yml`, mantendo o restante em inglês |
| `morphology` | Caracteres morfológicos estruturados: `basis` (`species` / `genus`), `status`, `castes` (soldado/operário/alado/ninfa → frases literais sobre cabeça, antenas etc.), `diagnosis`, `source`; objeto vazio quando sem fonte |
| `synonyms` | Matriz de sinônimos com `asPublished`, `name`, `authorship`, `reference`, `note`, `typeLocality`, `localityAlignment` |
| `subspecies` | Matriz de subespécies, presente apenas em nível de espécie |
| `parent` | `latin`, `zh` e `slug` da espécie parental; presente apenas em subespécies |
| `authorityChecks` | Itens de divergência frente a GBIF / CoL / BSF; presente apenas quando há divergências |
| `authorityReview` | Registro de revisão manual; presente apenas quando existente |
| `pageUrl`, `apiUrl` | Endereços da página legível por humanos e da API correspondentes |

`reference` é a página da publicação original e `asPublished` é a grafia original na lista. `localityAlignment` indica se a localidade-tipo do sinônimo coincide com a do nome aceito.

## Registro de gênero

`/api/v1/genus/<slug>.json` fornece os membros de um gênero, útil para consultas do tipo «quais espécies pertencem a este gênero e onde ocorrem». O slug do gênero é seu nome em minúsculas (ex.: `Amitermes` → `amitermes`).

| Campo | Descrição |
| --- | --- |
| `latin`, `zh`, `slug` | Nome do gênero, nome em chinês e slug |
| `classification` | Quatro níveis (`clade`, `family`, `subfamily`, `genus`) |
| `counts` | Contagens de espécies e subespécies do gênero |
| `members` | Matriz de membros, cada um com `latin`, `zh`, `rank`, `authorship`, `distribution` (apenas espécies), `slug`, `pageUrl` |
| `pageUrl`, `apiUrl` | Endereços da página do gênero e da API |

## Índice taxonômico

`/api/v1/taxonomy.json` fornece clados, famílias, subfamílias, gêneros e suas contagens, adequado para menus suspensos, filtros ou tabelas estatísticas. Detalhes de espécies ficam apenas em seus respectivos registros de espécie, sem repetição no índice taxonômico.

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

## Divergências nomenclaturais

`/data/name-issues.json` é a cópia pública existente no site registrando as comparações entre os nomes deste site e GBIF, Catalogue of Life e Blattodea Species File: cada item contém `source`, `group`, `kind`, `theirs`, `accepted`, `match`, `note` etc.; `synonym_pairs` registra pares de sinônimos entre bases e `species_authority` reúne sinônimos externos por nome aceito.

## Exemplos de código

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

Buscar um registro diretamente pelo slug:

```text
let
    Source = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/species/coptotermes-formosanus.json")),
    Synonyms = Source[synonyms]
in
    Synonyms
```

Consultar por nome: baixe `names.json` primeiro e use `Record.Field` para acessar a chave.

```text
let
    Names = Json.Document(Web.Contents("https://termite-extant-isoptera.org/api/v1/names.json")),
    Hit = Record.Field(Names, "coptotermes formosanus")
in
    Hit
```

Para padronização em lote, baixe `names.json` apenas uma vez, converta-o localmente em tabela e faça a junção com sua própria coluna de nomes — não envie requisições individuais em série.

### curl e jq

```bash
curl -s https://termite-extant-isoptera.org/api/v1/names.json \
  | jq '.["termes errabundus"]'
```

## Versões e citação

`apiVersion` é `1`. Novos campos não alteram a versão; remoções ou mudanças semânticas usarão `/api/v2/`, mantendo a v1. A versão dos dados acompanha cada publicação da lista, e `dateModified` em `index.json` indica a data da última alteração.

Ao citar esta interface ou os dados, utilize o DOI da versão do conjunto de dados:

> 班奈特格林. Lista comparativa de nomes científicos em latim e nomes em chinês de Isoptera viventes (térmitas) (versão {{ site.dataset.version }}). Zenodo. https://doi.org/{{ site.dataset.doi }}

{% if site.dataset.checklistbank_url %}<p>Esta lista também está hospedada no ChecklistBank (Dataset Key <code>{{ site.dataset.checklistbank_key }}</code>), e seus metadados podem ser consultados pela API padrão do ChecklistBank: <a href="{{ site.dataset.checklistbank_api }}">{{ site.dataset.checklistbank_api }}</a>. O DOI de conceito <a href="https://doi.org/{{ site.dataset.checklistbank_doi }}">{{ site.dataset.checklistbank_doi }}</a> aponta sempre para a versão mais recente; o DOI desta versão, <code>{{ site.dataset.checklistbank_version_doi }}</code>, corresponde ao instantâneo importado em {{ site.dataset.checklistbank_version_date }}.</p>{% endif %}

A licença é [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): cópia, distribuição e adaptação são permitidas mediante atribuição de autoria e fonte.

## Erros e limitações

- Um slug inexistente retorna a página 404 do GitHub Pages (HTML), não JSON; o cliente deve verificar o código de status HTTP.
- A API não oferece busca aproximada, pesquisa por pinyin nem busca em texto completo; essas funções ficam na página de pesquisa do site.
- A correspondência cobre apenas as grafias registradas na lista, sem correção ortográfica nem expansão automática por bases externas de sinônimos.
- `names.json` tem cerca de 2.9 MB descompactado; a transferência HTTP utiliza compressão gzip. Baixe-o apenas uma vez em operações em lote.
