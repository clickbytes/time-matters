# Sealed independent replication of record persistence (#8)

The [frozen protocol](protocol.md) fixes the preparations and tolerances. This independent report was sealed before inspecting the primary implementation or any primary result.

## Independent construction

The copy operator is a truth-table permutation: when the most significant source bit is one, XOR mask 6 flips the two register bits. It has no additional phase. This follows because `exp[-i(π/2)(I−X)]=X`, and the two controlled terms commute. A small test compared the truth table on all 16 columns to the exponential of the prescribed pulse generator.

The storage Hamiltonian was built by enumerating the diagonal occupations and adding only the active one-bit flip matrix elements. It was diagonalized directly as a real symmetric matrix. At each time the eigenvectors with factors `exp(−i E t)` yield the unitary, which acts on the full initial density. Register probabilities are traces over diagonal support projectors. For non-diagonal coherence observables the source reduced matrix element is the trace of the upper-right source block after reversal. The full echo applies the storage adjoint first and the copy adjoint second. The copy-only inverse does not undo storage phases.

For each fixed auxiliary preparation, observable and register, the decoder was calibrated on the ideal basis-input channels before looking at storage outcomes. Comparing the symbol laws at each outcome implements the maximum-likelihood rule with ties to zero. Channel calculations use matched storage settings for both symbols. Mixture accuracy uses those current channels, coherent-source accuracy remains N/A, and the optimal `(1+TV)/2` remains distinct from frozen-decoder accuracy. The four reference maps are computed independently as bit permutations. The density, pulse, storage unitary, inverse and physical masks are transported. Local coordinate masks instead act directly on the displayed bits. Equality of diagonal masks tests effect identity independently of agreement in any one state.

For a diagonal agreement or record projector `P`, `[P,H0]=0`. In the interaction picture, Duhamel's formula implies `||(I−P) U_I(t) P|| ≤ t ||W||`. Squaring bounds failure on a state initially supported in `P`, and convexity extends this to mixtures in the same sector. Here `||W||≤g` in source mode and `≤2g` in register mode. The code checks post-pulse support separately for every projector, never applies the bound to coordinate observables, and does not apply the original-symbol bound to the no-copy arm. That arm still permits the initialized `A=B` bound.

## Independent results

The five focused tests and the independent self-check passed. The self-check covered all 576 physical cases, 5,760 views and 60 calibrations. In every physical copied `g=0` channel the conditional supports remained disjoint. The no-copy diagonal controls retained agreeing registers but no physical information about the input. The reference-C coordinate register effects lost both ideal conditional bits despite preserved agreement. The source-transition control independently exhibited loss of agreement with the current source despite retention of the original record.

| Numerical diagnostic | Maximum absolute error or excess |
|---|---:|
| Transported prediction difference | 3.33e-16 |
| Unit trace | 1.89e-15 |
| Hermiticity | 1.00e-16 |
| Initial purity | 3.77e-15 |
| Initial global trace distance | 7.77e-16 |
| Full echo | 3.77e-15 |
| Eligible leakage versus analytic limit | 1.55e-15 |

The smallest density eigenvalue was `−4.08e-16`. All 720 eligible original-record comparisons per register, 2,880 register-agreement comparisons, and 1,800 eligible current-source comparisons per register passed. Counts include the five physical descriptions, and thus are not independent physical preparations. The copy-only test was required to recover the initial coherence at time zero, not at arbitrary storage times. The known-unitary full echo recovers it throughout.

One can reproduce the independent tests and study assertions from the repository root with one OpenBLAS thread:

```text
uv run --locked pytest tests/test_record_persistence_replication.py -q
uv run --locked python -m hrcm.record_persistence_replication
```

These are readable orthogonal-symbol records in a specified basis. Neither reversibility, global distinguishability nor any local record condition selects a single result.

## Post-seal comparison convention

The shared effect-identity columns compare a transported physical effect
with its coordinate-local counterpart and repeat the same flag in both
family rows. The first comparison exposed a B metadata convention error:
its physical-family row compared the physical effect with itself. For the
reference-C map, `A'=A XOR C` and `C'=C`, so coordinate `A'=C'` means
`A=0`, not physical `A=C`. The two `AC` projectors are different,
although the two `AB` projectors agree because the same XOR cancels.
B now compares the two projectors in both family rows. The independent
case probabilities, channels, bounds and their verdicts did not change.

The corrected independent verifier passed all 60 calibration, 2,880
conditional-channel, and 5,760 record rows. Maximum numerical differences
were `4.44e-16`, `5.00e-15`, and `9.99e-15`, respectively, within the
frozen cross-method threshold. The verifier checks exact inventories,
fixed decoder choices, effect identities, support-gated bounds and
N/A fields. All eight B tests passed, including rejection of missing or
duplicate keys, an altered decoder and a coherent-source symbol score.

```text
uv run --locked python directions/d5-subsystems/records/verify.py --data DIR
```
