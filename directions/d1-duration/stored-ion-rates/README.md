# Can stored praseodymium and promethium ions distinguish two laws of clock slowing?

**Follow-up D1-092.** This follows D1-085 and assumes the D1-080 mapping for each separate bound. A composite pion or ion needs independent effective-carrier evidence. [Study and reproduction](../../../directions/d1-duration/stored-ion-rates/pion-muon.md).

**D1-085.** Hydrogen-like Pr-140 and Pm-142 each retain one electron. Its capture by the nucleus supplies a clock with a measurable partial decay rate. At the same nominal speed the two rates have been measured accurately enough for a percent-level comparison. D1-080 would require sensitivity to a few parts in ten million or better for this pair.

## What the experiments measured

Separate many-ion runs tracked both the parent population and the growth of the daughter population. This separates electron capture from positron emission and losses from the ring. The published columns multiply the laboratory rates by the same nominal Lorentz factor, 1.43. It cancels in the Pm/Pr ratio. [Pr-140, Table I](https://doi.org/10.1103/PhysRevLett.99.262501) and [Pm-142, Table 2, averaged over cooler currents](https://www.sciencedirect.com/science/article/pii/S0370269309008296).

| Hydrogen-like ion | Published electron-capture rate in ion frame (s⁻¹) | Relative uncertainty |
|---|---:|---:|
| Pr-140 | 0.00219 ± 0.00006 | 2.74% |
| Pm-142 | 0.0051 ± 0.0001 | 1.96% |

The moving Pm/Pr rate ratio is **2.329 ± 0.078**, taking the quoted rate errors as independent and propagating them to first order. Its fractional uncertainty is 0.03369. Even perfect positive correlation of the quoted errors would give 0.00779 in this calculation. The nominal speed match suffices for this estimate. A precision test would also need the difference in mean speeds between runs.

Single-ion runs at the same nominal speed provide another check of provenance. Their full-window exponential slopes are 0.0014(10) and 0.0170(9) s⁻¹ in the laboratory for Pr and Pm. Those slopes include all disappearance channels. Using the fitted modulation period as a clock would also be unwarranted: a later Pm experiment with about 9,000 decays found a modulation compatible with zero. [Single-ion fits, Table 2](https://www.iris.unict.it/retrieve/dfe4d227-36b2-bb0a-e053-d805fe0a78d9/pub48.pdf) and [Pm replication](https://arxiv.org/abs/1907.06920).

## The comparison that would measure a common time

Write $Q(v)=\lambda_{\rm Pm}(v)/\lambda_{\rm Pr}(v)$ for the ratio of partial electron-capture rates. Universal slowing gives $K=Q(v)/Q(0)=1$ for any rest rates. The same test can use an independently measured $Q(v_2)$ at a second speed and the same charge and internal states. Substituting the two published, Lorentz-converted columns as rest rates forces $K=1$ algebraically. Substituting neutral atoms changes the processes: the measured H-like/He-like rate ratios alone are 1.49(8) and 1.44(6) for Pr and Pm.

A targeted search for the two H-like ions in traps, at rest and at a second ring energy located the ring measurements above. The two Pm cooler currents change the loss rate at one speed. None of the sources checked supplies an independent second column for both species. Therefore these data provide no measured value or confidence interval for $K$.

## Sensitivity under the two walk models

Take the measured lithium benchmark $\epsilon=2.3\times10^{-9}$ at $\beta_L=0.338$ as the reference amplitude, as in D1-080 and D1-083. Assume the same step for all species, treat each composite ion as a single carrier, and approximate their rest energies by their mass numbers times a common unit. Write $g(v)=\gamma^2-1$. To leading order at the lithium tolerance, the Pm/Pr cross-ratio shift is

$$K-1 \simeq s\,\epsilon\,\frac{g(v)}{g(v_L)}
\left[(142/7)^n-(140/7)^n\right].$$

Here $(s,n)=(-1,2)$ for the single-step walk or $(+1,1)$ for the positive fixed-coin split-step regime of D1-080. Smaller step amplitudes can give shifts arbitrarily close to zero. The lithium precision sets a conditional scale, with no joint confidence level assigned. [Lithium experiment](https://doi.org/10.1103/PhysRevLett.113.120405) and [model derivation](../two-readings/README.md).

| Model at the lithium benchmark | Estimated shift at γ = 1.43 | Moving-ratio uncertainty / magnitude of shift |
|---|---:|---:|
| Single step | −2.14 × 10⁻⁷ | 1.57 × 10⁵ |
| Split step | +5.32 × 10⁻⁹ | 6.33 × 10⁶ |

The regression checks these estimates against the exact single-step rate and the exact split-step rate for the three published coin angles. The factors in the last column assume an ideal rest calibration and independent published errors.

## Decision and next measurement

Close the sensitivity assessment for this pair. Even an exact rest ratio would leave the published moving rates far too uncertain to distinguish the two models on this scale. The result concerns the reach of these measurements. The universality of clock slowing and the choice of carrier energy for a composite (D1-073) remain open.

Screen other pairs first for **both** independent reference rates and the uncertainty on the moving ratio. Rank them by that uncertainty divided by the lithium-scaled shift, accounting for the difference in mass and in boost between conditions. A pair with a ratio near or below one at the benchmark merits a full analysis of calibration and covariance. The independent mathematical alternative is the range-two local walk of D1-077.

Reproduce from the repository root with `uv run --locked pytest tests/test_stored_ion_rates.py`.
