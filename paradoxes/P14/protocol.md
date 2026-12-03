# P14 protocol: the quantum twin paradox on the walk

Frozen before any number of this study is computed. Later changes are dated
addenda.

## Question of the hypothesis

D3-015 and D1-095. Zych et al. (2011) predict that a clock in a superposition of
two paths loses interference visibility V = |cos(ΔE Δτ / 2ħ)|, where Δτ is the
difference of the proper times of the paths. In the walk the clock is the rest
phase itself, and an internal energy is a rest phase.

**Q.** Does a carrier whose internal state is a superposition of two rest phases
reproduce this visibility, with Δτ taken from the time the carrier carries and no
added rule?

An outcome that changes the hypothesis text is a disagreement beyond the
threshold below in the regime where the walk is close to its continuum limit.

## Model

- **Walk.** The walk is that of P01/protocol.md. The field is θ(x) = q·b(x), as
  in D1-096 and `hrcm.walk_fall`.
- **Internal clock.** The carrier has an internal two-level clock: amplitudes
  c1 = c2 = 1/√2 on internal levels j = 1, 2, whose rest phases are θ_j = q_j·b(x)
  with q2 = q1(1 + η) and η ∈ {1e−3, 1e−2}. Each level evolves with its own walk.
  This is the mass–energy equivalence of Zych et al.: the internal energy adds to
  the mass.
- **Path A and path B.** Two external paths, each a packet (Gaussian, σ_x = 20,
  on the positive band):
  - **S (height):** both packets at rest (k0 at the band bottom), at sites where
    b = b_A and b = b_B, with b_B/b_A = 1 + β and β ∈ {1e−3, 1e−2}. The field is
    uniform around each packet, i.e. two separate uniform regions, so that the
    packets do not fall.
  - **V (speed):** both packets in the same uniform region, A at rest, B with
    group velocity v ∈ {0.1, 0.3}.
- **Visibility after n ticks.**
  - V(n) = |Σ_j |c_j|² ⟨φ_{j,A}(n) | T φ_{j,B}(n)⟩| / |⟨φ_{0,A}(n) | T φ_{0,B}(n)⟩|.
  - φ_{j,P}(n) is the external state of level j on path P.
  - T translates path B's packet onto path A's centre (and, in case V, boosts it
    back by the momentum difference, k-shift by multiplication with e^{−iΔk x}).
  - The denominator is the same quantity for a carrier without the internal
    splitting (θ_1 for both levels). It removes the external mismatch, so that V
    measures the which-path information of the internal clock only.
- **Prediction.**
  - V_Z(n) = |cos(Δφ(n)/2)|, where Δφ(n) is the difference between the paths of
    the internal phase difference.
  - For the carried clock, Δφ(n) = n·[Δω_A − Δω_B] with Δω_P = ω(k_P, θ2,P) −
    ω(k_P, θ1,P).
  - In the continuum limit Δφ = ΔE·Δτ with Δτ the proper-time difference from
    D1-071 and D1-097.

## Controls

- **C1.** η = 0 gives V ≡ 1 to 1e−12.
- **C2.** β = 0 in case S, and v = 0 in case V, give V ≡ 1 to 1e−10.

## Decisions

- **D1.** For every case, max over n ≤ n_max of |V(n) − V_Z(n)|, with n_max the
  smaller of 4000 and the tick of the second zero of V_Z.
  - Agreement: max ≤ 1e−3 in case S. In case V the requirement is the same, with
    the packet's momentum spread included in the prediction by averaging V_Z over
    |a(k)|².
- **D2.** The first-zero tick n_0 of V, compared with that of V_Z, to 1 %.
- **D3 (strontium number).** Using the map of D3-015 (`hrcm.quantum_units`), the
  first zero for strontium at 1 m of height must reproduce 10.676 s to the digits
  stated there. This checks the map, not the walk.

## Verdict rules

- **known.** D1 and D2 agree. The walk then reproduces Zych et al. with the
  carried clock, and the claim is recorded with novelty *reformulation*.
- **new.** Disagreement beyond the thresholds in a case that passes C1 and C2.
  The difference is stated, with the case, and proposed for review.

## Limits

One process with OPENBLAS_NUM_THREADS=1, full run within 20 minutes, tests within
60 s. The full run is `uv run python -m paradoxes.P14.run`.

## Addendum 2026-12-03 (after review; the text above is frozen)

- Frozen outcome for case V: **new** (D1 and D2 not met, controls C1 and C2 passed), by the verdict rules above. This outcome stands as recorded.
- After review, case V is reclassified as **known by literature**: the kinematic and recoil corrections to clock interferometry are described in Roura, Phys. Rev. X 10, 021014 (2020), and Loriani et al., Sci. Adv. 5, eaax8966 (2019). They make the simple |cos| law with the carried proper time fail for moving packets.
- The extended prediction of the review (coherent momentum average, level-dependent group velocities, spinor overlaps) is in effect the exact overlap of two Gaussian evolutions. Its 1e-12 agreement with the walk is a consistency check of the computation, not a test.
- Case S is a weak test: at k = 0 the carried phase is the rest phase itself, and the first zero is reached by extrapolation.
- The thresholds (D1 1e-3, D2 1 %) were not changed.
