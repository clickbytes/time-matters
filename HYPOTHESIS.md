# HRCM — current formulation

**Version:** 0.8.3 · **Date:** 2026-12-01 · **Status:** research programme, not a confirmed theory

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

## Principles

1. **No privileged observer.** A human, a detector and a particle are subject to the same fundamental laws.
2. **No distinguished measurement in the postulates.** Measurement is to be reconstructed as a physical interaction.
3. **No privileged representation.** Coordinates, labels, units and the choice of mathematical language do not by themselves define reality.
4. **No imposed division.** Matter, objects and subsystems themselves may be emergent.
5. **Reconstruction of knowability.** The theory should explain how a physical part of reality can obtain information about other parts of it.

## What can be proved

The statement above describes a programme. As it stands it cannot be proved or
refuted. What can be decided are precise claims inside concrete models, and the
directions exist to produce them. The first two are the forms of the founding
idea that [D3](directions/d3-time-and-matter/README.md) is to settle:

- **Weak form (to prove):** in a static gravitational field, the whole redshift
  and the free fall of slow bodies can be carried by a position-dependent scale
  of matter.
- **Strong form (to refute):** all of gravity can be carried by the scale of matter.

Each direction asks the same question for one kind of change of description:
what stays the same when the scale changes (D3), when the labelling of time
changes (D1), when the reference clock changes (D5), and when the labels of the
elements change (D4).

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
  - a network of n pairwise-coupled clocks has at least n + 1 equivalent
    readings, obtained by describing every clock relative to one of them
    (D5-001), and exactly five for four clocks (D5-002);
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
- **Shown false:** a variable lapse on flat space as a description of gravity (ARC-011, ARC-012).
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

Most of the checked results are known physics, and the registry marks them so.

## Directions

| Id | Direction | State | Question |
|---|---|---|---|
| D3 | [What part of time can belong to matter](directions/d3-time-and-matter/README.md) | active, first | Which part of dilation can be moved into matter? |
| D5 | [Reference clocks and subsystems](directions/d5-subsystems/README.md) | active, main bet | Does the dynamics fix which degrees of freedom are the clocks? |
| D1 | [Duration from change](directions/d1-duration/README.md) | active, secondary | Which subsystems are good clocks? |
| D4 | [When relations look like space](directions/d4-emergent-space/README.md) | parked | When do different probes agree on one geometry? |
| D2 | [Interacting quantum clocks](directions/d2-quantum-clocks/README.md) | closed | Its results are known; continued in D5. |
