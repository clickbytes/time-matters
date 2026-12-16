# Which relative rates can reveal a clock anomaly?

**Research proposal · 16 December 2026.** This note records a question and proposed checks. It does not change the active hypothesis, register an experiment, advance a milestone or certify a result. H1–H8 and R01–R15 below are local discussion labels. Existing project IDs retain their meanings.

Extend [the calorimeter review](moving-calorimeter.md) and issue #46. Keep D1-065 fixed-momentum energy derivatives separate from D1-068 phase rates and from irreversible relaxation.

## Model and inputs

For Rᵢ = bᵢ + (1 − bᵢ)D at D = 0.6, shares (0.5,0.5) give (0.8,0.8). Shares (0,1) give (0.6,1). A ratio sees only the second difference. For n standards choose n−1 independent log contrasts. Propagate shared-reference covariance.

## Proposed checks

In the extra CMB-frame toy model the annual amplitude is approximately abs(Δα) × 369.82 × 29.78 × cos(11.15°) / 299792.458² with velocities in km/s. Unit contrast gives 1.20226e−7 or 3.416 MHz at 28.413 THz. Compare with [SF₆/Cs](https://www.nat.vu.nl/~wimu/Varying-Constants-Papers/Shelkovnikov.pdf), 487 observations with Hz-scale scatter. Freeze orbital phase and timestamps, fit drift, equipment changes and seasonal effects, inject mock signals and reserve independent seasons. Compare [NIST optical ratios](https://www.nist.gov/publications/optical-clock-frequency-ratios-uncertainty-32-10-18) using their own covariance.

## Decision and handoff

Flag the extreme molecular prediction as a scale mismatch. Without timestamps or independent control of seasonal aliases, leave the amplitude unresolved. Neither an annual confidence limit nor a biological bound follows. Keep O6 separate.

Record the source revision, units, initial conditions, uncertainty, control outcomes and unresolved alternatives with any future run. Keep synthetic examples separate from measurements.

[Full derivation, H1–H8 and R01–R15](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/b6afc6585b7673bc3b98d76ac459cf52f4e7e346/docs/material-evolution.md) · [Integration review](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/15).
