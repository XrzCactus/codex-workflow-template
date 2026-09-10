# Structure And Governance

## Planning Axes

Keep two independent axes visible:

| Axis | Answers | Typical record |
| --- | --- | --- |
| Responsibility module | Who owns a durable area and which outputs, files, interfaces, and dependencies belong to it? | project module registry and module plan |
| Milestone or stage | What maturity or acceptance point has a module or deliverable reached? | module status, checkpoint, or review |

Several modules may occupy different milestone states simultaneously. Do not model the whole project as having one current stage when that would hide real parallel progress.

## Default Planning Granularity

Use the following logical relationship:

```text
project master plan
|-- module plan: functional responsibility
|   `-- execution checklist when useful
|-- module plan: shared support
|   `-- execution checklist when useful
`-- module plan: deliverable ownership
    `-- execution checklist when useful
```

This is a logical model, not a mandatory filesystem tree. A project may keep module sections in one plan, use linked module files, or retain an established stage-directory layout. Create separate files only when they reduce coordination ambiguity or context load.

The organizational default is two levels: project coordination and responsibility modules. Add at most one durable submodule level where a stable responsibility boundary justifies it. Tasks, checklists, temporary agents, review passes, and milestone phases do not add organizational levels.

## Ownership Rules

- Define modules by durable function, shared support, or deliverable responsibility.
- Record scope, explicit exclusions, owner, owned files or interfaces, deliverables, dependencies, and acceptance criteria.
- Use a shared workspace by default. Give each file one maintenance owner at a time; contributors coordinate changes through that owner.
- Give every deliverable one accountable owner and register it in the project plan or project-wide deliverable index.
- Allow autonomous execution within a module's authorized boundary.
- Coordinate cross-module dependency, interface, scope, or shared-resource changes at project level.
- Seek the user's decision before adding, removing, or merging long-lived modules unless that exact change is already authorized. Task decomposition within authorized work remains autonomous.

## Critical Synchronization Events

Update the project-level coordination record when any module reports:

- a deliverable completed or accepted;
- a blocker that affects schedule, scope, or another module;
- a dependency or public interface change;
- a responsibility or file-ownership transfer;
- a milestone transition that changes downstream readiness.

Cross-module coordination facts must not live only in an unsynchronized private note or agent memory.

## Existing Structures and History

Reuse the established planning root and avoid parallel systems. Existing numbered stage directories remain valid when they are the project's chosen structure. Treat completed stage plans and todo files as frozen historical snapshots. Do not automatically move, rename, or rewrite them when introducing module ownership to current plans.

If one existing plan can record the module registry and milestone state clearly, update it instead of creating separate files. Add module plans only for responsibility areas that need durable independent detail.

## External-System Coordination

Plans may include external project pages, knowledge index entries, formal document IDs, and review links. Keep mappings concise. Use the external system as authority only for fields the project explicitly assigns to it; avoid duplicating full external content locally.
