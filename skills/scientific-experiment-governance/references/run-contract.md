# Scientific Run Contract

## Run identity

Use a collision-resistant stable form such as `YYYYMMDDTHHMMSSZ-<short-id>`. A rerun with changed code, input, config, or seed receives a new `run_id`; use `parent_run_id` or comparison metadata to link it.

## Required formal identities

- Project and run IDs.
- Code revision/version, source hash where needed, and dirty-worktree state.
- Source snapshot or patch artifact when `dirty=true`.
- Model name/version and governing-source identifiers.
- Configuration path and SHA-256.
- Input IDs, roles, paths, SHA-256, and units or unit-contract reference.
- Environment/platform and dependency-lock identity.
- Executed command, working-directory role, UTC start/end timestamps, exit code, stdout/stderr logs, elapsed time, and relevant resource/hardware identity.
- Determinism declaration and random seeds.
- Output IDs, roles, paths, SHA-256, and media types.
- Validation report path/hash and overall status.
- Any pre-approved requirement waiver identity, rationale, authority, and evidence; apply it by updating the verification matrix before execution and recording the affected check as `not-applicable` with a reason.
- Supported claim IDs and known limitations.

Paths in the manifest are relative to the run directory and must not escape it. External immutable inputs may use `uri` instead of `path`; retain their canonical content hash and acquisition/cache evidence. Formal outputs, config, logs, validation, source snapshots, and figure files remain local hashed artifacts.

## Lifecycle

```text
planned -> running -> completed -> verified -> released
                 \-> failed
completed/verified -> superseded
```

`completed` means execution ended and expected artifacts exist. `verified` means every applicable required verification passed; a failed, partial, or not-run required check cannot be accepted after the fact. `released` requires a frozen artifact identity.

Do not reuse a run ID when promoting an exploratory result whose original code, inputs, config, environment, seeds, command, logs, and outputs cannot all be frozen exactly. If they can be frozen, complete the formal bundle under the same ID before it is cited; otherwise rerun under a new ID linked with `parent_run_id`.

## Output tiers

- `tmp/`: disposable intermediates, never a report source.
- `runs/<run_id>/`: immutable formal run bundle after verification.
- `releases/<release-id>/`: selected, frozen deliverables referencing run IDs.

Do not create new `output_test2_final_revised` style directories for formal work. Use stable run IDs and manifests instead.
