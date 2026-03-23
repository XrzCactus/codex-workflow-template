# Source Traceability

Traceability is required whenever PDF findings may be reused later.

## Minimum Traceability

For each important finding, try to record:

- source document name
- page reference
- whether the statement is a confirmed fact, an inference, or a gap

## Confidence Labels

Prefer explicit labels:

- `Confirmed fact`
- `Current inference`
- `Data gap`

Do not blend them together in one sentence when the distinction matters.

## Page References

If page numbering is ambiguous, say which one you are using:

- physical page number printed in the document
- PDF viewer page index

If a project already defines the page convention, use the project convention.

## Quoting and Paraphrase

Prefer paraphrase with page references.

Use short quotes only when:

- wording itself matters
- the phrase is critical to interpretation

## Degraded Reading

If the PDF is scanned, image-heavy, or text extraction is poor:

- state that confidence is lower
- avoid over-precise claims
- recommend narrowed follow-up reading if needed

## Upgrading Into Knowledge

A finding is ready to move into `docs/knowledge/` only when:

- it will likely be reused
- the source is stable
- the scope is known
- the wording no longer depends on a temporary reading context

