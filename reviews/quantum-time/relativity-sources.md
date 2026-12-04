# Relativity benchmark for composite quantum clocks

Source review for [issue #32](https://github.com/clickbytes/time-matters/issues/32). This note records a reference model and its scope. It is not a new derivation of universal coupling or a numerical protocol.

## The reference Hamiltonian

Verified against the [full arXiv text of Zych and Brukner, 1502.00971v1](https://arxiv.org/html/1502.00971v1), Sections II–III, equations (1)–(4) and Table I. Write `X` and `P` for the center-of-mass operators, `Phi(X)` for the external Newtonian potential per unit mass, and `I` for the internal identity. The internal Hamiltonians act on a different tensor factor from `X` and `P`.

Equation (3) introduces three test operators, `M_a = m_a I + H_int,a/c^2`, with `a = r, i, g`. The rest operator sets rest evolution, the inertial operator enters the inverse mass in the kinetic term, and the passive gravitational operator multiplies the external potential. In energy units the test Hamiltonian is `M_r c^2 + P^2/(2 M_i) + M_g Phi(X)`. The unnumbered compact test Hamiltonian just before equation (4) omits `c^2` on `M_r` in the preprint; equation (4) and the mass dimensions in equation (3) fix it. The expansion in equation (4) reads

```text
H_test = m_r c^2 + H_int,r + P^2/(2 m_i) + m_g Phi(X)
         - H_int,i P^2/(2 m_i^2 c^2) + H_int,g Phi(X)/c^2.
```

At this order the model tests the weak equivalence principle through `M_i = M_g`, local Lorentz invariance through `H_int,r = H_int,i`, and local position invariance through `H_int,r = H_int,g`. The common-operator benchmark is `M_r = M_i = M_g = m I + H_int/c^2` (equations (1)–(2)), with the unobservable constant rest energy in this fixed-background model chosen consistently with that equality. Agreement of diagonal expectations in rest-energy eigenstates does not establish operator equality on their superpositions.

The part of equation (2) that generates internal evolution is

```text
H_clock = H_int [1 + Phi(X)/c^2 - P^2/(2 m^2 c^2)].
```

The positive potential correction comes from the weight of the internal energy. The negative kinetic correction comes from expanding the inverse inertial mass at fixed momentum. On a localized semiclassical branch with `P ≈ m v` the bracket is the leading proper-time rate `dτ/dt ≈ 1 + Phi(x)/c^2 - v^2/(2 c^2)` in laboratory coordinates. Co-moving calibrated clocks can share this fractional rate without having equal frequencies. For superposed motion the bracket is an operator, not one scalar time for all branches.

This is a low-energy effective description of a massive system in a prescribed weak field and a laboratory frame. It requires `|Phi|/c^2 ≪ 1`, `|P|/(m c) ≪ 1` on the states used, and `|H_int,a|/(m_a c^2) ≪ 1` on the internal sector used. It retains the leading internal-energy couplings, not a complete post-Newtonian center-of-mass Hamiltonian. For an effective point-composite comparison the field should vary little across the composite, or tidal and multipole terms must be controlled separately. There is no active gravitational source equation in this test Hamiltonian.

## Assumptions and what the repository establishes

| Assumption or reference condition | Repository claim | What remains to establish |
|---|---|---|
| The same total internal energy contributes to rest energy, inertia and weight, including energy changes due to binding. | [D1-102](../../directions/d1-duration/weak-pair/README.md) scales all eigenphases by the field in an effective ray Hamiltonian. Rest redshift is then universal by construction, while release-from-rest acceleration differs from the target metric by the factor `Q = w(0) w''(0)` in the study normalization. | Match rest energy and inverse inertia as well as redshift. `Q = 1` tests one bound branch's rest acceleration under that prescription, not equality of the three internal operators. Pair-center ray validity and derivation of a local field update are separate requirements. |
| A local clock's rate couples to energy in the same proportion across kinds of clocks. | [D5-012](../../proofs/D5-012.md) proves a condition for equal fractional shifts in a specified pairwise clock network. | It does not derive the coupling, match inertial response, or supply a gravitational field equation. |
| The metric and matter scales, and where applicable the wave equation, are transformed consistently. | [D3-001](../../proofs/D3-001.md), [D3-002](../../proofs/D3-002.md) and [D3-015](../../proofs/D3-015.md) establish restricted changes of description given the coupling. | Equivalence of descriptions does not derive the coupling from a microscopic model or remove the remaining optical geometry. |
| Use the spatially flat, homogeneous and isotropic FLRW sector with a universal change of matter units. | [D3-006](../../proofs/D3-006.md) derives the Minkowski rewriting and its redshift in that sector. | Neither homogeneity alone nor Weyl-flatness reproduces this rewriting with a scale depending only on cosmic time. |

Refinement at fixed physical scales can test whether a chosen interacting walk converges to this weak-field, slow-motion benchmark. Sending lattice spacing to zero is not itself a low-velocity expansion or a derivation of Lorentz symmetry. Conversely, a relativistic continuum target does not imply exact matching at finite spacing. One matching bound dispersion or redshift law cannot substitute for matching all three couplings on the internal sector, including coherent states. These distinctions keep the proposed comparison in [#14](https://github.com/clickbytes/time-matters/issues/14) separate from a derivation of a general interacting relativistic theory.

## Precise cosmological qualification

In homogeneous and isotropic FLRW spacetime the Weyl tensor vanishes for all `k = 0, ±1`. This gives local conformal flatness, not a global Minkowski description or the removal of spatial curvature by a time-only rescaling. D3-006's specific rewriting takes `k = 0` and `a > 0`, uses conformal time `dη = c dt/a`, and rescales by `Ω = 1/a`. The rescaled metric is Minkowski on the conformal-coordinate domain, while masses and clock frequencies scale by `a` under D3-001. The redshift `1 + z = a_observed/a_emitted` is then a comparison with an evolving local frequency standard. For `k ≠ 0` dividing by `a^2` leaves a static spatial metric of nonzero curvature. A local conformal map to Minkowski in that case is not the same homogeneous matter-scaling prescription. The construction neither determines `a` nor adds a prediction. [Wetterich, arXiv:1303.6878](https://arxiv.org/abs/1303.6878), abstract checked only, is prior context for the change-of-variables idea, not the basis for the precise scope here.

Use the following qualification consistently in [the hypothesis](../../HYPOTHESIS.md) and [the D3 overview](../../directions/d3-time-and-matter/README.md): “In a homogeneous, isotropic, spatially flat FLRW universe, a universal change of units can describe expansion as growth of matter scales on a non-expanding flat background.” This is a scope clarification of what D3-006 proves, not a claim that the strong form holds for gravity generally.
