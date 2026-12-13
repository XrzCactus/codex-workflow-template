# Independent Review

## When to review

- **SC-0** uses implementer self-checks and focused verification.
- **SC-1** calls for independent review only when a credible failure would have material consequences or the user explicitly requests it.
- **SC-2** schedules review by a non-implementer at significant milestones and before delivery. Set the scope and depth according to the risk at each point. Reuse documented coverage for the same unchanged revision when it covers the current acceptance criteria and risks.

## Handoff and independence

For required review, use an available independent reviewer or delegate a bounded read-only pass to a fresh subagent under the active delegation rules. Keep implementation ownership with the author. Do not make the user repeat the review prompt. Provide the original request and constraints, authoritative specification and design, exact revision or diff with its base, affected modules and interfaces, and requirement-to-verification mapping. Include test commands and results, evidence locations, known gaps, and decisions that shape behavior.

Review read-only by default. Use the handoff to locate primary evidence and reach your own conclusions from the requirements, code, tests, and artifacts. Stay within the authorized scope, including any verification you run. External operations require existing authorization. If an independent reviewer is unavailable, record independent review as pending or unavailable and report any implementer self-check separately.

## Review checklist

Trace affected entry points, dependencies, data and failure paths. Scale inspection and verification to consequential risks. For scientific code, apply relevant checks from [Scientific Computing Adapter](scientific-computing.md).

1. Does the change meet the original requirement, constraints, and acceptance criteria?
2. Are the technical design and core algorithms correct under their assumptions, edge cases, and failure conditions?
3. Are module boundaries and dependencies consistent with the contracts and callers?
4. Does the change introduce duplication, compatibility code with no supported caller, or unnecessary abstraction?
5. Does a patch conceal the root cause or leave another path to the same failure?
6. Are the tests independently grounded in the contract or a credible reference, and would they fail for the defects they are meant to catch?
7. Is there a simpler feasible implementation that preserves the required behavior?
8. What issues materially affect acceptance, operation, or maintenance?

## Report and verify fixes

List evidence-backed findings by severity, highest first. For each finding, give the file and line or equivalent locator, triggering condition, practical impact, and a specific recommendation. Report when no material findings are supported. Record the revision, coverage, checks run, and evidence gaps. Follow existing acceptance rules without adding approval gates.

After fixes, inspect the revised diff, recheck affected findings and nearby behavior, and rerun relevant checks within authority. Record the verified revision, supporting evidence, and any unresolved items.
