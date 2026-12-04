# Sealed continuum implementation report (#14)

**Decision: unresolved for both ranges.** The continuum matching calculation ran on the frozen grid, but neither range met the `1e-7` absolute uncertainty target even by the empirical error indicator. The integrated phases were not enclosed with validated numerical bounds. This leaves formal root completeness proved, but the numerical count and isolation uncertified. These estimates are exploratory and do not enter a continuum-offset or order decision.

The [derivation](continuum-derivation.md) starts from the exact authored order of the walk, obtains the formal continuum operator, and establishes an exhaustive, strictly monotone phase condition, including absence of algebraic poles in the relevant gap. The moving free thresholds were obtained from the full signed free dispersion. Formal symmetric-step conjugacy is not taken as evidence of spectral convergence. The [table](continuum.csv) contains all 36 radius/tolerance/momentum rows and was produced without reading either discrete implementation or its results.

## Computed diagnostics

The following are tight-tolerance numerical estimates, not certified intervals.

| R | E(0) | Binding energy | RMS separation | Finest Richardson Q | 1 − Q | Minimum adjacent overlap | Minimum numerical gap |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 0.592941988998 | 0.007058011002 | 16.80166367 | 0.964408613679 | 0.035591386321 | 0.99988551 | 0.00705801 |
| 16 | 0.583282199370 | 0.016717800630 | 12.17771339 | 0.935986440001 | 0.064013559999 | 0.99993302 | 0.01671780 |

Both tolerances at every momentum gave one numerically detected level (`n=0`) between the edges. At rest the binding fractions are about 0.01176 and 0.02786, inside the prescribed interval, and both estimated curvatures are positive. Norms and overlaps integrate the tails analytically. The tight-tolerance phase residuals at the selected roots have absolute maxima below `5.4e-13` for R=8 and `2.6e-13` for R=16. The coarse R=8 run reached about `9.4e-9` on the study grid. A small computed residual does not bound the error of the integrated phase or of the true root.

## Error budget

| R | Adjacent Richardson difference in Q | Tolerance-run difference in Q | Propagated empirical energy errors | Sum of indicators |
|---:|---:|---:|---:|---:|
| 8 | 2.66e-9 | 1.32e-6 | 7.98e-6 | 9.30e-6 |
| 16 | 5.04e-10 | 2.25e-7 | 4.38e-6 | 4.60e-6 |

For each tight-run energy the empirical error combines half its numerical bisection bracket width, one floating-point spacing at the energy, and its difference from the coarse run. The five-point stencil and Richardson step amplify these using their absolute coefficients. The product error also includes the estimated uncertainty of E(0). The bracket width and one spacing do not bound accumulated integration or roundoff, and the difference between tolerance runs is not a guaranteed bound on either run. The small curvature-step differences do not outweigh amplification of the tolerance differences. Thus no reliable `u_Q` or numerical lower gap bound is claimed. No second solve was attempted: another unvalidated adaptive solve would not establish the missing enclosures. There were no grid or threshold changes.

## Reproduce

From the repository root in PowerShell, with the frozen environment:

~~~powershell
$env:OPENBLAS_NUM_THREADS = '1'
rtk proxy uv run --locked pytest -q tests/test_ranged_pair_continuum.py
rtk proxy uv run --locked python directions/d1-duration/ranged-pair/continuum-reproduce.py --out directions/d1-duration/ranged-pair
~~~

The three dedicated tests passed. They cover the free four-channel symbol and complex exterior modes, a small matching residual below `1e-10`, and the curvature stencil and its error amplification. The study driver completed successfully. Both commands ran with one OpenBLAS thread. These controls do not certify the study-grid results.
