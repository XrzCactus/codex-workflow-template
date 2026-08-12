---
name: build-method-matrix
description: Normalize evidence-backed literature cards into a traceable method-comparison matrix and synthesis memo. Use when Codex needs to compare model families, equations, physical processes, inputs, outputs, assumptions, calibration, validation, data demand, computational cost, applicability, and limitations across papers before designing a review outline or selecting a project method.
---

# Build Method Matrix

## Required Inputs

- review question and scope
- screened corpus or included-paper list
- evidence-backed literature cards
- project terminology or variable conventions when available

Do not build substantive matrix cells from titles, search snippets, or unsupported secondary summaries.

## Core Workflow

1. Assign a stable `Paper ID` to every included source.
2. Confirm that each source has enough full-text evidence for the fields being compared.
3. Normalize terminology without erasing the paper's original term. Record both when meanings differ.
4. Classify each paper by method family, evidence type, spatial and temporal scale, and research scenario.
5. Extract fields using `references/method-matrix-template.md`.
6. Apply the comparison rules in `references/normalization-and-synthesis-rules.md`.
7. Separate three layers in every synthesis:
   - author-reported method or result
   - cross-paper analytical comparison
   - project-specific applicability judgment
8. Identify agreement, disagreement, missing variables, weak validation, and evidence gaps.
9. Produce the method matrix, a short comparative synthesis, and a targeted return-to-search list.

## Output Rules

- Use `not reported` when the paper is silent and `unconfirmed` when extraction is unreliable.
- Link important cells to literature-card evidence IDs or page locations.
- Preserve units and operating conditions for numerical comparisons.
- Do not rank methods on a single universal scale when their goals or fidelity differ.
- Keep project recommendations out of the research-status columns; place them in a dedicated applicability section.
- Mark analyst-created categories and inferred comparisons explicitly.

## Stop Conditions

Stop and return to literature analysis when:

- a key method cell has no full-text support
- two cards use incompatible definitions that cannot yet be normalized
- a numerical comparison lacks matching conditions or units
- the corpus omits a method family required by the review protocol
