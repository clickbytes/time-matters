# Can a narrow resonance certify survival inside a broad product band?

**Iteration 0.10.4.** D1-017 asks what a finite rest observation tells us
about moving survival. D1-018 required the entire parent spectrum to fit
in a narrow bin. Here the detector, momentum and gap coupling A are fixed.
The predictor receives noisy integer rest probabilities, the bin half-width
$h$ and an upper bound on the parent weight outside it. Each probability
is for a single final parent measurement.

[D1-020](../../proofs/D1-020.md) bounds the effect of this tail even when
its energy moments are unknown. For a weak flat-star resonance with a
sufficiently dense bath, the structural contribution to the error vanishes
on the lifetime scale when the tail cap shrinks as in the proof.

## Finite experiment (D1-021)

Use the star of D1-011, $W=0.12$, $\theta=0.3$, $k=0.45$, $a=\pi g^2/(2W)$
and $h=a^{0.65}$. Round the exact rest spectral tail **up** to the next
multiple of 0.001. This is a synthetic calibration from the generator.
The global support bound $H=W+g$ follows by the operator triangle
inequality. Add alternating errors of magnitude 0.002 to the rest samples.
Test all moving steps through $\lfloor1.6/a\rfloor$. The predictor uses
the local derivative bound and the outer support for interpolation.
The half-width rule and this finite implementation are illustrative choices.

| Coupling | Levels | Tail cap | Last step | Earliest allowed | Direct crossing | Certified upper crossing |
|---:|---:|---:|---:|---:|---:|---:|
| 0.014 | 512 / 1024 | 0.068 | 623 | 57 | 266 | none within window |
| 0.003 | 512 | 0.026 | 13581 | 3458 | 5644 | 10292 |
| 0.003 | 1024 | 0.027 | 13581 | 3416 | 5644 | 10476 |

The direct curves stay inside the enclosures at every tested step.
An absent upper crossing means the certificate is inconclusive. The finite
widths of the intervals can include substantial slack from norm inequalities.
Run the numerical protocol and its independent far-tail control with

~~~sh
uv run python directions/d1-duration/tail_experiment.py
uv run pytest tests/test_survival_tail.py
~~~

## Summary and research directions

The weak-resonance theorem and the finite-data inference now share a regime
of validity. At accessible finite parameters the certificate can be very
wide. The calibrated tail weight and the assumed coupling remain inputs.

| Direction | Next test and decision |
|---|---|
| Intrinsic ambiguity | Construct two positive parent spectra compatible with the same rest readings, support and tail cap, and compare their first crossings. A separated pair certifies a lower bound on the uncertainty. |
| Tighter certificate | Partition the rest spectrum into several bins and propagate separate curvature bounds. Compare upper crossing times at fixed calibration cost. |
| Independent tail measurement | Replace the generator-derived cap by a simulated finite-count spectral readout. Determine the count needed for an upper crossing at a stated confidence level. |

**Prioritise intrinsic ambiguity.** The moderate-coupling control crosses
directly but yields no certified upper crossing. Use that control to test
whether the observations admit substantially different lifetimes before
designing a more expensive measurement. Failure to find a pair numerically
would still require a rigorous upper bound to establish uniqueness.
