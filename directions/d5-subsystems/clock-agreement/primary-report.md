# Sealed primary clock-agreement report (A)

[Issue #17](https://github.com/clickbytes/time-matters/issues/17) and
[frozen protocol](protocol.md), commit `feae255`. This report was
written from A's implementation and generated tables before reading B's
implementation or results. The coordinator ran A's commands with
`OPENBLAS_NUM_THREADS=1`.

**Primary decision.** The classical bounds passed for both rotor
patterns, but only the common pattern was rank-one compatible. In the
diagonal quantum model, all five descriptions agreed on the transported
physical experiments. Simple coordinate flips of a reference probe were
different transitions in every such comparison. The physical common
factor survived changes of description and uniform Hamiltonian scaling,
but not the single-probe coupling defect. Independent comparison is
outside this seal.

## Classical clocks

[Rotor table](rotor.csv): all 96 individual and 96 pairwise comparisons
were eligible and passed. The largest individual and pairwise reading
differences were about 0.5358984 and 1.0080343 in the chosen time units.
Minimum bound margin was zero in both groups. The four oscillator
intervals were ineligible because `T_min=0`; no bound was evaluated.
Angles were not reduced modulo a revolution.

The [rank table](ranks.csv) uses one rate row per energy condition,
not per time. The common pattern had `sigma2/sigma1 = 7.71e-17`
(compatible) and the split pattern `0.04136945` (incompatible).
Passing a path-length bound in the split case therefore did not imply
a common multiplicative rate.

## Four-qubit experiments

[Quantum table](quantum.csv): all 180 physical experiments and all
180 coordinate-control experiments passed their phase, magnitude and
norm checks. State, Hamiltonian, full local coherence operator and
both physical probe population effects were conjugated together.
With `M=|u><v|` on the prepared pair, the coherence is
`<psi|M|psi>=<v|rho|u>`. A linear fit to its unwrapped phase gives
minus the signed energy difference, so the recorded frequency is
minus that slope. The coordinate experiment independently prepares
the mapped background and its one-bit flip, without reordering them
by their new bit value.

| Maximum absolute error | Physical | Coordinate control |
|---|---:|---:|
| Phase frequency versus energy difference | 8.89e-16 | 1.78e-15 |
| Coherence magnitude versus one half | 2.78e-16 | 2.78e-16 |
| State norm versus one | 2.23e-16 | 2.23e-16 |

The population, coherence and frequency transport differences were
zero in the run. All 144 ordinary local coordinate comparisons were
numerically compatible. All 36 collective comparisons had a resolved
frequency difference, ranging from about 1.35 to 4.2475. These are
changes of clock, not failures of covariance.

On the calibrated physical rate matrices, standard, source-ground and
uniform-scale preparations were compatible in every description
(largest ratio `1.14e-16`). The defect was incompatible in every
description (`0.00919893`). On coordinate matrices, identity and
`ref3` are compatible for each of the three compatible preparations,
while `ref0`, `ref1` and `ref2` are incompatible. All five defect
coordinate matrices are incompatible. None of the 42 matrices was in
the unresolved band or failed an operational check.

These are checks of bounded agreement, rate factorization and consistent
observable transport in specified models. They do not prove a universal
time law, gravitational dynamics, exhaustive admissible readings for
nongeneric settings, or single measurement outcomes.

## Reproduce

The primary tests passed (4 tests). The full generator completed
separately and emitted 196 rotor, 180 quantum, and 42 rank rows.

```text
uv run --locked pytest tests/test_clock_agreement.py -q
uv run --locked python directions/d5-subsystems/clock-agreement/reproduce.py --out DIR
```
