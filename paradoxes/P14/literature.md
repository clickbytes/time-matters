# P14 — Quantum twin paradox / proper time in superposition: literature note

Citations `[key]` refer to `references.bib` (prefix `P14:`). Records were checked against Crossref or arXiv pages fetched in this session unless listed under Unverified.

## 1. The visibility witness of proper time

[zych2011] Zych, Costa, Pikovski, Brukner, "Quantum interferometric visibility as a witness of general relativistic proper time", Nat. Commun. 2, 505 (2011), arXiv 1105.4531. Read from the arXiv full text:

- Point: ordinary phase shifts in matter-wave interferometers can be reproduced by an Aharonov-Bohm-type effect in flat spacetime, so they do not test proper time. Interfering a particle with an internal clock does.
- State after the interferometer (Eq. 3): `|Ψ_MZ> = (1/√2)( i e^{−iΦ1}|r1>|τ1> + e^{−iΦ2+iφ}|r2>|τ2> )`, `|τi>` the clock state along path `γi`; entangled.
- Visibility (Eq. 5): `V = |<τ1|τ2>|`. Without a clock the contrast is maximal. A clock prepared in an energy eigenstate gives maximal visibility (only a phase).
- Two-level clock `(|0>+|1>)/√2`, `ΔE = E1 − E0`, uniform field `ΔV = gΔh` (Eq. 13): `V = |cos( ΔE ΔV ΔT / (2 ħ c²) )|`; equivalently with `t⊥ = πħ/ΔE` (Eq. 14): `V = |cos( (Δτ/t⊥) π/2 )|`, where `Δτ = ΔV ΔT/c²` is the proper-time difference (Eq. 15), `ΔT` the time spent in superposition at constant heights.

So `V` depends on `Δτ` only through the ratio `Δτ/t⊥`. With `V = |cos(ΔE Δτ/2ħ)|` the first zero is at `ΔE Δτ/2ħ = π/2`, i.e. `Δτ = πħ/ΔE = t⊥` (my derivation from the quoted formula).

## 2. Follow-ups

- [sinha2011] Sinha and Samuel, "Atom interferometry and the gravitational redshift", Class. Quantum Grav. 28, 145018 (2011), arXiv 1102.2587. Per a search summary: an atom is not a clock ticking at the Compton frequency, so atom interferometers to date do not give such sensitive redshift tests; they propose a quantum version of the clock paradox.
- [pikovski2015] Pikovski, Zych, Costa, Brukner, "Universal decoherence due to gravitational time dilation", Nat. Phys. 11, 668-672 (2015). Gravitational time dilation entangles the centre-of-mass state of a composite system with its internal degrees of freedom (a thermal internal state acts as a clock); content of the decoherence law from memory, not checked.
- [margalit2015] Margalit, Zhou, Machluf, Rohrlich, Japha, Folman, "A self-interfering clock as a 'which path' witness", Science 349, 1205-1208 (2015), arXiv 1505.05765. Rubidium Bose-Einstein condensate, two wave packets ticking at different rates; the clock reading acts as a which-path witness and degrades the interference. The tick-rate difference was simulated with a magnetic field, not gravity (per a search summary).
- [roura2020] Roura, "Gravitational Redshift in Quantum-Clock Interferometry", Phys. Rev. X 10, 021014 (2020). Record verified; content from memory.
- [loriani2019] Loriani et al., "Interference of clocks: A quantum twin paradox", Sci. Adv. 5, eaax8966 (2019), arXiv 1905.09102. Per a search summary: light-pulse atom interferometers without internal transitions are not sensitive to gravitational time dilation but can realise a quantum version of the special-relativistic twin paradox; the time difference between branches reduces the visibility; a geometry isolating the effect is proposed.

## 3. Recent progress (2024-2026)

- [meltzer2024] Meltzer and Sagi, "Atomic clock interferometry using optical tweezers", Phys. Rev. A 110, 032602 (2024), arXiv 2402.14412. Proposal: alkaline-earth-like atom at the magic wavelength, adiabatic splitting and recombination, modified Ramsey sequence; linear sensitivity to gravitational time dilation, insensitive to relative tweezer intensity noise; argued feasible with current technology.
- [sorci2026] Sorci, Foo, Leibfried, Sanner, Pikovski, "Quantum Signatures of Proper Time in Optical Ion Clocks", Phys. Rev. Lett. 136, 163602 (2026), arXiv 2509.09573. Hamiltonian model of clock ions in harmonic traps; time-dilation entanglement between motion and clock evolution could become observable in current trapped-ion clocks if the motion is strongly squeezed ("proper time interferometry").
- [wakakuwa2025] Wakakuwa, arXiv 2506.15014: quantum clock interferometry proposed to detect the gravitational field of a rotating mass; effects "currently too small to detect" (preprint only).
- A JILA/NIST/UChicago strontium lattice clock with coherence time 118(9) s was found in a news item (not cited; not about interferometry).
- I found no paper that carries out a strontium-lattice-clock superposition experiment with a visibility measurement; a search for one returned none. This is a limited search, not a proof of absence.
- I did not find a dedicated experiment measuring the Zych visibility drop gravitationally.

## What this means for P14

Formula to compare a walk calculation with: for a two-level internal clock with splitting `ΔE`, equal superposition, two paths with lapses `N1, N2`, hold coordinate time `T`:

`V = |<τ1|τ2>| = |cos( ΔE (N1 − N2) T / (2ħ) )|`, with `Δτ = (N1 − N2) T ≈ g Δh T/c²` [zych2011].

This is exactly the D3-015 item 5 expression (read from `proofs/D3-015.md`): `|<clock1|clock2>| = |cos( ΔE (N1−N2) T/2ħ )|`, in the description in which the clock runs for proper times `N_i T` and in the description with uniform time and energies `E_a N_i`. The two coincide with [zych2011] Eq. 13 on substituting `ΔV/c² = N1 − N2` (weak field).

The number 10.676 s: from D3-015, for the strontium transition (429.228 THz) and `Δh = 1 m`, `g = 9.80665 m/s²`, first zero at `T = c²/(2 ν g Δh) = 10.676 s`. Re-derivation: `ΔE = hν`, so `ΔE Δτ/2ħ = π ν Δτ`; the first zero is `Δτ = 1/(2ν) = t⊥`; with `Δτ = gΔh T/c²` one gets `T = c²/(2 ν g Δh)`; numerically `8.98755e16 / (2 × 4.29228e14 × 9.80665 × 1) = 10.676 s`. It agrees with the repository value. In context: it is the time for a complete loss of visibility, i.e. the point at which the clock reading is a perfect which-path record. Experiments reach a phase of order `πνΔτ`, not necessarily a full period: the proposals above ([meltzer2024], [loriani2019]) aim at measuring the phase or the visibility at fractions of this scale. Whether a 1 m, 10 s superposition of a strontium clock is achievable was not checked in the literature; the strontium coherence time of 118 s mentioned above is a different quantity (clock stability).

What would be new for HRCM (given that [zych2011] already gives the formula):

1. The formula is a prediction of a first-quantised model with an ad hoc internal clock Hamiltonian. In the HRCM walk the clock is the rest phase `θ` itself: a walk with mass term `θ_a` on one path and `θ_b` on the other gives a visibility from the overlap of the two internal evolutions. The new content would be to compute it for the lattice (exact `U^n`) and show it equals `|cos(...)|` in the continuum limit and where the lattice corrections enter (inference).
2. The change-of-units statement of D3-015 (the same visibility in the two descriptions, proper-time or uniform-time with rescaled masses) is a repository result I did not find in the literature; it is related to the equivalence of the Hamiltonian forms used in [pikovski2015] and [zych2011] (from memory) and its novelty must be recorded cautiously.
3. The proper-time superposition in an optical ion clock [sorci2026] shows that the field is active in 2025-2026; any claim of novelty must be stated against it and against [roura2020].

## Unverified

- The decoherence law of [pikovski2015], the results of [roura2020], and the details of [sinha2011], [margalit2015], [loriani2019] beyond the abstracts / search summaries: not read in full.
- [wakakuwa2025] journal version: the arXiv page links DOI 10.1103/hjfx-rlfj; not fetched.
- "Bushev?" in the request: no reference identified; not included.
- Any 2022-2023 measurement of quantum clock interferometry: none found in the search.
