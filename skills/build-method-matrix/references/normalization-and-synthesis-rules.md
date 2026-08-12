# Normalization And Synthesis Rules

## Normalize Conservatively

- Preserve the source term when introducing a normalized label.
- Do not merge variables that share a name but have different definitions.
- Convert units only when the conversion is unambiguous; retain the original value and unit.
- Record test conditions beside performance values.
- Treat absent information as `not reported`, not as zero or false.

## Evidence Layers

Label synthesis statements as one of:

- `author-reported`: directly stated or demonstrated in a source
- `cross-paper synthesis`: analyst comparison supported by multiple cards
- `project applicability`: transfer judgment for the current task
- `unconfirmed`: evidence is insufficient or extraction is unstable

## Comparison Discipline

- Compare like with like: objective, scale, boundary conditions, metric definition, and fidelity.
- Describe tradeoffs instead of forcing a total ranking.
- Keep contradictory findings visible and investigate differences in assumptions or conditions.
- Distinguish model capability from demonstrated validation.
- Distinguish an input considered by a model from an input shown to materially affect results.

## Gap Routing

- Missing paper or method family: return to scholarly search.
- Missing evidence in an included paper: return to PDF analysis.
- Ambiguous section role or claim: carry the issue into the evidence map.
