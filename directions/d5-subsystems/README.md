# D5 — Reference clocks and subsystems

**Branch:** `d5-subsystems` · **State:** active, main bet · **Registry:** `registry/d5.toml` (ids `D5-nnn`)

Absorbs the closed direction [D2](../d2-quantum-clocks/README.md).

## Question

HRCM 0.8 refuses a privileged division of the world into subsystems. For a
network of clocks, does the dynamics fix which degrees of freedom are "the
clocks"? If several divisions are equally valid, what is the same in all of
them, and what depends on the choice? In particular: are the rate of a clock and
the interaction between two clocks properties of the network, or of the reading?

## Starting point on main

- ARC-001, ARC-002: quantum formalism and weak-field energy–energy couplings are assumed.
- ARC-016 to ARC-020: conditional evolution, contrast formula, many-source limit,
  GHZ counterexample, dephasing versus entanglement. All are `checked`, and all
  are known results of decoherence theory.
- ARC-047 (open): subsystems without a privileged split.
- ARC-048 (open): universality of ideal clocks, answered in the literature.

## Findings of the review session (not yet in the registry)

- **Relative reading.** Relabel the configurations of n two-level clocks by
  n_i → n_i XOR n_k for every i ≠ k: each clock is described as agreeing or
  disagreeing with clock k. This maps every energy with only single-clock and
  pairwise terms to another such energy. Gaps and couplings to clock k trade
  places: free clocks, read relative to one of them, look coupled to it.
- **Count.** Together with permuting clocks and flipping levels, the relative
  readings generate a group of order 2^n (n+1)!. Hence a network has at least
  n + 1 inequivalent readings as n pairwise-coupled clocks.
- **n = 4 is exact:** exactly 5 readings (computer-assisted).
- **n = 3 is exceptional:** 24 readings for generic couplings, 48 for the
  archive chain, because the pairwise condition is a single equation there.

## Tasks

1. Record the findings above as claims with tests and proofs.
2. Decide the conjecture "exactly n + 1 readings for every n ≥ 4". The group is
   the symmetry group of the cut polytope; check whether the published theorem
   covers affine symmetries or only isometries.
3. Work out how rate, contrast and entanglement of a clock change between
   readings. Which statements of ARC-017 to ARC-020 hold in every reading?
4. Add non-commuting terms (for example tunnelling between the two levels) and
   find which ones leave only one reading. Compare with the uniqueness theorem
   of Cotler, Penington and Ranard and with the opposing result of Stoica.
5. Record the two known results inherited from D2 as cited lemmas: the contrast
   as the characteristic function of the rate distribution, and universality of
   dilation as equivalent to energy–energy coupling.

## Exit criteria

- **Result:** a theorem that describes the set of readings of a pairwise-coupled
  network and says what is invariant across them.
- **Refutation:** a natural physical requirement, such as one local
  non-commuting term, that always selects exactly one reading. The 0.8 principle
  "no imposed division" would then apply only to degenerate dynamics.

## Out of scope

Measurement and single outcomes (ARC-042). Realistic gravitational magnitudes
(ARC-015 shows they are negligible).

## Literature

Subsystems from the dynamics:

- J. Cotler, G. Penington, D. Ranard, *Locality from the spectrum*, Commun. Math. Phys. (2019), [arXiv:1702.06142](https://arxiv.org/abs/1702.06142).
- *On the emergence of preferred structures* (2025), [arXiv:2512.07468](https://arxiv.org/abs/2512.07468): review of Cotler et al. versus Stoica.
- S. M. Carroll, A. Singh, *Quantum mereology*, Phys. Rev. A 103, 022213 (2021), [arXiv:2005.12938](https://arxiv.org/abs/2005.12938).

Relative descriptions and their symmetry group:

- A.-C. de la Hamette, T. D. Galley, *Quantum reference frames for general symmetry groups*, Quantum 4, 367 (2020), [arXiv:2004.14292](https://arxiv.org/abs/2004.14292).
- M. Deza, V. Grishukhin, M. Laurent, *The symmetries of the cut polytope and of some relatives* (1991).
- A. Deza, B. Goldengorin, D. Pasechnik, *The isometries of the cut, metric and hypermetric cones*, J. Algebraic Combin. 23 (2006), [arXiv:math/0306049](https://arxiv.org/abs/math/0306049).

Clock networks (inherited from D2):

- E. Castro-Ruiz, F. Giacomini, Č. Brukner, *Entanglement of quantum clocks through gravity*, PNAS (2017).
- M. Zych, Č. Brukner, *Quantum formulation of the Einstein equivalence principle*, Nature Physics (2018), [arXiv:1502.00971](https://arxiv.org/abs/1502.00971).
- F. M. Cucchietti, J. P. Paz, W. H. Zurek, *Decoherence from spin environments*, Phys. Rev. A 72, 052113 (2005), [arXiv:quant-ph/0508184](https://arxiv.org/abs/quant-ph/0508184).
- D. N. Page, W. K. Wootters, *Evolution without evolution* (1983).
