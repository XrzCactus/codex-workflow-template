---
name: spec-coding
description: Guide new programs, feature development, recurring defects, refactoring and software acceptance from requirements through independent review. Use for software design, public interfaces, schemas, migrations, cross-module contracts, core algorithms and consequential behavior changes. Keep small reversible edits lightweight and design-only requests read-only.
---

# Spec Coding

Lead the work from the user's request. Infer the current phase and the smallest adequate process. The user need not name a skill, remember a sequence, activate a client mode or repeat an earlier instruction.

## Start or resume

1. Identify the requested outcome and authority. Design, diagnosis, planning, review and acceptance alone are read-only. Verification does not authorize repairs, production writes or external actions. Return the requested analysis in chat unless a document was requested. A request to write a spec authorizes that artifact only. A request to implement, fix or refactor authorizes work within its stated scope. Respect active client restrictions and project rules.
2. Inspect the relevant instructions, existing requirements, design, plan, code, tests and evidence. Resume at the earliest **affected** gap. Reuse valid work and prior decisions. For review or acceptance of an existing program, go directly to the corresponding checks.
   - If an earlier grilling or discovery discussion recorded accepted terms, decisions and reasons, examples, or open assumptions, reuse them. Map confirmed terms to interfaces, units and data semantics. Map examples to observable requirements and acceptance checks. Carry decisions and reasons into design. Verify a material open assumption with the smallest discriminating check. Revisit a settled point only when evidence conflicts or a choice could change the outcome. Grilling is optional and is never a prerequisite for SC-0.
3. For substantial work, briefly explain the current stage, known basis, next verifiable outcome and any material decision at kickoff, meaningful transitions or a change of direction. Omit empty fields. Present real tradeoffs with a recommendation. Only pause dependent work for unresolved choices that change scope, technical meaning, public behavior, compatibility, failure policy, acceptance, external effects or irreversible actions. Continue independent work.

## Choose the scope

| Level | Decision | Work product |
| --- | --- | --- |
| SC-0 | Clear, local and reversible, with no material contract or data impact. Includes a simple one-off script. | Use the request as the mini-spec, inspect relevant code, implement the smallest complete change if authorized, run focused checks and report. No compulsory file, plan or delegation. |
| SC-1 | A bounded new tool, feature or refactor with meaningful design choices, or a change to a public API, schema, data semantics, compatibility or failure behavior. | Use one concise specification with design, runnable increments and verification mapping, or extend the existing equivalent. |
| SC-2 | Core algorithm, data migration, cross-module architecture, high-consequence behavior or a long, multi-stage system. | Link requirements, design, verification matrix and milestones in the established project records. Use `$layered-project-planning` when needed. |

Choose by impact. A short patch to a critical calculation can be SC-2. File count alone never requires escalation. Prefer the lower level when the extra risk is speculative. Explicit requests for review, testing or a particular deliverable still apply at every level.

## Guide development

For SC-1/2 use the applicable parts of [Development lifecycle](references/development-lifecycle.md). Combine steps and stop at the requested boundary. These are engineering checks. They add no approval gates. Keep any required record in the project's existing format or adapt [Spec template](references/spec-template.md).

- **Define and design (01–05).** Establish the problem, testable requirements and independent acceptance basis before coding. Set architecture, data semantics and failure behavior. Check uncertain technical assumptions, then break the work into runnable user-visible increments.
- **Build and verify (06–07).** With authority, proceed through implementation and targeted tests. Adapt internals to evidence. Simplify as you go. For any recurring failure, including a small fix, apply [root-cause checks](references/development-lifecycle.md#when-a-problem-returns) before adding another workaround.
- **Review and accept (08–10).** Arrange [independent review](references/independent-review.md) for explicit requests, material SC-1 risks and significant SC-2 milestones including delivery. Repair supported findings within scope and recheck affected behavior. Trace the delivered result to the original requirements and authorized changes. Distinguish self-checks, independent review and actual acceptance.

For scientific computing, read [Scientific computing](references/scientific-computing.md). Link each relevant physical and numerical check to evidence. Use `$scientific-experiment-governance` for formal runs when available. Separate software verification from model validity. Enable learning or pairing only for a requested or agreed learning objective.

## Close the requested scope

Report what was delivered, what actually ran, which requirements passed, failed or remain unverified, and material limitations. Missing required review or evidence stays open. Reuse current evidence and stop after the applicable checks pass. Update only affected authoritative records, instructions, examples and handoff pointers. Do not invent follow-up work.
