# D3 — What part of time can belong to matter

**Follow-up ARC-105.** ARC-105 answers ARC-059 within the two-parameter passive model and explicit composition envelope. Complete sample assays were not available. [Study and reproduction](../../directions/d3-time-and-matter/fall-composition.md).

**Branch:** `d3-time-and-matter` · **State:** completed in 0.9.6 (exit criteria met in 0.9.0, last question answered in 0.9.6) · **Registry:** `registry/d3.toml` (ids `D3-nnn`)

## Question

The programme started from "time is a property of matter". Which part of
gravitational time dilation can be moved into matter by a change of units, and
which part cannot be moved under any reinterpretation?

D3 turned the founding idea into two statements that can be decided:

- **Weak form.** In a static gravitational field there is an equivalent
  description in which coordinate time runs uniformly everywhere, and the whole
  gravitational redshift and the free fall of bodies at rest are carried by a
  position-dependent scale of matter (masses and clock frequencies).
- **Strong form.** All of gravity can be carried by the scale of matter, so
  that nothing is left in the geometry.

## Results

Code: `hrcm.conformal`. Tests: `tests/test_conformal.py`.

| Claim | Status | Content |
|---|---|---|
| D3-001 | derived, [proof](../../proofs/D3-001.md) | A change of units (metric by Ω², masses and frequencies by 1/Ω) changes no cycle count, no light cone and no free-fall worldline. |
| D3-002 | derived, [proof](../../proofs/D3-002.md) | **The weak form is true.** With Ω = 1/N time is uniform, the redshift is in matter, a body at rest falls along the gradient of its mass, and the geometry that remains is the optical metric of space. |
| D3-003 | refuted, [proof](../../proofs/D3-003.md) | **The strong form is false** for an isolated mass. A flat geometry bends no light, and the Weyl tensor of the field of a mass cannot be rescaled away. |
| D3-004 | derived, [proof](../../proofs/D3-004.md) | Light deflection is (1 + γ)·2GM/(c²b). Lapse only: γ = 0, half. Matter scale only: γ = −1, none. Both are excluded by measurement. |
| D3-005 | derived, [proof](../../proofs/D3-005.md) | The Sagnac effect comes from a one-form that no rescaling changes. |
| D3-006 | derived, [proof](../../proofs/D3-006.md) | **For homogeneous, isotropic, spatially flat FLRW cosmology:** a universal change of units replaces expansion by growth of matter scales on a non-expanding flat background. |
| D3-007 | answered | Is there any observable version of the founding idea? No. |
| D3-008 | derived, [proof](../../proofs/D3-008.md) | Only a *difference* of scale between kinds of matter is observable. A scale common to all matter is a convention, or a different law of redshift. |
| D3-009 | reported | Clock comparisons find no such difference, to about 3·10⁻⁷ for hydrogen against caesium. |

Also proved here: the archive claim ARC-012 ([proof](../../proofs/ARC-012.md)).

### What this means for the founding idea

- What can be assigned to matter is one function, the *scale*: enough for the
  redshift, for the fall of bodies at rest, and for the whole expansion of a
  homogeneous, isotropic, spatially flat FLRW universe.
- What cannot be assigned to matter is the *shape of the light cones*: light
  bending, signal delay, the Sagnac effect, gravitational waves, and all vacuum
  curvature.
- As long as all matter shares one scale, the assignment is a convention. The
  two descriptions predict the same counts of clock cycles. All of these results
  are known physics; their value here is that they delimit the hypothesis.

### The answer to D3-007

The programme predicts no difference of scale between kinds of matter, because
nothing in it distinguishes kinds of matter. That is the prediction of general
relativity and it agrees with the measurements. In the form the programme has
given it, the founding idea therefore has no observable content of its own.
It would acquire some only through a mechanism that ties the scale to the
composition of matter, and no such mechanism is proposed.

## Open tasks

1. ~~D3-007.~~ Answered in 0.9.6.
2. Fields that are not static: say which part of the rescaling freedom remains
   meaningful when no static frame exists (rotating masses, gravitational
   waves).
3. Write the field equations in the uniform-time description for the static
   case, as equations for the scale of matter and the optical metric.

## Exit criteria

- **Result (met in 0.9.0):** the weak form proved and the strong form refuted,
  with tests; `HYPOTHESIS.md` narrowed accordingly.
- **Refutation of the weak form (did not occur):** a static field in which no
  rescaling makes the time coefficient constant, or in which the rescaled
  description changes a dimensionless observable.

## Out of scope

New field equations with new physics. D3 classifies reinterpretations of known
physics; it does not propose new dynamics.

## Literature

- R. H. Dicke, *Mach's principle and invariance under transformation of units*, Phys. Rev. 125, 2163 (1962).
- R. M. Wald, *General Relativity* (1984), Appendix D (conformal transformations).
- V. Faraoni, E. Gunzig, P. Nardone, *Conformal transformations in classical gravitational theories and in cosmology* (1999).
- B. Bertotti, L. Iess, P. Tortora, Cassini test of GR, Nature (2003).
- C. Wetterich, *A Universe without expansion*, [arXiv:1303.6878](https://arxiv.org/abs/1303.6878) (2013).

[D3-010 — Two calibrated marker populations identify active duration](../../directions/d3-time-and-matter/trace-clocks/README.md). Two persistent records resolve order in 399,506 of 400,000 histories. Their hazards identify duration across switches between the two calibrated activities. A silent interval has unbounded length.

[D3-012 — A third activity shifts the two-bank duration reading from 32 to 36](../../directions/d3-time-and-matter/third-activity/README.md). At activity 1.5 the mean reading is 36.045 for 32 elapsed units. The precommitted interval excludes 32 and includes 36. Both calibrated controls include 32.

[D3-015 — For one quantum particle the change of units is exact when its wave equation is conformally covariant](../../directions/d3-time-and-matter/quantum-units/README.md). The Hamiltonian of a particle with internal energy is the same function in both descriptions, the conformally coupled scalar and the two-dimensional Dirac equation transform into themselves, and a clock on two paths has the same visibility (first zero at 10.68 s for strontium and one metre). For quantum fields the question stays open; the literature is recorded.

[D3-013 — Marker banks needed to identify a duration, and the error with too few](../../directions/d3-time-and-matter/marker-identifiability/README.md). A duration is identifiable exactly when a combination of the marker responses is constant on the admissible activities: for power-law banks, as many banks as levels. On a range of activities the smallest worst-case error is 1/T_J(κ). A silent interval needs a process that runs without activity.
