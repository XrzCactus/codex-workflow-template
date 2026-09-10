---
name: spec-coding
description: Apply risk-scaled specification-driven development to code changes. Use for public API or schema changes, data migrations, cross-module contracts, core algorithms, significant compatibility or failure-strategy changes, and long-running implementation work that needs traceable requirements and verification. Skip the formal workflow for small local reversible edits unless the user explicitly asks for a spec.
---

# Spec Coding

Use the lightest process that still makes the requested change safe, testable, and reviewable. Project rules and the user's stated scope take precedence.

## Classify the task

- `SC-0`: local, reversible change with no public contract or data-semantics impact. Keep a mini-spec in the conversation or internal working notes; do not create files solely for ceremony.
- `SC-1`: a feature or fix that changes a public interface, schema, persistent data, compatibility boundary, failure behavior, or important algorithm. Create a concise repository spec and design record.
- `SC-2`: cross-module architecture, migration, core algorithm, safety-critical behavior, or a long-running multi-stage program. Create a spec, design, verification matrix, and update the established project/module planning structure; use `$layered-project-planning` when available.

If classification is borderline, choose the lower level unless a credible failure mode justifies the higher one.

## Establish authority and source of truth

1. Read the applicable `AGENTS.md` chain and only the project files relevant to this change.
2. Identify the implementation, tests, data contracts, runtime constraints, and authoritative project documents.
3. Treat a request to diagnose, review, explain, or draft a spec as read-only. Treat an explicit request to fix, implement, update, or refactor as implementation authority within the stated scope.
4. Pause only when a missing choice would materially change a public interface, data meaning, compatibility, failure strategy, acceptance result, external side effect, or irreversible operation.

## SC-0 workflow

1. State the intended behavior and non-goals only when they are not already obvious.
2. Inspect the relevant implementation and tests.
3. Make the smallest complete change.
4. Run focused checks proportional to risk.
5. Report the outcome, verification, and only material residual risk.

Do not create a formal spec, design document, plan tree, or learning artifact for routine SC-0 work.

## SC-1 and SC-2 workflow

### 1. Discover

Record current behavior and concrete evidence. Inventory only resources that affect this change.

### 2. Draft the specification

Use [spec-template.md](references/spec-template.md) as a menu, deleting sections that do not apply. Requirements must use testable wording and stable IDs. Include:

- goal, context, scope, non-goals, constraints, and source of truth;
- interfaces, identities, schemas, units, versions, and compatibility boundaries;
- failure, retry, fallback, and rollback behavior where relevant;
- risks and open questions that genuinely affect the result;
- a requirement-to-verification mapping.

For scientific models, simulations, optimization, calibration, or validation code, read [scientific-computing.md](references/scientific-computing.md). Apply only the checks supported by credible model and numerical failure modes. Use `$scientific-experiment-governance` for formal run artifacts; keep code-change specification and run governance as linked but distinct responsibilities.

### 3. Align the design

Discuss only decisions with real alternatives, in this order:

1. architecture and module boundaries;
2. domain objects, fields, types, units, and invariants;
3. functions, interfaces, and data flow;
4. algorithms, edge conditions, and failure paths;
5. tests and acceptance evidence.

When one path is clearly best, recommend it directly. If the user's original request already authorized implementation, design approval is the final gate; do not ask for a duplicate implementation confirmation.

### 4. Plan and implement

- `SC-1`: maintain a short implementation sequence and verification matrix in the spec or an existing plan.
- `SC-2`: connect the implementation sequence to the project plan, relevant responsibility-module plan, and short-horizon execution checklist when those granularities are useful. Update the established hierarchy instead of creating a parallel plan or forcing a fixed stage-directory layout.
- Keep module responsibility independent from milestone stage: a cross-module change may involve modules at different maturity states. Coordinate interface, dependency, and acceptance changes through the project-level plan or main coordination thread.
- Keep implementation within the authorized contract. If scope, interface, or data semantics change materially, update the spec and realign before continuing.

### 5. Verify and close

- Map every key requirement to a passing check or explicit evidence.
- Run focused tests plus established lint, type, format, and integration checks required by the affected boundary.
- Update only documents, examples, plans, indexes, and status records made inaccurate by the change.
- Leave explicit placeholders for unavailable evidence; never convert assumptions into completed claims.
- For scientific changes, map relevant dimensional, invariant, limiting-case, convergence, determinism, calibration/validation, and applicability-domain checks to verification IDs.

## Definition of Ready for SC-1/SC-2

- Goal, scope, non-goals, contracts, units, failure behavior, resources, and risks are clear.
- Architecture, data structures, interfaces, algorithms, and verification mapping have been discussed at the depth their impact requires.
- No outcome-changing question remains unresolved.
- The design is approved; implementation is authorized either by the original request or an explicit later instruction.

## Definition of Done

- Implementation matches the approved requirements and design.
- Relevant tests and quality checks pass with traceable evidence.
- Public behavior, configuration, examples, and authoritative documentation are consistent.
- Plans and status records are closed without inventing follow-up work.
- Residual risks are reported only when they affect use or a later decision.

## Optional learning track

Enable learning-oriented pairing only when the user asks to learn or the project has an active learning plan. Then agree on a user-owned implementation or test slice, prerequisite knowledge, review method, and learning Done When. Do not change production structure or comment density merely to make it instructional.
