---
name: verified-project-reporting
description: Produce evidence-backed weekly updates, phase reviews, project summaries, decision briefs, and release reports from authoritative plans, specifications, verification results, run manifests, file indexes, and decision records. Use when a status or formal report must distinguish completed, active, blocked, pending-decision, recommendation, and unknown claims and remain traceable after conversation history is gone. Do not use for casual prose summaries with no project evidence requirement.
---

# Verified Project Reporting

Create a report from current project evidence, not from conversational plausibility. This skill governs evidence discovery, status semantics, claim support, and reporting gates; use document, PDF, spreadsheet, or presentation skills for final artifact rendering.

## Discover the current sources

1. Read the project `AGENTS.md` chain and `.codex-memory/README.md` when present. Follow it to the project recovery entry and any relevant module or deliverable recovery entry; new projects commonly use `.codex-memory/current-state.md`, while older indexed names such as `current.md` remain valid.
2. Follow only task-relevant links to the project plan, affected responsibility-module plans and execution lists, approved spec/design, verification matrix, run manifests, decision records, and project-wide file or deliverable index.
3. Reuse the project's declared Source of Truth. Do not make an old archive, chat transcript, Notion mirror, or presentation deck authoritative by convenience.
4. When orientation is unclear, run the read-only inventory:

```powershell
python scripts/inventory_project_sources.py <project-root>
```

Read [evidence-authority.md](references/evidence-authority.md) when sources conflict or a report spans research, code, and documents.

## Build the evidence ledger

Copy `assets/status-evidence-ledger.csv` only when the project lacks an equivalent. For each material statement, record:

- stable item ID and report section;
- one status from the controlled set;
- concise claim;
- authoritative evidence paths and `as_of` date;
- owner or decision authority where relevant;
- limitation or missing evidence.

Use these statuses:

- `completed`: completion criterion has direct evidence.
- `active`: current plan or execution evidence shows work in progress.
- `blocked`: an explicit dependency or failure prevents the item.
- `pending-decision`: work depends on an unresolved authorized choice.
- `recommendation`: proposed next action, not current fact.
- `unknown`: evidence is absent, stale, contradictory, or too weak.

Never infer `completed` from a checked todo alone when the required artifact or validation evidence is missing.

For a multi-module report, identify the accountable owner of each deliverable and its contributing modules from the project-level register. Module ownership and milestone status are separate fields: modules may be at different stages, and a project-wide narrative must retain those differences.

Map verification evidence conservatively:

- passed check with authoritative, current evidence: eligible for `completed`;
- check executing or acceptance work actively underway: `active`;
- failed mandatory check that prevents progress: `blocked`;
- waiver or changed acceptance rule awaiting an authorized decision: `pending-decision`;
- partial, not-run, flaky, stale, conflicting, or missing evidence without a confirmed gate: `unknown`.

Aggregate the report scope explicitly. Mark the scope `completed` only when every mandatory item is completed. Otherwise expose all material statuses and select the status that controls the next acceptance action; do not average mixed statuses into an optimistic percentage.

## Generate the report

1. Freeze the reporting period, audience, document type, and evidence cutoff.
2. Validate the ledger before drafting.
3. Use `assets/report-template.md` as a menu; omit irrelevant sections rather than filling them with boilerplate.
4. Lead with outcomes and evidence. Separate failures, boundaries, decisions, risks, and recommendations.
5. Keep citations or local file links adjacent to the claims they support.
6. State the canonical editable source and derivative formats for a formal document family.
7. For DOCX/PDF/slide output, invoke the corresponding artifact skill and complete its render-and-verify workflow.
8. For release or phase closure, read [release-gates.md](references/release-gates.md).

## Automation boundary

Scheduled reporting should be read-only by default. It may inventory evidence and produce a task response, but it must not edit project plans, files, Zotero, Notion, repositories, or external systems unless a separately authorized workflow says so.

If the scheduler cannot access a project, report that coverage gap rather than claiming no work occurred. A portfolio report should aggregate project-local verified summaries, not recursively scan every historical file.

## Validate and close

Run:

```powershell
python scripts/validate_evidence_ledger.py <ledger.csv> --project-root <project-root>
python scripts/validate_evidence_ledger.py <ledger.csv> --project-root <project-root> --max-evidence-age-days <project-defined-days>
```

Then verify that:

- every completed claim has at least one existing authoritative evidence path;
- blocked and pending-decision items name the actual gate;
- recommendations are not phrased as present state;
- unknowns and stale evidence remain visible;
- document status, plan status, memory entry, and file index do not contradict the report.

Report the evidence cutoff, covered projects, modules, deliverables, or milestones, missing sources, and artifact paths. Do not claim portfolio-wide coverage from a projectless automation that could not access every project.
