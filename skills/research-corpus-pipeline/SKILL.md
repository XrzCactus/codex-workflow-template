---
name: research-corpus-pipeline
description: Govern an end-to-end scholarly or patent corpus from reproducible search and screening through Zotero linking, lawful full-text acquisition, evidence cards, method synthesis, claim mapping, drafting, and citation export. Use for long-running literature reviews, research-status reports, method surveys, prior-art corpora, Zotero-backed project libraries, or requests to make references.bib and local evidence assets traceable. Do not use for a quick one-paper summary or a simple citation lookup.
---

# Research Corpus Pipeline

Build one traceable corpus without turning the project into a second bibliography manager. Reuse the existing atomic research skills and the Zotero capability; this skill owns stage order, identity, status, gates, and rollback.

## Establish authority

1. Read the project rules, current plan, reference area, and any existing corpus registry.
2. Reuse an existing corpus or plan instead of creating a parallel system.
3. Keep these sources authoritative:
   - Zotero: bibliographic metadata, collections, tags, attachments, item keys, citation keys, and citation exports.
   - Local project: screening decisions, page-level evidence cards, matrices, claim maps, and reports.
   - Corpus registry: cross-system IDs and processing state only.
4. Copy `assets/corpus-registry.csv` only when the project lacks an equivalent mapping file.
5. Read [corpus-contract.md](references/corpus-contract.md) before creating or changing IDs, status, fields, or tags.

## Run the pipeline

Use this order and return to an earlier stage when a gate fails:

1. **Frame** — freeze the research question, document type, scope, source coverage, inclusion/exclusion rules, and completion criteria. Use `$layered-project-planning` for a multi-stage review.
2. **Search and screen** — use `$search-scholarly-literature`; retain queries, dates, databases, deduplication keys, and inclusion/exclusion decisions. Do not treat snippets as paper evidence.
3. **Normalize and register** — assign stable `record_id` values, normalize DOI/patent-family identifiers, and create thin mapping rows. Freeze the target metric as `target_count + target_status` (for example, 20 records at `analyzed`); do not leave “20 papers” semantically undefined. Do not copy full Zotero metadata into the registry.
4. **Link to Zotero** — probe Zotero first. For writes, follow [zotero-transaction.md](references/zotero-transaction.md): exact collection key, pre-write deduplication, frozen batch manifest, small batch, read-back, and reconciliation.
5. **Acquire full text** — use lawful sources only. Record source URL or repository, acquisition date, file hash, version identity, and access status. Read [acquisition-and-privacy.md](references/acquisition-and-privacy.md) for restricted or sensitive material.
6. **Analyze full text** — use `$pdf-literature-analysis` to create page-traceable evidence cards. Keep uncertainty, OCR defects, formula ambiguity, and missing pages explicit.
7. **Synthesize methods** — use `$build-method-matrix`; route missing cells or method families back to search or PDF analysis.
8. **Map claims** — use `$map-review-evidence`; freeze the outline and claim-evidence map before drafting.
9. **Draft and audit** — use `$draft-evidence-based-review`, then `$audit-literature-review`. Route material findings back to the responsible stage.
10. **Export citations** — generate `references.bib` from the project Zotero collection. Treat it as generated output and never repair it by hand.

For a new corpus, use a five-record first pilot unless the project specifies another batch size. Use two named gates:

- `write-ready`: protocol and target metric frozen; exact collection key known; five records screened and classified; collisions resolved; import manifest frozen; requested Zotero operations and authorization scope explicit.
- `analysis-ready`: write read-back reconciled; all five records are at least `fulltext-ready`; registry and acquisition ledger validate; each full text has a lawful source, correct-version/completeness/readability check, primary Zotero attachment key or approved external asset ID, and SHA-256.

Neither gate means the planned corpus is complete or matrix-ready.

## Enforce gates

- Require explicit user authority before importing, tagging, moving, merging, or editing Zotero items unless the request already authorizes that exact operation.
- Never retry a timed-out Zotero write until read-back proves the records were not created.
- Never change a citation key already used in a released or active document without an inbound-reference scan and a coordinated migration.
- Keep one item in multiple collections instead of duplicating it. Merge confirmed duplicates through Zotero so links and collection membership survive.
- Use status transitions defined in [corpus-contract.md](references/corpus-contract.md); do not mark an item analyzed from metadata or an abstract alone.
- Append status transitions to `corpus-events.csv`; do not reconstruct history by guessing from the current registry snapshot.
- Do not route paywall bypasses, Sci-Hub, credential sharing, or unverified downloader extensions into the formal acquisition path.

## Validate and close

Run:

```powershell
python scripts/validate_zotero_import_batch.py <zotero-import-batch.json> --require-write-ready --min-count 5
python scripts/validate_zotero_import_batch.py <zotero-import-batch.json> --require-reconciled
python scripts/validate_corpus_registry.py <project-registry.csv> --project-root <project-root>
python scripts/validate_corpus_registry.py <project-registry.csv> --project-root <project-root> --require-status fulltext-ready --min-count 5
python scripts/validate_acquisition_ledger.py <fulltext-acquisition-ledger.csv> --project-root <project-root>
python scripts/validate_analysis_ready.py --registry <project-registry.csv> --acquisition-ledger <fulltext-acquisition-ledger.csv> --min-count 5
python scripts/validate_corpus_events.py <corpus-events.csv> --registry <project-registry.csv> --project-root <project-root>
```

Before a stage closes, report:

- records added, excluded, merged, or still unresolved;
- Zotero item/citation/attachment key coverage;
- full-text and evidence-card coverage;
- open evidence gaps and the stage that owns each one;
- the exact generated bibliography path and entry count when exported.

Do not claim corpus completion while missing full text, unresolved duplicates, unverified metadata, or unsupported claims remain outside an explicit gap register.
