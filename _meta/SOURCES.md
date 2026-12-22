# Source Archive Spec
> Rule: archive before claiming facts (name/synonym/dist/year/taxonomy/stats/term/img license).
- Layers: `_unpublished/文库/`=fulltext (gitignored); `.sources/`=ledger (tracked: meta+verbatim quote+locator+`used_in`).
- Existing library IDs: books `S0001`–`S0005`, papers `S0006`–`S0017` (9 fulltext; `S0010`/`S0011` abs only; `S0012` no fulltext). Reuse ID; `locator`: `p. 412 / 0401-0600.txt`.

## 1. Archive vs Skip
- **Must**: fetched web/PDF/HTML; API fields written to `_data/`/`_species/`/posts (OpenAlex/Crossref/GBIF/CoL/BSF/BHL/Zenodo); local PDF/docx/xlsx/md/json/txt; user/Issue evidence URLs.
- **Skip**: builds/templates/CSS/diff/`_tools/*.py`; uncited search lists; existing sources (`canonical_key` auto-merges).

## 2. Schema
| field | rule |
| --- | --- |
| `title` | verbatim original (translation in `notes`) |
| `source_type` | `web`/`paper`/`book`/`report`/`dataset`/`database`/`file`/`other` |
| `reliability` | `primary`/`peer_reviewed`/`official`/`reference`/`secondary`/`unverified` |
| `url`/`doi`/`file_path` | ≥1; repo-rel path for local (auto sha256) |
| `authors`/`year`/`publisher`/`lang`/`license` | fill if known (`unknown` if license unclear) |
| `evidence` | verbatim quotes (`MAX_QUOTE=1200`), `{quote,locator,note}` |
| `used_in` | repo-rel paths (≥1) |
| `notes` | exclusions/conflicts/abs-only |

## 3. Commands (Windows: `_tmp/`, never `/tmp`)
```bash
python _tools/sources.py add --json _tmp/sources-task.json
python _tools/sources.py check --strict
python _tools/sources.py list
python _tools/sources.py import-library   # idempotent, after library rebuild/chunk
```
Payload: `[{"title":"...","source_type":"paper","reliability":"peer_reviewed","doi":"10.1038/...","year":2024,"retrieved_via":"pdf_extract_text","evidence":[{"quote":"...","locator":"p.4 ¶2","note":"..."}],"used_in":["_posts/...md"]}]`

## 4. Fulltext Ingest (`library-add`)
```bash
python _tools/sources.py library-add --file <pdf> --title "<orig>" --kind paper --reliability peer_reviewed --doi <doi> --year <yr> --lang en --authors "A; B" --used-in "<path>"
# text: --text _tmp/paper.txt --no-copy --kind paper (JATS XML supported)
```
- Stores `_unpublished/文库/<slug>/`: `full.txt` (>200k chars → `part-001.txt`…) + `source/<orig>` + `manifest.json`.
- `--doi`/`--url` sets `canonical_key`. Paywall/403/abs-only: `notes: access: blocked，仅有摘要`. Separate preprint & published (`notes` cross-ref). Verify PDF text vs publisher before formal cite.

## 5. Vault Backup (`.library-vault/`)
`python _tools/library_vault.py pack | info | verify | unpack --target _tmp/vrestore`
- Key: `LIBRARY_VAULT_KEY` or `--key-file` (default `_tmp/vault.key`, gitignored). **Never commit key.** `pack` is deterministic; re-run & commit `.library-vault/` after library updates.

## 6. Inline Citations
- Markdown: `<!-- src:S0001 -->` (1 id per comment; place side-by-side for multiple).
- Binary (docx/pptx): end section listing `Sxxxx`+title+URL/DOI, add to `used_in`.
- Legacy `[12]`: do not renumber; note mapping in `notes`.

## 7. Red Lines & Check
1. No fabricated title/author/year/DOI/URL/page/quote; never archive unopened pages.
2. Verbatim quotes only; paraphrases in `notes` labeled `转述`.
3. Fulltext → `_unpublished/文库/` only; `.sources/`=meta+quotes only; no full web/CNKI/Google Books dumps.
4. Blocked/unreadable → mark `access: blocked，仅有摘要`.
5. Unreliable sources logged as `reliability: unverified` + reason in `notes`.
6. `used_in` must actually contain the claim.
7. Run `python _tools/sources.py check --strict` before finishing (fix errors; `[W001]`/`[W004]` explainable).
