# Scientific Computing Adapter

Use this reference for scientific models, simulations, optimization, calibration, validation, and report-producing numerical code. It extends the normal specification; it does not replace project physics, data contracts, or `$scientific-experiment-governance`.

## Specification fields

Record only applicable fields:

- Governing equations, literature or standard identifiers, and implemented version.
- Variables, types, units, coordinate systems, sign conventions, time bases, and reference frames.
- Model assumptions, closures, applicability domain, and invalid-domain behavior.
- Input roles: measured, literature-derived, calibrated, synthetic, or model output.
- Calibration and validation dataset identities and non-overlap policy.
- Solver, discretization, tolerance, convergence, randomness, and determinism semantics.
- Expected outputs, uncertainty, numerical tolerances, and acceptance interpretation.

## Design review

Discuss at the depth of the change:

1. module boundaries between domain model, numerical solver, data adaptation, calibration, validation, and presentation;
2. domain objects and unit-bearing data contracts;
3. pure equations/functions versus stateful iteration and I/O;
4. convergence, failure, invalid input, out-of-domain, and partial-result paths;
5. evidence that distinguishes code verification from scientific validation.

Do not accept a design whose fallback silently replaces a failed scientific calculation with a plausible value.

## Verification menu

Assign stable verification IDs to relevant checks:

- dimensional consistency and interface unit checks;
- analytic, manufactured, or independently calculable cases;
- conservation/balance residuals and mathematical invariants;
- limiting, degenerate, and boundary cases;
- grid, time-step, iteration, quadrature, or sample-size convergence;
- deterministic replay and random-seed capture;
- sensitivity and uncertainty checks for influential parameters;
- calibration/validation identity separation;
- like-for-like comparison of conditions, units, aggregation, and uncertainty;
- applicability-domain and explicit out-of-domain failure behavior;
- regression baselines whose code, inputs, config, and expected tolerances are all identified.

Passing implementation tests proves conformance to the code contract. It does not by itself prove the physical model is validated or suitable for a new domain.

## Run linkage

When a change produces formal scientific results, link the specification and verification IDs to a governed `run_id`. The run manifest captures executable evidence; the specification captures intended behavior and acceptance meaning.
