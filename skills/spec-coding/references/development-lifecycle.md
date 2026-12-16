# Development lifecycle

Use the relevant phases in one conversation or across existing project records. For ongoing work, locate the current deliverable, accepted decisions, evidence and next gap before choosing a phase. Adjust the order when a finding invalidates an earlier assumption.

## Define and design

### 01 · Define the problem

Establish who needs which observable outcome, why the current behavior falls short and what is already available. Inspect a representative input, failing case or actual use path. Identify the mechanism in any reference implementation that addresses the problem and whether it can be reused. State the current scope and non-goals.

### 02 · Analyze requirements

Translate outcomes into testable requirements with stable IDs. Map each to the check, expected result or tolerance, and an independent basis for that expectation **before implementation**. Use a user example, a contract, an independently computed fixture or an external reference appropriate to the task. Preserve the original baseline and identify any authorized changes. Group unresolved decisions that affect the outcome. Give a recommendation and the consequences of each genuine alternative.

### 03 · Design the architecture

Trace the normal path and consequential failure paths from inputs to users. Assign one owner per domain rule. Define module responsibilities, data flow, public interfaces, types, units, identities, invariants and relevant migration, compatibility or rollback behavior. For algorithms, state assumptions and limits. Decide only the details needed to protect these contracts. Leave internal helpers and execution order flexible.

### 04 · Validate the technical approach

Identify the assumption most likely to invalidate the design. Use existing evidence first. If necessary and authorized, run the smallest discriminating calculation, prototype, interface trial or representative measurement. State the pass condition, observation and decision. Revisit phase 03 if the approach fails, or phase 02 if the target conflicts with the evidence. Where no material uncertainty remains, proceed without a prototype. In planning-only work describe any needed trial and leave its result open.

### 05 · Break down the work

Choose the smallest runnable path from a real entry point through the core behavior to observable output. Give each subsequent increment an expected result and check. Keep later milestones coarse. Reuse the current plan. Where SC-1/SC-2 work has real module or sequencing dependencies, record the blockers, write ownership boundaries and acceptance checks in that plan. Link to authoritative evidence so the plan can track acceptance without duplicating evidence. Parallelize only independent work. In modular projects, coordinate shared contracts, affected consumers and integration ownership through the existing project structure. Do not create a separate ticket ledger. A delivery phase does not create a new module.

## Implement and verify

### 06 · Implement one runnable increment

Start when the slice has an authorized scope, defined behavior and check, and no unresolved decision that would change its outcome. Exercise the first path early. Preserve unaffected callers and in-flight work. Simplify duplicated rules and obsolete branches in scope where evidence establishes that this is safe. Avoid speculative options, abstractions and compatibility layers.

### 07 · Test and debug

Reproduce faults against a known expectation. Run focused tests, then the interface, integration, regression, performance and established quality checks justified by the change. Check both a normal path and credible failures. A changed public contract needs a consumer check. Preserve the failing example when it protects against recurrence. Never weaken an acceptance criterion to match current output.

#### When a problem returns

On recurrence, growing special cases, a fix that breaks another path, or a scale change that defeats the approach, stop stacking patches. Compare the failing and passing paths, the earlier fix and relevant evidence. Locate the earliest broken assumption in the requirement, domain model, architecture, data, interface, algorithm, implementation, test or environment.

Compare a local correction, scoped refactor and changed design against the same criteria of correctness, maintenance, regression risk, migration and verification cost. Choose the smallest complete correction at the responsible layer. A repeated symptom triggers analysis, not an automatic rewrite. Return to the affected phase, update changed decisions and verify the original failure plus related behavior.

## Review and accept

### 08 · Independently review

Use [Independent review](independent-review.md) at the applicable milestones. Include the current integrated structure and representative user path. Record the review coverage and any unresolved findings in the existing work record.

### 09 · Repair and refactor as needed

Triage findings against evidence. For behavior-preserving refactors, protect current behavior with tests before restructuring. Identify contract changes separately and revisit design or requirements when needed. Only the implementation owner makes authorized edits. Recheck affected evidence and request focused independent follow-up for material fixes. If the user requested review alone, return findings without repairs. Skip changes when there is no supported defect or useful simplification.

### 10 · Accept the delivered outcome

First reuse applicable evidence. Check an actual caller or documented entry point only within existing authority, using an isolated verification environment where needed. If an entry point would mutate live data, start jobs or cause other side effects without corresponding permission, leave that check unverified and continue safe checks. Compare the delivered revision against the baseline from phase 02 and any authorized changes. For batches compare the usable outputs with the requested total. Capture the actual outcome, evidence location and status per requirement. A result copied from the implementation itself cannot establish its correctness. Keep missing evidence, unresolved material findings or outstanding user acceptance visible.

Deliver runnable instructions, version or input references and limitations where relevant. Record the next open action in existing project state only when work continues. Reuse valid checks for unchanged behavior.
