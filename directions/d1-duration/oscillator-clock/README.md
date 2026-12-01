# Does a calibrated oscillator still distinguish the moving couplings?

**D1-038.** At the same indicated step, can a moving return count distinguish
gap coupling (A) from independent coupling (B) when calibration at rest also
uses the noisy clock? With 26,249 moving trials, the two predicted count
bands separate on 39 of 56 fresh synthetic calibrations. Sixteen of the 17
overlaps occur at the two sources with the strongest negative warp. The
design, seeds and decision rule were fixed before scoring. [Protocol](protocol.md).

## Preparation and observations

The moving experiment prepares the parent at momentum parameter 0.45 with
central gap 0.3. On each shot a clock reset at preparation triggers a binary
parent-return measurement. A phase comparator locates the trigger within a
32-step cycle. An independent coarse counter identifies the cycle. A centred
von Mises phase error of concentration 20, rounded to the nearest step,
and a one-cycle slip with probability 0.01 determine the delay $D$. Both
signs of slip are equally likely. The actual step at label $m$ is
$\max(0,m+D)$. The simulation independently samples shots with the same
delay distribution for the calibration log, rest settings and moving readout.

An independent reference logs the delay in walk steps. From 8,000 training
triggers the 98th percentile of absolute delay selects a core radius $h=3$.
Of 20,000 validation triggers, 296 fall outside this core and 238 have a
cycle slip. A one-sided exact binomial limit gives
$\Pr(|D|>3)\leq 0.017144$. A one-sided Hoeffding limit for the bounded
variable $|D|\mathbf{1}_{|D|\leq3}$ gives an unconditional mean of at
most 0.90688 steps. Each limit has 99.5% coverage. Together they have at
least 99% coverage conditional on the independent choice of radius. The
same clock validation is used for all 56 records.

Each spectral calibration comprises 15,000 binary shots at each of the
327 rest labels from 0 to 326 and 300,000 draws for the shared radial
histogram. Counts are drawn from the clock-averaged rest law. There are
eight independent records for each of the six D1-033 cell centres and
the undeformed star. The inference allows absolute biases of 0.005 in
rest probability, 0.002 in spectral tails and 0.01 in moving probability.
The synthetic observations use zero bias. The two budgets below count
moving trials only.

## How timing uncertainty enters the prediction

For spectral shifts $X,Y$ drawn independently from the parent measure,
the ideal rest curve satisfies $P_0(t)=E\cos(t(X-Y))$. Hence
$|P'_0(t)|\leq E|X-Y|\leq 2E|X|$. An upper bound for $E|X|$ is the
first radial edge plus the sum of each successive edge spacing times
the tail cap at its left edge. This follows by integrating the tail
probability out to the hard support edge. With $M$ the resulting bound,
$u$ the upper core mean and $e$ the upper tail probability, each rest
observation has a timing allowance of $2Mu+e$. Clipping the trigger at
preparation only shortens the displacement. Outside the core, any two
return probabilities differ by at most one.

For A we add this allowance to the rest sampling radius and bias, then
evaluate the D1-026 pair certificate at every step from 262 to 268. If
$L$ is the smallest lower endpoint and $U$ the largest upper endpoint,
the clock-averaged return lies in $[(1-e)L,(1-e)U+e]$. For B the moving
and rest probabilities agree at each latent step. Their averages therefore
agree at label 265 under the shared trigger law. Its rest count gives the B
interval directly. Both model intervals receive the moving bias allowance.
The analytic trigger distribution supplies data and benchmark truth. The
predictor takes only observed counts and the held-out clock limits.

We use the D1-037 binomial count bands. An outcome accepted by exactly one
model selects it. Both or neither gives an inconclusive outcome. For a single
preselected comparison under either model, the chance of a wrong selection
is at most 5% by a union bound (1% clock calibration, 1.5% simultaneous
rest and tail calibration, 2.5% moving-count prediction). If calibration
is valid and the count bands are disjoint, the chance of a correct selection
is at least 97.5% over fresh moving counts. These statements assume a stable
outcome-independent trigger and identically prepared, independent moving shots.

## Results

| Spectral warp | Spectral tilt | Disjoint at 1,000 moving trials | Disjoint at 26,249 moving trials |
|---:|---:|---:|---:|
| −0.29 | −0.575 | 0/8 | 0/8 |
| −0.29 | +0.575 | 0/8 | 0/8 |
| −0.01 | −0.025 | 0/8 | 8/8 |
| +0.01 | +0.025 | 0/8 | 8/8 |
| +0.29 | −0.575 | 0/8 | 7/8 |
| +0.29 | +0.575 | 0/8 | 8/8 |
| 0 | 0 | 0/8 | 8/8 |
| **All** | | **0/56** | **39/56** |

Before moving-count sampling uncertainty is included, the probability
intervals separate on 50 records. On the other six they overlap by up to
0.765 percentage points. Increasing only the moving budget cannot resolve
that probability overlap with this rule. On eleven more records, a positive
probability gap closes at the 26,249-shot budget. The observable pattern
therefore distinguishes two different limits on the measurement.

The table counts disjoint bands for all compatible spectral measures at
each calibration. Individual counts in an overlap case can still select
one model. The seven sources are fixed benchmarks, and the fraction 39/56
describes these records. D1-037 assumed exact timing at rest and bounded
timing error in motion. Several design inputs changed together, so the
difference from its 56/56 result cannot be attributed to cycle slips alone.

The Python calculation uses floating-point certificates and integrates the
binomial distribution of moving counts. All 56 records include the two
intervals, the count bands and exact-law benchmark decision probabilities.
[Python](reproduce.py) · [Results](results.json).

~~~sh
uv run --locked python directions/d1-duration/oscillator-clock/reproduce.py
uv run --locked pytest tests/test_oscillator_clock.py
~~~

## Decision and next branches

A common, calibrated clock preserves a measurable difference between the
two specified dynamics on some benchmark spectra. The clock is a model of
a trigger driven by underlying walk steps, calibrated against a reference
that resolves those steps. The existence of fundamental time and the
dimensionality of spacetime remain outside what this comparison can decide.

| Direction | First test | Decision criterion |
|---|---|---|
| **Prioritise use of the measured delay distribution.** | Construct simultaneous confidence bounds on delay-bin weights from the held-out trigger log. Use them to weight the rest and moving kernels for A, sharing one spectrum across steps. Compare with the present certificate on the same records, beginning with warp −0.29. | At the same bias limits, error budget and shot budget, count how many of the 17 overlaps close. Check coverage on fresh seeds before adopting the new rule. |
| Test clock transfer from rest to motion | Impose a controlled phase drift or change of slip probability in motion and calibrate it on an independent moving reference log. | Find the largest measured response difference for which B can still be bounded and the predictions separate. |
| Specify a physical reference | Map oscillator preparation, counter, trigger and detector to an implementable walk and identify how an independent reference could log a missed cycle. | Determine whether the error and bias allowances can be measured at the stated budgets. |
