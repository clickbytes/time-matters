# Does the reported interval cover a source between grid points?

**D1-033, addressing D1-017.** D1-030 through D1-032 give moving-count
coverage conditional on a true candidate in the accepted family. Here the
generating spectrum can lie between the 775 trial spectra. We compare six
fixed cell centres with two opposite on-grid corners per cell. Each of the
18 positions has 30 independent calibration records. The central on-grid
source occurs in two matched comparisons with different seeds. This study
uses the nominal star and deformations of D1-029. [Fixed protocol](protocol.md).

## What is measured

The true lifetime is the first integer step at which direct propagation of
the source gives parent survival at or below one half. Each new calibration
uses 327 rest settings at 15,000 shots each and a 300,000-shot histogram.
Keep every record, including initially narrow intervals. Select step 265
or 538 by the D1-032 single-step rule using only the accepted grid
candidates. Integrate over all 26,249-shot moving outcomes using the
**source's** return probability. For each outcome, check if the reported
closed interval of crossings includes the true crossing. Its two endpoints
can come from different candidates. Empty intervals contribute zero.

## End-to-end results

| Average across fixed source positions | Six centres | Matched grid corners |
|---|---:|---:|
| Calibration records | 180 | 360 |
| Nonempty calibration families | 180 | 360 |
| Calibration intervals excluding the true crossing | 4 | 0 |
| Additional loss of coverage during moving readout, as a share of all records and outcomes | 7.28% | 3.67% |
| Final crossing coverage | **90.50%** | **96.33%** |
| Final interval contains truth and has width at most six | 20.71% | 35.31% |

| Centre (warp, tilt) | True crossing | Centre coverage | Mean coverage at its two controls |
|---|---:|---:|---:|
| −0.29, −0.575 | 324 | 88.30% | 96.39% |
| −0.29, +0.575 | 318 | 83.91% | 96.87% |
| −0.01, −0.025 | 267 | 96.48% | 96.95% |
| +0.01, +0.025 | 265 | 97.34% | 97.05% |
| +0.29, −0.575 | 266 | 95.02% | 95.40% |
| +0.29, +0.575 | 254 | 81.95% | 95.33% |

The equal-cell mean difference is **−5.83 percentage points**. The estimated
Monte Carlo standard error from the independent calibration replicates is
1.00 point (sum the within-position sample variances of the means with
squared weights 1/36 for centres and 1/144 for corners). Moving counts are
integrated exactly up to floating-point error. The figures describe these
six cells and this model; they give no uniform bound over possible sources.
[All records and source parameters](results.json).

## A calibration that already misses the true crossing

For centre (−0.29, +0.575) and seed 11026 the true spectrum passes all
rest and tail tolerance checks and crosses at step **318**. Exactly six
grid spectra pass. Their crossings range from **320 to 328**. Subsequent
moving measurements can only remove candidates, so every resulting
interval misses 318. The [independent check](../../../tests/test_off_grid.py)
evaluates each of the 775 spectra directly and uses the spectral propagation
formula to verify the crossings. In all 540 simulations the generating
source itself passes the calibration tolerances when evaluated explicitly.

~~~sh
uv run --locked python directions/d1-duration/off-grid/reproduce.py
uv run --locked pytest tests/test_off_grid.py
~~~

## Decision and next branches

Coverage on the inference grid overstates coverage at several intermediate
sources. The failure can precede the moving measurement, so resolving
discretisation takes priority over changing the shot allocation.

| Direction | First test and decision |
|---|---|
| **Prioritise bounds over continuous parameter cells.** | Start with seed 11026. Bound rest, tail and moving probabilities throughout each retained warp–tilt cell, subdividing where needed. Check whether the enclosure covers 318 and record how much extra crossing width it requires. |
| Measure convergence under refinement | Halve both grid spacings. Use new held-out sources between the finer points and compare coverage and width on fresh calibrations. |
| Test another physical generator | Change the nominal coupling and repeat the matched comparison to determine whether the loss concentrates in the same regions. |
