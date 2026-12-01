# HRCM — current formulation

**Version:** 0.8.0 · **Date:** 2026-12-01 · **Status:** research programme, not a confirmed theory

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

## Method

- Every assumption can be questioned, including the original hypothesis of material time.
- What was assumed is kept apart from what was derived. The registry of claims records which is which.
- Known laws are reference points and tests, not mandatory postulates.
- No parameter is introduced only to fit an expected result.
- Negative results are kept and count as progress.
- The target is a dimensionless, representation-independent prediction that could refute a concrete realisation.

## State of evidence

The registry in `registry/` lists every claim with its status: assumed,
derived, reproduced, computed, reported, open, refuted or withdrawn. To print it:

```
uv run python -m hrcm.registry          # summary by direction
uv run python -m hrcm.registry --list   # every claim
```

In short, at version 0.8.0:

- **Shown, within the adopted models:**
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

## Directions under way

| Id | Direction | Question |
|---|---|---|
| D1 | [Duration from change](directions/d1-duration/README.md) | Why do clocks defined by different subsystems agree? |
| D2 | [Interacting quantum clocks](directions/d2-quantum-clocks/README.md) | When is a clock rate sharp, and when is dilation universal? |
| D3 | [What part of time can belong to matter](directions/d3-time-and-matter/README.md) | Which part of dilation can be moved into matter? |
| D4 | [When relations look like space](directions/d4-emergent-space/README.md) | When do different probes agree on one geometry? |
| D5 | [Subsystems without a privileged split](directions/d5-subsystems/README.md) | Does the dynamics fix the division into subsystems? |
