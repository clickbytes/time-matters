# What can two clocks and a calorimeter establish?

[Issue 46](https://github.com/clickbytes/time-matters/issues/46) · Explanatory note and proposed controls. No registry entry, empirical bound or release decision is introduced.

## Three different measurements

1. [D1-065](../proofs/D1-065.md) differentiates energy at fixed momentum. In the Dirac control, H = √((pc)² + U²), so ∂H/∂U at fixed p is 1/γ. Heating at fixed velocity instead gives ΔH = γΔU because momentum also changes. See the [complete balance](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/moving-calorimeter.md).
2. [D1-068, item 4](../proofs/D1-068.md) measures relative phase to first order. For normalized shares the rates are Rᵢ = bᵢ + (1−bᵢ)D. A common factor across distinct D requires equal shares. With both shares 1/2 and D = 0.6 both rates are 0.8. The ratio is one. With shares 0 and 1 the rates are 0.6 and 1. Independent kinematic calibration distinguishes the first pair from two zero shares.
3. Relaxation is a kinetic observable. Multiplying both rates in a reversible two-state process by λ > 0 preserves the equilibrium ratio and can preserve heat per transition while changing relaxation time from 1/(k₊+k₋) to 1/[λ(k₊+k₋)]. A velocity-dependent λ would require additional physics. Heat measurements alone do not measure aging.

## Candidate finite transfer check

Assume a preferred frame, fixed total p ≠ 0, independent state labels x calibrated at rest, and no hidden energy or momentum channels. Extend the control provisionally to H = F(U) + bᵀx, F(U) = √((pc)²+U²), U = U₀ + (1−b)ᵀx. This assumption goes beyond the phase model.

For a proposed transfer s with Σsᵢ = 0 and δ = bᵀs, the exact change is

    ΔH = δ + F(U−δ) − F(U)
       = δ [1 − (2U−δ)/(F(U−δ)+F(U))].

The bracket is positive for nonzero p. Thus the same rest-calibrated transfers S (one per column) conserve H exactly if Sᵀb = 0. Rank n−1 forces a common share, still undetermined. One reaction (−2,1,1) permits (1/2,0,1). At p = 0 with positive initial and final U, all shares pass.

The availability of identical transfers needs independent evidence. For shares 0 and 1, losing Q from the first and crediting F(U)−F(U−Q) to the second preserves H even with unequal shares. Defining the labels by that same measured exchange would make the check circular.

## Molecular comparison to consider before a biological claim

A separate illustrative model takes rates proportional to γ_CMB raised to −α in a preferred microwave-background frame. This frame is an extra physical assumption. For two co-moving standards the leading annual log-ratio amplitude on a circular orbit is |Δα| v_sun v_orbit cos(latitude)/c². Using [Planck table 3](https://www.aanda.org/articles/aa/pdf/2020/09/aa33880-18.pdf#page=7), 369.82 km/s, ecliptic latitude −11.15° and 29.78 km/s gives about 1.20 × 10⁻⁷ for |Δα| = 1.

At 28.413 THz that would mean 3.42 MHz for an exempt SF₆ transition against conventional Cs. [Shelkovnikov et al., pp. 2–3, Fig. 3](https://www.nat.vu.nl/~wimu/Varying-Constants-Papers/Shelkovnikov.pdf) report 487 measurements with hertz-scale scatter across seasons. The extreme model is inconsistent in scale under ordinary signal transfer. This is a retrospective illustration, without a fit or confidence interval. The paper tested mass-ratio drift. The comparison cannot be applied directly to metabolism.

Before any inference freeze the orbital projection, timestamps, beam and laboratory motion, drift and seasonal controls, uncertainty model, injection recovery and held-out replication. Report unresolved degeneracy if the signal cannot be separated from environmental terms. Keep the lattice, the Dirac control and this preferred-frame model distinct.
