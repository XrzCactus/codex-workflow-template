---
name: draft-evidence-based-review
description: Draft or revise formal literature-review prose from a frozen outline, claim-evidence map, method matrix, and evidence-backed literature cards. Use when Codex needs to write a research-status review that distinguishes source findings, cross-paper synthesis, limitations, and project applicability, keeps citations close to supported claims, and leaves explicit placeholders instead of inventing missing evidence.
---

# Draft Evidence-Based Review

## Required Inputs

- frozen outline version
- claim-evidence map
- method matrix
- literature cards or approved source excerpts
- terminology, citation, formula, and document-style rules

Do not start full prose drafting while core outline claims remain unmapped.

## Core Workflow

1. Confirm the target document type and writing scope.
2. Load only the cards and matrix rows needed for the current section.
3. Draft section by section using `references/review-writing-patterns.md`.
4. Keep author-reported findings, analyst synthesis, and project applicability linguistically distinct.
5. Attach citations close to the claims they support.
6. Preserve operating conditions, units, assumptions, and validation context for technical comparisons.
7. Use the formula and citation rules in `references/citation-and-technical-writing-rules.md`.
8. Insert explicit evidence-gap markers where the map is unresolved.
9. After each section, reconcile the prose against its claim IDs and evidence IDs.
10. Record any new claim introduced during writing and return it to the evidence map before treating it as final.

## Writing Rules

- Use formal report language and domain-appropriate terminology.
- Present the field before evaluating project fit.
- Explain representative studies in terms of who did what, with which method, variables, validation, and reported outcome.
- Compare methods on their intended purpose and evidence base, not only on implementation convenience.
- Avoid generic praise, unsupported causal language, and claims of effectiveness without conditions.
- Do not cite a reference merely because another paper cites it; distinguish primary evidence from cited background.
- Keep formulas editable and define every symbol with letters, units, and scope.

## Output States

Mark a section as:

- `draft`: prose exists but mapping review is pending
- `evidence-checked`: every core claim has matching evidence
- `blocked`: a named evidence gap prevents completion
- `ready-for-audit`: structure, evidence, terminology, and citations are internally consistent
