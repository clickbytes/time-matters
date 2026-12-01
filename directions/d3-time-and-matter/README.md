# D3 — What part of time can belong to matter

**Branch:** `d3-time-and-matter` · **Status:** active · **Registry:** `registry/d3.toml` (ids `D3-nnn`)

## Question

The programme started from "time is a property of matter". Which part of
gravitational time dilation can be moved into matter by a change of units,
and which part cannot be moved under any reinterpretation?

## Starting point on main

- ARC-006: static metric with zero shift is assumed.
- ARC-011, ARC-012: a lapse on flat space gives half the light deflection and
  is not a vacuum solution.
- ARC-013: the conformal frame moves dilation into clock frequencies (numbers only).

## First tasks

1. Prove: rescaling the metric by Ω² together with masses and frequencies by
   1/Ω leaves every cycle count and every dimensionless observable unchanged
   (Dicke's transformation of units).
2. Show what cannot be moved: the Weyl tensor is conformally invariant, so in
   vacuum the whole curvature, and with it light bending and gravitational
   waves, stays in the geometry.
3. Compute the PPN parameter γ of a "time in matter" description and compare
   with the Cassini bound.
4. Treat the Sagnac effect: show why a scalar rate field cannot carry it.

## Exit criteria

- **Result:** a theorem that delimits the hypothesis precisely: what part of
  dilation can be assigned to matter and what part cannot.
- **Refutation:** the strong version (all of time in matter) fails if task 2
  holds. Recording that failure is itself the result.

## Out of scope

New field equations. D3 classifies reinterpretations of known physics; it does
not propose new dynamics.

## Literature

- R. H. Dicke, *Mach's principle and invariance under transformation of units*, Phys. Rev. 125, 2163 (1962).
- V. Faraoni, E. Gunzig, P. Nardone, *Conformal transformations in classical gravitational theories and in cosmology* (1999).
- B. Bertotti, L. Iess, P. Tortora, Cassini test of GR, Nature (2003).
