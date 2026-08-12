# Scientific Computation Verification

Select checks from credible failure modes; record `not-applicable` only with a reason.

## Contract and numeric integrity

- Validate units, coordinate systems, time bases, sign conventions, identities, versions, and hashes at interfaces.
- Check NaN/Inf behavior, solver termination, tolerance meaning, bounds, and invalid-domain failure behavior.
- Confirm deterministic runs reproduce within the declared tolerance; record all random seeds.

## Physics and mathematics

- Dimensional consistency.
- Conservation laws or balance residuals.
- Symmetry, monotonicity, positivity, boundedness, or other invariants.
- Limiting and degenerate cases.
- Analytic, manufactured, or independently calculable cases.
- Grid, time-step, quadrature, sample-size, or iteration convergence.
- Sensitivity to important uncertain parameters.

## Evidence identity

- Separate calibration, tuning, verification, and validation datasets.
- Verify the correct experimental condition, geometry, material, sensor, and preprocessing version.
- Record excluded data and the decision basis.
- State the model applicability domain and test at or beyond important boundaries.

## Comparison and regression

- Use stable baselines with code/input identities, not screenshots or manually copied numbers.
- Compare like-for-like units, conditions, aggregation, and uncertainty.
- Record expected numerical tolerance and why it is scientifically acceptable.
- Treat a changed result as an investigation until code, inputs, and model semantics explain it.

## Performance

- Measure only when runtime or scale affects usability or acceptance.
- Record hardware, concurrency, problem size, warm-up, repetitions, and summary statistic.
- Do not trade scientific correctness for speed without an approved accuracy/performance contract.
