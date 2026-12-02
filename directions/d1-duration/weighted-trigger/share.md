# What the calibrated counts say about the step share

**D1-088 answers D1-063 for the frozen D1-039 design.** Use the 56
holdouts, label 265, each 20,000-trigger delay log, the original
rest/radial counts and biases, and 1,000 or 26,249 independent moving
trials. The budgets for trigger calibration, rest/radial calibration and
moving counts remain 1%, 1.5% and 2.5%. The held-out records do not
contain observed moving counts from nature. The returned intervals come
from inverting all possible moving outcomes, and power is conditional
on the frozen records under their synthetic $b=0$ truths.

## Continuum certificate and inversion

For spectral shift $x$, define $U_b(x)=e^{-ibx}W(k,\theta+(1-b)x)$.
The moving kernel is the real inner product of $U_b(x)^n\chi$ and
$U_b(y)^n\chi$, for the same positive central spinor $\chi$ as in
D1-061. Average using the observed reference trigger weights before
applying the D1-026 pair certificate and the D1-039 timing allowance.
For rest use the weighted cosine kernel. The independent alternative
$b=1$ also retains its direct timed rest certificate. The replay
checks the predictions for $b=0,1$ against all 56 saved endpoint
intervals; their probability bands remain disjoint at 26,249 trials.

For each fixed $b$, $\|\partial_x U_b\|\le1$ because the generator
has eigenvalues $1,2b-1$. The second derivative of an $n$-step
state in $x$ is bounded by $n^2$. The pair-certificate spatial
interpolation correction is therefore unchanged. Use 12 verification
subcells per shell on interior shares and the original 24 at the
endpoints. This changes computational resolution, not coverage.

For the newly interpolated share coordinate, derivatives of the
$n$-step state satisfy $\|\partial_b\psi_x\|\le2n|x|$ and
$\|\partial_{bb}\psi_x\|\le4n^2x^2$. Thus the kernel curvature is at
most $4n^2(|x|+|y|)^2$. Integrating under the unknown spectrum bounds
it by $16n^2\mathbb E[x^2]$, with the second moment bounded by the
original radial caps. Use the simultaneous upper trigger weights in
named bins with $n=\max(0,265+d)$. An overflow component contributes
at most its full upper mass to the interpolation error, since both its
true and interpolated probabilities lie in $[0,1]$. At every share
cell of width $1/40$ enlarge the endpoint envelopes by the resulting
curvature divided by $8(40)^2$, plus overflow. Apply the same additive
readout offset at both knots as at the interpolated share. No
assumption of monotonicity in $b$ is made.

Each cell is retained when the count belongs to its binomial acceptance
band obtained from the outer probabilities and the 0.0125 and 0.9875
quantiles. The union of retained cells has at least 95% unconditional
coverage for one calibrated record by the original error allocation
and a union bound. An empty set is reported separately, never counted
as a precise upper limit. Summing exact binomial masses over outcomes
gives the distribution of the supremum of the union. There is no
averaging across shares or treating the 56 records as one experiment.

| Trials | Upper-limit median across individual records, value (number of records) | Weakest record by expected upper limit | Probability of upper limit strictly below 0.05, uniform record average |
|---:|:---|:---|---:|
| 1,000 | 0.65 (4), 0.675 (19), 0.70 (2), 0.725 (7), 0.75 (7), 0.775 (13), 0.80 (4) | 50101, mean 0.794 and median 0.80 | $1.52\,10^{-48}$ |
| 26,249 | 0.55 (5), 0.575 (19), 0.625 (4), 0.65 (16), 0.675 (8), 0.70 (4) | 50106, mean 0.697 and median 0.70 | $10^{-898.43}$ |

These are conservative **attained certificate** limits, not optimal
limits under the same observations. In particular a failure to exclude
$b=0.05$ is not a proof of non-identifiability. The small power can
decrease at higher counts because the rare fluctuations that clear the
calibration envelope become still rarer.
[Per-record distributions and inverted bands](share-results.jsonl).

~~~sh
uv run --locked python directions/d1-duration/weighted-trigger/estimate_share.py
uv run --locked python directions/d1-duration/weighted-trigger/estimate_share.py --summarize
uv run --locked pytest tests/test_weighted_trigger.py tests/test_share_inversion.py
~~~

**Decision.** Endpoint discrimination does not deliver the
0.05 parameter estimate with this certificate. A next statistical
test should construct a near-$b=0.05$ competing spectrum and jointly
optimize the timing and spectral uncertainty, or add a moving readout
step chosen to eliminate that witness. The series now turns to an
exact common rate in higher-range local walks.
