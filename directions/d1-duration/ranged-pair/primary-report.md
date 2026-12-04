# Sealed primary sparse-ring report (A)

[Issue #14](https://github.com/clickbytes/time-matters/issues/14).
The [frozen protocol](protocol.md) was read at commit `cbce6d4`. This
report was prepared without access to B or C code or results.

**Decision: unresolved for both ranges.** All 24 rings returned an
exploratory estimate with a complete momentum stencil, but A did not
certify the highest eligible level at rest or a lower gap to all other
spectrum at the stencil points. A therefore supplies no accepted `Q`
or fitted order. This is an execution limit, not a result about equality
to one or about a nonunit continuum limit.

## Calculation

The sparse fibre applies the tensor coin, the conditional shifts, then
the target-site profile at `r_j = 2 lambda j`. Four shift-invert Ritz
pairs were retrieved at each frozen rest shift. Deduplication used the
frozen phase tolerance and inspected eigenvector overlap within the
highest phase cluster. In the rest gap, exactly one candidate phase was
returned on each ring. The largest detected candidate was carried forward
before applying the binding and curvature checks. This candidate search
does not exclude a closer level in the strip above it.

At nonzero momentum the four free spectral arcs were recomputed. For
signed branch `(a,b)`, the interior extrema satisfy
`a v1((K+p)/2) = b v2((K-p)/2)`. Since `v_i(k)` is the same odd
strictly increasing function of `sin(k)/tan(theta_i)` for the two
constituents, the extremum equation reduces to
`tan(theta2) sin((K+p)/2) = a*b tan(theta1) sin((K-p)/2)`.
Evaluating the solutions and both relative-zone endpoints gives each
unwrapped arc. Chord distances use the union modulo `2 pi`. This supplies
the free-band geometry, not an exclusion of other discrete levels.

Branch tracking used maximum adjacent overlap, starting independently in
both momentum directions from rest. Ring states were compared on the
signed interval common to both rings. For `U psi = exp(-i w) psi`,
`dU/dK = -i diag(v) U`, so `dw/dK = <diag(v)>`. Also `dE/dP = dw/dK`,
so the central velocity differences use physical momentum directly.
The reported extrapolant is `Q = E0 R(0.005)`, and the differentiation
indicator is `E0 abs(R(0.005) - R(0.01))`. The table retains the raw
stencils as well as both extrapolations.

Residuals use normalized eigenvectors and a unit-modulus eigenvalue.
Distances to computed levels and free arcs use unit-circle chords.
The observed separation is not a lower gap bound for either the ring or
the infinite walk. The table therefore stores `delta_lower`,
`u_Q_certified` and `u_E0_certified` as blank. The separate diagnostic
budget propagates `4 (rho+eta)/delta_observed` through the velocity
differences and the absolute Richardson weights, includes the rest-phase
contribution, and adds the ring and differentiation differences. A
diagnostic pass does not certify any of those error bounds.

## Checks and limitations

- All five primary tests passed. They cover sparse-step unitarity, the
  target ordering against the dense contact operator, the single-walker
  phase and curvature, free fixed-mode and moving-edge curvatures, the
  saved D1-102 contact row, and centred ring embedding.
- All 24 exploratory candidates met the binding-fraction and positive-J
  cuts. Every tracked sample lay in the computed free gap, with maximum
  normalized residual `3.36e-16`. Minimum adjacent overlap was
  `0.999879449` and minimum cross-ring overlap was `0.9999999998688`.
- The absolute cut cap failed at one or more momenta on all smaller rings
  and on five of six larger `R=8` rings. Even on the remaining larger
  `R=8` ring, the diagnostic total Q error exceeded `1e-7`. All six
  larger `R=16` rings met the diagnostic tail and Q error thresholds,
  but lack certified level selection and isolation.
- No complete spectral count or justified exclusion bound was produced
  for A. Repeating the same shift search cannot close this gap. It also
  cannot repair the observed cut failures on the fixed rings. No
  change of model, grid, cut cap, or precision target was made.

The full [CSV](results.csv) retains each ring and its status. For
orientation, the two estimates on the larger rings at the finest spacing
are shown below. The error column is diagnostic only.

| Range | Exploratory E0 | Exploratory Q | Exploratory 1 − Q | Diagnostic total Q error |
|---|---:|---:|---:|---:|
| 8 | 0.5929418723 | 0.9643707575 | 0.0356292425 | 4.658e-4 |
| 16 | 0.5832820172 | 0.9359499696 | 0.0640500304 | 9.205e-9 |

This report does not estimate `Q_cont`, `Q_cont-Q_lambda`, or
`1-Q_cont`. Comparisons to B and C are outside the sealed primary
calculation. No order verdict, field construction, packet-fall result,
or change to the hypothesis follows from these numbers.

## Reproduction

From the repository root with `OPENBLAS_NUM_THREADS=1`:

```text
uv run --locked pytest tests/test_ranged_pair.py -q
uv run --locked python directions/d1-duration/ranged-pair/reproduce.py --out DIR
```

The first full-grid attempt completed. The table was checked for all
24 ring cases and all seven momentum points in each case. No second
calculation or replay was needed to complete the primary exploratory
artifact. The existing replay tolerance was not changed.
