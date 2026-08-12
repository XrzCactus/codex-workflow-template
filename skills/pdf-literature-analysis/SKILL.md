---
name: pdf-literature-analysis
description: Analyze one or a small batch of academic PDFs into comprehensive, evidence-first literature cards with traceable quotes, page markers, equations and variables, method-matrix-ready fields, uncertainty labels, and cited-reference role classification. Use when Codex needs reusable full-text evidence for a literature review, method comparison, research lineage, or project-transfer assessment. Use a lighter PDF-reading skill for quick summaries or targeted extraction.
---

# PDF Literature Analysis

## Scope Check

- Use this skill for full-text academic-paper analysis that must remain reusable and auditable.
- Use one card per paper.
- Do not use search snippets or index metadata as substitutes for the paper's method, result, or conclusion.
- Follow project rules for allowed PDFs, output locations, naming, page numbering, citations, and confidentiality.

## Core Workflow

1. Confirm the source PDF, output path, review question, and formal corpus branch.
2. Load all four reference files listed below.
3. Inspect extraction quality and establish the page-number convention before analysis.
4. Read title page, abstract, introduction, methods, results, conclusion, appendices, figures/tables, and references.
5. Fill bibliographic metadata from the PDF first. Use an external metadata source only when the task permits it, and label that provenance explicitly.
6. Extract research goals, the authors' description of prior work, stated gaps, methods, equations, assumptions, conditions, validation, results, conclusions, and limitations.
7. Support every important claim with the evidence format in `references/evidence-format.md`.
8. Populate the method-matrix-ready fields in `references/analysis-template.md`.
9. Classify cited references using the standard or exhaustive mode in `references/reference-role-taxonomy.md`.
10. Apply `references/failure-handling.md` whenever text, figures, formulas, metadata, or page markers are unreliable.
11. Finish with confidence ratings and a concrete manual-review list.

## Evidence Discipline

- Separate `author-reported`, `analyst synthesis`, `project-transfer inference`, and `unconfirmed` content.
- Keep quoted evidence short and tightly aligned with the associated claim.
- Preserve source language in excerpts.
- Record both printed page and PDF page when they differ.
- Do not infer missing parameters, institutions, DOI, formulas, units, or experimental conditions.
- Do not treat a cited reference's result as something the current paper independently verified.
- Do not force a fixed number of excerpts when the paper lacks suitable evidence; state the insufficiency instead.

## Output Rules

- Use `references/analysis-template.md` and retain all ten main sections unless the project defines a stricter template.
- Name the file `YYYY_FirstAuthor_ShortTitle.md` or follow the project naming convention.
- Store stable paper IDs, citation keys, Zotero keys, and local PDF paths when available.
- Mark every unavailable field `无法确认` or `需人工复核`.
- Keep figure and equation references traceable to the source location.

## References To Load

- `references/analysis-template.md`
- `references/evidence-format.md`
- `references/reference-role-taxonomy.md`
- `references/failure-handling.md`

## Non-Goals

- broad scholarly retrieval
- OCR-first document recovery
- recursive full-text analysis of every cited paper
- cross-paper method ranking
- automatic review prose generation from a card alone
