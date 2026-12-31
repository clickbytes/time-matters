# MG III / R02c · Electron cooler current as a fixed-boost control

31 December 2026 UTC. [Issue 50](https://github.com/clickbytes/time-matters/issues/50) · Exploratory secondary analysis planned after viewing [Winckler et al., 2009, Table 1](https://www.sciencedirect.com/science/article/pii/S0370269309008296), before computing the contrasts below. No unseen sample and no claim of prospective physical testing. Keep all earlier plans intact.

## Scope

Use the published partial electron-capture (EC) and positron (β⁺) rates of hydrogen-like H and helium-like He promethium-142 at electron cooler currents 50 and 250 mA. These labels concern electronic preparation and cooler settings. The ion-frame conversion uses one nominal γ = 1.43. This is a control for changes between operating conditions. It cannot provide the missing second speed, a delay-law test or independent hardware gain calibration.

## Fixed inputs

Table 1 rates and quoted uncertainties, in inverse seconds. Values were visible before this protocol. Exclude the fully stripped row (no EC electron and only one current) and Table 2 averages (same records). Keep the two channels from a fit correlated in principle.

| mA | State | EC | EC error | β⁺ | β⁺ error | EC share % | Share error in percentage points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 50 | H | 0.0051 | 0.0002 | 0.0127 | 0.0010 | 28.7 | 2.5 |
| 50 | He | 0.0033 | 0.0004 | 0.0132 | 0.0016 | 20.0 | 3.4 |
| 250 | H | 0.0052 | 0.0002 | 0.0126 | 0.0003 | 29.1 | 1.6 |
| 250 | He | 0.0036 | 0.0001 | 0.0141 | 0.0006 | 20.3 | 1.1 |

## Analysis

1. Compute $C_j=(H/He)_{250,j}/(H/He)_{50,j}$ separately for EC and β⁺, then the interaction $I=C_{EC}/C_{β^+}$. A multiplicative current factor common to both charge states cancels separately in each C. I additionally cancels current-dependent factors specific to charge state but shared by channels. A charge-by-channel-by-current effect survives. Compute exact central ratios using the tabulated decimals and report finite-rounding sensitivity by perturbing each quoted rate up to half its last digit in the worst direction. These envelopes are distinct from statistical uncertainty.
2. Check I against a second calculation using the odds from the printed EC shares. Allow half of the last printed percentage digit and compare the rounding envelopes for overlap. Treat the two calculations as dependent.
3. Propagate first-order log uncertainty with the quoted errors treated as marginal standard deviations. Report an independent-input reference and sharp extrema over all positive semidefinite correlation matrices with those diagonals. Repeat for the odds contrast via the printed share errors. Do not assign a p-value or a physical confidence bound from unknown covariance. No test threshold or post-hoc cell selection.
4. Verify invariance to common boost normalization and the above gain transformations. Force a 1% synthetic change in a single EC cell as a positive control. Report if the table cannot distinguish the nominal interaction from unity on the stated diagnostics. Retain the source's fit, charge-state, loss and uncertainty limitations.
