---
name: project-context-governance
description: Govern retrieval, use, update, and promotion of context in long-running projects. Use when Codex needs to resume prior work, answer from project history, identify the current Source of Truth, audit an empty or conflicting memory layer, prepare a handoff, update current state, or determine whether a repeated conclusion belongs in project memory, formal documentation, AGENTS.md, or a reusable skill. Skip for self-contained one-off questions.
---

# Project Context Governance

Recover the smallest authoritative context needed for the task, then keep each conclusion in the layer that owns it. Treat memory as a recall aid, never as a second Source of Truth.

## Authority Order

Use the nearest applicable project rules first, then resolve conflicts in this order:

1. Primary source files, frozen specifications, accepted evidence, and the project file index.
2. Active plans, decision records, review records, and current-state files.
3. Stable knowledge pages that point back to authoritative evidence.
4. Native or third-party episodic memory used only to locate candidate evidence.
5. Conversation history and unverified summaries.

Authority is field-specific: plans and execution lists own intended work and task status, formal decision records own accepted choices, and evidence records own verification claims. Never promote a remembered claim over a current authoritative file. If two authoritative files conflict, report the conflict and its effect instead of choosing silently.

## Workflow

### 1. Read the project and task entry points

Read only the entries that exist and are relevant:

- the loaded `AGENTS.md` chain and `.codex/WORKSPACE_RULES.md`;
- `docs/knowledge/index.md` when present;
- `.codex-memory/README.md`, then the linked project recovery entry;
- the recovery entry for the named module, deliverable, or durable task when one exists;
- the project-wide file index, project plan, and relevant module plan or execution list.

For new projects, prefer `.codex-memory/current-state.md` as the project recovery entry. Existing projects may use `current.md` or another indexed name: discover it through `.codex-memory/README.md` and keep using it. Do not rename or migrate a working legacy entry merely to standardize the filename.

Extract task keywords before opening more files: deliverable, subsystem, version, status, decision, evidence ID, and requested action.

### 2. Retrieve in three layers

Follow [retrieval-and-promotion.md](references/retrieval-and-promotion.md):

1. Search filenames, headings, indexes, and memory registries to obtain candidate paths or IDs.
2. Read the narrow neighboring sections that establish chronology, status, or relationships.
3. Open full evidence or source material only for the candidates that survive filtering.

Do not load entire histories merely because they exist. Stop when the task's facts, authority, and open decisions are clear.

### 3. Build a compact context packet

Keep a working packet with these fields:

- goal and requested action;
- scope and explicit exclusions;
- current Source of Truth, project recovery entry, and relevant module or deliverable entry;
- frozen decisions and claim boundaries;
- completed, active, blocked, and unknown items;
- evidence paths or IDs;
- downstream artifacts affected by a change;
- unresolved user decisions.

Label inference as inference. Do not infer completion from file existence or conversation tone.

### 4. Map impact before changing state

For any material edit, classify relevant artifacts and relationships using [context-impact-map.md](references/context-impact-map.md). Identify the authoritative source, derived deliverables, reviews, indexes, and recovery entries that would become stale.

Edit the authoritative source first. Regenerate or update only affected derivatives. Do not fix a derivative while leaving its source inconsistent.

### 5. Promote the result to the correct layer

After a material decision, coordination event, or completed milestone:

- first update the authoritative plan, task status, decision record, evidence, or review record for traceable state;
- update the existing project recovery entry for the current goal, progress, next step, blocker, and links to affected modules or deliverables;
- update a module or deliverable recovery entry only when that durable area needs an independent resume point; do not create a full memory tree for every directory;
- put durable domain conclusions in formal project documentation or `docs/knowledge`;
- put repeated project boundaries in project rules;
- put a repeated method in a focused skill;
- leave native global memory as a generated recall layer and follow the host's explicit memory-update rules. Do not edit native memory to synchronize the project.

Do not duplicate full content across layers. Project memory is a short recovery summary and pointer, not a second task ledger, decision log, or evidence store. A cross-module delivery, blocker, dependency, or interface change must be recorded in the shared project coordination source; it cannot remain only in unsynchronized private memory.

### 6. Close with a consistency check

Confirm that:

- the current Source of Truth and version are named correctly;
- status labels match evidence;
- successor and derivative relationships remain valid;
- the project index and current-state entry are not stale;
- project and affected module or deliverable recovery entries point to the same authoritative status;
- sensitive, private, or machine-specific data were not copied into shared project files.

## Native Memory Diagnosis

When the global memory store is empty or stale, use [native-memory-diagnostics.md](references/native-memory-diagnostics.md). Diagnosis is read-only unless the user explicitly authorizes a configuration or memory update. Do not hand-edit generated native memory files to manufacture a successful result.

## Output

For read-only recovery, report the conclusion, supporting paths, conflicts, and remaining unknowns. For changes, name the authoritative file changed, affected derivatives, validation performed, and any intentionally deferred updates.
