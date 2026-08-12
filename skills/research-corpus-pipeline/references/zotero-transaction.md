# Zotero Transaction Protocol

## Read-only preflight

1. Run the Zotero skill status check.
2. Resolve the exact target collection and retain its collection key; do not rely only on the currently selected UI collection.
3. Freeze the intended records into an import manifest with batch ID, source file, canonical IDs, expected count, target collection key, and timestamp.
   Validate the frozen file with `validate_zotero_import_batch.py --require-write-ready --min-count <pilot-size>` before presenting or writing the batch.
4. Search the library and target collection by DOI, patent family, and normalized title. Classify each record as `create`, `link-existing`, `merge-review`, or `reject`.
5. Present unresolved collisions before writing.

## Write

1. Confirm that the user's request authorizes the exact import/tag/move/merge operation.
2. Import no more than 20 records per batch unless a tested project procedure allows more.
3. Do not perform a second write while the first response is ambiguous.

## Read-back and reconciliation

1. Search every planned canonical ID after the write.
2. Record the returned Zotero item key, citation key, collection membership, and attachment state.
3. Compare planned, created, linked, unresolved, and rejected counts.
4. Treat connector timeout as `outcome-unknown`, not `failed`. Read back before retrying.
5. If duplicates were created, stop additional batches and prepare a merge review; do not silently delete records.
6. Run `validate_zotero_import_batch.py --require-reconciled` before declaring a batch closed.

## Partial-write recovery

- Preserve the frozen manifest and write/read-back logs; never rewrite them to match the outcome.
- Mark the batch `outcome-unknown` until every canonical ID is reconciled.
- Update registry rows only from read-back evidence and append status events; do not advance missing records.
- Prepare a correction manifest for wrong collection membership, tags, or attachments and obtain authority for the exact corrective writes.
- Never automate rollback of a Zotero merge. Review the surviving item, children, collection membership, citation key, and document links first.
- Restore a damaged local registry from version control or the pre-write backup, then reapply only verified read-back facts.
- Resume new batches only when planned/created/linked/unresolved/rejected counts reconcile and unresolved records are zero or explicitly removed from scope.

## Better BibTeX and exports

- On Zotero 8/9, the citation key is a native Zotero field. BBT provides generation and robust Bib(La)TeX export.
- Adopt a project key pattern before first formal export. Do not mass-regenerate keys already referenced by documents.
- Configure collection-scoped auto-export only after a manual export and citation audit pass.
- Keep the generated `references.bib` in the project only when the project's build or writing workflow needs it.
- Never repair metadata by editing the generated `.bib`; update Zotero, then regenerate.
