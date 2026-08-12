---
name: audit-literature-review
description: Audit a literature-review draft for scope drift, selection bias, claim-evidence mismatch, citation misuse, unsupported synthesis, missing method families, inconsistent variables or formulas, and premature project recommendations. Use when Codex needs an independent, findings-first quality review before a research-status report is revised, approved, or converted into a project method report.
---

# Audit Literature Review

## Review Stance

Audit before editing. Report findings first, ordered by severity, with section or claim references. Do not silently rewrite the document unless the user explicitly asks for revision.

## Required Inputs

- review question and search protocol
- search and screening register
- included corpus and literature cards
- method matrix
- claim-evidence map
- current review draft

If an input is absent, record the resulting audit limitation rather than assuming it exists.

## Core Workflow

1. Apply `references/review-audit-checklist.md`.
2. Trace a risk-based sample of important claims back to evidence cards and source excerpts.
3. Inspect all project-specific recommendations and confirm they are separated from research status.
4. Check method-family coverage against the search protocol and matrix.
5. Check formulas, variable names, units, conditions, and source attribution.
6. Check whether contradictory or negative evidence was omitted.
7. Check whether citations support the exact adjacent claim.
8. Record findings with `references/audit-report-template.md`.
9. Route each finding to search, PDF analysis, matrix, evidence map, or drafting.
10. Give an overall status: `pass`, `pass-with-warnings`, or `revision-required`.

## Severity

- `P0`: fabricated, materially unsupported, or dangerously misleading content
- `P1`: major scope, evidence, method-coverage, or attribution defect
- `P2`: localized comparison, citation, terminology, formula, or structure defect
- `P3`: clarity, consistency, or maintainability improvement

## Output Rules

- Cite section IDs, claim IDs, table rows, or exact headings.
- Explain why each issue matters and which artifact should be corrected.
- Separate confirmed defects from audit limitations and open questions.
- Do not declare completeness solely because the prose is polished.
- Preserve a concise residual-risk section even when no major issue is found.
