# How far apart can two count-compatible lifetimes be?

**Question (D1-017).** Can the same seven-band observations admit spectra
whose first half-survival steps differ by at least ten? We use both observation
records in [D1-027](../pair-certificate/README.md), keeping momentum 0.45,
gap 0.3, hard support 0.134 and all 327 rest settings fixed. The counted
record uses 15,000 independent return shots per setting and 300,000
independent spectral shots, seed 20261201.

## Preparation and search

Start from the 1024-product-level star of D1-021. Move the magnitude of
each nonzero shift a fraction of the distance to the outer edge (positive
warp) or inner edge (negative warp) of its own radial shell. Keep the
central line at zero. Multiply each weight by one plus the tilt times
the sign of its shift and normalise. The search uses 31 warps from −0.30 to
+0.30 in steps of 0.02 and 25 tilts from −0.60 to +0.60 in steps of 0.05.
No independent constraint on the mean shift was imposed by the calibration.

**D1-029.** Of 775 trials, 63 satisfy every two-sided rest and cumulative
tail interval for the observed counts. The simultaneous confidence region
uses D1-024's radii (0.018414 for rest, 0.003208 for cumulative tails).
We checked the two extreme candidates again by summing their characteristic
amplitudes and computing each tail from its weights. Step-by-step propagation
of a two-component direction state independently confirms the first crossings.

| Warp | Tilt | Max rest residual vs counts | Max tail residual vs counts | First crossing | Moving survival at 265 |
|---:|---:|---:|---:|---:|---:|
| +0.06 | +0.15 | 0.017369 | 0.000893 | 259 | 0.491785 |
| 0 | −0.20 | 0.015484 | 0.000893 | 271 | 0.506893 |

This gives a 12-step lower bound on the diameter of the **observed confidence
set**, whose outer crossing interval was 203–383. Membership says each
spectrum passes the same calibrated acceptance rule; it gives no posterior
probability for either candidate. The two spectra also meet the six
deterministic tail caps. Their maximum rest residuals against the
deterministic readings are 0.013236 and 0.009017, above the 0.002 tolerance.
Only the undeformed star passed that screen (numerical slack $10^{-13}$).
The D1-025 translations are outside this search family. The demonstrated
deterministic diameter remains between 1 and 127.

## Why the deterministic record is unusually restrictive

**D1-028.** The deterministic errors alternate between the two extremes
of their allowed interval. At every even step an admissible rest curve has
to lie on or above the generating curve, and at every odd step on or below.
Compact spectral support limits how quickly their difference can alternate.
A 17-reading block bounds disagreement with the generating curve by
$1.36\times10^{-9}$ everywhere in the block and $1.06\times10^{-13}$
at its centre in exact arithmetic. The bound constrains rest probabilities;
distinct spectra can still share those probabilities. This argument also
explains why a solver's tolerance matters for this particular record.
[Proof and allowance for numerical slack](../../../proofs/D1-028.md).

## Decision and next branches

The ten-step target is attained for the finite counts. For these two
specific candidates, one fresh moving readout at step 265 has a probability
gap of 0.015108. Classifying by the midpoint of the two predicted probabilities
gives per-candidate error at most $\exp(-N\Delta^2/2)$ by the one-sided
Bernoulli Hoeffding bound. **26,249 independent moving preparations** suffice
for at most 5% error under either candidate, assuming unbiased readout.
This is a calculated design for a future measurement.

| Next question | First test and decision |
|---|---|
| **Prioritise a moving readout (D1-029).** | Simulate held-out shots at 265 with a third compatible spectrum, and invert the readout over the full candidate family. Compare the surviving crossing range with 259–271 for both possible sides of the threshold. This tests whether the step resolves ambiguity beyond the two design candidates. |
| How representative is the count result? | Repeat the fixed search on independent count seeds and tabulate how often the accepted diameter reaches ten. |
| Can phase freedom explain deterministic ambiguity? | Construct spectra with equal rest magnitudes analytically, then check all six tail caps. Any separation beyond one tightens D1-025. |

The moving readout has priority because the two compatible spectra give
different predictions at a specified step. It directly probes what the
rest readout left unresolved. These conclusions concern the assumed walk.

~~~sh
uv run --locked python directions/d1-duration/spectral-witnesses/reproduce.py
uv run --locked pytest tests/test_spectral_witnesses.py
~~~
