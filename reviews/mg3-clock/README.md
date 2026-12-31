# What detector swaps can tell us about two clocks

31 December 2026 · [issue 50](https://github.com/clickbytes/time-matters/issues/50) · MG III / R02 and R02b · Prospective design review

A carrier-dependent signal can follow the **instrument** or follow the **carrier**. Swapping the readout chains helps distinguish those cases. A bias upstream of the swap can still follow the carrier exactly as a physical change would. The distinction determines what a calibration has to measure.

**Empirical status.** The [source screen](SOURCES.md) still lacks two independently matched speed settings for the same pair. K is unavailable. A separate [promethium current control](CURRENT.md) uses actual published rates at one nominal boost. These exact calculations describe synthetic designs. They do not measure a departure from relativity, determine how a physical clock works or change the native registry. Issue 50 stays open.

## 1. Two simultaneous channels and two switches

For positive rates A and B let $K=(A_h/B_h)/(A_l/B_l)$, with h and l denoting high and low boost. Measure both rates at each equally spaced block. Let $s=+1$ denote high boost and $s=-1$ low. Let $d=+1$ assign A to chain 1 and B to 2. Reverse that assignment for $d=-1$. Always form $y=\log(A/B)$ in carrier order. Common factors in both rates cancel even if they vary arbitrarily with speed. The contrast is therefore blind to the common dilation law.

For a polynomial degree p we assume

$$
E[y_t]=P_p(t)+s_t\theta/2+d_t Q_p(t)+d_t s_t b,\qquad \theta=\log K .
$$

P includes baseline and smooth carrier drift. Q describes smooth drift that changes sign under the swap. The coefficient b allows a constant speed-dependent readout difference. Preparation, losses, response outside these terms and speed reconstruction require separate checks. In particular this assumes a model for the **mean of fitted log rates**. Low counts, zero estimates and censoring may require a joint hazard likelihood.

The fixed estimator is $2\sum_t s_t y_t/N$. It returns θ in mean for all stated coefficients precisely when

$$
\sum_t s_t t^j=\sum_t s_t d_t t^j=0\quad (j=0,\ldots,p),\qquad \sum_t d_t=0 .
$$

Indeed each sum is the response to an independently variable nuisance. The zeroth moments and the last condition give equal occupancy of all four cells. Thus N is a multiple of four. The search enumerates the sign vectors s and $h=sd$ satisfying the power sums, then keeps pairs with $s\cdot h=0$ and recovers $d=sh$ pointwise. Labels, sign reversals and time reversals count separately.

## 2. Exact search

| Blocks | Labelled quadratic schedules | Labelled cubic schedules |
| ---: | ---: | ---: |
| 4 | 0 | 0 |
| 8 | 0 | 0 |
| 12 | 0 | 0 |
| 16 | 104 | 0 |
| 20 | Search stopped | 0 |
| 24 | Search stopped | 88 |

These minima apply to the stated fixed estimator, equal cadence and balanced assignments. Other estimators can have smaller designs. The [first plan](PLAN.md) and [extension](EXTENSION.md) select first by cyclic lag cancellation, then switch cost, then lexicographic order. The extension was planned **after** the quadratic result. Below, read each sign string left to right starting at block zero.

| Degree | Speed s | Wiring d | Speed / wiring changes with wrap |
| --- | --- | --- | --- |
| 2 | `-+-++-++----+++-` | `--++--+--++--+++` | 8 / 8 |
| 3 | `--++++-+-+----+-+-++++--` | `-++--++++------++++--++-` | 12 / 8 |

**What leaks through.** The quadratic schedule gives zero response to each of seven nuisance columns and exactly recovers injected θ = 0.01 with all seven present. With $x=2t/(N-1)-1$, an extra unit $x^3$ shifts that estimate by $16/225$. An extra unit $d x^3$ shifts it by $-32/1125$. Both terms cancel in the cubic schedule. Neither design controls arbitrary smooth drift.

A unit term equal to the previous speed sign cancels under cyclic operation for both choices. With no preceding state, setting this term to zero in block zero gives a response of −1/8 and −1/12 respectively. In fact no even-length equal-weight sign design can give exact cancellation in a cold start of this type. The remaining N−1 sign products sum to an odd integer. A preceding warm-up block matching the final sign supplies the assumed initial condition for a one-block lag only.

## 3. Missing data and uncertainty

With independent equal log-ratio variance $\sigma^2$, the intact estimator has variance $4\sigma^2/N$. At each single omission we solved for fresh minimum-norm weights w satisfying $X^T w=e_\theta$ where X is the corresponding design matrix. Unbiasedness follows for the same mean model with original block times preserved. The minimum follows by projecting the signal column perpendicular to the nuisance space and normalizing it to unit response.

| Degree | Rank after each deletion | Variance increase factor, range over deletions |
| --- | --- | --- |
| 2 | 8 of 8 | 1.09525 to 1.24671 |
| 3 | 10 of 10 | 1.05500 to 1.50276 |

The reported penalties concern variance, not standard deviation. These ratios assume a missed reading independent of its error, with the physical sequence still run. A skipped preparation can change carryover. Lag cancellation after deletion is outside the frozen deletion model. With general covariance Σ the variance is $w^T\Sigma w$ and optimal weights may change.

## 4. A detector blind spot and the cost of calibration

A physical θ = 0.01 and no bias gives the same record as θ = 0 and a carrier-by-setting bias $s\eta/2$ with η = 0.01. No number of repetitions or wiring swaps distinguishes them. The identical columns make the sum $\theta+\eta$ identifiable.

Consider simultaneous reference readings with known true log ratio subtracted and the **same** bias η. Allow the reference its own quadratic P, Q and b. At fixed wiring d the reference has independent quadratic drift $P+dQ$ and a slope on s of $\eta/2+db$. Their two slopes sum to η. Each wiring needs at least four distinct times because a quadratic can reproduce any three observations. At four or more times its speed pattern must also fall outside the quadratic span. These conditions suffice. The original science blocks need no additional preparation for this calculation.

For the selected 16-block schedule, exact enumeration found **4,092 of 12,870** eight-block reference subsets identify θ. None smaller did. Adding all reference records reduces the total variance in this unit-error model.

| Reference blocks, zero-based | Variance of estimated θ for independent unit errors |
| --- | ---: |
| None, η unknown | Unidentifiable |
| Best eight, 0, 1, 6, 9, 11, 12, 13, 15 | 94141/118580 ≈ 0.79390 |
| All sixteen | 1/2 |
| Ideal externally known η, no calibration noise | 1/4 |

For the first two feasible designs the joint matrix has rank 16. With a transfer mismatch $s\delta/2$ **only on the reference**, the extra column equals the η column minus the θ column. The rank stays 16 with 17 unknowns. Differencing the two fitted contrasts gives $m=\theta-\delta$. With $|\delta|\le D$ the sharp noiseless identified set is $[m-D,m+D]$. Every point is attained by choosing δ and shifting η correspondingly. This is a systematic ambiguity, not a statistical confidence interval.

A reference must enter before the suspect bias and reproduce its speed and carrier response. A downstream digital injection cannot rule out upstream preparation, charge or selection errors. The next step is a blinded transfer experiment using an independently characterized input and an upstream perturbation. Measure a defensible bound D and the joint covariance before interpreting any nonzero K residual. The ability to exchange physical readout paths and measure both carriers simultaneously must be established separately for each platform.

## 5. Replay and provenance

At the repository root with the locked environment, run

~~~sh
export OPENBLAS_NUM_THREADS=1
folder=reviews/mg3-clock
uv run --locked python -B "$folder/check.py" > /tmp/mg3-r02.json
cmp /tmp/mg3-r02.json "$folder/result.json"
uv run --locked python -B "$folder/extension.py" > /tmp/mg3-r02b.json
cmp /tmp/mg3-r02b.json "$folder/extension.json"
uv run --locked pytest tests/test_flight_dilation.py tests/test_stored_ion_rates.py
~~~

[First freeze](https://github.com/clickbytes/time-matters/commit/e2375be832753c4de6cd97a6e7cdc430ece61199) · [Extension freeze and original computation](https://github.com/clickbytes/time-matters/commit/01fa55383971a1d7f663e0113e91b35570faca92) · [Checklist](SHA256SUMS).

[First calculation](check.py) uses subsets and rational projections. [Second calculation](extension.py) pairs centered half-sequences, checks the same quadratic winner and counts, recomputes all 16 deletion variances by Gram matrix inversion and verifies joint calibration ranks. [Original records](result.json) · [Extended records](extension.json). The calibration search rows list reference count, subsets scanned and subsets identifying θ. The two implementations are a same-reviewer consistency check. Independent scientific replication and a physical measurement remain open.

A separate reviewer wrote [a recursive C++20 enumeration](replicate.cpp) using attainable moment bounds. The two plans were visible, including the first count of 104, but neither implementation nor output was supplied. It [reproduced the counts, winners, lag and switch costs](replicate.txt) for both degrees. The same separate reviewer [projected all nuisance columns directly](replicate_rank.py) onto the calibration subsets and recovered the [calibration counts, best subset, variance and deletion factors](replicate_rank.txt). This replicates the numerical design checks only.

~~~sh
cd reviews/mg3-clock
g++ -std=c++20 -O2 replicate.cpp -o /tmp/mg3-r02-enumerate
/tmp/mg3-r02-enumerate > /tmp/mg3-r02-enumeration.txt
cmp /tmp/mg3-r02-enumeration.txt replicate.txt
python -B replicate_rank.py > /tmp/mg3-r02-ranks.txt
cmp /tmp/mg3-r02-ranks.txt replicate_rank.txt
sha256sum -c SHA256SUMS
~~~
