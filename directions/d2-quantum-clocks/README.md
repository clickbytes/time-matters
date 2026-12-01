# D2 — Interacting quantum clocks (closed)

**State:** closed in hypothesis version 0.8.1 (2026-12-01) · **Tag:** `closed/d2-quantum-clocks` · **Continued in:** [D5](../d5-subsystems/README.md)

## Why it was closed

D2 asked when an interacting clock has a sharp, classical rate, and when time
dilation is the same for every kind of clock. A second review found that all
three planned results are already in the literature:

| Planned result | Already known from |
|---|---|
| The contrast of a clock is the modulus of the characteristic function of its rate distribution | Cucchietti, Paz, Zurek, *Decoherence from spin environments* (2005): the decoherence factor is the Fourier transform of the distribution of environment energies |
| Many independent sources sharpen the rate; the decay is Gaussian | Zurek, Cucchietti, Paz, *Gaussian decoherence from spin environments* ([arXiv:quant-ph/0312207](https://arxiv.org/abs/quant-ph/0312207)): central limit theorem |
| Dilation is universal exactly when the coupling has the energy–energy form | Zych, Brukner, *Quantum formulation of the Einstein equivalence principle* (2018): mass–energy operator M = m + H/c² |

A direction whose results are all known cannot produce a result of its own, so
it does not stay open as a separate line of work.

## What remains of it

- The clock-network model and its checks stay in the repository: `hrcm.clocks`
  and the claims ARC-001, ARC-002 and ARC-015 to ARC-020, now assigned to D5.
- The open claim ARC-048 (universality of ideal clocks) also moved to D5, where
  the known answer will be recorded as a cited lemma.
- No claim with an id `D2-nnn` was ever issued.
- The new question that grew out of D2, how clock rates change when the network
  is read relative to a different clock, belongs to D5.
