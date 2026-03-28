---
name: layered-project-planning
description: Create and maintain layered planning workspaces for complex, long-running, multi-stage projects. Use when Codex is handling a project framework, work system, research program, or implementation roadmap that spans phases, has distinct stage deliverables or completion criteria, needs stage review/retrospective, or must stay coordinated with external systems such as Notion, knowledge bases, or work-document libraries. Prefer this skill when a flat single-file plan is no longer enough. Reuse existing layered structures if they already exist, and skip this skill for small one-shot tasks or single-function fixes.
---

# Layered Project Planning

## Overview

Use this skill to build or maintain a three-layer planning structure:

- one L1 master `plan.md`
- one L2 `plan.md` per stage
- one L3 `todo.md` per stage

Keep the planning structure reusable and reviewable. Reuse an existing layered structure when one already exists instead of creating a second planning system.

## Fit Check

Use this skill only when the work is truly complex enough. Good triggers include:

- long-cycle or multi-stage work
- clearly different research or implementation phases
- stage-specific deliverables or completion criteria
- need for stage reviews or frozen execution snapshots
- coordination with external systems such as Notion, knowledge bases, or work-document libraries
- work that is really a project framework, operating system, or roadmap instead of a single feature

Do not force this structure onto:

- small tasks
- one-round deliveries
- isolated bug fixes
- short implementation spikes that do not need stage review

If the fit is unclear, stop and compare the cost of layered planning against a simpler single plan before creating more structure.

## Planning Root

Choose a planning root that matches the project's existing conventions.

- If the project already keeps durable plans under `docs/plans/`, create the layered structure under one initiative directory there, such as `docs/plans/<initiative>/`.
- If the project already has a dedicated planning area, reuse it.
- Do not drop a new `plan.md` into the repository root unless the project explicitly wants planning at root.

Use the directory and governance rules in [references/structure-and-governance.md](references/structure-and-governance.md) before writing files.

## Workflow

1. Check whether the task deserves layered planning.
2. Search for an existing master `plan.md`, numbered stage directories, or stage-local `todo.md` files.
3. Reuse and update the existing structure if found. Do not create a parallel second system.
4. Create the skeleton in this order:
   - L1 master `plan.md`
   - stage directories
   - current stage `plan.md`
   - current stage `todo.md`
   - future-stage skeleton files
5. Write the current stage in more detail than future stages.
6. Keep L1, L2, and L3 separate. Do not merge stage plan content and execution checklist content into one file unless the project is tiny and the user explicitly wants that simplification.
7. When the stage changes, update:
   - the L1 master `plan.md` current-stage fields
   - the new stage `plan.md`
   - the new stage `todo.md`
8. Keep finished `todo.md` files as frozen review snapshots instead of clearing them.

## Layer Responsibilities

- L1 master `plan.md`: overall objective, stage map, current stage, governance rules, external-system mapping placeholders, and status history
- L2 stage `plan.md`: stage objective, boundaries, task decomposition, inputs, outputs, completion criteria, dependencies, risks, review section
- L3 stage `todo.md`: short-horizon execution list organized as `Now / Next / Blocked / Done`

Use the exact templates in [references/file-templates.md](references/file-templates.md) unless the project already has a stronger house style.

## External Systems

Treat the local layered `plan.md` system as the planning source of truth.

- Keep only mapping fields and sync hooks in local plan files.
- Do not copy full Notion pages, full knowledge entries, or full external documents into local planning files unless the project explicitly wants duplication.
- Move stable formal documents into the work-document system or model library.
- Move stable atomic knowledge into the knowledge base as complete standalone pages, not as link-only stubs.

## Failure Handling

Stop and discuss before continuing if:

- the task looks too small for layered planning
- stage boundaries are still unclear
- the project already has two conflicting planning systems
- the proposed planning root would violate the project's existing document layout
- the user asks for full external-system content to be duplicated locally without a clear reason

When you stop, explain the tradeoff and recommend the lower-cost structure if layered planning is not justified.

## Non-Goals

This skill does not decide:

- the exact stage names for a specific project
- the user's fixed research domain
- a specific Notion database or repository path
- project-specific governance beyond the general layered-planning workflow
