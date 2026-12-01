# Recovering a crossing excluded by the grid

**Question (D1-017).** Does enclosing every parameter value recover step
318 for calibration 11026, and how wide must its crossing interval be?
The [off-grid control](../off-grid/README.md) fixes the rest counts, six
tail readings, generator and family. The data are held fixed here.

## Entities and calculation

Warp changes line positions within the original shells; tilt changes
normalised line weights. Cover the full parameter rectangle
$[-0.30,0.30]\times[-0.60,0.60]$ by the 720 cells between the original
775 samples. D1-034 encloses each rest and moving probability from its four
corners, a warp interpolation error and a tilt mixing error. The cumulative
tail bounds are exact at the tilt endpoints. Split each retained cell in
four and repeat. At each depth, bound each surviving cell's first crossing
through step 623 and retain explicit feasible corner spectra as witnesses.
Stop once the outer and witnessed endpoints coincide or at depth four.
[Proof and assumptions](../../../proofs/D1-034.md).

| Refinements | Cells passing the exclusion test | Outer crossing interval | Witnessed extremes |
|---:|---:|---:|---:|
| 0 | 6 | 310–328 | 320–328 |
| 1 | 18 | 313–328 | 317–328 |
| 2 | 52 | 315–328 | 316–328 |
| 3 | 170 | 315–328 | 316–328 |
| 4 | 610 | **316–328** | **316–328** |

**D1-035.** A compatible spectrum at (−0.295, +0.5625) crosses at 316;
another at (−0.29875, −0.600) crosses at 328. Their raw rest and tail
residuals and both crossings are independently checked in the tests.
Thus the smallest enclosing interval in this continuous two-parameter
family has width 12, four steps wider than the original point-grid
interval. Endpoint attainment leaves open which individual interior
integers are attainable. The analytic bound is proved in real arithmetic;
the benchmark evaluates it in double precision with an additive 1e-10
margin, without directed-rounding interval arithmetic.

## Consequence for the moving readout

Keep the D1-033 measurement design fixed at step 265 with 26,249 independent
trials. In each final cell, use the lower 2.5% binomial count quantile at
its lowest enclosed probability and the upper 97.5% quantile at its highest.
Binomial quantiles are monotone in the probability, so this interval
includes the ordinary acceptance interval for every member. For each
possible count combine crossing bounds for the cells that survive.
Integrating under the source (−0.29,+0.575) gives **98.93%** probability
of including 318, **53.47%** of including it with width at most six, and
**0.36%** of an empty interval. The old grid gives zero coverage on this
record. These probabilities condition on this calibration and source.

~~~sh
uv run --locked python directions/d1-duration/continuous-cells/reproduce.py
uv run --locked pytest tests/test_continuous_cells.py
~~~

## Decision and next branches

Within the specified family, a continuous enclosure fixes the D1-033
counterexample at a measurable cost in width. The test used the known
failure record. A fresh comparison is needed to assess practical resolution.

| Direction | First test and decision |
|---|---|
| **Prioritise independent matched calibrations.** | Freeze the cell rule and depth budget, use fresh records at the six off-grid sources and their controls, and compare with point inference using identical counts and moving times. Record coverage, covered width-six probability, calibration widths and censoring. |
| Establish floating-point certification | Recompute enclosure and witness decisions with outward rounding or explicit numerical error bounds and check the endpoints on seed 11026. |
| Broaden the spectral family | Free another shell weight and test whether the same measurements still constrain the crossing to a useful interval. |
