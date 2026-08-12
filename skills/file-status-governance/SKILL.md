---
name: file-status-governance
description: Govern document versions, status prefixes, successor relationships, material classes, and a single project-wide file index. Use for long-running projects with competing report versions, mixed source and generated materials, renames that can break references, archive cleanup, or requests to establish or audit document status governance. Do not use for ordinary source-code filenames or a small one-off folder.
---

# File Status Governance

Make the current authoritative document easy to identify without destroying history. Keep lifecycle status separate from evidence or material class.

## Decide whether governance is needed

Use this workflow when at least one condition holds:

- a document family has multiple drafts or historical versions;
- users cannot tell which report, plan, or review file is authoritative;
- renaming can break inbound links, plans, memory, or indexes;
- the project mixes formal evidence, internal requirements, navigation records, and temporary outputs;
- the user asks for a version cleanup, archive, or unified material index.

Skip it for code files, stable data IDs, source PDFs, bibliographic databases, generated caches, and small folders without version competition.

## Status vocabulary

| Prefix | Meaning | Required invariant |
| --- | --- | --- |
| `(MAIN)` | Current authoritative file in one document family | Exactly one per family |
| `(WIP)` | Active working draft | Not a formal conclusion entry point |
| `(RVW)` | Candidate under review | Review outcome is recorded in the index |
| `(REF)` | Current supporting reference, matrix, or evidence note | Does not replace the main document |
| `(SUP)` | Previously valid, now superseded | Successor is recorded |
| `(ARC)` | Historical snapshot or completed-stage record | Used only for traceability |
| `(VOID)` | Known-invalid file | Reason and replacement are recorded |

Typical lifecycle: `(WIP) -> (RVW) -> (MAIN) -> (SUP) -> (ARC)`. Use `(VOID)` only for known-invalid content, not simply for an old version.

Do not prefix `README.md`, `AGENTS.md`, `plan.md`, `todo.md`, the project-wide index, raw PDFs or data, BibTeX/JSON, Zotero attachments, stable-ID literature cards, source code, test fixtures, or generated caches unless the project already has a stronger convention.

## Maintain one project index

Prefer `docs/项目文件与资料总索引.md`, unless the project has an established equivalent. Do not create a second parallel source index. Merge or convert older indexes into compatibility pointers when practical.

Use [index-template.md](references/index-template.md) and record, at minimum:

- document family, current status, path, and current role;
- predecessor and successor for `(SUP)` or `(VOID)` files;
- material class and whether it may support a formal claim;
- source, citation, confidentiality, and reuse boundaries;
- last review date and known issues.

Status answers whether a file is current. Material class answers how the file may be used. Never infer one from the other.

## Safe audit and rename workflow

When the user asks only for an audit or proposal, remain read-only and return a rename/index plan.

When changes are authorized:

1. Inventory candidate files and group them into document families by responsibility, not merely by similar names.
2. Identify the current authoritative file from content, inbound references, project decisions, and timestamps; do not use modification time alone.
3. Scan all inbound Markdown links and plain-text path references before renaming.
4. Verify every source exists, every destination does not, and every resolved path stays inside the intended project.
5. Prefer exact, recoverable renames. Preserve history; do not delete content merely because it is superseded.
6. In the same change, repair links and update plans, project memory, knowledge indexes, and the project-wide material index.
7. Scan for old path remnants and validate relative links.
8. Verify one `(MAIN)` per document family and complete successor/reason fields for `(SUP)` and `(VOID)`.

If all references cannot be repaired in the same round, do not perform the rename.

## Markdown paths

Status prefixes contain parentheses. Wrap Markdown link targets in angle brackets:

```markdown
[主文档](<./reports/(MAIN)主文档.md>)
```

## Completion checks

- Every governed document belongs to an explicit family and has an unambiguous current role.
- Each family has at most one `(MAIN)`; families needing a main document have exactly one.
- Every `(SUP)` has a successor; every `(VOID)` has a reason and replacement or an explicit statement that none exists.
- No old filename remains in live references.
- Relative links resolve and the project-wide index matches the filesystem.
- No raw source, stable ID, or generated artifact was renamed without a project-specific reason.
