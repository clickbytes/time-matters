# Does the measured distribution of trigger delays resolve the earlier overlaps?

**Follow-up D1-088.** D1-088 answers the synthetic D1-063 design for this conservative continuous-share certificate, not the optimal attainable limit. [Study and reproduction](../../../directions/d1-duration/weighted-trigger/share.md).

**D1-039.** At label 265 and 26,249 moving trials, accounting for the
frequency of each trigger delay separates the two model predictions on
all 56 D1-038 records. This resolves all 17 previous overlaps and retains
the 39 previous separations. The same rule separates all 56 held-out
calibrations. At 1,000 moving trials the count bands overlap on every
record in both cohorts. [Fixed protocol](protocol.md) · [Records](results.jsonl).

## What is measured

The observable is a binary return of the parent state in the D1-007 walk.
Model A couples the spectral shift to the walk's gap. Model B evolves the
parent independently of the walk and gives the rest return at the same
true step. An oscillator with a phase comparator and cycle counter times
both rest and motion. The instrument model, the seven parent spectra, the
327 rest settings at 15,000 shots each, the 300,000 spectral draws and the
two moving budgets are those of D1-038. Allowed absolute biases are 0.005
at rest, 0.002 in the spectral tails and 0.01 in motion. The simulation
uses nominal zero bias. [Instrument and preparation](../oscillator-clock/README.md).

The clock input is a log of 20,000 independently timed triggers. The
27 named bins resolve integer delays within four steps of zero or either
one-cycle slip (±32). A 28th bin counts all other delays. We use simultaneous
99% bounds on the bin weights obtained by splitting the 1% error budget
equally across all 56 one-sided exact binomial limits. This allocation
allows dependence between the bin counts. [Clopper and Pearson (1934)](https://doi.org/10.1093/biomet/26.4.404).

The old records use the original shared timing log, seed 41001. Each of the
56 held-out records has fresh rest counts, spectral counts and its own
20,000-trigger timing log. Bin locations and the analysis rule were fixed
before the holdout. The held-out sources are the same seven benchmark
spectra. The analytic trigger law is used only to simulate observations
and check coverage.

## Inference

The empirical delay distribution defines a reference clock, with observed
overflow assigned to zero. The upper confidence limit on the true overflow
mass still enters the uncertainty in full. At each named delay $d$, the
largest possible change in return from the nominal step is bounded by
$\min(1,2M|d|)$, where $M$ bounds the parent mean absolute spectral shift.
Multiplying these changes by the bin-weight uncertainties gives a uniform
timing allowance. On the replay it ranges from 1.237 to 1.254 percentage
points. This allowance applies once to the rest input and once to the
moving output of A, at their respective stages of the calculation.

For A we average each pair kernel over delays **before** bounding its
expectation under a common parent spectrum. A single fitted spectral
measure need never be selected. For B the timed rest probability at label
265 already equals the timed moving probability under the shared clock.
For a single prespecified budget, the probability of choosing the wrong
model remains at most 5%, assuming
the model, calibration, detector and independent-trial conditions. This
follows from the union bound on clock calibration (1%), simultaneous
rest and tail calibration (1.5%) and moving-count prediction (2.5%).
The deterministic timing and weighted-kernel arguments are set out in
[D1-040](../../../proofs/D1-040.md).

## Results

| Calibration cohort | Disjoint at 1,000 | Disjoint at 26,249 | Smallest gap between probability bands | Both nominal returns enclosed |
|---|---:|---:|---:|---:|
| Old records, old D1-038 rule | 0/56 | 39/56 | −0.764 percentage points | 56/56 |
| Same records, weighted rule | 0/56 | 56/56 | +1.890 percentage points | 56/56 |
| Fresh records and clocks, weighted rule | 0/56 | 56/56 | +2.297 percentage points | 56/56 |

The most difficult replay record is seed 40100. At 26,249 trials, B accepts
8,382–10,539 returns and A accepts 10,679–19,168. The narrowest fresh
case is seed 50004 (warp −0.29, tilt −0.575). Its B band ends at 10,541
and its A band starts at 10,787. Counts accepted by both or by neither
give an inconclusive outcome. For every fresh log the true bin probabilities
also fall within the simultaneous timing limits.

Using the nominal unbiased source probabilities to integrate all possible
moving counts, the largest wrong-selection probabilities across fresh
records and both models are about $1.37\times10^{-4}$ at 1,000 trials and
$1.16\times10^{-68}$ at 26,249 trials. These are source-specific numerical
values. Coverage of the full calibrated class follows from the error budget
above. The 56/56 figures describe separation of prediction bands for fixed
synthetic benchmarks. Assessing a physical instrument requires measured
delay distributions, bias calibration and return counts.

~~~sh
uv run --locked python directions/d1-duration/weighted-trigger/reproduce.py
uv run --locked pytest tests/test_weighted_trigger.py tests/test_survival_kernel.py
~~~

## Decision and next branches

Adopt the weighted rule as the stationary-clock benchmark. The paired
comparison shows that the 17 overlaps came from information the earlier
bound discarded. It leaves open which coupling a measured system follows.
The model uses discrete evolution steps and assumes that motion preserves
the clock response.

| Direction | First test | Decision criterion |
|---|---|---|
| **Prioritise clock transfer from rest to motion.** | Introduce a controlled phase offset or change in slip probability only in motion. Calibrate separate rest and moving delay laws using independent logs and report their cost. | Determine the mismatch under which both predictions still cover their source probabilities and the count bands stay disjoint. The shared-clock identity for B is the outstanding assumption this test can break. |
| Reduce the moving budget | Evaluate integer count bands between 1,000 and 26,249 on the fixed calibrations. Freeze a candidate budget and test it on fresh records. | Find a lower budget that keeps separation under stationary timing. Include the rest and timing costs in any total. |
| Identify a physical reference | Specify an implementable walk, independent timing reference and detector calibration. | Check whether cycle slips, rest-to-motion drift and detector bias can be bounded at the simulated precision. |
