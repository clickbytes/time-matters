# D5 — Subsystems without a privileged split

**Branch:** `d5-subsystems` · **Status:** active · **Registry:** `registry/d5.toml` (ids `D5-nnn`)

## Question

HRCM 0.8 refuses a privileged division of the world into subsystems. Does the
dynamics itself (the spectrum, the Hamiltonian) fix the division, or is the
division a choice of description?

## Starting point on main

- ARC-047 (open): subsystems without a privileged split.
- ARC-001 assumes a tensor-product split; D5 questions exactly this assumption.

## First tasks

1. Commit the computation from the setup session as D5-001: the eight energy
   levels of the 0.3 network admit 48 inequivalent readings as three two-level
   clocks with only pairwise couplings (counted modulo permuting clocks and
   flipping levels). This is the commuting case, which is non-generic.
2. Extend the count to four clocks without brute force over all 16! labellings.
3. Move to non-commuting Hamiltonians and compare with the uniqueness theorem
   of Cotler, Penington and Ranard and with the opposing result of Stoica.
4. Relate to Carroll and Singh's selection of quasi-classical factorisations.

## Exit criteria

- **Result:** a characterisation of when the spectrum fixes the split, in a
  class of models wide enough to include the clock networks of D2.
- **Refutation:** a proof that the split is fixed generically. The 0.8
  principle "no imposed division" would then hold trivially for generic dynamics.

## Out of scope

Measurement and single outcomes (ARC-042).

## Literature

- J. Cotler, G. Penington, D. Ranard, *Locality from the spectrum*, Commun. Math. Phys. (2019), [arXiv:1702.06142](https://arxiv.org/abs/1702.06142).
- *On the emergence of preferred structures* (2025), [arXiv:2512.07468](https://arxiv.org/abs/2512.07468): review of Cotler et al. versus Stoica.
- S. M. Carroll, A. Singh, *Quantum mereology*, Phys. Rev. A 103, 022213 (2021), [arXiv:2005.12938](https://arxiv.org/abs/2005.12938).
