# `{task name}` technical specification

Reuse the existing record where possible. Keep only applicable fields. Link the original request and known evidence. Record an expectation before coding and the actual outcome after testing. Status values do not introduce approval steps.

## Metadata

| Field | Value |
| --- | --- |
| Spec ID | `{SPEC-ID}` |
| Status | `DRAFT / IMPLEMENTING / VERIFYING / OPEN / DONE` |
| Risk level | `SC-1 / SC-2` |
| Version | `{version}` |
| Source of truth | `{links}` |
| Implementation authority | `{original request or later instruction}` |

## Outcome

- Goal: `{...}`
- Current problem and evidence: `{...}`
- Done When: `{...}`
- Non-goals: `{...}`

## Scope and constraints

- In scope: `{...}`
- Out of scope: `{...}`
- Runtime, dependency, license, security, and compatibility constraints: `{...}`

## Contracts and data semantics

| Name | Meaning | Type / format / unit | Producer | Consumer | Invariant |
| --- | --- | --- | --- | --- | --- |
| `{field}` | `{...}` | `{...}` | `{...}` | `{...}` | `{...}` |

- Interfaces and schemas: `{...}`
- Identity, version, hash, and ordering rules: `{...}`
- Errors, retry, fallback, rollback, and forbidden silent behavior: `{...}`

## Requirements

| ID | Testable requirement | Priority | Verification ID |
| --- | --- | --- | --- |
| `FR-001` | `The system must ...` | `P0` | `VT-001` |

## Design

- Architecture and boundaries: `{...}`
- Domain objects and data flow: `{...}`
- Functions and interfaces: `{...}`
- Algorithm and edge conditions: `{...}`
- Alternatives and tradeoffs: `{...}`

## Technical feasibility when uncertain

| Assumption | Smallest useful check | Success criterion | Observed evidence | Design decision |
| --- | --- | --- | --- | --- |
| `{risk}` | `{trial or existing evidence}` | `{expected}` | `{result or pending}` | `{keep or revise}` |

## Implementation plan

- Existing plan links: `{...}`
- Runnable increments, real entry point and observable result for each: `{...}`
- Migration or rollback sequence: `{...}`

## Verification matrix

| Check | Requirement | Method and level | Independent basis and pass condition | Actual outcome and evidence | Status |
| --- | --- | --- | --- | --- | --- |
| `VT-001` | `FR-001` | `{caller, input, check}` | `{reference, expected result, tolerance}` | `{observed value, revision, evidence link}` | `pass / fail / unverified` |

## Review, repair and acceptance

- Record the review type, reviewer independence, revision, coverage and evidence gaps.
- Link material findings to their root cause, correction and focused recheck. Reference unchanged coverage where valid.
- Summarize the original scope, authorized changes, user-path result, remaining limits and acceptance decision. Leave pending review or user sign-off explicit.

## Risks and decisions

| ID | Type | Description | Blocking | Decision / status |
| --- | --- | --- | --- | --- |
| `Q-001` | `question / risk / assumption` | `{...}` | `yes / no` | `{...}` |
