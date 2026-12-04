# P15: the grandfather paradox and the record rule: literature note

Citations `[key]` refer to `references.bib` (prefix `P15:`). Checked on 2026-12-04. Every record (authors, title, journal, volume, pages, year, DOI) was compared with Crossref or the arXiv API. What was read of each work is stated per entry, one of: **full text** (the open arXiv PDF was read in the part named), **abstract** (read on the publisher's page, on arXiv or in OpenAlex), **record only** (bibliographic data verified, content not read). A statement without the mark "(from memory)" or "(inference)" comes from what was read.

## 1. Self-consistency and what a closed loop must satisfy

- [friedman1990] (Friedman, Morris, Novikov, Echeverria, Klinkhammer, Thorne, Yurtsever, Phys. Rev. D 42, 1915; abstract). If closed timelike curves are permitted, the semiclassical laws should be augmented by a principle of self-consistency: a local solution can occur in the real Universe only if it can be extended to a global solution. The consequences are explored for a classical massless scalar field in model spacetimes with such curves; in general self-consistency constrains the initial data. The abstract does not use the word "Novikov principle"; its use for this idea is that of [lloyd2011prl] (full text, below).

## 2. Two quantum rules for the loop

- [deutsch1991] (Deutsch, Phys. Rev. D 44, 3197; abstract). Quantum computation methods are used to analyse closed timelike lines. In classical physics such lines impose "paradoxical" constraints on matter in their past; in quantum mechanics this does not occur. Effects named in the abstract include violations of the correspondence principle and of unitarity, and the possibility to clone quantum systems. The consistency condition itself is not in the abstract; it is taken from [lloyd2011prl] (below).
- [lloyd2011prl] (Lloyd et al., Phys. Rev. Lett. 106, 040403, arXiv 1005.2219; **full text**, pages 1 to 3). Read in full text:
  - Deutsch's condition is `rho = Tr_A[ U (rho x rho_A) U^dagger ]` (their Eq. 1): the state `rho` of the loop system equals at input and output; a state satisfying it always exists because the map is completely positive and has at least one fixed point; the induced map on the chronology-respecting system is nonlinear.
  - The alternative, P-CTC, is post-selected teleportation: two systems are prepared in a maximally entangled state and, at the end, projected onto the same state. If the amplitude of that projection is non-zero it is renormalised to one; if it is zero, the event cannot happen, which they present as embodying the Novikov principle that only logically self-consistent sequences of events occur.
  - The grandfather circuit: a qubit in `|1>` ("time traveller exists") passes a NOT (`sigma_x`); two CNOT gates onto ancillas, before and after the NOT, record its value. Opposite values mean she has killed her grandfather. Under Deutsch's condition the state is `(|0><0| + |1><1|)/2`, "the only fixed point of the corresponding map", and "she always succeeds". Under P-CTC "the probability amplitude of the projection ... is always null" and "she always fails". With an imperfect NOT, `exp(-i theta sigma_x)`, the post-selection keeps only histories in which she fails.
  - A photonic experiment with a single-photon source realises the circuit (polarisation and path as the two qubits).
- [lloyd2011prd] (Lloyd et al., Phys. Rev. D 84, 025007, arXiv 1007.2615; abstract). The theory of P-CTCs is physically inequivalent to Deutsch's, and consistent with path-integral approaches. The map used in the protocol, `A = Tr_B(U) / dim B` acting on the other system, is **not read in this paper**; it is derived in `protocol.md` from the construction of [lloyd2011prl] (the projection of the pair onto the maximally entangled state), and the derivation is part of the check of the protocol.
- [ringbauer2014] (Ringbauer, Broome, Myers, White, Ralph, Nat. Commun. 5, 4145, arXiv 1501.05014; abstract). An experimental simulation of the non-linear behaviour of a qubit interacting unitarily with an older version of itself, with effects including perfect discrimination of non-orthogonal states and the dependence on the initial state, the form of the unitary and decoherence. The abstract does not name the rule simulated; both rules are non-linear in the state (full text of [lloyd2011prl]: Deutsch's condition induces a nonlinear transformation of the chronology-respecting system; the P-CTC amplitude is renormalised after projection, which they call a nonlinear process), so the abstract does not say which one is simulated. The earlier remark that the experiment simulates both rules was wrong and is withdrawn: the experiment with the grandfather circuit under P-CTC is that of [lloyd2011prl].

## 3. Going back in time as an antiparticle

- [stueckelberg1941pairs], [stueckelberg1941mechanics] (abstracts of the 2009 reprints). The first says the mechanics of relativity can be put in a form that lets one understand the creation of pairs of particles of opposite electric charge without the quantum theory; the second says a slight modification of Einstein's mechanics (extremum of `(1/2) integral of dq.dq dlambda` in place of `integral of m ds`) gives a new relativistic mechanics whose results do not differ for gravitational and electromagnetic fields, and in which new fields would cause the creation of particles. Neither abstract speaks of motion backwards in time. The original pages of the 1941 papers in Helvetica Physica Acta were not seen (the reprint pages are given in the bibliography).
- [feynman1949] (Feynman, Phys. Rev. 76, 749; abstract). The theory of holes is replaced by a reinterpretation of the solutions of the Dirac equation. The "negative energy states" appear as waves travelling away from the external potential backwards in time, "as by Stueckelberg". Experimentally such a wave corresponds to a positron approaching the potential and annihilating the electron. This is the source for reading a reversed sign of the rest phase as an antiparticle that moves forward.

## 4. Records and collapse

- [zurek2003] (Zurek, Rev. Mod. Phys. 75, 715, arXiv quant-ph/0105127; abstract). The environment monitors certain observables of the system and destroys interference between the pointer states; in measurements, einselection replaces the quantum entanglement between apparatus and system with a classical correlation. Hence a record is a correlation with many environment degrees of freedom; the abstract does not say when a correlation is "a fact".
- [diosi1989] (Diosi, Phys. Rev. A 40, 1165; abstract). Gravitational measures are used to reduce macroscopic quantum fluctuations of the mass density; for massive objects, unwanted macroscopic superpositions are destroyed in very short times.
- [diosi1987] (Diosi, Phys. Lett. A 120, 377) and [penrose1996] (Penrose, Gen. Relativ. Gravit. 28, 581): **record only**. Not read. What is stated about them in the protocol comes from [donadi2021].
- [donadi2021] (Donadi et al., Nat. Phys. 17, 74, arXiv 2111.13490; abstract). Penrose proposed that a spatial superposition collapses as a back-reaction from spacetime; he provided a heuristic formula for the decay time, similar to one suggested earlier by Diosi, hence the Diosi-Penrose model. A dedicated underground experiment sets a lower bound on the effective size of the mass density of nuclei about three orders of magnitude larger than previous bounds, which rules out the natural parameter-free version of the model. (The arXiv identifier given from memory in the discussion of 2026-12-04, 2004.14181, was wrong; the right one is 2111.13490.)

## 5. In this repository

- P01 (tunnelling time): Q1 and Q2 of its protocol are the non-negative carried time and its bound by coordinate time (`paradoxes/P01/protocol.md`).
- D1-105 (P02): a unit absorber at one site reflects a plane wave of group velocity `v` with probability `(1 - v)/(1 + v)`.
- Issue #8: when does a reading become a fact; issue #3: what links the unsolved paradoxes.

## Not read in the original (attempted on 2026-12-04)

- [penrose1996] and [diosi1987]: the publishers' pages are closed, Semantic Scholar and OpenAlex return no abstract and no open copy. Neither was read, and no statement of this repository depends on what they contain; their content is taken from [donadi2021] only.
- [stueckelberg1941pairs] and [stueckelberg1941mechanics]: the originals are digitised on e-periodica.ch (Helvetica Physica Acta 14, articles 703 and the one on the mechanics of the point particle), but the PDF download is behind a verification challenge, which was not bypassed. Only the abstracts of the 2009 reprints were read. The statement about moving backwards in time rests on [feynman1949] (abstract), which attributes it to Stueckelberg.

## Not searched

- Whether the reflection at a step of the rest phase (in particular `1 - v^2` for a sign flip and `(1 - v)/(1 + v)` for a step to zero, `protocol.md` section E1) is stated in the literature on the one-dimensional Dirac equation with a mass step or a mass domain wall. No search was made and no text was opened, so the novelty of those two formulas is `unknown`, not `new`.
- Hartle's path-integral treatment of loops, Bennett and Schumacher's teleportation proposal and the criticisms of Deutsch's rule are cited inside [lloyd2011prl] and were not read.

## What this means for P15

The two rules, written as they appear in the full text of [lloyd2011prl], give opposite answers on the same circuit. The study asks which of them agrees with a count of ticks that does not decrease, in a model where the count is a register, and what a record costs in reversibility when the walk is run with the added detectors of `protocol.md`.
