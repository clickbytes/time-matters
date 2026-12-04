# D5 — Reference clocks and subsystems

**Branch:** `d5-subsystems` · **State:** active · **Registry:** `registry/d5.toml` (ids `D5-nnn`)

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
  GHZ counterexample, dephasing versus entanglement. ARC-016 is reproduced;
  ARC-017 through ARC-020 have written proofs.
- ARC-047 (open): subsystems without a privileged split.
- D1-086 applies the matched ARC-016 reference to two probes and tests
  transfer at detuning. [Fixed phase clock](../d1-duration/fixed-clock/README.md).
- ARC-048 (answered by D5-012): the coupling condition for universal dilation.

## Results so far

- **D5-014 (computed, [study](records/README.md)).** Copied basis-symbol
  records remain readable under diagonal storage and obey the stated
  leakage bound under weak transitions. Physical-observable transport
  preserves every prediction. Agreeing coordinate bits can carry no original
  information; global coherence survives and no unique outcome is selected.

- **D5-013 (computed, [study](clock-agreement/README.md)).** The frozen rotor
  bounds pass even when calibrated rates are not rank one. In the four-qubit
  network, physical-observable transport preserves all predictions; a
  one-probe coupling defect breaks a common factor, and a collective
  coordinate transition is a different clock. The next study tests records
  using these same physical-observable conventions.

Code: `hrcm.readings`. Tests: `tests/test_readings.py`.

- **D5-001 (derived, [proof](../../proofs/D5-001.md)) — relative reading.**
  Relabel the configurations of n two-level clocks by n_i → n_i XOR n_k for
  every i ≠ k: each clock is described as agreeing or disagreeing with clock k.
  This maps every energy with only single-clock and pairwise terms to another
  such energy, with gaps and couplings in closed form. Free clocks, read
  relative to one of them, look coupled to it. With the cube symmetries these
  maps generate a group of order 2^n (n+1)!, so a network has at least n + 1
  inequivalent readings as n pairwise-coupled clocks.
- **D5-002 (derived, computer-assisted, [proof](../../proofs/D5-002.md)).** For
  n = 4 there are exactly five readings.
- **D5-003 (computed).** n = 3 is exceptional: 24 readings for generic
  couplings, 48 for the archive chain, because the pairwise condition is a
  single equation there.
- **D5-004 (derived, [proof](../../proofs/D5-004.md)) — exactly n + 1 readings
  for every n ≥ 4.** The relabellings that keep the pairwise form are the
  automorphisms of the *folded cube*, the graph that joins configurations
  related by an elementary flip. Its automorphism group is known and has order
  2^n (n+1)!. For three clocks the graph is K_{4,4}, which explains D5-003.
- **D5-010 (derived, [proof](../../proofs/D5-010.md)) — weak tunnelling.** The
  reading relative to clock k stays a valid local description up to an error of
  at most g_k·t: for as long as clock k does not change its own level.
- **D5-011 (computed).** Off resonance the error stays near 2g/ω for times up
  to about ω/g², much longer.
- **D5-007 (derived, [proof](../../proofs/D5-007.md)) — n + 1 candidate
  clocks.** A network has n + 1 elementary flips: one per clock, and the flip of
  all clocks at once. A reading uses n of them as its clocks and is fixed by the
  one it leaves out. The frequencies of each flip are the same in every reading.
- **D5-008 (derived, [proof](../../proofs/D5-008.md)) — contrast and
  entanglement depend on the reading.** Free clocks that never entangle in the
  original reading are periodically maximally entangled in a relative one. For
  the network of archive 0.3, clock 0 has contrast 0.995 in the original reading
  and 0.07 relative to clock 2 at the same moment. All readings agree on the
  energy levels, their probabilities and the return amplitude.
- **D5-009 (derived, [proof](../../proofs/D5-009.md)) — tunnelling selects the
  reading.** If each clock can change its own level, only one of the n + 1
  readings keeps the Hamiltonian a sum of single-clock and pairwise terms.
- **D5-005, D5-006 (answered)** by the three results above.

### Where the direction stands

D5-009 meets the refutation criterion below, within the n + 1 readings
compared: the freedom to divide a network into clocks in several ways exists
only when the Hamiltonian is diagonal. With tunnelling the dynamics fixes the
division. The principle "no imposed division" survives in this form: the
division is not chosen by the describer; it is either fixed by the dynamics or,
for degenerate dynamics, genuinely open.

### Literature check of 2026-12-01

- *Quantum reference frames.* De la Hamette and Galley treat the group Z2 in
  their Example 2. On basis states their change of frame adds the label of the
  new reference to the labels of all other systems. This is the relative
  reading, with the auxiliary variable of the proof of D5-001 as the old
  reference. Read from the ar5iv version; the operator form (their eq. 25) was
  not compared term by term.
- *Cut polytope.* Deza, Goldengorin and Pasechnik prove that the isometry group
  of the cut cone on m nodes is Sym(m) for m > 4 and Sym(3) × Sym(4) for m = 4.
  Both agree with the group orders found here (m = n + 1). The earlier paper of
  Laurent, Deza and Grishukhin on the cut polytope itself could not be
  retrieved, so it is still unknown whether a published theorem covers all
  affine symmetries. D5-004 stays open until that is settled.

## Tasks

1. ~~Record the findings above as claims with tests and proofs.~~ Done in 0.8.2.
2. ~~Decide the conjecture D5-004.~~ Proved directly in 0.9.2, through the
   folded cube.
3. ~~Work out how rate, contrast and entanglement of a clock change between
   readings.~~ Done in 0.9.1 (D5-007, D5-008).
4. ~~Add non-commuting terms and find which ones leave only one reading.~~ Done
   in 0.9.1 for the n + 1 readings (D5-009). Still open: the comparison over all
   divisions into subsystems, where the theorem of Cotler, Penington and Ranard
   and the result of Stoica disagree.
5. ~~Record the two known results inherited from D2 as cited lemmas.~~ Done:
   the contrast as the characteristic function of the rate distribution
   (ARC-017, ARC-020), and universality of dilation as equivalent to
   energy–energy coupling (D5-012, 0.9.7).
6. ~~Weak tunnelling: quantify how well a "wrong" reading describes the
   network, and for how long.~~ Done in 0.9.2 (D5-010, D5-011). Still open: a
   proved bound for the off-resonant case.
7. Readings outside the n + 1: a chain with a transverse field has a second
   local description by the Kramers–Wannier duality, which is not a relabelling
   of configurations. Say how such dualities relate to the readings studied here.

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
- O. C. Stoica, *3D-space and the preferred basis cannot uniquely emerge from the quantum structure*, [arXiv:2102.08620](https://arxiv.org/abs/2102.08620).
- A. Soulas, G. Franzmann, A. Di Biagio, *On the emergence of preferred structures* (2025), [arXiv:2512.07468](https://arxiv.org/abs/2512.07468): argues that the disagreement between Cotler et al. and Stoica dissolves once absolute and relational uniqueness are distinguished.
- S. M. Carroll, A. Singh, *Quantum mereology*, Phys. Rev. A 103, 022213 (2021), [arXiv:2005.12938](https://arxiv.org/abs/2005.12938).

Relative descriptions and their symmetry group:

- A.-C. de la Hamette, T. D. Galley, *Quantum reference frames for general symmetry groups*, Quantum 4, 367 (2020), [arXiv:2004.14292](https://arxiv.org/abs/2004.14292).
- M. Laurent, M. Deza, V. Grishukhin, *The symmetries of the cut polytope and of some relatives*, in *Applied Geometry and Discrete Mathematics: The Victor Klee Festschrift*, DIMACS Series 4, AMS (1991), pp. 205–220.
- A. Deza, B. Goldengorin, D. Pasechnik, *The isometries of the cut, metric and hypermetric cones*, J. Algebraic Combin. 23 (2006), [arXiv:math/0306049](https://arxiv.org/abs/math/0306049).
- S. M. Mirafzal, *Some other algebraic properties of folded hypercubes*, Ars Combinatoria 124 (2016), [arXiv:1103.4351](https://arxiv.org/abs/1103.4351).

Clock networks (inherited from D2):

- E. Castro-Ruiz, F. Giacomini, Č. Brukner, *Entanglement of quantum clocks through gravity*, PNAS (2017).
- M. Zych, Č. Brukner, *Quantum formulation of the Einstein equivalence principle*, Nature Physics (2018), [arXiv:1502.00971](https://arxiv.org/abs/1502.00971).
- F. M. Cucchietti, J. P. Paz, W. H. Zurek, *Decoherence from spin environments*, Phys. Rev. A 72, 052113 (2005), [arXiv:quant-ph/0508184](https://arxiv.org/abs/quant-ph/0508184).
- D. N. Page, W. K. Wootters, *Evolution without evolution* (1983).
