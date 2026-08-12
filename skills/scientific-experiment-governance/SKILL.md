---
name: scientific-experiment-governance
description: Govern reproducible scientific computations, simulations, optimization studies, calibration or validation runs, and report-producing experiments. Use when outputs must trace to code, configuration, inputs, units, environment, random seeds, verification checks, figures, and supported claims; especially for formal comparisons, safety-relevant models, or long-running engineering research. Skip full governance for disposable local exploration unless it enters a report or decision.
---

# Scientific Experiment Governance

Make a formal scientific result reproducible and auditable without forcing release-grade ceremony onto every exploratory run.

## Classify the run

- `exploratory`: local investigation, reversible, not cited or used for a decision. Record the command/config and obvious limitations; upgrade before reuse.
- `formal`: used in comparison, calibration, validation, a report, patent support, or an engineering decision. Require the full run bundle.
- `release`: externally delivered or frozen baseline. Require the full bundle, independent verification, stable artifact paths, and release identity.

If an exploratory output enters a figure, report, requirement decision, or baseline comparison, rerun or promote it as `formal`; do not relabel an undocumented result after the fact.

## Discover authority

1. Read the project rules, approved spec/design, data contracts, test tools, and existing run conventions.
2. Reuse an existing stable manifest schema if it covers the requirements below.
3. Use `$spec-coding` for public interfaces, core algorithms, data semantics, cross-module contracts, or high-risk model changes.
4. Do not migrate historical output directories merely to make the tree look uniform.

## Create a formal run bundle

Prefer `runs/<run_id>/` or the project's established equivalent:

```text
run_manifest.json
config/
inputs/ or input references
outputs/
figures/
logs/
validation_report.json
figure_lineage.csv
```

1. Generate a stable `run_id`; never reuse it for different inputs or code.
2. Freeze code identity, dirty-worktree state, config, units, dependency lock, environment, and randomness.
   - A dirty worktree requires a source snapshot/archive or patch artifact with a hash; a commit ID plus `dirty=true` is not reconstructible by itself.
3. Hash every formal input, configuration artifact, validation report, and reported output with SHA-256.
4. Record model name/version, governing equations or source references, assumptions, calibration identity, and validation identity.
5. Execute the calculation using the project-approved command. Do not hide failures with fallback outputs.
   Record command, working-directory role, start/end time, exit code, stdout/stderr log paths, runtime, and relevant resource identity.
6. Run project tests plus applicable scientific checks from [scientific-verification.md](references/scientific-verification.md).
7. Record each validation check, its evidence, and pass/fail/partial/not-run status.
8. Register every formal figure in `figure_lineage.csv` before citing it in a report.

Copy the files in `assets/` only when the project lacks equivalent contracts. Read [run-contract.md](references/run-contract.md) before adapting field names or lifecycle states.

## Preserve evidence boundaries

- Distinguish measured data, literature-derived values, calibrated parameters, model outputs, synthetic fixtures, and presentation-only data.
- Keep units explicit at interfaces and in data dictionaries; a label in a plot is not a substitute for input units.
- Never describe a mock, synthetic run, spatial overlay, or file-exchange stub as real-system integration or empirical validation.
- Calibration success is not validation. Do not use the same identity as both without an explicitly approved cross-validation design.
- A failed or partial check remains visible in the validation report and overall run status.

## Validate and close

Run from the skill directory:

```powershell
python scripts/validate_run_bundle.py <run-directory>
```

The validator defaults to the formal verification gate: it requires `run_kind=formal|release`, `lifecycle_status=verified|released`, successful execution, `verification.overall_status=passed`, no failed/partial/not-run checks, matching report status, and complete figure lineage for reported figures. Use `--structural-only` only while building a run bundle; that mode cannot support a verified claim. Also run the project's own tests, lint, type checks, domain validation, and rendering checks required by its rules.

Report the run ID, code identity, config/input hashes, output paths, validation status, figure IDs, limitations, and any check not run. Do not call the run reproducible when required files or hashes are missing.
