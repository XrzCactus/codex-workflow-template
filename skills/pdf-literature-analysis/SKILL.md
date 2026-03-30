---
name: pdf-literature-analysis
description: Comprehensive, evidence-first analysis of academic PDF papers with traceable quotes, structured literature cards, and reference-role classification. Use when Codex needs to analyze one or a small batch of research-paper PDFs, extract rigorous findings with supporting original text, classify all cited references by their role in the paper, and write reusable markdown literature-analysis notes for later review, synthesis, thesis writing, or method comparison. Use `read-pdf` instead for quick summaries, targeted extraction, or simple PDF comparison.
---

# PDF Literature Analysis

## Overview

Use this skill to turn one or a small batch of academic PDFs into reusable literature-analysis markdown cards.
This skill is specialized for paper analysis, quote-backed findings, and cited-reference classification rather than generic PDF reading.

## Scope Check

- Use this skill when the task is to analyze academic literature in a way that can be reused later in a review, thesis, proposal, or method survey.
- Do not use this skill for:
  - quick summaries
  - targeted section extraction
  - PDF comparisons
  - OCR-heavy recovery workflows
- If the task is generic PDF reading, prefer `read-pdf`.
- Project rules win over this skill for:
  - allowed PDF directories
  - output location
  - page-number convention
  - traceability detail
  - naming rules

## Core Workflow

1. Read project `AGENTS.md` and `.codex/WORKSPACE_RULES.md` before opening the PDF.
2. Confirm the source paper, output path, and whether the paper already belongs to a formal branch.
3. Read the paper in this order:
   - title page and metadata
   - abstract
   - introduction
   - method section
   - results
   - conclusion
   - references
4. Fill the required metadata fields first.
5. Extract only evidence-backed findings. Do not guess missing facts.
6. Format every important viewpoint, method, result, or conclusion using the evidence format in `references/evidence-format.md`.
7. Classify every cited reference using `references/reference-role-taxonomy.md`.
8. Write one markdown card per paper using `references/analysis-template.md`.
9. If extraction quality is poor, apply the downgrade rules in `references/failure-handling.md`.

## Output Rules

- Create exactly one markdown analysis card per paper.
- Name the file `YYYY_第一作者_短标题.md` unless the project defines a stricter naming rule.
- Default output location is the paper's formal branch directory under `文献分析/`.
- Treat papers in a temporary holding area, such as `第二轮/`, as not ready for final card generation until they are placed in a formal branch.
- Every important finding must include:
  - a concise conclusion or claim
  - a short supporting original-text excerpt
  - a page marker
  - a note explaining how the excerpt supports the conclusion
  - an evidence status label
- If the paper cites references that already exist in the local library, add the local mapping path when discoverable.

## Required Fields

The analysis card must cover all of the following:

- basic information:
  - title
  - authors
  - journal or conference
  - publication date
  - author affiliations
  - DOI or URL when reliably visible
  - local PDF path
  - direction
  - branch
- research background:
  - research goal
  - current state
  - existing limitations or gap
  - what problem the paper tries to solve
- research method
- results
- conclusions
- relation to the current project
- full cited-reference role classification
- risk and manual-review notes when needed

## Evidence Discipline

- Do not overstate what the paper says.
- Do not convert an inference into an author conclusion.
- Do not write unsupported expansions just because they sound plausible.
- If a fact cannot be confirmed from the PDF, mark it as:
  - unknown
  - unconfirmed from current extraction
  - needs manual review
- Prefer short quotes with explanation over long copied passages.
- Keep the quote and the paraphrased conclusion tightly aligned.

## References To Load

- `references/analysis-template.md`
- `references/evidence-format.md`
- `references/reference-role-taxonomy.md`
- `references/failure-handling.md`

## Non-Goals

- OCR-first recovery pipelines
- PDF editing or rewriting
- recursive deep reading of every cited reference
- automatic thesis prose generation from the paper card alone
