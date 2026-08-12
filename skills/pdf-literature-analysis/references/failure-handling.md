# Failure Handling

## Scanned Or Low-Quality PDFs

- State extraction limitations at the start of the card.
- Narrow claims to readable text, figures, tables, or metadata.
- Do not reconstruct unreadable formulas or parameters from context.
- Request or recommend OCR/manual review when the missing content is central.

## Missing Metadata

- Record `无法确认` when the PDF does not provide reliable metadata.
- Use an external authoritative record only when browsing or metadata verification is allowed.
- Label external metadata fields and their source; do not blend them invisibly with PDF-derived facts.

## Formula, Figure, And Table Problems

- Mark garbled symbols `需人工复核`.
- Preserve the visible equation number even when the expression is incomplete.
- Do not infer axes, units, legends, or values from an unreadable image.
- Record whether a result came from body text, caption, table, or visual estimation.

## Broken References Section

- In standard mode, classify only recognizable priority references.
- In exhaustive mode, keep unrecognized rows and mark them `待判定`.
- Record missing pages or extraction failures in the card.

## Page Number Ambiguity

- Record printed and PDF page numbers when they differ.
- If neither is stable, write `页码识别不稳定，需人工复核`.

## Stop Conditions

Stop or narrow the analysis if:

- the PDF is outside project scope or permission boundaries
- corruption prevents evidence-backed claims
- the requested conclusion would require guessing
- the paper is only a secondary citation and the task requires primary evidence

Return a partial card with confirmed content, limitations, and a recovery list rather than fabricating completeness.
