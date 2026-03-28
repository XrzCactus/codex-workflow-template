# Structure And Governance

## Trigger Checklist

Use layered planning when at least one of these is true:

- the project is long-cycle or multi-stage
- phases produce different deliverables
- each phase has its own completion criteria
- review or retrospective will matter later
- the project must stay aligned with external systems
- the work is a project framework or work system, not a single feature

Use a simpler single plan when the task is small, one-shot, or unlikely to benefit from stage review.

## Default Directory Shape

Treat the chosen planning root as the root of the layered structure.

In repositories using this workflow, prefer an initiative directory under `docs/plans/`:

```text
docs/
  plans/
    <initiative>/
      plan.md
      01_阶段名/
        plan.md
        todo.md
      02_阶段名/
        plan.md
        todo.md
      03_阶段名/
        plan.md
        todo.md
```

If the project already uses another stable planning root, reuse that location instead of creating a second tree.

## Naming Rules

- Name stage directories as `01_阶段名`, `02_阶段名`, `03_阶段名`
- Use numeric prefixes to preserve ordering
- Use readable Chinese stage names unless the project already uses another naming convention
- Keep one master `plan.md` per planning root
- Keep one `plan.md` and one `todo.md` per stage directory

## Writing Strategy

- Write the current stage concretely
- Keep future stages skeletal but actionable
- Do not overfill future stages too early
- Keep L2 stage planning and L3 execution checklist separate

## Stage Switching

When entering a new stage, update at least:

1. L1 `plan.md` current-stage fields and stage status table
2. the new stage `plan.md`
3. the new stage `todo.md`

When a stage finishes:

- do not clear the old `todo.md`
- keep it as a frozen execution snapshot
- add a short retrospective to the stage `plan.md`
- update stage status in the L1 master file

## Governance Rules

- Reuse an existing layered structure before creating a new one
- Avoid maintaining two competing planning systems for the same initiative
- Keep planning as the local source of truth for project sequencing
- Use external systems for synchronization, archival, and long-term knowledge
- Keep only mapping fields locally, not full duplicated external content

## External-System Coordination

Use placeholders such as:

- external project page
- knowledge index entry
- work-document or model-library document ID
- review record or checkpoint link

Keep stable formal outputs out of the planning files once they belong in a formal document system.
