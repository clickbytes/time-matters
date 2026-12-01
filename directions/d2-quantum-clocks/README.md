# D2 — Interacting quantum clocks

**Branch:** `d2-quantum-clocks` · **Status:** active · **Registry:** `registry/d2.toml` (ids `D2-nnn`)

## Question

When does a clock that interacts with its surroundings have a sharp,
classical rate? Under what condition is the resulting time dilation the same
for every kind of clock?

## Starting point on main

- ARC-001, ARC-002: quantum formalism and weak-field energy–energy couplings are assumed.
- ARC-016: conditional evolution from a stationary history state.
- ARC-017 to ARC-020: contrast formula, many-source limit, GHZ counterexample,
  dephasing versus entanglement.
- ARC-048 (open): universality of ideal clocks.

## First tasks

1. State and prove: for diagonal couplings the contrast of a clock equals the
   modulus of the characteristic function of its rate distribution.
2. Derive the many-source results as limit theorems: the central-limit regime
   for independent sources, the GHZ regime, and the time scale t ~ sqrt(n) at
   which the limit stops being uniform.
3. Prove or refute: dilation is identical for every clock type if and only if
   the coupling has the energy–energy form.

## Exit criteria

- **Result:** theorems 1–3 with proofs and tests.
- **Refutation of task 3:** a coupling that is not energy–energy but still
  yields universal dilation, or the converse.

## Out of scope

Realistic gravitational magnitudes (ARC-015 shows they are negligible) and
experimental proposals.

## Literature

- E. Castro-Ruiz, F. Giacomini, Č. Brukner, *Entanglement of quantum clocks through gravity*, PNAS (2017).
- A. R. H. Smith, M. Ahmadi, *Quantum clocks observe classical and quantum time dilation*, Nat. Commun. (2020).
- D. N. Page, W. K. Wootters, *Evolution without evolution* (1983).
