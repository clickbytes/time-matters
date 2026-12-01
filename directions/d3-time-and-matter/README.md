# D3 — What part of time can belong to matter

**Branch:** `d3-time-and-matter` · **State:** active, first in order · **Registry:** `registry/d3.toml` (ids `D3-nnn`)

## Question

The programme started from "time is a property of matter". Which part of
gravitational time dilation can be moved into matter by a change of units, and
which part cannot be moved under any reinterpretation?

D3 turns the founding idea into two statements that can be decided:

- **Weak form (to prove).** In a static gravitational field there is an
  equivalent description in which coordinate time runs uniformly everywhere, and
  the whole gravitational redshift and the free fall of slow bodies are carried
  by a position-dependent scale of matter (masses and clock frequencies).
- **Strong form (to refute).** All of gravity can be carried by the scale of
  matter, so that nothing is left in the geometry.

## Starting point on main

- ARC-006: static metric with zero shift is assumed.
- ARC-011, ARC-012: a lapse on flat space gives half the light deflection and
  is not a vacuum solution.
- ARC-013: the conformal frame moves dilation into clock frequencies (numbers only).

## Tasks

1. Prove: rescaling the metric by Ω² together with masses and frequencies by
   1/Ω leaves every cycle count and every dimensionless observable unchanged
   (Dicke's transformation of units).
2. Prove the weak form: choose Ω so that the time coefficient of a static metric
   is constant; show that free fall becomes motion in the gradient of the mass
   scale, and that what remains in the geometry is the spatial optical metric.
3. Refute the strong form: the Weyl tensor is conformally invariant, so in
   vacuum the whole curvature stays in the geometry under any rescaling. A
   description with a conformally flat geometry bends no light.
4. Classify the descriptions with a single scalar field by their PPN parameter:
   variable lapse on flat space gives γ = 0 (half the deflection), a conformally
   flat geometry gives γ = −1 (no deflection), general relativity gives γ = 1.
   Compare with the Cassini bound.
5. Treat the Sagnac effect: the one-form g_0i/g_00 that produces it is
   conformally invariant, so a scalar rate field cannot carry it.

## Exit criteria

- **Result:** the weak form proved and the strong form refuted, with tests. The
  formulation in `HYPOTHESIS.md` is then narrowed accordingly (version 0.9.0).
- **Refutation of the weak form:** a static field in which no rescaling makes
  the time coefficient constant, or in which the rescaled description changes a
  dimensionless observable.

## Out of scope

New field equations. D3 classifies reinterpretations of known physics; it does
not propose new dynamics.

## Literature

- R. H. Dicke, *Mach's principle and invariance under transformation of units*, Phys. Rev. 125, 2163 (1962).
- V. Faraoni, E. Gunzig, P. Nardone, *Conformal transformations in classical gravitational theories and in cosmology* (1999).
- B. Bertotti, L. Iess, P. Tortora, Cassini test of GR, Nature (2003).
