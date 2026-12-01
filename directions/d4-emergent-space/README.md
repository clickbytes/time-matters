# D4 — When relations look like space

**Branch:** `d4-emergent-space` · **State:** parked · **Registry:** `registry/d4.toml` (ids `D4-nnn`)

## Why it is parked

A second review found that everything that can be proved here in the short
term is a known theorem, and that this direction needs the most literature of
all. It stays in the programme because it carries the question of how binding
becomes space, but no work is planned until D3, D5 and D1 have produced results.

## Question

Which properties of a structure of relations make different probes (signal
propagation, diffusion, static response) agree on one geometry? Which of them
force dimension three and isotropy?

## Starting point on main

- ARC-004, ARC-005: imposed lattice geometry; graphs as one realisation of binding.
- ARC-021, ARC-025, ARC-027 to ARC-031: zero mode, flux law, degree versus
  dimension, short-loop bounds, shortest path versus response, common speed,
  attraction.
- ARC-033 (reported) and ARC-045 (open).

## The one task kept for now

Write the list of known theorems that limit graph realisations of binding, each
with its hypotheses checked against the models of 0.7:

- graphs of polynomial growth have an integer growth dimension, and their
  scaling limits are tori with Finsler metrics (Gromov; Breuillard–Green–Tao;
  Benjamini–Finucane–Tessera);
- the hop distance of a periodic lattice has a polyhedral unit ball, so it is
  never isotropic;
- no finite-valency graph is compatible with Lorentz invariance
  (Bombelli–Henson–Sorkin).

## Tasks for when the direction is reopened

1. Make ARC-033 precise: give conditions under which the volume and walk
   dimensions determine the force law.
2. Define probe consistency (graph distance, resistance distance, diffusion,
   spectral dimension) and measure it on the families of ARC-027.

## Exit criteria

- **Result:** a theorem or a sharp numerical criterion for when probes agree.
- **Refutation:** a proof that graph realisations with finite valency cannot
  give isotropic, Lorentz-compatible geometry. This would close the graph branch
  of binding, not binding itself.

## Literature

- I. Benjamini, H. Finucane, R. Tessera, *On the scaling limit of finite vertex transitive graphs with large diameter*, Combinatorica (2017), [arXiv:1203.5624](https://arxiv.org/abs/1203.5624).
- L. Bombelli, J. Henson, R. D. Sorkin, *Discreteness without symmetry breaking: a theorem* (2009), [arXiv:gr-qc/0605006](https://arxiv.org/abs/gr-qc/0605006).
- T. Konopka, F. Markopoulou, S. Severini, *Quantum graphity* (2008); S. A. Wilkinson, A. D. Greentree on its clustering.
