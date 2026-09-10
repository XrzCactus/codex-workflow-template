---
name: modular-project-coordination
description: Coordinate a long-running project through a project lead and persistent responsibility modules, including shared support and deliverable ownership. Use when establishing or changing module responsibilities, starting or handing off module work, resolving cross-module dependencies, or accepting integrated outcomes. Skip ordinary local execution that stays within an existing module contract.
---

# Modular Project Coordination

Keep responsibility, plans, working context, and evidence connected. The project opts into this protocol through its entry rules or an explicit user request; installing this skill does not reorganize existing projects.

## Establish responsibility

- Default to two organizational levels: project coordinator and responsibility modules. Use a third only for stable, independently accountable subdomains; never exceed three. Revisit boundaries or split the project before adding a fourth. Plan detail, folders, temporary subagents, and individual deliverable tasks are not organizational levels.
- Distinguish functional modules, shared support, and deliverable coordination. A shared library or decision log needs an owner, not automatically a dedicated agent. Establish a persistent support module only when it has continuing work, distinct context, and identifiable outputs.
- The coordinator proposes creation, merger, retirement, or responsibility changes of persistent modules with boundaries and downstream impact. Obtain the user's decision unless that exact change is already authorized. Routine task decomposition within approved responsibilities proceeds autonomously.
- Maintain one module map in the project's existing index or `docs/project-map.md`: stable module ID, responsibility/type, owned paths, plan/context entry links, and relevant input/output contracts. Keep detailed progress in the owning plan, not another manually maintained status table.

## Start the right conversation

Read the loaded project rules, module map, and current-state index. Establish the role (`coordinator`, `module`, or `deliverable`), responsible ID, authoritative inputs, and writable scope. Follow only relevant module and dependency links.

Root `AGENTS.md` contains common rules and role routing. Read the responsible module's `AGENTS.md` explicitly when it is not already loaded. Do not infer role from a title, assume all conversations are coordinators, or assume changing a shell directory reloads instructions. Verify the actual instruction entry at startup.

Persistent module conversations retain responsibility across turns; temporary subagents return bounded work to their delegator. A new conversation can take over an existing module using its plan and context packet without creating a new module.

Use available conversation tools to find, continue, or notify the exact registered task. Create user-visible tasks only within explicit authorization to create them; agreement on a method alone does not create tasks. Keep actual task IDs and machine-specific checkout mappings in local working context, not reusable templates. If messaging is unavailable, record the handoff and its pending recipient in shared coordination records; do not claim notification or acceptance occurred.

## Execute and coordinate changes

- Assign goal, scope, inputs, dependencies, deliverable, acceptance criteria, and owning plan. Use an existing plan entry or conversation for small tasks instead of mandatory new paperwork. Optional message forms are in [handoffs.md](references/handoffs.md).
- Modules choose their technical approach and execution sequence inside the agreed contract. Changes affecting another module, shared definitions, interfaces, or delivery commitments require coordination before dependent work proceeds. Continue unaffected work. Ask the user only for material choices outside existing authority or unresolved conflicts.
- Accept direct user instructions in a module conversation. Propagate their cross-module effects; do not require the user to repeat an already clear instruction to the coordinator. Clarify an actual conflict rather than silently choosing between incompatible goals.
- Default to a shared project checkout with explicit file ownership. The owner integrates changes to shared files. Serialize conflicting edits or isolate the affected task when necessary. Git worktrees isolate file copies, not external services or shared state; specify the baseline and integration route when using them.
- A responsibility tree does not encode execution order. Track cross-module dependencies and the exact input/interface versions in plans or existing contracts. Repeated synchronous changes across the same boundary are evidence to reconsider the boundary.

## Keep plans and context aligned

Use `layered-project-planning` when available for project, module/workstream, and execution granularity. Milestones may require several modules that are in different internal stages. Reuse valid legacy stage plans and completed snapshots; do not create a competing plan tree.

Use `project-context-governance` when available for recovery. The project state is a short coordinator summary and module links; module/task state captures relevant sources, adopted versions, open decisions, next action, and blockers. New projects use `current-state.md`; discover an existing `current.md` through its index without silently creating a second current state.

Plans and acceptance records own execution status; decision records own accepted changes; evidence owns technical claims. Working memory summarizes and links to them. Native memory is a recall aid, not live coordination. Shared decisions and delivery contracts must be accessible from the participating workspaces even when private context is not synchronized.

## Synchronize meaningful events

On delivery, a blocker, a dependency/interface change, or a change in a shared commitment:

1. Update the authoritative artifact, contract, or issue record and the relevant plan. Distinguish a proposed change from one accepted for use.
2. Refresh the module's short recovery entry when its next action or adopted basis changes.
3. Notify the coordinator and affected consumers with the change, evidence/version, impact, and requested action.
4. The coordinator updates project-level coordination records. A consumer records whether it has adopted or rejected the handoff and any required validation.

An event is sent by work that is actually running. This protocol does not itself start background polling or promise that an idle coordinator is continuously monitoring. Message dispatch, consumer adoption, and integrated validation are separate facts.

## Deliver and accept

- Register each formal report, paper, or patent-related artifact in the existing project file index and appoint one main-source owner. A local module can own a local output; use a dedicated deliverable conversation for substantial cross-module writing. A permanent output module requires continuing coordination work and the usual structural decision.
- Technical modules own the correctness and traceability of their results. The deliverable owner owns the main draft, structure, and citation placement. Refer to exact accepted evidence/run/figure versions; retain snapshots used by issued outputs. A writer routes evidence gaps back to their source owner instead of inventing confirmation.
- Keep Zotero authoritative for bibliography and attachments when used, and project evidence cards/analyses authoritative for local interpretation. Share sources without duplicating conflicting bibliographic records; let modules own domain-specific applicability judgments.
- Module verification establishes readiness under the module contract. Consumer checks establish usable integration. The coordinator accepts project milestones and outcomes against project criteria; module completion alone is insufficient.
- Use relevant research, experiment, reporting, and document skills for their professional checks. This coordination skill does not replace their methods or authorize external publication.

Before pausing or handing off substantive work, leave enough current context for a fresh conversation. Promote stable knowledge to formal documentation, and preserve historical evidence instead of indefinitely expanding recovery summaries.
