# How much survival information remains when lines merge?

**Iteration 0.10.3.** D1-017 asks for the range of moving survival compatible
with finite rest data. This iteration obtains a certified outer interval under
two extra calibrations: the coupling is A and all parent spectral weight lies
in a known bin of half-width $h$ around the nominal gap. Individual mode
frequencies, their number and their weights are unavailable to the predictor.

**Result.** [D1-018](../../proofs/D1-018.md) uses the measured rest curve,
its curvature bound and the finite-time phase bound to enclose every admissible
moving probability. Its width remains controlled through times of order $1/h$.
It can be conservative and can fill the full probability range. In particular,
a small resonance width inside a broad product band does not certify the
support assumption with that small width. D1-017 stays open for this case.

**Numerical control.** The generator uses 301 equally spaced shifts in
$[-0.005,0.005]$, equal weights, $\theta=0.3$ and $k=0.45$. Rest steps
0–500 receive alternating errors of amplitude 0.002. Using only the stated
calibration and these readings gives a first half-survival interval of
**496–572 steps**. Independent evaluation of the moving curve gives **532**.
These are synthetic probabilities. The interval bounds the set of compatible
crossings; attainability of its endpoints is open.

Run the reproduction from the repository root:

~~~sh
uv run pytest tests/test_survival_interval.py
~~~

## Iteration summary and next directions

The narrow-support case gives a prediction despite unresolved lines. The open
issue is how far the support calibration can be weakened.

| Direction | Test and decision |
|---|---|
| Spectral tails | Allow a calibrated fraction of parent weight outside the narrow bin. Derive a probability penalty and test whether the upper envelope still crosses one half on the lifetime scale in the flat star of D1-011. |
| Sharpness | Search for two spectra compatible with the same rest readings that maximise the separation of crossing times. An explicit pair gives a lower bound on the ambiguity. |
| Additional readout | Bound the total weight on one side of the bin and recompute the interval. Its shrinkage quantifies the value of the extra measurement. |

**Prioritise the tail bound.** The lifetime theorem in the preceding study
uses a narrow resonance within a broad band. Testing tails addresses this
specific gap. If the resulting interval is too broad, extremal pairs can
distinguish genuine ambiguity from slack in the estimate.
