# Research decisions

| Evidence | Decision | Consequence |
|---|---|---|
| [Coupling selection, D1-041 to D1-047](../directions/d1-duration/coupling-selection/README.md) | Take gap coupling as the member selected by the relativity requirement D1-042. Park the moving-readout design and consolidate the literature of D1 next. | In the family spanned by the two couplings, only gap coupling gives a carried process the rate of a moving clock. The rate is Lorentz's formula with the excitation's own limiting speed. The requirement is assumed. |
| [Delay-weighted clock, D1-039 and D1-040](../directions/d1-duration/weighted-trigger/README.md) | Adopt the weighted rule as the stationary-clock benchmark and test transfer of the clock calibration to motion. | All 17 previous overlaps close at 26,249 moving trials. The bands separate on every fresh calibration with its own clock log. |
| [Calibrated oscillator, D1-038](../directions/d1-duration/oscillator-clock/README.md) | Use the measured delay distribution in the spectral bounds and retest the overlap cases. | At 26,249 moving trials, count bands separated on 39 of 56 synthetic records. Six retained overlapping probability intervals even before moving-count uncertainty. |
| [Coarse clock readings, D1-037](../directions/d1-duration/clock-window/README.md) | Calibrate a reference clock and carry its errors through both stages. | With 26,249 moving trials the bias-expanded count bands separated on every fresh record for radius 12 and on none for radius 24. |
| [Top-down review, D1-036](../reviews/0.10.14.md) | Prioritise a held-out comparison of the two coupling predictions. | The conditional interval is reproduced; the same source has different moving half-crossings under two rest-compatible dynamics. |
| [Continuous cells, D1-034 and D1-035](../directions/d1-duration/continuous-cells/README.md) | Validate the cell method on fresh matched calibrations. | For seed 11026 a width of 12 covers the true crossing at 318, with both extremes 316 and 328 attained in the specified family. |
| [Off-grid coverage, D1-033](../directions/d1-duration/off-grid/README.md) | Bound the observables between trial spectra, starting with calibration seed 11026. | The true spectrum passes calibration and crosses at 318, while every accepted grid candidate crosses at 320 or later. |
| [Split readout, D1-032](../directions/d1-duration/split-readout/README.md) | Retain the calibration-selected single step as the reference and test coverage between grid points. | The fixed split won on 53 of 100 records. The 95% win-frequency interval includes 50%. |
| [Independent calibrations, D1-031](../directions/d1-duration/calibration-transfer/README.md) | Test a split between two moving steps at the same total cost. | Step 538 won on 67 of 100 records. Its median worst-case success probability was 12.06%. |
| [Moving readout, D1-030](../directions/d1-duration/moving-readout/README.md) | Freeze steps 265 and 538 for an independent calibration comparison. | Across 63 candidates the worst-case chance of halving the crossing width rises from 9.56% to 28.78% at the same shot budget. |
| [Spectral witnesses, D1-028 and D1-029](../directions/d1-duration/spectral-witnesses/README.md) | Test a moving readout at step 265 against the count-compatible candidates. | A twelve-step separation survives the rest calibration in this count record. The perfectly alternating deterministic record needs a separate analysis. |
| [Pair certificate, D1-025 through D1-027](../directions/d1-duration/pair-certificate/README.md) | Search for two compatible spectra with different weights and line positions. | The deterministic crossing was enclosed between steps 220 and 347, while translations demonstrated only a one-step ambiguity. |
| [Finite counts, D1-022 through D1-024](../directions/d1-duration/finite-counts/README.md) | Tighten inference from existing observations. | Seven bands give an upper crossing for the benchmark and establish a baseline for preparation cost. |

Earlier changes are recorded in the [hypothesis changelog](../CHANGELOG.md).
The [0.9.7 review](../reviews/0.9.7.md) audits early claims against their
evidence and records corrections.
The [queue](../TODO.md) gives the experiments proposed after the latest decision.
