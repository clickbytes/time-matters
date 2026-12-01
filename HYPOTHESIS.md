# HRCM — current formulation

**Version:** 0.9.6 · **Date:** 2026-12-01 · **Status:** research programme, not a confirmed theory

This file is the versioned text of the hypothesis. It changes only on `main`,
and every change bumps the version (see [WORKFLOW.md](WORKFLOW.md)). The
history of earlier formulations is in [CHANGELOG.md](CHANGELOG.md), and the
full record of versions 0.1–0.8 is in [docs/HRCM_0_1-0_8_full_record.md](docs/HRCM_0_1-0_8_full_record.md).

## Statement

> There may exist a more fundamental structure, independent of any
> distinguished observer, provisionally called *binding*. We do not prejudge
> its nature, nor do we regard time, space, matter, the wave function, the
> division into systems or even dynamics as fundamental in advance. We
> investigate whether their known properties can be recovered from consistent
> rules of admissible states, processes or histories. The aim is not only to
> reproduce the laws of physics, but also to explain where the possibility of
> physical measurement and of a common description of reality comes from.
> Every concrete realisation must have explicit assumptions, mathematical
> consequences and conditions for rejection.

## Central question

> What structure of reality could exist independently of any observer, and at
> the same time lead to the emergence of observers, their measurements and all
> the laws of physics known to them?

## The founding idea, settled (new in 0.9)

The programme began with the question: is time a property of matter rather
than of spacetime? Within general relativity this now has a precise answer
([D3](directions/d3-time-and-matter/README.md)).

- **What matter can carry: the rate of clocks.** A change of units, the metric
  by Ω² and every mass and clock frequency by 1/Ω, changes no count of clock
  cycles (D3-001). In a static field it can make time run uniformly everywhere;
  the whole gravitational redshift and the fall of a body at rest are then
  carried by a position-dependent scale of matter (D3-002). For a homogeneous
  universe it can remove the expansion altogether and replace it by a growth of
  the scale of matter (D3-006).
- **What matter cannot carry: the shape of the light cones.** The bending of
  light, the Sagnac effect, gravitational waves and all curvature of empty
  space are the same in every such description (D3-003, D3-004, D3-005). The
  claim that all of gravity is a property of matter is refuted.
- **A convention, unless matter has more than one scale.** As long as every
  kind of matter shares one scale, "time dilation belongs to matter" and "time
  dilation belongs to geometry" predict the same observations. The idea becomes
  a physical claim only if different kinds of matter define different scales
  (D3-008). Nothing in the programme distinguishes kinds of matter, so it
  predicts no such difference, and clock comparisons find none to about
  3·10⁻⁷ (D3-009). In its present form the founding idea has no observable
  content of its own.

The founding idea is therefore replaced by this narrower statement:

> The rate of clocks can be assigned to matter. The causal structure cannot.

## Principles

1. **No privileged observer.** A human, a detector and a particle are subject to the same fundamental laws.
2. **No distinguished measurement in the postulates.** Measurement is to be reconstructed as a physical interaction.
3. **No privileged representation.** Coordinates, labels, units and the choice of mathematical language do not by themselves define reality. *New in 0.9:* a quantity that changes under an admissible change of description is not a property of the world; claims about the world are to be stated through what stays the same.
4. **No imposed division.** Matter, objects and subsystems themselves may be emergent.
5. **Reconstruction of knowability.** The theory should explain how a physical part of reality can obtain information about other parts of it.

## Organising principle (new in 0.9)

Each direction studies one kind of change of description and asks what it
leaves unchanged. The results so far:

| Change of description | Direction | Stays the same | Depends on the description |
|---|---|---|---|
| Units: metric by Ω², masses and frequencies by 1/Ω | D3 | counts of clock cycles, light cones, the Weyl tensor, the Sagnac one-form | whether geometry or matter carries time dilation; whether a homogeneous universe expands |
| Reference clock: every clock described relative to one of them | D5 | the energy levels and their probabilities; the return amplitude; the frequencies of each of the n + 1 elementary flips; the form "single-clock plus pairwise terms" | which n flips are called clocks; the gaps and couplings; whether the clocks interact; the contrast of a clock and its entanglement with the others |
| Labelling of time along a history | D1 | the path in configuration space and the duration computed from it | the parameter; the reading of a subsystem clock, which depends on the energy it is credited with |
| Labels of the elements of a structure | D4, parked | not yet studied | not yet studied |

The change of reference clock is a freedom of diagonal dynamics only. If every
clock can change its own level, exactly one of the n + 1 readings keeps the
Hamiltonian a sum of single-clock and pairwise terms (D5-009): the dynamics
then fixes which degrees of freedom are the clocks. Principle 4 is to be read
accordingly: the division into subsystems is not chosen by the describer; it
is fixed by the dynamics, and left open only where the dynamics is degenerate.

## What can be proved

The statement at the top describes a programme. As it stands it cannot be
proved or refuted. What can be decided are precise claims inside concrete
models, and the directions exist to produce them.

Decided so far:

- the weak form of the founding idea is true (D3-002), the strong form is false
  for an isolated mass (D3-003) and true for a homogeneous universe (D3-006);
- what every reading of a clock network agrees on, and that the contrast and
  entanglement of a clock are not among it (D5-007, D5-008);
- that a network of n ≥ 4 clocks has exactly n + 1 readings (D5-004);
- that tunnelling of every clock leaves a single reading (D5-009), and that
  each other reading stays valid for as long as its reference clock does not
  tunnel (D5-010).

- which subsystems are good clocks: read from the length of its path, one whose
  kinetic energy stays away from zero; read by counting periods, one whose
  period is insensitive to its energy (D1-004, D1-005).

- that the founding idea has no observable version of its own: only a
  difference of scale between kinds of matter would be observable, and the
  programme predicts none (D3-008).

The next claims to decide are:

- a prediction not put in by hand (ARC-044), which no result so far supplies.

## Method

- Every assumption can be questioned, including the original hypothesis of material time.
- What was assumed is kept apart from what was derived. The registry of claims records which is which.
- Known laws are reference points and tests, not mandatory postulates.
- No parameter is introduced only to fit an expected result.
- Negative results are kept and count as progress.
- The target is a dimensionless, representation-independent prediction that could refute a concrete realisation.

## State of evidence

The registry in `registry/` lists every claim with its status. A claim verified
by tests is `checked`; it becomes `derived` only when a written proof is in
`proofs/`. To print the registry:

```
uv run python -m hrcm.registry          # summary by direction
uv run python -m hrcm.registry --list   # every claim
```

In short:

- **Proved, with a written proof:**
  - the results on the founding idea listed above (D3-001, D3-002, D3-004 to D3-006);
  - a network of n pairwise-coupled clocks has at least n + 1 equivalent
    readings, obtained by describing every clock relative to one of them
    (D5-001), and exactly n + 1 for n ≥ 4 (D5-004);
  - a reading is a choice of n of the n + 1 elementary flips of the network;
    the contrast and entanglement of a clock depend on that choice, and
    tunnelling of every clock leaves only one choice (D5-007 to D5-009);
  - a subsystem that reads a duration from its own path runs at a rate fixed
    by the energy it exchanges with the rest (D1-001); an oscillator read this
    way loses a fraction of order sqrt(ε) for an energy mismatch ε, a body in
    free motion only ε/2 (D1-002).
- **Checked by tests, within the adopted models:**
  - conditional evolution from a stationary state;
  - duration recovered from a path;
  - a joint dynamics of states and relations;
  - the conditions under which a clock rate becomes sharp;
  - several eliminative results about graphs and lattices.
- **Shown false:**
  - all of gravity as a property of matter, for an isolated mass (D3-003);
  - a variable lapse on flat space as a description of gravity (ARC-011, ARC-012).
- **Withdrawn:** the cubic correction to Schwarzschild (ARC-014).
- **Open:**
  - full GR;
  - the equivalence principle;
  - quantum rules;
  - the arrow of time;
  - the selection of three dimensions;
  - a common limiting speed;
  - subsystems;
  - a prediction not put in by hand.

Most of these results are known physics, and the registry marks them so. No
result so far predicts anything that standard physics does not.

## Directions

| Id | Direction | State | Question |
|---|---|---|---|
| D5 | [Reference clocks and subsystems](directions/d5-subsystems/README.md) | active, main bet | Does the dynamics fix which degrees of freedom are the clocks? |
| D1 | [Duration from change](directions/d1-duration/README.md) | active, secondary | Which subsystems are good clocks? |
| D3 | [What part of time can belong to matter](directions/d3-time-and-matter/README.md) | active, exit criteria met | Is there an observable version of the founding idea? |
| D4 | [When relations look like space](directions/d4-emergent-space/README.md) | parked | When do different probes agree on one geometry? |
| D2 | [Interacting quantum clocks](directions/d2-quantum-clocks/README.md) | closed | Its results are known; continued in D5. |
