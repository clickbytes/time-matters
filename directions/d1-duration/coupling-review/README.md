# D1-036 — Does rest calibration select the moving coupling?

Reconstruct D1-035 from the specified generator, count seed and observables,
then predict a held-out moving readout under both D1-007 couplings.

~~~sh
uv run --locked python directions/d1-duration/coupling-review/reproduce.py --broad
uv run --locked pytest tests/test_coupling_review.py
~~~

The main calculation imports NumPy and SciPy and shares no HRCM solver code.
It diagonalises the generator, regenerates the count record, iterates spinors,
subdivides the parameter domain to depth four using the D1-034 bound, and
sums the binomial mass separately for every possible moving count. The
optional broader check uses the existing D1-026 certificate on the
independently reconstructed data.

| Quantity, seed 11026 | Result |
|---|---|
| First crossings of the six grid preparations | 320, 321, 322, 325, 326, 328 |
| Continuous-family gap-coupled hull and terminal cells | 316–328 in 610 cells |
| Truth for the source at warp −0.29 and tilt +0.575 | gap coupling 318, independent coupling 165 |
| Gap-coupled coverage / covered and width ≤6 / empty | 98.9290% / 53.4703% / 0.3571% |
| Return probability at 265, gap coupling in the two-parameter family | about 0.56182–0.57640 |
| Return probability at 265, gap coupling over all compatible measures with the stated support and tail limits | about 0.47261–0.67388 |
| Return probability at 265, independent coupling | about 0.33599–0.37281 |

Model B factorises and has return probability equal to its rest probability
at the same step. Its enclosure comes directly from the 265th rest-step
frequency 0.3544 and the simultaneous rest radius 0.018414. Model A's
broader enclosure allows any positive spectral measure consistent with the
rest readings, hard support and upper tail caps. The displayed intervals
are rounded descriptions of model probabilities conditional on calibration.
An observed moving frequency would have its own sampling and systematic
errors. No moving frequency was measured in this study.
