# Corpus Contract

## Stable identities

| Field | Meaning | Rule |
| --- | --- | --- |
| `record_id` | Stable project corpus identity | Create once; never derive future identity from a mutable filename or title. |
| `source_type` | Material class | One of `paper`, `patent`, `standard`, `report`, `dataset`, `other`. |
| `canonical_id` | External normalized identity | Prefer lowercase DOI without URL prefix; patent family ID for patents; approved stable ID otherwise. |
| `zotero_item_key` | Zotero database identity | Eight-character key; not a citation key. |
| `bibtex_key` | Text citation identity | Zotero/Better BibTeX citation key; do not hand-maintain in `.bib`. |
| `attachment_key` | Primary Zotero full-text attachment identity | Keep separate from the parent item key; supplementary/version attachments use the acquisition ledger. |
| `fulltext_asset_id` | Approved external immutable full-text identity | Use when the primary full text intentionally remains outside Zotero. |
| `card_path` | Local evidence-card path | Relative to project root when practical. |

Recommended `record_id` forms are `PAPER-0001`, `PATENT-0001`, `STD-0001`, or an established project convention. Preserve an existing stable Paper ID system.

## Status model

Use only these forward states:

```text
candidate
screened-in
metadata-verified
zotero-linked
fulltext-ready
analyzed
matrix-ready
cited
```

Use `screened-out`, `blocked`, or `superseded` as terminal/exception states with `status_note` populated.

Minimum evidence for transitions:

| Target state | Required evidence |
| --- | --- |
| `screened-in` | Recorded inclusion decision against frozen criteria. |
| `metadata-verified` | Canonical ID and core bibliographic fields checked against an authoritative source. |
| `zotero-linked` | Zotero item key read back from the intended collection. |
| `fulltext-ready` | Correct readable version, source, and SHA-256 recorded; primary `attachment_key` or `fulltext_asset_id` resolves. |
| `analyzed` | Page-traceable evidence card exists and passed its own quality gate. |
| `matrix-ready` | Required comparison fields are populated or explicitly unknown. |
| `cited` | Citation key appears in the approved claim map or draft and in generated bibliography output. |

## First-pilot readiness

Default to five records. A project may set another batch size before import. The first pilot is ready for evidence-card analysis when:

- every pilot record is `fulltext-ready` or later;
- canonical identifiers have no unresolved collisions;
- Zotero item keys and either primary attachment keys or approved external asset IDs were read back/resolved;
- the frozen import batch reconciles planned and actual records;
- each PDF/full text has lawful provenance, correct-version confirmation, and SHA-256;
- the registry validator passes with the required status/count gate.
- the analysis-ready cross-check proves every ready registry row resolves to exactly one matching primary full-text acquisition row with the same SHA-256 and attachment/asset identity.

Do not call this `corpus complete`, `analyzed`, or `matrix-ready`.

## Role and tag authority

The registry `role` field is the project-processing role authority. When Zotero needs the same classification, derive exactly one `role:<role>` tag during a governed sync. Do not also store `role:*` inside registry `project_tags`; a conflict must stop the sync.

The primary full text is identified by `attachment_key` or `fulltext_asset_id`. Additional versions, supplementary files, datasets, and appendices use separate rows in `fulltext-acquisition-ledger.csv` with `material_role` and their own hashes. Do not concatenate multiple Zotero keys into one registry cell.

## Controlled tags

Use namespaced tags:

- `project:<stable-project-id>`
- `topic:<normalized-topic>`
- `method:<recognized-method>`
- `role:<method-source|validation-source|data-source|review|prior-art|background>`
- `status:<fulltext-needed|metadata-review|ready|analyzed|cited>`
- `evidence:<abstract-only|fulltext|page-verified>`
- `risk:<low|medium|high>`

Collections express project or corpus membership. Tags express cross-cutting properties. The registry stores `role` separately and derives the Zotero role tag during sync. Do not create case variants, translated duplicates, decorative stars, or free-form workflow status when a controlled tag exists.

## Registry ownership

The registry contains mapping and workflow state, not a duplicated bibliography. Do not add author lists, abstracts, journal titles, or full notes unless a project has a documented non-Zotero authority model.
