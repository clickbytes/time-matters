# Sealed independent replication of clock agreement (#17)

The [frozen protocol](protocol.md) was the sole source of new study parameters. This initial report was sealed before inspecting the primary implementation or any primary result.

## Independent derivation and checks

For a free rotor of unit inertia, constant kinetic energy gives speed `sqrt(2 T_i)`. Dividing the unwrapped path length by the nominal speed gives `tau_i=t sqrt(T_i/E0_i)`. The implementation evaluates the D1-004 bound with `|T_i-E0_i|/T_i`, not with the nominal energy in the denominator. The pairwise limits are sums of the two individual bounds by the triangle inequality. These bounds are not statements about a common rate factor.

For a fixed source occupation `n_S`, the only pair term differing across a physical probe excitation is its source coupling because the other probes remain unoccupied. Thus the local energy increment is `a_i−J_iS n_S`, multiplied by 2 only in the uniform-scale control. The original gaps remain the divisors. Independently of this formula, the implementation enumerates all sixteen diagonal energies using the frozen bit and coupling convention. It builds each basis permutation as a full matrix and evolves the full four-qubit ket by repeated multiplication of the matrix exponential at a step of 0.01. The slope of the unwrapped phase of `<v|rho|u>` is negated to obtain the signed frequency. Physical and coordinate experiments have their own prepared endpoints, and each applies the same phase convention. We compare all sixteen transported population histories, not just the two nonzero endpoints, and separately compare the transported complex coherence histories. Norm and coherence magnitude are monitored throughout.

A bit flip at the reference coordinate pulls back to flipping all four original bits. All other coordinate flips pull back to the same local physical transition. The start of the coordinate control is the transformed physical ground endpoint, which need not have its coordinate bit in 0. The independent computation checks this using actual pullbacks, not by labeling the frequency difference alone.

## Independent results

- All 96 individual and 96 pairwise rotor bounds passed. All four oscillator intervals are ineligible because they include the zero-kinetic-energy turning point. No oscillator bound was evaluated.
- The common-energy rotor pattern was rank-one compatible. The split pattern was incompatible, with singular-value ratio `0.04136945059712164`, although its pairwise bounds passed.
- All 180 quantum rows passed the physical and coordinate phase and operational controls. The maximum absolute energy/phase discrepancy was `3.553e-15`, the maximum norm error `8.882e-15`, and the maximum deviation from coherence magnitude one half `4.441e-15`. Population and coherence transport discrepancies were zero in this computation.
- Among the 42 rate matrices, the physical standard, source-ground and uniform-scale quantum matrices were compatible with rank one in all five descriptions. Their ratios were at most `1.131e-16`. All five physical single-probe defect matrices were incompatible, with ratio about `0.009198932734307486`. The rank inputs included the calibrated baseline rates, not just shifts.
- All 36 collective coordinate cases had resolved frequency differences. They are different-clock diagnostics, not counterexamples to physical transport. The other 144 coordinate cases are ordinary local flips with numerically compatible frequencies. The coordinate matrices are retained separately because neither frequency agreement nor rank compatibility would establish clock identity.

Five focused independent tests and the full independent self-check passed with one OpenBLAS thread. To repeat from the repository root:

```text
uv run --locked pytest tests/test_clock_agreement_replication.py -q
uv run --locked python -m hrcm.clock_agreement_replication
```

These are statements about the specified path-length rotor clocks, preparations and diagonal four-qubit model. They do not establish clock universality, motion or gravitational dynamics, or a mechanism for selecting a unique result.

The technical review clarified failure scoping. The rotor rank test uses
finite calibrated rates independently of the D1-004 bound verdict. A
synthetic bound-failure regression retains the rank verdict when the rates
are unchanged. This distinction changes none of the frozen cases. The
quantum rank tests still gate on their respective operational controls.

## Cross-comparison after both reports were sealed

The [verifier](verify.py) independently recomputes all cases rather than
importing the primary solver. It passed on all 196 rotor, 180 quantum, and
42 rank rows. Maximum cross-method discrepancies were `8.88178e-16` for rotor
quantities, `4.44089e-15` for energy- and phase-derived frequencies, and
`7.71082e-17` for normalized singular-value ratios. All are within the
frozen cross-method limits. The integrated comparison agrees on all
decisions, including the four ineligible turning-point rows. The
coordinate matrices that include a collective transition are incompatible
in these four variants. This does not invalidate any physical matrix:
the failed common factor there is a property of the changed observables.

```text
uv run --locked python directions/d5-subsystems/clock-agreement/verify.py --data DIR
```
