# P03 protocol: the walk as a Page–Wootters history

Frozen before any number of this study is computed. Later changes are dated
addenda.

## Question of the hypothesis

D1-095 asks whether the time of matter is a second time. D1-099 describes the
carried time as a fifth coordinate conjugate to mass. Page and Wootters describe
time as a correlation between a clock and the rest, with the clock conjugate to
the total energy. Lomoc et al. (2022, literature.md) already built the
Page–Wootters history of a one-dimensional walk.

The study asks:

1. **Q1.** Does the history state of the walk reproduce its evolution exactly,
   and what does Kuchař's two-time objection give on the walk?
2. **Q2.** Is the fifth coordinate of D1-099 the Page–Wootters clock, or a
   different variable?

No outcome here can change the text of the hypothesis on its own. The study
places D1-099 in the literature.

## Calculations

- **H1 (history state).** On a ring of N_s sites and a cyclic clock of N_t ticks:
  - |Ψ⟩ = N_t^{−1/2} Σ_n |n⟩ ⊗ U^n |ψ⟩, with W = T ⊗ U where T|n⟩ = |n+1 mod N_t⟩.
  - Report ‖W|Ψ⟩ − |Ψ⟩‖ and compare it with the closed form of the boundary
    defect, √(2/N_t)·‖U^{N_t}ψ − ψ‖/√2 (derive and test).
  - Also report the case where U^{N_t}ψ = ψ is arranged on a small ring through
    the full period of U. A ring with a commensurate spectrum is used only if one
    exists; otherwise report that it does not.
  - Check that the conditional states ⟨n|Ψ⟩·√N_t equal U^n ψ to 1e−12.
- **H2 (Kuchař two-time test).** For sites x1 and x2 and readings n1 < n2:
  - (a) Naive Page–Wootters: condition |Ψ⟩ on (n1, x1), then ask for (n2, x2).
  - (b) Sequential quantum mechanics: ‖P_{x2} U^{n2−n1} P_{x1} U^{n1} ψ‖² /
    ‖P_{x1} U^{n1} ψ‖².
  - (c) Giovannetti–Lloyd–Maccone: a memory qubit records "x1 at n1" through a
    unitary controlled by the clock. Build it explicitly and compute the
    conditional probability.
  - **Expected:** (a) = 0 for n2 ≠ n1, and (c) = (b). Requirement: |c − b| ≤ 1e−12
    on a grid of 20 random (x1, x2, n1, n2).
- **H3 (fifth coordinate against Page–Wootters).** Take one carrier in a
  superposition of two rest phases θ1 and θ2, i.e. two masses.
  - Build (i) the Page–Wootters history with the coordinate-time clock.
  - Build (ii) the D1-099 description, where the carried time τ is conjugate to
    the mass label. Use `hrcm.quantum_units` and proofs/D1-099.md; do not invent
    another construction.
  - Report whether conditioning (ii) on a reading of τ yields states of the
    Page–Wootters form (i) with the clock replaced by the rest-phase count. The
    test is equality of conditional states to 1e−10 after the map
    n ↦ τ = n·∂ω/∂θ, for a carrier at rest.
  - Report also where the equality fails for a moving carrier (k ≠ 0).
  - This is a reported finding without a threshold on its outcome. The tolerance
    only decides "equal" or "not equal".

## Verdict rules

- **known.** H1 and H2 reproduce Page–Wootters and Giovannetti–Lloyd–Maccone on
  the walk, which is expected and was already shown by Lomoc et al. for H1.
- H3 is recorded as a claim:
  - novelty *reformulation* if (ii) reduces to (i) with a rest-phase clock;
  - *unknown* with an explicit statement of the difference otherwise.

## Limits

Ring N_s ≤ 64 and N_t ≤ 64 (dense linear algebra), full run within 5 minutes,
tests within 60 s. The full run is `uv run python -m paradoxes.P03.run`.

## Addendum 2026-12-03 (after the referee report, wave 6)

Frozen text above is unchanged. This addendum records what the run did and fixes
one sign convention.

- The frozen H3 map is n ↦ τ = n·∂ω/∂θ, with equality of the conditional states to
  1e−10. The literal map (E1, D1-099 state read at s = +nR, kernel ⟨s|θ⟩ = e^{iθs})
  does not meet that equality at rest: it holds only up to a global phase
  (phase-free 9.1e−16, raw 2.6). The Page–Wootters phase is e^{−iωn}, opposite in
  sign to the kernel.
- A matched sign, E2 (D1-099 state read at s = −nR), was added after the first
  run. It meets the frozen equality at rest (raw 5.2e−15). E3 (read along the
  centre of the packet at s = nR, t = n) was added as a third reading.
- One convention is used from now on in the chapter, the README and the registry:
  the carried time is s = nR with R = ∂ω/∂θ, the kernel is e^{iθs}, E1 reads at
  s = +nR, E2 at s = −nR. The "−n dω/dθ" of D1-106 is the E2 reading.
- Scope of H3 at rest: the equality follows from ω(0, θ) = θ (R = 1), so it is an
  identity and not an independent test. Wording of the verdict: the walk is a
  Page–Wootters history only where U^{N_t} = 1 (or with an open clock).
