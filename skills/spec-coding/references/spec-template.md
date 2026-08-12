# `{task name}` technical specification

Delete sections that do not affect the task. Do not fill fields with invented content.

## Metadata

| Field | Value |
| --- | --- |
| Spec ID | `{SPEC-ID}` |
| Status | `DRAFT / REVIEW / APPROVED / IMPLEMENTING / VERIFYING / DONE` |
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

## Implementation plan

- Existing plan links: `{...}`
- Ordered implementation steps: `{...}`
- Migration or rollback sequence: `{...}`

## Verification matrix

| Verification ID | Requirement ID | Level | Method | Passing condition | Evidence |
| --- | --- | --- | --- | --- | --- |
| `VT-001` | `FR-001` | `unit / integration / system / review` | `{...}` | `{...}` | `{path or result}` |

## Risks and decisions

| ID | Type | Description | Blocking | Decision / status |
| --- | --- | --- | --- | --- |
| `Q-001` | `question / risk / assumption` | `{...}` | `yes / no` | `{...}` |
