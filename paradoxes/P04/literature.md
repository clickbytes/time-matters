# P04 — The arrow of time: literature note

Citations `[key]` refer to `references.bib` (prefix `P04:`). Records were checked against Crossref or arXiv pages fetched in this session unless listed under Unverified. Content statements come from fetched pages unless marked "(from memory)" or "(inference)".

## 1. Loschmidt's objection and the past hypothesis

- Loschmidt (1876), provoked by Boltzmann's H-theorem: if a motion from `t0` to `t1` to `t2` leads to a steady decrease of `H` (increase of entropy), reversing all velocities at `t1` gives an allowed motion in which `H` must increase. Reversible microscopic laws therefore cannot by themselves single out the entropy increase (seen in a search summary of a Stanford Encyclopedia entry; the original Sitzungsberichte reference is unverified).
- Past hypothesis: the second law is taken to express a boundary condition, a low-entropy initial state of the universe (the Big Bang); reversible laws alone cannot explain why the present entropy is comparatively low (search summary). Sources: Albert [albert2000] (*Time and Chance*, Harvard University Press, 2000) and Penrose [penrose1979] ("Singularities and time-asymmetry", in *General Relativity: An Einstein Centenary Survey*, pp. 581-638, 1979). I confirmed only the bibliographic details, not the arguments inside them.

## 2. Loschmidt echo

Definition [goussev2012] (Goussev, Jalabert, Pastawski, Wisniacki, arXiv 1206.6348, the Scholarpedia article):
`M(t) = |<ψ0| e^{iH2 t/ħ} e^{−iH1 t/ħ} |ψ0>|²`, the revival after an imperfect time reversal; `H1` forward, `H2` backward.

Decay regimes for chaotic systems as stated there:

1. Perturbative (Gaussian): `M(t) ≈ exp[−(η t/ħ)²]`, `η` = dispersion of the perturbation in the initial state, weak perturbation.
2. Fermi golden rule: `M(t) ≈ exp(−Γ t)`, `Γ = cκ²`, with `c κ² = 2π η²/(ħ Δ)` (`Δ` the mean level spacing), for perturbation strength `κ` below a critical `κ_c`.
3. Lyapunov: `M(t) ≈ exp(−λ t)`, rate independent of `κ` and equal to the mean classical Lyapunov exponent, for `κ_c < κ < κ_b` (`κ_b` is a breakdown strength).

The full theory of these regimes, with regular and random-matrix cases, is the review [gorin2006] (Phys. Rep. 435, 33-156, 2006; only the abstract sentence "describe these regimes, to give the theory that supports them" was read). Original papers: [peres1984] (Phys. Rev. A 30, 1610-1615, "Stability of quantum motion in chaotic and regular systems"), [jalabert2001] (Phys. Rev. Lett. 86, 2490-2493, "Environment-Independent Decoherence Rate in Classically Chaotic Systems": the Lyapunov regime), and [cucchietti2003] (Phys. Rev. Lett. 91, 210403, "Decoherence and the Loschmidt Echo"). The titles and records are verified; the claims in the preceding clause about what each paper shows other than by title are from memory of the field and should be re-read.

## 3. Coarse-grained entropy in unitary dynamics

A unitary evolution conserves the fine-grained (von Neumann) entropy; entropy growth is a property of a coarse-graining. [safranek2019] (Šafránek, Deutsch, Aguirre, Phys. Rev. A 99, 010101, 2019, "Quantum coarse-grained entropy and thermodynamics") defines a quantum coarse-grained entropy and relates it to thermodynamics (title verified; content from memory).

## 4. Echo in quantum walks

[omanakuttan2021] Omanakuttan and Lakshminarayan, Phys. Rev. E 103, 012207 (2021), arXiv 2008.11318: discrete-time walks whose coin is a deterministic (integrable to chaotic) system; the fidelity `<0|U_l^{-t} U_k^t|0>` is a Loschmidt-echo-like object; with a chaotic coin it approximates the characteristic function of a classical random walker, giving diffusion before ballistic spreading; coin-walker entanglement grows logarithmically and saturates (abstract read; the Fermi-golden-rule statement is from a search-result summary of the same paper). That is a different set-up from HRCM: the coin is itself a dynamical system. A walk with a fixed rotation coin `C(θ)` is translation invariant and integrable (inference); I found no paper studying the echo for a fixed-`θ` walk with coin error `δθ`.

History-state entanglement of the same walk is in [lomoc2022] (see P03).

## What this means for P04

Quantities to compute, for `U = S·C(θ)` and `U' = S·C(θ+δθ)`:

1. Echo `F(n) = |<ψ|U'^{−n} U^n|ψ>|²`. For a translation-invariant walk this is exact and cheap: for each quasi-momentum `k` the walk is a `2×2` matrix `U_k`, and `F(n) = |∫ dk/2π <χ_k|U_k'^{−n} U_k^n|χ_k>·(weights)|²` for a localised state (inference from the structure of the model; to be checked numerically against a brute-force lattice run). Also run the echo with a perturbation of the shift (`δk`) and of the coin separately.
2. Coarse-grained position entropy `S_cg(n) = −Σ_b p_b(n) ln p_b(n)` with `p_b` the probability in cells of width `b` (a coarse-graining). Report it as a function of `b` and `n`, with the walk and with the echo-reversed walk. For a ballistic walk the expected growth is `ln n` (the width grows linearly; inference).
3. Reversal: `U^{−n}` applied after `U^n` is exact. Test the arrow as in Loschmidt: a velocity flip in the walk is the swap of chirality with `k → −k` (to be defined consistently with the chosen `S`).

Classifying the result honestly. The three regimes of §2 are those of a chaotic (or Peres-type regular) underlying system, with level spacing `Δ` and a Lyapunov exponent. The fixed-`θ` walk has a pure band spectrum and no classical chaos (inference). Therefore:

- A Lyapunov regime is not expected. If an exponential decay appears it must not be called Lyapunov; at most it signals the Fermi-golden-rule picture, which needs a dense spectrum (here a continuous band in `k`), and has to be tested, not assumed.
- The perturbative Gaussian regime `F ≈ exp[−(n η)²]` is the natural candidate: first-order perturbation theory gives `ln F ≈ −n² Var_ψ(G)` with `G = ∂_θ` of the generator, i.e. `∝ (n δθ)²` (inference from standard first-order perturbation, to be checked: the variance is taken over the initial state and `k`-integration may change this to a power law in `n` since the quasi-energy dispersion produces dephasing between `k` modes).
- Report the observed law as `F(n)` versus `n δθ`: collapse onto one curve means a pure perturbative regime; a power law or a different collapse variable is a result that [peres1984], [gorin2006] would classify under regular dynamics, to be read before claims are made.
- The coin-chaos mechanism of [omanakuttan2021] is the only walk-specific precedent and does not apply to a fixed rotation coin.

## Unverified

- Loschmidt's original paper (Sitzungsber. Akad. Wiss. Wien 73, 128, 1876): title seen on a lecture slide, volume and page not confirmed.
- Albert's book: ISBN and publisher from library catalogue listings in search results; no argument content checked. Penrose chapter: pages from two reference lists, content not checked.
- Scholarpedia citation for [goussev2012] (volume, number, DOI): scholarpedia.org returned an expired certificate; the arXiv record is used.
- What [peres1984], [jalabert2001], [cucchietti2003], [safranek2019] establish beyond their titles: from memory.
- The regime classification for the walk in the last section is my inference, not a published result.

## Addendum 2026-12-03 (referee report)

Uniform error: dephasing in a translation-invariant (integrable) system, Gaussian then a slow non-exponential tail; Peres 1984 and Prosen and Znidaric, J. Phys. A 35, 1455 (2002), doi 10.1088/0305-4470/35/6/309. Disordered error: golden rule, Jacquod, Silvestrov, Beenakker, PRE 64, 055203(R) (2001), doi 10.1103/PhysRevE.64.055203. Jalabert and Pastawski concern classically chaotic systems. Loschmidt echo in quantum walks: Omanakuttan and Lakshminarayan, PRE 103, 012207 (2021); Lomoc et al. is about history states, not echoes. DOIs checked against Crossref.
