# Sealed primary basis-record report (A)

[Issue #8](https://github.com/clickbytes/time-matters/issues/8) and
[frozen protocol](protocol.md), commit `917b118`. Prepared from A's
tables before reading B's code or results. The coordinator ran the five
focused tests and the complete generator with `OPENBLAS_NUM_THREADS=1`.
All tests passed. The tables contain all 60 calibration rows, 5,760
record rows (576 physical cases viewed in five descriptions and two
observable families), and 2,880 matched conditional-channel rows.

**Primary decision.** A copied basis symbol is readable without a
change of decoder under diagonal storage, and the specified leakage
bounds pass under perturbed storage on the applicable physical
projectors. A record can remain readable while a changing source
stops agreeing with it. Coordinate register agreement by itself
does not imply readability, and the echo confirms that the coherent
record preparation did not become the corresponding mixture.
Independent table comparison is outside this seal.

## Preparation, transport and decoding

The pulse is the matrix exponential of the copy Hamiltonian with
storage off. Its maximum entrywise error against the copy truth
table was `3.46e-16`. A separately exponentiated transported
Hamiltonian supplies each storage unitary. The density matrix,
copy pulse and physical effects are transported by the same
permutation. The coordinate-bit effects are specified afresh on
the new local coordinates. Effect identities are stored separately
from numerical prediction agreement.

[Calibration](calibration.csv) fixes each decoder from the two
ideal copied symbol preparations before storage. The exact ideal
calibration laws are dyadic with denominator two from the known
basis populations. The implementation verifies those values to
the matrix tolerance before assigning exact ties to symbol 0.
The [channel table](channels.csv) keeps both current symbol
conditionals, the fixed decoder scores, TV and the optimal
equal-prior score separately. A balanced mixture uses the two
current conditional scores, whereas an original-symbol score
for coherent C is not applicable.

All required calibration, channel and record-status checks passed.
At reference C, all six local coordinate calibration channels
had TV below `4e-32`, equal-prior accuracy `0.5`, and both outcomes
decoded to 0. Both coordinate registers agree in this copied
control, but neither carries information about the original symbol.
No-copy under diagonal storage also has register agreement but
no original-symbol information. Neither example is a failure of
transported physical decoding.

## Leakage and reversibility

For a diagonal support projector P, `[P,H0]=0`. In the interaction
picture the free part of the propagator preserves its range. Duhamel's
formula and unitarity bound the escaped amplitude from that range by
`t ||W||`. Squaring gives the probability bound for any initially
supported pure state and therefore, by linearity, for an initially
supported density matrix. Use the smaller of one and `t²||W||²`,
with the perturbation norm bounded by g or 2g in the two different
modes. The numerical support gate checks the exact prepared sectors.
It does not extend this bound to arbitrary approximately supported
states.

In the 2,880 physical description rows, each original-register bound
passed on 720 copied basis-symbol rows and was ineligible on the
other 2,160. AB agreement passed its bound on all physical rows,
including no-copy. Each current-source agreement bound passed
on 1,800 eligible rows and was ineligible on 1,080. The largest
excess over the bound without numerical tolerance was `1.12e-16`.
Coordinate rows do not use physical leakage verdicts.

For a concrete separation, start with copied symbol 1, auxiliary 0,
source-transition mode, g=0.01 and t=4. Both physical registers
still decode 1 with probability one to numerical precision and
agree with each other, while their current-source agreement is
about 0.99903353. This is not a failure of original-symbol
retention.

| Numerical control | Worst value |
|---|---:|
| Unitarity and propagator transport entry error | `6.67e-15` |
| Record prediction transport difference | `1.20e-14` |
| Conditional probability transport difference | `5.89e-15` |
| Trace error | `6.22e-15` |
| Hermiticity entry error | `1.12e-16` |
| Minimum density eigenvalue | `-4.86e-16` |
| Absolute purity change | `1.25e-14` |
| Absolute matched global trace-distance change | `1.34e-15` |
| Copy-only inverse coherence error at t=0 | `2.23e-16` |
| Full echo state entry error | `1.24e-14` |
| Full echo coherence error | `2.84e-15` |

The [record table](records.csv) repeats the matched global trace
distance between the + and mixture preparations across all source
labels of the same setting. It does not compare the basis-input
states to the mixture. The global and echo controls remain physical
in both family rows. Copy-only inverse and full echo are recorded
separately. The inverse alone can leave storage phase at nonzero
time, while full reversal returns the initial physical source
coherence (X expectation 1 for + and 0 for the mixture).

This study concerns readable prepared basis records under specified
unitary dynamics. It is not copying an arbitrary unknown quantum
state, selecting an outcome, or creating a causal loop.

## Reproduce

With one OpenBLAS thread, from the repository root:

```text
uv run --locked pytest tests/test_record_persistence.py -q
uv run --locked python directions/d5-subsystems/records/reproduce.py --out DIR
```
