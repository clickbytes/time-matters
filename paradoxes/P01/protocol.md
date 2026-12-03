# P01 protocol: tunnelling time on the walk

Frozen before any number of this study is computed. Changes after the freeze
are appended as dated addenda; the original text stays.

## Question of the hypothesis

D1-064 asks whether time is strictly tied to matter. In the walk the clock a
carrier holds is its rest phase θ per tick. On every classical worldline that
clock is non-negative and never runs faster than coordinate time (proper time ≤
coordinate time). Tunnelling is the place where this could fail: the carrier
is evanescent inside the barrier and has no classical worldline there. The study
asks three things:

1. **Q1.** Is the carried time inside a barrier non-negative?
2. **Q2.** Is it never larger than the coordinate time spent there (τ_θ ≤ τ_y, defined below)?
3. **Q3.** Does any clock reading imply a signal outside the light cone of the walk?

An outcome that would change the text of the hypothesis is a failure of Q1 or Q2
in any case of the grid. It would mean that the time carried by matter is not an
ordinary count of ticks where matter has no classical path. Such a result is
proposed for 0.11 and decided by the author. It is not entered silently.

## Model and conventions

- **State.** Sites x ∈ ℤ, two components ψ_x = (u_x, d_x). One tick is
  U = S·C(θ_x)·P_x, where:
  - C(θ) = exp(−iθX) = cos θ·I − i sin θ·X (`hrcm.dispersion.coin`);
  - S moves u one site to the right and d one site to the left;
  - P_x is a site phase, identity unless a potential is inserted.
- **Dispersion.** A uniform walk has plane waves ψ_x(n) = χ e^{i(kx − ωn)} with
  cos ω = cos k cos θ. The positive band is ω ∈ [θ, π − θ] and the group velocity is
  v = ∂ω/∂k.
- **Barrier.** θ_x = θ_b on sites 0 … L−1 and θ_0 elsewhere, with θ_0 < θ_b < π/2.
- **Tunnelling window.** ω ∈ (θ_0, θ_b): propagating outside, evanescent inside.
  ω = θ_0 + f (θ_b − θ_0) with f ∈ {0.25, 0.5, 0.75}.
- **Scattering state.**
  - A wave of unit incident probability flux comes from the left.
  - r is the amplitude of the reflected wave at site 0. t is the amplitude of the
    transmitted wave at site L.
  - Both are measured in flux-normalised eigenvectors of the outside walk. The
    gauge of each eigenvector is fixed by a real, non-negative upper component,
    and the same gauge is used at every ω.
  - With this convention a free stretch of L sites gives t = e^{ikL}.
- **Probabilities.** The state ψ is the eigenvector of the full step at integer
  ticks. Site probability is ‖ψ_x‖². T = |t|², R = |r|².

## Clocks (all in ticks)

| Symbol | Definition | Literature analogue |
|---|---|---|
| τ_φ | ∂ arg t / ∂ω at fixed barrier | Wigner phase (group) time |
| τ_D | Σ_{x=0}^{L−1} ‖ψ_x‖² / j_in | dwell time |
| τ_y, τ_z | −∂ arg t/∂V, −∂ ln\|t\|/∂V at V = 0, where P_x = e^{−iV} on barrier sites | Büttiker local (Larmor) times |
| τ_θ, τ_θz | −∂ arg t/∂θ_b, −∂ ln\|t\|/∂θ_b at fixed ω | **carried time**: mass-coupled Büttiker time |
| τ_S | Σ_{x=0}^{L−1} ⟨ψ_x\|X\|ψ_x⟩ / j_in | scalar-density (proper-time) dwell |
| reflection versions | the same derivatives of arg r, ln\|r\| | for the sum rules |

Sign of τ_θ: in a free stretch of length L at fixed ω, −∂(kL)/∂θ = L(∂ω/∂θ)/v. This
is the number of ticks spent times the rest phase gathered per unit θ, that is the
proper time in ticks. The sign convention is fixed by this and checked in test C3.

All derivatives are central differences with step h = 1e−6. Each is repeated at
h = 2e−6, and the two must agree to 1e−6 relative or 1e−9 absolute, whichever is
larger. A case that fails is reported and excluded from the decisions, never re-tuned.

## Grid

- **Main grid.** θ_0 ∈ {0.1, 0.2}, θ_b ∈ {0.3, 0.5, 0.8}, L ∈ {1, 2, 4, 8, 16, 32}
  and f ∈ {0.25, 0.5, 0.75}: 108 cases.
- **Opaque case.** T < 1e−2.

## Controls (must pass before any decision is read)

- **C1.** R + T = 1 to 1e−12 in every case.
- **C2.** θ_b = θ_0 gives t = e^{ikL} and r = 0 to 1e−12. Then τ_φ = L/v,
  τ_D = L/v (unit-flux normalisation) and τ_θ = L(∂ω/∂θ)/v, each to 1e−8.
- **C3.** Sum rules, to 1e−8 relative:
  - T τ_y^T + R τ_y^R = τ_D;
  - T τ_θ^T + R τ_θ^R = τ_S.
  If a sum rule fails, the study reports the size of the failure and the
  identification of τ_θ with a weighted dwell is not claimed.
- **C4.** Continuum limit. The Dirac mass-barrier amplitude of literature.md §6.2
  is the reference, with μ → θ, E → ω, p → k and L in sites. Scale
  (θ_0, θ_b, ω) = ε·(1, 3, 2) and L = 2/ε for ε ∈ {0.08, 0.04, 0.02, 0.01}.
  - Compare |t| and the two delays (∂ arg/∂E against τ_φ, and ∂ arg/∂μ_b against
    −τ_θ after removing free flight in the same way on both sides).
  - Requirement: the relative error falls by at least a factor 1.8 at each halving
    of ε.
  - Phase conventions may differ by a constant gauge, so only |t| and derivatives
    are compared.
- **C5.** Light cone. A packet started on sites ≤ 0 has exactly zero amplitude on
  sites > n after n ticks (≤ 1e−15 total probability).

## Decisions

- **D1 (Q1, sign).** Count the cases with τ_θ < 0, separately for all cases and for
  opaque cases. Q1 holds if the count is zero.
- **D2 (Q2, proper ≤ coordinate).** Count the cases with τ_θ > τ_y (1e−9
  tolerance). Q2 holds if the count is zero. Also report the ratio τ_θ/τ_y. In
  opaque cases compare it with the evanescent weight ω/θ_b of literature.md §6.1,
  item 2. This comparison is a reported number with no threshold.
- **D3 (Q3, light cone).**
  - Report the cases with τ_φ < L, τ_D < L or τ_y < L ("apparently faster than light").
  - Packet test on L ∈ {2, 4, 8}, f = 0.5 and all θ pairs with T > 1e−3:
    - a Gaussian packet with momentum width σ_k = 0.02 around the k of ω;
    - run on a ring large enough that nothing wraps;
    - measure the delay of the transmitted packet's centroid at a detector 200
      sites past the barrier, relative to free propagation.
  - The delay must agree with τ_φ − L/v within 10 % (narrow-band consistency).
  - Q3 holds if C5 passes. An apparently superluminal delay is then reshaping of
    the packet and not a signal: the known resolution of the Hartman paradox.
- **D4 (Hartman).** For f = 0.5 and each θ pair with T(L=16) < 1e−2, saturation
  holds if τ_φ(32)/τ_φ(16) < 1.05. Report the same ratio for τ_θ and τ_y.
- **D5 (identification).**
  - In opaque cases report max |τ_θ − τ_y|/τ_y, max |τ_θ − τ_D|/τ_D and
    max |τ_θ − τ_φ|/τ_φ.
  - τ_θ is called a distinct clock if each of these exceeds 1 % in at least half
    of the opaque cases.

## Verdict rules (fixed now)

- **known.** Q1, Q2 and Q3 all hold. The walk then reproduces the paradox: the phase
  time saturates and looks faster than light, while the front respects the light
  cone. The standard resolution applies. The carried time is recorded as the
  mass-coupled Büttiker clock, novelty *reformulation*, with the D2 ratio as its
  content.
- **new.** Q1 or Q2 fails in any case passing all controls. The study then states
  where the carried clock runs backwards or faster than coordinate time, and
  proposes a qualification of D1-064 for 0.11.
- If C1–C5 fail and cannot be fixed by correcting the code (not the thresholds),
  the study stops and reports the failure.

## Limits

One process with OPENBLAS_NUM_THREADS=1. The transfer-matrix grid must finish
within 5 minutes and the packet runs within 20 minutes. Tests run within 60 s
and use a reduced grid. The full run is `uv run python -m paradoxes.P01.run`.
