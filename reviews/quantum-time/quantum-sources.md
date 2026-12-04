# Quantum clocks, reference frames and curved walks

Source pack for [#32](https://github.com/clickbytes/time-matters/issues/32),
2026-12-04. This is a literature and scope check. It adds no calculation,
registry claim or change to the hypothesis.

## What the sources establish

- **Giacomini, Castro-Ruiz and Brukner, _Quantum mechanics and the covariance of
  physical laws in quantum reference frames_.** Relevant full text checked
  (arXiv v2, Results on translations and dynamics, Eqs. 2 and 5–6, Methods C
  and E, Eqs. 26 and 32–34, and Supplementary Note 5). A unitary change from
  frame C to frame A takes the degrees of freedom external to C to those
  external to A. For the same event, both the state and the effect are
  transported: `rho' = S rho S†`, `E' = S E S†`, so their trace pairing is
  unchanged. The apparatus example transports the measurement interaction as
  well and retains the pointer projection. A time-dependent map requires the
  term `i hbar (dS/dt) S†` in the transformed Hamiltonian. Covariance in the
  sense of Eq. 6 additionally requires the same Hamiltonian functional form
  after exchanging the frame labels. Neither the reduced state nor a new
  frame-local observable must reproduce the old frame-local observable.
  Their weak-equivalence example is Galilean, with an acceleration
  superposition from a piecewise-linear prescribed potential (general
  potentials only locally and for infinitesimal times in the extension).
  It does not replace the evolution parameter with readings of a finite
  clock, prove a universal proper-time law, or select a unique pointer
  outcome. [Original paper](https://arxiv.org/pdf/1712.07207v2).

- **Arrighi, Facchini and Forets, _Quantum walking in curved spacetime_.**
  Relevant full text checked (arXiv v2, Secs. II, III.F, IV–V). Grouping,
  encoding and spacetime-dependent local coins on a fixed lattice give a
  unitary walk with continuum generator
  `B1 d_x + (d_x B1)/2 + i C`, with Hermitian coefficients and bounded
  characteristic speed in lattice units. In Sec. IV the prescribed metric
  sets these coefficients for the massive Dirac test particle in 1+1
  dimensions. The construction recovers walk parameters from the target
  equation, generally non-uniquely. The update index and continuum coordinate
  time are not an operational clock that the walk derives.
  [Original paper](https://arxiv.org/pdf/1505.07023v2).

- **Arrighi and Facchini, _Quantum walking in curved spacetime: (3 + 1)
  dimensions, and beyond_.** Relevant full text checked (arXiv v2,
  Secs. IV–V and VII). Directional operator splitting of paired walks gives
  the multidimensional continuum generator. In Sec. V the supplied tetrad
  fixes the derivative coefficients and the potential matrix, including
  mass and tetrad-derivative terms, for the massive curved Dirac equation
  in 3+1 dimensions. This is continuum matching using local unitary
  evolution, not exact covariance at finite spacing. In both papers the
  background is input. Neither evolves it from the walker's stress-energy,
  accounts for backreaction, or derives universal coupling of interacting
  composite clocks. [Original paper](https://arxiv.org/pdf/1609.00305v2).

- **Zych and Brukner, _Quantum formulation of the Einstein equivalence
  principle_.** The weak-field benchmark and relevant full-text scope were
  checked in [#32](https://github.com/clickbytes/time-matters/issues/32),
  Secs. II–III, Eqs. 1–4. Quantum EEP equates the rest, inertial and
  gravitational mass-energy operators, not merely their diagonal values.
  At leading internal-energy order the same `H_int` enters the rest
  evolution, potential coupling and kinetic time dilation. This is a
  benchmark for D5-012, not the same theorem and not a derivation of the
  coupling. [Original paper](https://arxiv.org/abs/1502.00971).

## Assumptions, controls and gaps

| Assumptions | Repository claims and controls | Established comparison | Open gap |
|---|---|---|---|
| Diagonal pairwise energy on a product basis of two-level clocks, generic distinct energies and pairwise coefficients for the count | [D5-004](../../proofs/D5-004.md) reduces admissible configuration permutations to folded-cube automorphisms, giving exactly `n+1` readings for `n >= 4`, up to cube symmetries. [D5-007](../../proofs/D5-007.md) tracks the fixed transition spectra. [D5-008](../../proofs/D5-008.md) controls for changes in reduced contrast and entanglement. [D5-009](../../proofs/D5-009.md) selects the original reading within this family when all clocks tunnel locally and there is no collective flip. | Giacomini et al. transport preparations, effects and dynamics together. This gives a benchmark for testing the same event in two descriptions, not an identification of all D5 readings with their Galilean frame changes. | Operational covariance for a specified clock and instrument, or subsystem selection beyond these permutations (ARC-047). Three clocks are exceptional ([D5-003](../../registry/d5.toml)): the four elementary-flip readings are a subset, not the complete generic set of 24. |
| Fixed physical clock and source assignments, co-located probes, nonzero gaps, and comparison for every source occupation | [D5-012](../../proofs/D5-012.md) requires `J_ij/a_i` independent of the co-located probe, by isolating each source. Universality also on the source side plus symmetric couplings gives `J_ij = kappa_ij a_i a_j`, with a geometry-only coefficient. The clock test compares energy scaling with a coupling independent of the probe gap. | Zych–Brukner's operator benchmark includes inertia, rest energy and gravitational response. D5-012 tests only fractional transition shifts in its diagonal network and its chosen physical reading. | Derive the coupling (ARC-041), including off-diagonal internal physics, motion and binding. Comparing the same effective fractional law for specific co-moving clocks is not a proof of EEP. |
| Calibrated finite clock, fixed phase observable and preparation | [D1-086](../../proofs/D1-086.md) has exact matched-gap and detuning controls. A gap absent from the reference ladder's differences has no stationary conditional phase in the additive model. | A frame change of the same experiment is different from conditioning on a different physical clock. The latter requires calibration and a comparison of event statistics over a stated validity window. | For [#17](https://github.com/clickbytes/time-matters/issues/17), specify the clocks and held-fixed preparations before comparing them. The classical path-length bound in [D1-004](../../proofs/D1-004.md) cannot be carried over to a finite quantum phase register without a separate bound. |
| Supplied background and a one-particle continuum target | The [Dirac control of D1-069](../../proofs/D1-069.md) has a common rate law. The tested finite-gap walk need not, even when limiting speeds coincide ([D1-075](../../proofs/D1-075.md)). The [bound-pair controls](../../directions/d1-duration/weak-pair/README.md) separate imposed phase redshift from the test of inertial response. | The curved-walk papers provide constructive prior art for local discretization of prescribed Dirac dynamics. | A continuum limit with controlled errors for interacting composites ([#14](https://github.com/clickbytes/time-matters/issues/14)), and a field law with consistent matter sourcing and energy exchange ([#9](https://github.com/clickbytes/time-matters/issues/9)). |
| Unitary dynamics, a specified interaction and readout, and standard quantum probabilities | The [P02 detector](../../paradoxes/P02/README.md) needs its own coupling. [P03](../../paradoxes/P03/README.md) uses an explicit memory qubit. [ARC-020](../../proofs/ARC-020.md) distinguishes dephasing from entanglement. | The Giacomini et al. pointer example preserves outcome probabilities for the transported procedure. It uses a pointer effect, rather than deriving outcome selection from unitarity. | [#8](https://github.com/clickbytes/time-matters/issues/8) can test persistent shared records, while unique outcome selection remains ARC-042. |

## How to compare the same clock or record

In the canonical product reading, a physical probe clock `k` uses its
single-clock transition `F_k`. In the reading relative to `k`, changing
the new bit `k` while holding the relative bits fixed applies `F_0`,
the simultaneous flip of every original clock. This is a collective
transition in the canonical reading, not the transported probe. If the
relative reading is used as a passive description, the original `F_k`
is represented by a simultaneous flip of the relative bits including bit
`k`. Comparing the two single-bit gaps with index `k` therefore compares
different transitions. Transport the probe observable, source projectors,
calibration and readout with the state. D5-012 need not retain its
energy–energy coefficient form when rewritten for the new coordinate clocks.

For clock agreement, compare joint event and tick probabilities for the
transported instrument. Only compare conditional probabilities where the
conditioning event has support. If physically changing clocks, report
the calibration, error and validity interval independently of the
description-change check. Apply the rate-rank test ARC-058 to the same
identified processes and conditions. A collective transition or a different
local marginal may be a useful control, but does not measure the same probe.

For records, copy a specified readable alternative into separate registers
and test agreement and retention over the stated interval. Under a passive
change of description, transport the copy interaction and the joint record
effects. Counting agreement between untransported labels can change the
event being tested. Correlation and retention can hold in a coherent
superposition of different joint records, so even stable agreement does
not imply that the unitary model selected one outcome.

**Decision.** Use transport of the entire measurement as the positive
description-change control for #17 and #8. Keep the fixed-clock comparison
and the collective-flip comparison separate. Use the curved-walk
constructions as prescribed-background benchmarks, not as evidence for
matter-sourced gravity or a universal quantum clock. None of these source
checks changes the hypothesis.
