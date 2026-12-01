# What the data determine about the crossing at step 266

**Iteration 0.10.5 · D1-022 to D1-024.** The observable is the first integer
step at which the parent survival probability reaches or falls below one half.
Use gap coupling A, the same parent detector, fixed momentum 0.45, central
angle 0.3 and observation window 0–623 as in [D1-021](../spectral-tails.md).
The benchmark generator has 1024 product levels, coupling 0.014 and band
half-width 0.12. Its direct first crossing is step 266. Moving probabilities
are reserved for validation.

## Can the same data imply different lifetimes?

Translate every shift by a common amount while keeping its weight. The rest
characteristic function gains a phase of unit modulus. Thus both preparations
have the same rest probabilities for **every** real time, including the 327
calibration readings with their alternating errors. For translations of
−0.002 and +0.002 the tail weights are each 0.067389 to six decimals, below
the original 0.068 cap. Both supports lie within the calibrated outer edge
0.134. The moving crossings are 268 and 265. This certifies at least three
steps of intrinsic ambiguity for the benchmark data. The search gives no
upper limit on that ambiguity. An independent constraint fixing the spectral
mean to zero would exclude the translated pair.

A separate stress test uses shifts ±0.006, weights 0.85355 and 0.14645,
and common translations of ±0.0146. Both spectra lie entirely inside the
original core. They share their own exact rest curve. One crosses at step
521, the other stays above one half through step 623. This deliberately
near-threshold example establishes a larger ambiguity for a *different*
rest dataset. The computed probabilities and crossings are reproducible as
D1-022. All times are discrete model steps.

## Can the original upper crossing be certified?

Yes. The [amplitude bound](../../../proofs/D1-023.md) centres the phase
remainder and bounds an amplitude before squaring it. Using just the
original core cap and rest errors of ±0.002 gives **101–592**. The previous
bound had no upper crossing in this window. For seven radial bands use
interior edges at 1/8, 1/4, 1/2, 1, 2 and 4 times the original core
half-width and the same hard outer edge. Round each cumulative tail up to
the next multiple of 0.001. The six caps in order are 0.489, 0.286, 0.146,
0.068, 0.027 and 0.007. Intersecting the two valid enclosures gives
**194–381**. The accuracy per reading is identical. The seven-band result
uses five additional cumulative readings.

## How many independent preparations suffice?

For design purposes we call an interval useful if it has two crossings
within 623 steps and width at most **250 steps**, with simultaneous
confidence at least **95%**. The threshold is a study choice. Count the
surviving parents among fresh preparations at each rest step. In a separate
sample draw one radial bin per preparation. Assume perfect bin assignment,
known outer support and independent trials. No exact parent weights enter
the counted-data predictor.

Use the simultaneous probability bounds proved in D1-023. To plan the
budget for this particular benchmark, use the generator populations and
double both confidence radii: on the coverage event one radius covers
sample fluctuation and the other the construction of the interval. Clip
tail caps at one. Both operations used to combine the bounds are monotone
in the allowed errors. Thus if this conservative design interval meets the
target, the random experiment also meets it with probability at least 0.95.
Model-independent coverage applies at any fixed design; the width guarantee
uses the benchmark populations.

The script searches the Cartesian grid of rest shots per time (1000, 3000,
10000, 30000, 100000) and spectrum shots (10000, 30000, 100000, 300000,
1000000). The lowest total passing the design check was **10,810,000**:
327 settings × 30,000 plus 1,000,000 spectral shots. The design interval is
177–422. Seed 20261201 gives **185–398** from actual simulated counts.
The [saved counts](counts.csv) allow independent reanalysis using
the script's analyse_counts function. The seven spectral rows are counts
from one shared million-shot sample. This is a sufficient budget on the
tested grid. Hardware efficiency, systematic errors and preparation time
would be needed for a laboratory cost estimate.

~~~sh
uv run python directions/d1-duration/finite-counts/reproduce.py
uv run pytest tests/test_survival_bands.py
~~~

## Summary and research directions

Finite counts yield a finite, fairly broad interval for this benchmark.
Its demonstrated intrinsic ambiguity is smaller than the present enclosure.

| Follow-up | First test and decision |
|---|---|
| Tighten inference from existing data | Optimise over positive spectra consistent with the saved calibration. Verified witness pairs raise the lower bound on ambiguity; rigorous outer bounds lower its upper bound. |
| Reduce preparation cost | Compare fewer rest times with interpolation error accounted for, or allocate shots unequally. Hold the 95% coverage and 250-step width target fixed. |
| Test a physical calibration | Add bin misclassification and readout bias to the likelihood. Determine the largest calibrated bias compatible with an upper crossing by 623. |

**Prioritise tightening inference from existing data.** Even the finely
calibrated deterministic range spans 187 steps, while the benchmark witnesses
are separated by three. Determining how much of that gap is avoidable comes
before increasing the number of preparations.
