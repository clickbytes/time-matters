# Worker B independent seal

The independent infinite-line transfer implementation is complete as an exploratory replication. The four focused controls passed. It generated all eight rows in [replication.csv](replication.csv), with both ranges and all four required refinements. All eight rows are **unresolved** under the frozen protocol. This report was sealed before access to the primary discrete or continuum implementation, reports, or data.

The focused checks cover unitarity and the determinant phase, substitution into the original four-component equations on a contact control at nonzero momentum, the saved D1-102 contact result, and the moving free-gap and matching phase on a small control. The derivation in [transfer-derivation.md](transfer-derivation.md) gives the analytic, pole-free lift and root-counting criterion. Every study stencil produced an interior candidate with minimum adjacent momentum overlap above 0.9998. The tapers, physical normalizations, five-point curvature, and Richardson extrapolation follow the frozen design. The largest original-step residual evaluated with a periodic cut was less than `4.8e-11`, and the finest adjacent extrapolation differences in Q were below `3.7e-8`. Those are retrospective diagnostics, not sufficient error bounds.

The unresolved requirements are a numerical enclosure of the lifted phase at the true upper edge, completeness through the unsampled strip, a lower gap to every other spectral component, and absolute root/stencil error certification. The implementation uses the phase lift to avoid a simple sign-scan error, but evaluates it in ordinary floating point with a small inset from both numerical free edges. It therefore cannot use the exact count criterion as a numerical certificate. No order or continuum offset is asserted, and agreement with another implementation would not establish a missing certificate.

Reproduce the controls and independent table from the repository root with one OpenBLAS thread:

```text
uv run --locked pytest tests/test_ranged_pair_transfer.py -q
uv run --locked python -m hrcm.ranged_pair_transfer --out directions/d1-duration/ranged-pair/replication.csv
```

## Verification after the independent reports were sealed

The [verifier](verify.py) independently recomputes all eight transfer rows,
compares the two discrete implementations on the larger rings, checks the
primary and continuum table inventories and internal arithmetic, and
reconstructs the unresolved decision rows. It imports neither the primary
operator nor the continuum solver. For R=8 the maximum A/B differences
were `5.31622e-8` in Q and `8.75966e-14` in physical E0. For R=16 they were
`1.29078e-8` and `5.04041e-14`. All eight comparisons met the prescribed
tolerances. The integrated focused tests also exercised missing rows,
altered stencils, and unsupported promotion to an accepted result.

Artifact validity and numerical agreement do not change the scientific
outcome. There were 113 failed primary momentum tail checks and 18 failed
primary ring diagnostic Q-error checks. The level/gap/error certificates
are absent and both continuum empirical errors exceed the accuracy target.

```text
uv run --locked python directions/d1-duration/ranged-pair/verify.py --data DIR
```
