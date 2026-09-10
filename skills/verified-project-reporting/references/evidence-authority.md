# Reporting Evidence Authority

## Default precedence

Use the nearest project-specific rule first, then:

1. Approved specification, data contract, signed/frozen source, or authoritative external record.
2. Current project plan, relevant responsibility-module plan, and execution checklist for intended and execution status.
3. Verification matrix, test output, run manifest, validation report, and artifact hash for achieved behavior.
4. Project-wide file/material index for document identity and successor relationships.
5. Indexed project, module, or deliverable recovery entry for navigation and short-lived status.
6. Stable project knowledge for established interpretation and terminology.
7. Notion or another collaboration mirror when the project declares it authoritative for that field.
8. Conversation or old archive only as a pointer requiring current verification.

An implementation file proves what code currently contains, not that a scientific model is validated. A report proves what was written, not that its underlying claim is true. A checked todo proves a recorded status action, not necessarily the acceptance result.

Plan/task status, formal decisions, and accepted evidence remain authoritative in their assigned records. Memory entries summarize and point to those records; they are not duplicate ledgers. Native memory is a recall aid rather than a real-time synchronization channel. Cross-module delivery, blocker, dependency, and interface facts require a shared project-level record.

## Conflicts

- Prefer the source explicitly assigned to the disputed field.
- Compare timestamps, versions, stable IDs, and hashes.
- Record the conflict as `unknown` or `pending-decision` until reconciled.
- Do not silently select the source that makes the report look complete.

## Evidence sufficiency

For each material completion claim, record the evidence type, authority, evidence date, and path or stable external identifier. Path existence proves location only. The reporter must inspect content and confirm that it covers the claim, acceptance condition, identity/version, and reporting period.

Evidence age is domain- and project-specific. Use an explicit project threshold or report cutoff; do not invent a universal number. Evidence older than the threshold becomes `unknown` until refreshed unless the source is immutable and the relevant state cannot drift.

Map verification results as follows:

| Verification result | Default report status |
| --- | --- |
| passed with sufficient evidence | `completed` |
| running | `active` |
| failed mandatory gate | `blocked` |
| waiver/change awaiting authority | `pending-decision` |
| partial, not-run, flaky, missing, stale, or contradictory | `unknown` |

An approved waiver must name the authorized reviewer, scope, rationale, date, and evidence record. It does not transform a failed scientific result into a pass; report completion only against the explicitly waived acceptance condition and retain the limitation.

For a mixed scope, declare one aggregate status and its rule. `completed` requires all mandatory items completed. Otherwise use the status controlling the next acceptance action and show the remaining status counts; never average statuses into a misleading completion claim.

## Document families

Declare one editable canonical source per document family. Examples:

- Word-centric delivery: DOCX is editable main; PDF is frozen/rendered derivative; Markdown is review extraction.
- Text/code-centric delivery: Markdown/LaTeX is editable main; DOCX/PDF are generated derivatives.

Do not maintain multiple co-equal editable sources without a synchronization contract and conflict policy.
