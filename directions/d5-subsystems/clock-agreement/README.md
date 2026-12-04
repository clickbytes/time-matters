# When good clocks agree

[Issue #17](https://github.com/clickbytes/time-matters/issues/17), programme
[#32](https://github.com/clickbytes/time-matters/issues/32). Claim D5-013,
release 0.10.64. The core questions are ARC-047, ARC-065 and principle 4:
does bounded agreement of several clocks imply a common rate factor, and
does changing a description change a physical clock?

## Decision

The two agreement criteria are different. All 96 individual and 96 pairwise
rotor bounds pass, including the differential-energy pattern whose calibrated
rate matrix is not rank one. Four oscillator controls include a turning point
and fail the positive-kinetic-energy assumption; they are ineligible, not
counterexamples to D1-004. The rate singular-value ratio is about 0.04136945
for the differential pattern, above the frozen incompatibility threshold.

All 180 quantum cases preserve the transported physical probe predictions
and pass the energy-difference/phase-evolution controls. The 15 physical
matrices for standard coupling, a ground-state source and uniform Hamiltonian
scaling are rank-one compatible. The five single-probe defect matrices are
incompatible, with ratio about 0.00919893. Both implementations retain the
baseline rates, so subtracting the baseline cannot conceal that defect.

There are 36 collective coordinate transitions with resolved frequency
differences and 144 ordinary local coordinate transitions with compatible
frequencies. A collective transition measures a different clock. Every
physical prediction remains invariant when preparation, Hamiltonian and
observable are transported together. The 42 rank rows keep physical and
coordinate matrices separate. These checks do not assert that the five
chosen descriptions exhaust nongeneric cases such as zero source coupling.

## Model, controls and reproducibility

The [protocol](protocol.md) was reviewed and committed in `feae255` before
calculation. It specifies all energies, strengths, times, permutations and
thresholds. See [protocol review](protocol-review.md), independent
[derivation](derivation.md), [primary report](primary-report.md),
[replication report](replication-report.md) and [technical review](technical-review.md).
A uses direct phase evolution of the full diagonal Hamiltonian; B independently
enumerates energies and repeatedly applies a matrix exponential. Reports were
sealed before comparing their outputs.

```text
uv run --locked context D5-013
uv run --locked check D5-013
uv run --locked check D5-013 --release
uv run --locked python directions/d5-subsystems/clock-agreement/reproduce.py --out build/clock-replay
uv run --locked python directions/d5-subsystems/clock-agreement/verify.py --data build/clock-replay
```

The saved tables contain 196 rotor rows, 180 quantum rows and 42 rank rows.
Scientific absolute tolerances are `1e-12` for rotor readings/bounds and rank
ratios, and `1e-10` for cross-worker frequencies. The separate file replay
tolerances are `rtol=1e-9, atol=1e-10`. Missing cases, unsupported decisions
and nonfinite values fail verification. Computation demonstrates the frozen
finite cases; the analytic explanation uses D1-004 and D5-012.

## Consequence and next experiment

No principle of the hypothesis changes. Agreement within known errors does
not derive exact universal time, and covariance does not identify a new
coordinate bit with the original physical probe. The coupling condition is
an input to the network. The study does not derive inertial response, source
motion or a gravitational field equation.

The next approved study is [records, #8](../records/protocol.md): copy fixed
basis symbols, freeze decoders and compare retained original information,
current-source agreement and global coherence under the same transport rule.
The deciding control is a pair of agreeing coordinate bits with no information
about the original symbol. General clock universality remains with ARC-065
and the source-rule proposal #9; no additional parameter search is queued.
