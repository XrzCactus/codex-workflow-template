---
name: search-scholarly-literature
description: Search, screen, deduplicate, and document scholarly literature for a review or research-method survey. Use when Codex needs to turn a research question into reproducible multilingual database queries, process either live search results or externally supplied search exports, record inclusion and exclusion decisions, identify acquisition gaps, and prepare a traceable corpus for Zotero or full-text analysis. Do not use this skill to summarize papers from snippets alone.
---

# Scholarly Literature Search

## Core Workflow

1. Confirm the review question, document type, time window, languages, source types, and inclusion/exclusion criteria.
2. Create the search protocol with `references/search-protocol-template.md` before broad retrieval.
3. Build query families from concepts, synonyms, abbreviations, model names, equipment names, and translated terms.
4. Search each approved database or ingest externally supplied results. Record the exact query, date, filters, and result count.
5. Deduplicate by DOI first, then normalized title, author, and year.
6. Screen in two passes: title/abstract, then full-text availability and relevance.
7. Use backward and forward citation chasing for method-foundational and high-priority papers.
8. Record decisions with `references/screening-register-template.md`.
9. Stop or narrow the search using the coverage and failure rules in `references/search-quality-rules.md`.
10. Produce a search log, screened corpus, acquisition queue, and evidence-gap list.

## Operating Modes

- `direct-search`: Codex searches approved scholarly databases and institutional sources.
- `external-intake`: Codex receives exports, links, citations, or search results produced by the user or another tool.
- `hybrid`: Codex starts from supplied materials and performs targeted gap-filling searches.

Keep the mode visible in the output. Never imply database coverage that was not actually searched.

## Output Rules

- Preserve exact database names, query strings, dates, and filters.
- Separate `included`, `excluded`, `pending`, `duplicate`, and `full-text-unavailable` records.
- Give every exclusion a short reason code.
- Treat snippets and generated search summaries as discovery evidence only, not as support for research findings.
- Prefer original papers, official reports, standards, and datasets over secondary summaries.
- Hand included records to Zotero or the project corpus before deep analysis.
- Mark incomplete metadata as `unconfirmed`; do not fill it from memory.

## Non-Goals

- full-text paper analysis
- literature-card generation
- method comparison
- review prose drafting
- claiming systematic-review completeness without a documented protocol
