---
name: layered-project-planning
description: Create and maintain layered planning workspaces for complex, long-running projects. Use when a project needs a durable project plan, responsibility-module plans, short-horizon execution lists, milestone reviews, or coordination with external systems. Reuse existing planning structures and historical stage directories; skip this skill for small one-shot tasks or single-function fixes.
---

# Layered Project Planning

Use three planning granularities when the project needs them:

- project master plan: overall objective, module map, shared milestones, dependencies, and governance;
- module plan: one durable responsibility area with its own scope, owner, deliverables, dependencies, and current milestone state;
- execution checklist: short-horizon actions for a module or deliverable.

These are planning granularities, not a requirement to create three directory levels. Keep the smallest structure that preserves ownership, traceability, and useful review.

## Fit Check

Use this skill for long-running or multi-stage work with distinct responsibility areas, deliverables, completion criteria, dependencies, reviews, or external-system coordination. Use a single existing plan or direct execution for small tasks, one-round deliveries, isolated fixes, and short spikes.

If the fit is unclear, use the simpler existing plan unless concrete coordination needs justify more structure. Do not pause merely to choose a planning format.

## Planning Root

Choose a planning root that matches existing conventions. Prefer an initiative directory under `docs/plans/` when the project already uses it. Reuse any established planning area and avoid adding a root-level `plan.md` unless the project explicitly plans at repository root.

Read [structure-and-governance.md](references/structure-and-governance.md) before changing the planning layout. Use [file-templates.md](references/file-templates.md) as a menu when the project lacks a stronger house style.

## Workflow

1. Search for the current project plan, module or workstream plans, execution lists, stage directories, milestone records, and historical snapshots.
2. Identify responsibility modules by function, shared support, or deliverable ownership. Do not turn every phase, task, temporary subagent, or checklist into a module.
3. Reuse the current plan hierarchy. Add only the missing granularity needed for the present coordination problem; do not create a second planning system.
4. Record each module's responsibility boundary, owner, deliverables, dependencies, and current milestone state in the project plan or its established registry.
5. Keep module responsibility and milestone progression orthogonal. Different modules may be in different stages at the same time.
6. Detail active module plans and execution lists only as far as current work requires. Keep future work concise.
7. Preserve completed execution lists, milestone reviews, and older stage directories as historical snapshots. Do not rewrite them into the new layout merely for consistency.
8. Update the project plan and affected module plan when a deliverable, blocker, dependency, interface, or milestone state changes.

## Coordination Boundary

The default coordination hierarchy is project coordination plus responsibility modules. A third organizational layer is allowed only when a module has a stable, durable submodule boundary. Execution checklists and temporary subagents do not count as organizational layers.

- Module owners advance work autonomously within the recorded scope and acceptance criteria.
- Cross-module scope, dependency, interface, or shared-resource changes are coordinated through the project-level plan or main coordination thread.
- Outcome-changing choices beyond existing authority go to the user; unaffected work continues.
- Adding, removing, or merging long-lived modules requires the user's decision unless that exact change is already authorized. Decomposing already authorized work into tasks does not require another structural decision.
- Use a shared workspace by default and assign each file one maintenance owner at a time.
- Assign every deliverable an owner and register it once at project level, even when several modules contribute.

When `modular-project-coordination` is available, use it for live module coordination and this skill for durable plan structure. The workflow remains executable from the rules above when that skill is unavailable.

## Source of Truth and External Systems

Treat the established local planning system as the source of truth for project sequencing, module responsibility, and recorded execution status unless project rules assign a field elsewhere.

- Keep external-system mappings and synchronization hooks in local plans.
- Do not copy full external pages or documents into plans without a project-specific reason.
- Move stable formal outputs to the project document system and stable domain knowledge to the knowledge base.
- Keep plan/task status, formal decisions, and evidence in their authoritative records. Memory may summarize and link to them but must not become a duplicate ledger.

## Failure Handling

Resolve routine names, placement, and task breakdown from project conventions. Ask only when conflicting authoritative plans, module-boundary changes, scope, acceptance, external effects, or irreversible choices require a user decision; continue unaffected work.

## Non-Goals

This skill does not prescribe project-specific module names, milestone names, repository paths, or external databases. It does not require converting a working stage-based plan into a module-based directory tree.
