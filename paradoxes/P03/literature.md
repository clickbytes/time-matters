# P03 — The problem of time in quantum gravity: literature note

Scope: what the literature says about time in a constrained (timeless) quantum description, and what to compute for the HRCM quantum walk. Citations are `[key]` and refer to `references.bib` (keys prefixed `P03:`). Every bibliographic record in `references.bib` was checked against a Crossref record or an arXiv page fetched in this session, except where listed under Unverified. Statements about the content of a paper were read from the fetched abstract or text unless marked "(from memory)".

## 1. Wheeler–DeWitt and the frozen formalism

- DeWitt's canonical quantisation of gravity [dewitt1967] (Phys. Rev. 160, 1113-1148, 1967, doi 10.1103/PhysRev.160.1113) yields a Hamiltonian constraint on the state, `H|Ψ> = 0`: the state functional does not depend on any time parameter. This is the "problem of time". (Equation content from memory; only the bibliographic record was fetched.)
- Isham's review [isham1993] (pp. 157-287, doi 10.1007/978-94-011-1980-1_6) is the standard survey of the approaches to the problem (record verified; its contents were not fetched).
- A one-line summary of Kuchař's survey [kuchar1992] seen in a search result: "the state functional in canonical quantization of gravity does not seem to depend on time, which hampers the physical interpretation of quantum gravity". Only the record, not the text, was seen.

## 2. Page–Wootters (PW)

Source: [pagewootters1983], Phys. Rev. D 27, 2885-2892 (1983), doi 10.1103/PhysRevD.27.2885, "Evolution without evolution: Dynamics described by stationary observables". The formalism below is stated as given in the discrete-time and "Quantum time" papers [giovannetti2015], [lomoc2022], not read from the 1983 paper itself.

- Hilbert space `H_T ⊗ H_S` (clock times system). Total constraint operator `J = ħ Ω ⊗ 1_S + 1_T ⊗ H_S` (notation of [giovannetti2015]), where `Ω` is the clock Hamiltonian. Physical states satisfy `J |Ψ>> = 0` (eigenvector with null eigenvalue) [giovannetti2015].
- Conditional (relative) state at clock time `t`: `|ψ(t)>_S = <t|Ψ>>`, normalised as `<t|Φ>>/φ(t)` [giovannetti2015]. With `H_S` time-independent this obeys the Schrödinger equation of the system; the evolution is an entanglement structure of a static state ("evolution without evolution").
- Discrete form for a clock `|n>`, `n = 0..N-1` and a fixed step operator `U`: `|Ψ>> = (1/√N) Σ_n |Ψ_n> ⊗ |n>` with `|Ψ_n> = U^n |Ψ_0>`; it is an eigenstate with eigenvalue 1 of the system-clock unitary `𝒰 = Σ_n U_{n,n-1} ⊗ |n><n-1|`, which for constant `U` is a "discrete Wheeler–DeWitt-type equation `𝒥|Ψ>> = 0`" [lomoc2022]; also [boette2018] ("We discuss some fundamental properties of discrete system-time history states", Phys. Rev. A 98, 032108).

## 3. Kuchař's objection

As reported in [giovannetti2015] (the paper cites Kuchař's 1992 text as its reference [7]): the PW mechanism "is not able to provide the correct propagators, or the correct two-time correlations"; the point is that "after the first time measurement, the clock remains 'stuck'". Stated precisely, in my reading of that report:

1. The conditional probability for an observable `A` at clock time `t` is `P(A at t) = ||P_A <t|Ψ>>||²` (up to normalisation). That is fine for one time.
2. For two times `t1 < t2` the naive PW rule would need a joint projector `|t1><t1| ⊗ P_A` followed by `|t2><t2| ⊗ P_B`. Their product is zero (`<t1|t2> = 0`) on the clock factor. The sequential conditioning, performed with state-update on the global constraint state, projects the clock onto `t1` and leaves nothing to condition at `t2`: the clock is stuck. The correct two-time statistics (the propagator `<x2,t2|x1,t1>`) are not reproduced.

The GLM answer [giovannetti2015] (abstract: "We give a consistent quantum description of time ... the model allows to reproduce the correct statistics of sequential measurements performed on a system at different times"): model each measurement as a von Neumann interaction with a memory system, so that conditioning on the clock reading is applied to the whole history, "A measurement at one time and a later measurement are then treated as a single joint process". The abstract was read in full; the mechanism summary comes from the fetched text of the introduction and should be re-read in the paper before being quoted. The precise two-time formula was not extracted (the PDF was not machine-readable here). Treat it as to be taken from [giovannetti2015] directly.

## 4. Experiment, relational dynamics and clocks

- [moreva2014] Moreva, Brida, Gramegna, Giovannetti, Maccone, Genovese, "Time from quantum entanglement: An experimental illustration", Phys. Rev. A 89, 052122 (2014). An experimental illustration of PW (title and record verified; the optical set-up and results from memory only).
- [hoehn2021] Höhn, Smith, Lock, "Trinity of relational quantum dynamics", Phys. Rev. D 104, 066001 (2021). Relates three approaches to relational dynamics (title verified; content from memory).
- [smithahmadi2019] Smith and Ahmadi, "Quantizing time: Interacting clocks and systems", Quantum 3, 160 (2019). Clocks that interact with the system (title verified; content from memory).
- [castroruiz2017] Castro Ruiz, Giacomini, Brukner, "Entanglement of quantum clocks through gravity", PNAS 114(12) (2017), doi 10.1073/pnas.1616427114.
- [castroruiz2020] Castro-Ruiz, Giacomini, Belenchia, Brukner, "Quantum clocks and the temporal localisability of events in the presence of gravitating quantum systems", Nat. Commun. 11, 2672 (2020). Note: this is the paper that was called "Time reference frames" in the request; that title does not match the DOI-verified record, which has the title above. I did not find a Nat. Commun. 2020 paper called "Time reference frames".

## 5. Discrete time and quantum walks

- [lomoc2022] Lomoc, Boette, Canosa, Rossignoli, "History states of one-dimensional quantum walks", Phys. Rev. A 106, 062215 (2022), arXiv 2208.01187. Directly relevant: they construct exactly the PW history state of the Hadamard-type walk with a clock `|n>` of dimension `N`, `|Ψ>> = (1/√N) Σ |Ψ_n>⊗|n>` as an eigenstate of `𝒰` and compute the system-time entanglement (von Neumann, and quadratic `E2 = 1 − (1/N²) Σ |<Ψ_n'|Ψ_n>|²`). Results as read: separable history state for a stationary initial state; `θ → 0` with a localised particle gives `E2 = 1 − 1/N` (maximal); `θ = π/2` is period-2 and the entanglement stays bounded; overlaps for a localised particle are a Jacobi-type polynomial in `cos²θ` decaying roughly as `n^(−1/2)`; asymptotic quadratic entropy has a term `∝ tanθ · ln N / N`; for real Hadamard-type coins the entanglement does not depend on the initial spin. The paper does not mention Kuchař or two-time correlations. (Read from an ar5iv summary of the first 100000 characters.)
- [boette2018] discrete-time history states in general (Phys. Rev. A 98, 032108).
- [baumann2022] Baumann, Krumm, Guérin, Brukner, "Noncausal Page-Wootters circuits", Phys. Rev. Research 4, 013180 (2022): PW with several agents, each with a discrete quantum clock.
- [diaz2025] Diaz et al., Phys. Rev. Research 7, 033294 (2025): PW history states used for parallel-in-time simulation with `log N` clock qubits.

## What this means for P03

Prior art for the exact object exists: [lomoc2022] already did the walk history state. The new work for HRCM is therefore not the construction but (a) the two-time problem and (b) the identification with D1-099.

Construction to compute (walk `U = S·C(θ)`, dispersion `cos ω = cos k cos θ`):

1. History state `|Ψ>> = N^(-1/2) Σ_{n=0}^{N-1} |n> ⊗ U^n |ψ>`.
2. Constraint. Write `𝒰 = Σ_n |n+1 mod N><n| ⊗ U`. Then `𝒰|Ψ>> = |Ψ>>` holds exactly only if `U^N|ψ> = |ψ>`, i.e. the clock is cyclic and the initial state is a superposition of `U`-eigenstates with `ω N ∈ 2πZ`. For an open clock (no wrap) one has instead a boundary term at `n = N-1`. How [lomoc2022] handle this point I did not verify. In the energy (Fourier) basis of the clock the constraint reads `(Ω ⊗ 1 + 1 ⊗ H) |Ψ>> = 0` with `U = e^{-iH}`: for a plane wave `k` the two bands `±ω(k)` fix the clock frequency.
3. Conditional states `<n|Ψ>> = U^n|ψ>/√N`: check numerically that `||<n|Ψ>>||² = 1/N` for all `n` and that the conditional state equals the direct walk state.
4. Single-time probabilities: position distribution at clock time `n` equals the walk distribution (trivial check).
5. Kuchař's two-time test: choose projectors `P_A` (site cell) at `n1` and `P_B` at `n2`. Compare (i) the naive PW product `<Ψ|(|n1><n1|⊗P_A)(|n2><n2|⊗P_B)|Ψ>>` (zero for `n1 ≠ n2`) with (ii) the sequential walk probability `||P_B U^{n2-n1} P_A U^{n1} ψ||²` and (iii) the GLM construction with a memory qubit `M` coupled at clock time `n1`. The test passes if (iii) = (ii). This three-way comparison is the computation that would settle Kuchař's objection for the walk.
6. Add the system-time entanglement `E2(θ)` of [lomoc2022] as a cross-check of the code.

Is HRCM's fifth coordinate (D1-099) the same as PW with a mass/rest-phase clock? Likely not identical, probably related. Reasons (my inference, not from a source):

- In D1-099 the carried time `s` is the Fourier conjugate of the mass (rest phase) `m`, amplitude `ψ(x,s,t) = ∫ a(k,m) e^{i(kx+ms−ω t)} dk dm`, and `s = ω_m t` is the proper time along a classical path (for the Dirac dispersion `ω_m = m/ω = 1/γ`). The PW clock variable is conjugate to the total energy `ω`; D1-099's `s` is conjugate to a parameter inside `ω`.
- A PW reading would need the rest phase promoted to an operator so that the internal ("mass") Hamiltonian acts as the clock. This is the route of the proper-time-in-superposition work (see P14); I have not seen it done for the lattice walk.
- D1-099's criterion (common time = `det H = 0`, no independent spreading in `s`) is a statement about wave-packet spreading, with no analogue in PW, which has no spreading of the clock reading in the constraint formalism except through the clock's spectrum.

Honest status: the HRCM claim is not a duplicate of PW but cannot be called new until the dictionary `s ↔ clock reading` is written out and the two-time test (item 5) is run.

## Unverified

- Kuchař 1992 page range: one search result lists pp. 211-314, the fetched GLM reference list gives pp. 69-76; no DOI for the proceedings. Treat the pages as unknown. A reprint seen in a search result: Int. J. Mod. Phys. D 20 (2011), doi 10.1142/S0218271811019347 (record not fetched).
- Isham 1993 arXiv id `gr-qc/9210011`: from a search result list, page not fetched.
- PNAS 2017 page numbers: Crossref gave volume 114 and issue 12 only.
- The contents of [dewitt1967], [pagewootters1983], [moreva2014], [hoehn2021], [smithahmadi2019], [castroruiz2017]: only the bibliographic records were verified.
- The exact two-time formula of GLM: not extracted.
