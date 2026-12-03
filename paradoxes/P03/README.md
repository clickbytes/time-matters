# P03: the walk as a Page–Wootters history

State: protocol frozen, study run (`uv run python -m paradoxes.P03.run`, about 1 s), tests pass
(`paradoxes/P03/test_p03.py`, about 2 s). The chapter is not yet updated with these results.

## Question

Q1: does the history state of the walk reproduce its evolution exactly, and what does Kuchař's two-time objection give
on the walk? Q2: is the fifth coordinate of D1-099 the Page–Wootters clock, or a different variable? (protocol in
`protocol.md`; D1-095, D1-099.)

## Method

- Walk U = S·C(θ) on a ring (P01 convention, index 2x + c). Dense matrices; U^n through the Schur form.
- H1: Ψ = N_t^(−1/2) Σ_j W^j |0⟩⊗ψ built by applying W = T⊗U (no formula for U^n in the construction). ψ is a Gaussian
  packet with the positive-band spinor (k0 = 0.7). Grid N_s ∈ {8, 16, 32}, N_t ∈ {8, 16, 32, 64}, θ ∈ {0.3, 0.7}, plus
  commensurate rings and a search of the period of U (N ≤ 64).
- H2: N_s = 16, N_t = 32, θ = 0.4, packet with k0 = 0.6, width 2, seed 20260306. (a) naive projectors on Ψ; (b)
  sequential formula; (c) memory qubit: V = P_x1⊗X_M + (1 − P_x1)⊗1_M acts at clock reading n1, the constraint is
  W' = (T⊗U⊗1_M)·(controlled V), the history Ψ' is built by applying W', and (c) = P(x2 | clock n2, memory = 1).
- H3: carrier in (|θ1⟩ + |θ2⟩)/√2 with θ = (0.3, 0.5), a plane wave of momentum k = 2πj/16 with the positive-band spinor of
  each mass, so U^n ψ is exact. (i) PW conditional state at clock reading n, U^n ψ, built from the step matrices, its mass
  label contracted with ⟨s = 0|. (ii) D1-099 amplitude Σ_m c_m e^{i(θ_m s − ω(k,θ_m) t)} (phase +ims, scalar a(k,m) with
  the band spinor attached), contracted state ⟨s|Ψ(t)⟩ in the same (x, coin) space. Map τ = n·R, R = ∂ω/∂θ at the mean θ
  (`dispersion.split_rate`). Readings n = 0 … 31.

## Results

### H1 (history state)

- Derivation: (WΨ)[n+1] = UΨ[n] = Ψ[n+1] for n = 0 … N_t − 2, so only clock slice 0 differs, by N_t^(−1/2)(U^{N_t}ψ − ψ).
  Hence ‖WΨ − Ψ‖ = N_t^(−1/2)‖U^{N_t}ψ − ψ‖, which is the protocol's √(2/N_t)·‖U^{N_t}ψ − ψ‖/√2. For an eigenvector with
  phase ω it is 2|sin(N_t ω/2)|/√N_t (tested).
- Measured against the closed form over 24 grid cases and 4 commensurate cases: max difference 1.5e-14 (limit 1e-12 used by
  the study; the protocol gives no limit for this item). The defect itself is 0.10 to 0.46 on the grid (largest 0.460 at
  N_s = 16, N_t = 8, θ = 0.7): a generic ring is not closed by a clock of N_t ticks.
- Conditional states √N_t⟨n|Ψ⟩ against U^n ψ: max error 1.3e-13 ≤ 1e-12 (protocol limit 1e-12 stated as 1e−12): agree.
- Commensurate rings exist. With θ = π/4: N_s = 4 has U^8 = 1 and N_s = 8 has U^24 = 1; with θ = π/3, N_s = 4 has U^12 = 1.
  With N_t equal to that period the defect is ≤ 3.7e-16 (≤ 1e-12). No period ≤ 64 for θ = 0.3 or 0.7 (N_s = 8, 16), for
  N_s = 6 with θ = π/3 and for N_s = 7 with θ = π/4.

### H2 (Kuchař two-time test)

- (a) naive Page–Wootters = 0 exactly for all 40 readings (n2 ≠ n1), as expected.
- (c) − (b): max 1.4e-14 ≤ 1e-12 over both sets: agree.
- The 20 literal random draws leave only 7 with (b) > 1e-12: the walk moves one site per tick, so a random x2 is often of
  the wrong parity or outside the light cone and (b) = 0 = (c) trivially. A second set of 20 draws with (b) > 1e-3 (same
  seed stream, `set = reachable` in `h2.csv`) has (b) up to 0.933 and the same agreement 1.4e-14. The decisions use both.
- On a ring with 12 sites (test) the (c) probabilities sum to 1 over x2.

### H3 (fifth coordinate against Page–Wootters)

Distances are over n = 0 … 31 between the unnormalised contracted vectors; "phase-free" removes one global phase before
comparing. Tolerance 1e-10 only decides equal or not equal.

| Reading of the map | rest (k = 0, R = 1) | moving k = π/8, π/4 | zero-rate k = π/2 (R = 0) |
|---|---|---|---|
| E1: (ii) at s = +nR, t = 0, against (i) at n (literal map) | raw 2.6 not equal; phase-free 9.1e-16 equal | raw 2.8; phase-free 0.197 not equal | raw 2.8; phase-free 2.0e-15 equal |
| E2: s = −nR (opposite sign of the Fourier kernel) | raw 5.2e-15 equal; phase-free 1.1e-15 equal | raw 2.8; phase-free 0.0203 not equal | raw 2.8; phase-free 2.0e-15 equal |
| E3: (ii) along the centre, s = nR at t = n | raw 2.8, phase-free 1.37 not equal | raw 2.5, phase-free 1.40 not equal | 7.7e-15 equal (nothing evolves) |

- Why it fails for k ≠ 0: the relative phase between the two masses is (ω2 − ω1)n in (i) and R(θ2 − θ1)n in (ii). The
  mismatch ω2 − ω1 − RΔθ is exactly zero at k = 0 (ω = θ is linear in θ), −1.1e-3 at k = π/8, −3.4e-4 at k = π/4
  (`omega_mismatch` in `h3.csv`). Because ∂²ω/∂θ² ≠ 0, one map τ = nR cannot serve two masses.
- E3 shows that the conditional state of (ii) at the centre of the packet is frozen at rest (the carried time of the
  worldline cancels the phase), while the PW conditional state is not.
- Structural difference (not a number): the PW clock is an added register of dimension N_t; the carried time s is the Fourier
  variable of the mass label that is already part of the carrier, so the (ii) state at coordinate time t is the PW
  conditional state U^t ψ written in the s representation. Conditioning on s contracts the mass label.
- Controls: two-level overlap of the (ii) construction against `quantum_units.two_level_overlap` agrees to 1.1e-16; the rate
  `split_rate` against a difference quotient to 5e-11.

## Decisions against the frozen tolerances

- H1 closed form: 1.5e-14 (used limit 1e-12): agrees. Conditional states: 1.3e-13 ≤ 1e-12: agrees.
- H2: naive = 0, |c − b| = 1.4e-14 ≤ 1e-12 on both sets: agrees.
- H3 equality to 1e-10: at rest, equal for E2 raw and for E1/E2 phase-free; not equal for E1 raw (sign of the phase only)
  and for E3; moving carrier, not equal in every reading.

## Implied verdict

known for H1 and H2 (Page–Wootters and Giovannetti–Lloyd–Maccone reproduced on the walk; H1 was shown by Lomoc et al.).
H3: at rest, (ii) reduces to (i) with the rest-phase count as clock (up to the sign convention τ = −nR, or a global
phase), so novelty *reformulation*. For a moving carrier it does not: *unknown*, with the explicit difference above
(ω nonlinear in θ, so no single map n ↦ τ serves both masses). The rule of the protocol applies to "reduces"; the
result is a split, to be decided by the author.

## Protocol issues

- H1: the protocol gives no tolerance for the closed form; 1e-12 was used. The closed form √(2/N_t)·‖…‖/√2 simplifies to
  N_t^(−1/2)‖U^{N_t}ψ − ψ‖.
- H2: "20 random readings" is mostly empty on a lattice walk (wrong parity or outside the light cone); the literal set is
  reported, plus a reachable set. The size of the ring, the clock, θ and the packet are not fixed by the protocol (chosen,
  not tuned). The ring is cyclic, so readings above N_t − 1 do not exist.
- H3: the protocol does not say how a state with the mass label is compared with a conditional state of (ii). Closest literal
  reading: both contracted with the mass-label bra ⟨s| (⟨s|θ⟩ = e^{iθs}, from the phase +ims of D1-099). Because D1-099
  uses a scalar amplitude of one band, the band spinor of each mass is attached to it. The literal map n ↦ τ = +nR has the
  opposite sign to PW's e^{−iωn} (E1); the sign-flipped map is E2 and the comoving reading E3. "Carrier at rest" is
  the plane wave k = 0 (no packet width). For a moving carrier R is taken at the mean θ; R = 0 at k = π/2 is degenerate
  (ω does not depend on θ) and is listed apart. Whether to compare raw vectors or rays is not fixed; both are reported.

## Addendum 2026-12-03 (referee report)

Sign convention: carried time s = nR, R = d omega / d theta, kernel exp(i theta s); E1 reads at s = +nR, E2 at s = -nR (the matched sign, added after the first run), E3 along the centre at s = nR, t = n. E1 does not meet the frozen equality at rest (only up to a global phase). The walk is a Page-Wootters history only where U^{N_t} = 1; equality at rest follows from omega(0, theta) = theta.
