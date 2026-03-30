# Failure Handling

Use these downgrade rules when PDF extraction is unreliable.

## Scanned Or Low-Quality PDFs

- State clearly that extraction quality is limited.
- Avoid precise claims that depend on unreadable passages.
- Prefer:
  - confirmed metadata
  - abstract-level findings
  - visible figures/tables only when clearly readable
  - a short list of manual follow-up needs

## Missing Metadata

If title, affiliations, venue, or publication date cannot be read reliably:
- record `未从 PDF 可靠识别`
- do not fill from memory
- do not browse unless the user or project workflow explicitly allows it for this task

## Broken References Section

If the references section extracts poorly:
- still classify what can be recognized from titles and local context
- mark uncertain rows as `待判定`
- add a note in `风险与待复核项`

## Page Number Ambiguity

- If the PDF viewer page and printed page differ, say which one you used.
- If no stable page numbering can be determined, write `页码需人工复核`.

## Stop Conditions

Stop and narrow the output if:
- the PDF is outside the allowed project scope
- the paper is too corrupted to support evidence-backed claims
- the requested result would require guesswork rather than extraction
