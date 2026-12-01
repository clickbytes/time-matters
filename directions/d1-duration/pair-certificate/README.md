# What the seven-band calibration determines

**Question (D1-017).** How much can the first integer step with moving
parent survival at or below one half vary across spectra compatible with
the same observations? The preparation, gap coupling, momentum 0.45, central
gap 0.3, hard support 0.134, six interior edges, 327 rest settings and
623-step horizon are those of [D1-024](../finite-counts/README.md).
The deterministic rest readout alternates errors of +0.002 and −0.002,
with each tail rounded upward to the next thousandth. The inference uses
these six numbers as upper caps. The benchmark generator has 1024 product
levels and coupling 0.014. Direct propagation first reaches half at 266.

| Numerical question | D1-024 | This iteration |
|---|---:|---:|
| Guaranteed enclosure from deterministic readings | 194–381 | 220–347 |
| Sufficient independent preparations for width ≤250 in the benchmark design | 10,810,000 | 5,205,000 |
| Design enclosure on the simultaneous 95% event | 177–422 | 188–428 |
| Enclosure from one seeded count experiment at the corresponding budget | 185–398 | 203–383 |

**D1-025.** Translate every generator eigenvalue by −0.00005 or +0.00005
while holding the central gap, weights and moving readout fixed. Each rest
amplitude gains only a common phase at every time. Both spectra lie inside
the same support and return exactly the same six rounded tails
(0.489, 0.286, 0.146, 0.068, 0.027, 0.007). Their first crossings are
267 and 266 respectively. This tests the full seven-band observation.
The three-step witness in D1-022 used only one interior cap.
An independent constraint fixing the absolute mean shift would change
the admissible family.

**D1-026 and D1-027.** A pair of independent shifts converts both rest and
moving survival into expectations. At each step and for each sign, a linear
program chooses coefficients of up to eight rest cosines and six tail
penalties on a coarse grid. A second grid checks the residual in every
pair of shells, with a second-derivative bound between nodes. Sparse cosine
selection and coefficient limits are choices of estimator. Validity follows
from the [residual bound](../../../proofs/D1-026.md). Intersect with the
previous pointwise bounds or their crossing consequences. Exclude every
step below the lower endpoint and exhibit an upper-envelope hit for the
upper endpoint. This procedure allows oscillations in survival.
The compatible crossing range has diameter **at least 1 and at most 127**
steps. Neither outer endpoint has a known attaining spectrum.

**Count experiment.** Allocate 15,000 independent Bernoulli shots to each
rest setting and 300,000 preparations to one shared seven-bin histogram.
Use D1-024's joint Hoeffding radii. For design, freeze coefficient selection
at the nominal benchmark populations with doubled error radii as in the
[reproduction script](reproduce.py). For inference, evaluate those same
coefficients against measured frequencies expanded by single radii.
On the simultaneous event each signed rest linear functional is bounded
by its design value (triangle inequality), and each measured upper tail
cap is at most the doubled-radius design cap. The residual correction is
monotone in those caps by D1-026. Thus for the nominal benchmark the
measured interval lies within the design enclosure on that event. Coverage
for compatible preparations follows from the joint event even when the
nominal design spectrum differs from the actual one. The width guarantee
is benchmark-specific. The count example uses seed 20261201. The sufficient
budget drops by 51.9%; minimal cost and instrument biases remain open.

~~~sh
uv run --locked python directions/d1-duration/pair-certificate/reproduce.py
uv run --locked pytest tests/test_survival_kernel.py
~~~

## Decision and next branches

The assumed walk now gives a narrower conditional prediction from the same
observables. This synthetic test cannot select that walk as the coupling
realised in nature.

| Direction | First test | Outcome that would change the conclusion |
|---|---|---|
| **Prioritise the compatible spectra (D1-017, D1-025).** | Optimise asymmetric positive weights and line positions against the fixed readings. Recheck all 327 rest residuals, support, six caps and first crossings independently for each candidate. | A verified pair separated by 10 or more steps would demonstrate substantial intrinsic ambiguity under this calibration. Failure of a search alone gives no upper bound. |
| Improve the outer bound (D1-026). | Add rest cosine modes adaptively at steps near 220 and 347 and repeat the continuous residual check. | Excluding either endpoint lowers the maximum compatible diameter. |
| Test readout systematics (D1-027). | Add a bounded bin-migration probability and a rest offset to the observed-data radii. | Determine the largest error budget retaining a finite upper crossing by 623. |

The witness search has priority because the available readings still leave
a factor of 127 between the demonstrated and the maximum allowed separation.
