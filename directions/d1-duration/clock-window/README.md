# Can the moving couplings be distinguished by a coarse clock reading?

**D1-037.** D1-036 separated the two model probabilities on a selected
calibration at a known step. Here the observer receives a clock label and
a binary parent-return outcome. We fixed the design and decision rule
before evaluating the [56 fresh records](results.jsonl). [Protocol](protocol.md).

## Entities, assumptions and decision rule

The sources are the six D1-033 cell centres and the undeformed star, each
with eight new calibrations. Inference for gap coupling (A) uses the D1-026
pair-kernel certificate over all positive spectral measures consistent with
hard support, tail caps and rest readings. For independent coupling (B) the
moving probability equals the rest probability at that step. We retain the
327 time-labelled rest settings and the shared radial histogram. We allow
absolute probability offsets up to 0.005 on rest readings, 0.002 on tails
and 0.01 on the moving readout. The records themselves use nominal unbiased
calibration counts.

Conditional on the clock label, let the true step have any weights
$w_n\ge0$, summing to one on the specified window. Under the assumed
outcome-independent clock error the return probability is
$\sum_n w_n P(n)$. It is enclosed by the smallest lower and largest upper
bound across those steps, expanded for moving bias. This also follows for
a register recording the step in orthogonal states and a clock measurement
diagonal in that basis. No distribution within the window needs to be
fitted. The window width is assumed known. The calculation still uses
ordered walk steps and accurately timed rest settings.

For each model we take the inclusive lower 1.25% and upper 98.75% binomial
quantiles at its two probability endpoints. A count accepted by exactly one
model selects it. A count accepted by both or by neither is inconclusive.
On the simultaneous calibration event, monotonicity of binomial quantiles
and independent identically prepared moving trials give at least 97.5%
probability of accepting the true model. With disjoint count bands this
also guarantees at least 97.5% probability of correctly selecting it on that
event. Without conditioning, the chance of selecting the wrong model is
at most $1-0.975^2=0.049375$ under the stated assumptions. The count bands
are prediction intervals; tails outside both bands can still occur.

## Results

| Possible true steps when the clock reads 265 | Smallest gap between biased probability bands, percentage points | Records with disjoint count bands, 26,249 shots | Same, 1,000 shots |
|---|---:|---:|---:|
| 265 | +5.25 | 56/56 | 37/56 |
| 261–269 | +3.61 | 56/56 | 14/56 |
| 253–277 | +1.37 | 56/56 | 0/56 |
| 241–289 | −2.21 | 0/56 | 0/56 |

At radius 12 the narrowest probability gap occurs on seed 30001. Its
26,249-shot B band ends at 11,003 returns and the A band starts at
11,004. The integer bands are adjacent. Extra timing or bias uncertainty
could change the all-record separation at this resolution.

At radius 24, **23/56** records still have separated probability bands.
Sampling dispersion suffices to make the count bands overlap on those
records as well. Overlap allows an inconclusive outcome; some observed
counts can still distinguish the models. For instance, at radius 12 and
1,000 trials the lowest probability of a correct decision across the
seven nominal sources, their records and both couplings is **98.64%** when
the true step is exactly 265 and the moving readout is unbiased. That
figure uses specified source probabilities, while the separation column
protects the full calibrated spectral class and allowed timing and bias.

The seed frequencies are descriptive for these seven sources. This is a
numerical design result using floating-point certificates, with simulated
calibration records and integrated moving counts. It establishes how much
step information this model comparison can forgo on the tested windows.
It supplies no measurement of a physical clock or derivation of time.

~~~sh
uv run --locked python directions/d1-duration/clock-window/reproduce.py
uv run --locked pytest tests/test_clock_window.py
~~~

## Decision and next branches

Use the 253–277 window as a reference for the next design. The loss of
separation at 241–289 concerns this conservative test; the onset within
that range and the optimal classifier remain open.

| Direction | First test and decision |
|---|---|
| **Prioritise a clock calibrated independently of the walk.** | Specify a reference oscillator, its phase readout, preparation, cycle identification and error law. Infer its step uncertainty on held-out calibration trials, including tails outside the window, then propagate clock uncertainty on both rest and moving measurements. Check if either model can still be selected with controlled error. |
| Identify a physical implementation | Specify the prepared sector, momentum calibration, detector and timing reference in an implementable walk. Compare independently measured readout bias with the design tolerances. |
| Tighten overlapping bands | Use a calibrated clock response to weight the time steps and fit common spectral constraints across the window. Test whether radius 24 remains inconclusive at the original budget. |
