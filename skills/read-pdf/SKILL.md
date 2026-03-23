---
name: read-pdf
description: Read, extract, summarize, and compare PDF documents while preserving source traceability. Use when Codex needs to work with PDF files for quick summaries, targeted section extraction, terminology capture, interface or requirement extraction, PDF-to-notes workflows, or comparisons between two PDF documents. Always check project AGENTS.md and .codex/WORKSPACE_RULES.md first because project-level PDF scope restrictions override this skill.
---

# Read PDF

## Overview

Use this skill when the task is to read, extract, summarize, compare, or turn PDF content into structured notes.

This skill provides a repeatable reading workflow. It does not override project rules. If the current project limits which PDFs may be read, which directory is authoritative, or how traceability must be recorded, follow the project rules first.

## Core Workflow

1. Read project `AGENTS.md` and `.codex/WORKSPACE_RULES.md` before opening any PDF.
2. Confirm the task mode:
   - quick summary
   - targeted extraction
   - compare two PDFs
   - terminology / interface capture
   - upgrade stable findings into project knowledge
3. Confirm the source-of-truth documents and whether the project restricts PDF scope.
4. Read the PDF with a structure that matches the task mode.
5. Record findings with source traceability.
6. Separate:
   - confirmed facts
   - current inferences
   - data gaps
7. If the result is stable and reusable, recommend upgrading it into `docs/knowledge/`.

## Project Rules Win

Project or subdirectory rules override this skill in all of the following cases:

- allowed PDF directories
- source-of-truth definitions
- output structure
- required traceability detail
- whether the task result belongs in working memory or long-term knowledge

If a project rule says “only read PDFs from directory X”, do not read PDFs outside that scope unless the user explicitly changes the rule.

## Task Modes

Use the matching extraction pattern from `references/extraction-patterns.md`:

- quick summary
- section extraction
- compare two PDFs
- terminology / interface extraction
- PDF-to-knowledge-note workflow

Use `references/source-traceability.md` whenever the output may be reused later, quoted in notes, or upgraded into project knowledge.

## Output Rules

Default output should be structured and easy to reuse. Prefer:

- short task summary
- key findings
- source references with page markers
- separated facts / inferences / gaps
- recommendation on whether to upgrade into `docs/knowledge/`

## Failure Handling

Stop and ask for clarification if:

- the PDF appears outside the allowed project scope
- the task depends on a source-of-truth document that is not identified
- the PDF is scanned or unreadable and text extraction becomes unreliable
- page numbering is ambiguous and traceability matters

If extraction quality is poor, explain the limitation clearly and continue only with a narrower or lower-confidence summary.

## Non-Goals

This first version does not cover:

- OCR workflows
- PDF editing or rewriting
- page rotation or merging
- batch conversion pipelines

