# D4 — When relations look like space

**Branch:** `d4-emergent-space` · **Status:** active · **Registry:** `registry/d4.toml` (ids `D4-nnn`)

## Question

Which properties of a structure of relations make different probes (signal
propagation, diffusion, static response) agree on one geometry? Which of
them force dimension three and isotropy?

## Starting point on main

- ARC-004, ARC-005: imposed lattice geometry; graphs as one realisation of binding.
- ARC-021, ARC-025, ARC-027 to ARC-031: zero mode, flux law, degree versus
  dimension, short-loop bounds, shortest path versus response, common speed,
  attraction.
- ARC-033 (reported) and ARC-045 (open).

## First tasks

1. Collect the theorems on graphs of polynomial growth: integer growth
   dimension (Gromov; Breuillard–Green–Tao) and scaling limits that are tori with
   Finsler metrics (Benjamini–Finucane–Tessera). Check their hypotheses
   against the models of 0.7.
2. State the consequence of Bombelli–Henson–Sorkin: no finite-valency graph is
   compatible with Lorentz invariance. Decide what this rules out for graph
   realisations of binding.
3. Make ARC-033 precise: give conditions under which the volume and walk
   dimensions determine the force law, and test them on candidate families.
4. Define probe consistency (graph distance, resistance distance, diffusion,
   spectral dimension) and measure it on the families of ARC-027.

## Exit criteria

- **Result:** a theorem or a sharp numerical criterion for when probes agree.
- **Refutation:** a proof that graph realisations with finite valency cannot
  give isotropic, Lorentz-compatible geometry. This would close the graph branch
  of binding, not binding itself.

## Out of scope

Dynamics of the graph (rewiring rules) until a static criterion exists.

## Literature

- I. Benjamini, H. Finucane, R. Tessera, *On the scaling limit of finite vertex transitive graphs with large diameter*, Combinatorica (2017), [arXiv:1203.5624](https://arxiv.org/abs/1203.5624).
- L. Bombelli, J. Henson, R. D. Sorkin, *Discreteness without symmetry breaking: a theorem* (2009), [arXiv:gr-qc/0605006](https://arxiv.org/abs/gr-qc/0605006).
- T. Konopka, F. Markopoulou, S. Severini, *Quantum graphity* (2008); S. A. Wilkinson, A. D. Greentree on its clustering.
