# Material time — the two-speed ion audit

Proposed work · 2026-12-17 · time-matters

[Shared protocol and project map](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/material-time.md) · [Tracking issue #50](https://github.com/clickbytes/time-matters/issues/50)

## R01–R03 · Reconstruct the four observations

Start with [D1-085](../directions/d1-duration/stored-ion-rates/README.md) and [D1-092](../directions/d1-duration/stored-ion-rates/pion-muon.md). Extract the electron-capture partial rates for hydrogen-like Pm-142 (A) and Pr-140 (B). Keep parent and daughter fits, cooler current and losses separate.

| Nominal boost | A | B | Eligibility |
| --- | --- | --- | --- |
| γ = 1.43 | Published, corrected | Published, corrected | Common nominal multiplier cancels in A/B. Check differences between runs. |
| Second distinct boost | Missing in this comparison | Missing in this comparison | Leave K unavailable. |

Reject a neutral atom or a rest value inferred by correcting the same run as an independent cell. Verify any second pair against the original tables. Record uncorrected laboratory rates where available and the shared covariance. Use the pion and muon studies for separate calibrations only.

## Decision

Freeze matching tolerances and the composite interpretation before fitting. Return either a four-cell log contrast with an uncertainty budget or a list of missing inputs. D1-080 needs a justified mapping to each composite carrier. A common residual requires independent kinematics. Keep D1-068 and D1-127 within their model assumptions. No claim or release follows from this proposal.


## Material Time checkpoint MT-2026-12-18

**Status: exploratory research and handoff, not a promoted empirical claim.** Source snapshot: [STO @ 9e19539](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/9e1953938ad36d70dc777232de540513f7872fb1); [live programme index](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/material-time.md).

| Shared finding | Evidence and limitation |
| --- | --- |
| Differential-clock contrast K | [40/40 synthetic checks](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/pilot-results.md); a physical channel offset and uncalibrated differential gain are indistinguishable. A common time factor cancels from K. |
| Branching rates | [Synthetic mixed-state example](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/branching-results.md), K≈1.0153 under the SR null due to selection/loss; single-state hazard assumptions matter. |
| Collider acceptance | [80 million generated synthetic events](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/collider-results.md); matched correction recovered injected effects in the specified toy model; real detector performance is not inferred. |
| NA62 and alternatives | [Kaon screen](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/kaon-anomaly-screen.md), [LEP/LHCb data plan](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/particle-scale-data.md); no event-level data acquired or new anomaly established. |
| Scale extension | [Clock design](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/scale-and-clock-design.md), [moving OH− molecules](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/9e1953938ad36d70dc777232de540513f7872fb1/docs/material-time/molecular-beams.md); internal-state rates measured, but unmatched boost/conditions and insufficient precision. |

All four STO scripts were rerun with identical JSON output in the same environment; remote CI did not execute test steps. Neither local repeatability nor reuse in this project counts as independent validation. No empirical universality bound, biological exemption from relativity, or change of accepted physics follows.

### Local implications and next action

D1-085 remains a one-boost comparison; no second eligible Pm/Pr pair was acquired. The NA62 2024 thesis fit (11.28 ± 0.25 ns versus stopped 12.380 ± 0.016 ns) is an exploratory lead, not a collaboration lifetime result; a residual efficiency gradient of −1.733e−4 per metre is exactly degenerate with that fitted slope. R01–R03 next: request event-level path, independently measured momentum, exposure and detector efficiencies; reconstruct the pion/kaon/muon baselines and add the two-ring OH− measurements (10/60 keV, 145 ± 28 / 193 ± 7 s) as **intrinsic lifetime fits**, not independent boost cells. Preserve charge/ionization and thermal state. Track the existing [ion audit #50](https://github.com/clickbytes/time-matters/issues/50); publish missing cells explicitly.

### Maintenance and provenance

At each local research handoff, compare the pinned checkpoint above with the live programme index. For a changed upstream result, record its immutable revision, evidence status, shared data roots, local applicability, affected assumptions and next test in this document or the project's canonical records. Keep prior checkpoints and negative results. If no local consequence exists, explicitly record that disposition rather than importing a claim. Use reviewed PRs; do not silently change dependency pins or accepted claims. The live link is a discovery path, not evidence that local synchronization has run automatically.


## Checkpoint MT-2026-12-18-R2 — source data and independent calibration

Pinned source revision [5f8afc7c515d](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/tree/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time). [Actual data audit](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/readout.md) · [ALICE and nuclear scan design](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/followup.md) · [Molecular/nuclear/quantum bridge](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/bridge-clock-readout.md).

- Xe-124 RDDS: published summary reprofit gives one upstream flight-length scale, not two independent boost lifetimes; models with and without dilation cannot be distinguished from these data. Two-setting ideal Fisher/simulation design shows independent calibration is essential.
- Th-229: actual 2026 figure-source downloads, four clock-stability fits reproduced; fluorescence lifetime estimates depend on fit method/window; no boost contrast.
- CERN: LHCb educational ROOT has 91,583 candidates and four populated branches. Cut-sensitive diagnostics are not lifetime anomalies. ALICE V0 archive has 287 event directories and 346 V0 records, including 37 repeated fingerprints; full daughter momenta available but primary vertex and response absent. Neither file supports an unbiased boost test.
- Sr2 molecular vibration and Th nuclear clocks motivate matched-worldline tests; synthetic transport rank and quantum composite dispersion clarify differential sensitivity and coherence, not an observed deviation from SR or biological exemption.

**Local disposition:** Add Xe-124 RDDS upstream scan, Bi-209 two charge-state observations, and independent Th-229 fluorescence and clock fits to the acquisition ledger; mark ALICE/LHCb educational samples ineligible for a boost exponent. D1-085 remains unmatched.

**Evidence status:** retrospective source/educational data checks and deterministic synthetic calculations; no accepted physical claim, release, dependency pin or canonical proof promotion. Reproduction in one environment is not independent replication. Prior checkpoint retained.


## MT-2026-12-18-R3 — calibrated geometry and selection audit

Source: [R13–R21 extended readout](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/545dab93765a710af8dbdcfac20875a67e86f2d2/docs/material-time/hour-data-audit/geometry-extended-readout.md) (immutable evidence revision `545dab93765a710af8dbdcfac20875a67e86f2d2`).

- LHCb educational record 400: 175 files / 5,250 events; full reconstructed momentum and production/decay display positions. A pooled plain joint mass/time model gives 619 fs versus 428 fs with a hypothetical logistic acceptance; PDG reference approximately 410 fs. The latter is not a calibrated detector correction. Velocity remains inferred from momentum and the relativistic mass relation.
- In 512 synthetic histograms, omitted selection caused 100% nominal rejection under the selected logistic simulation; matched logistic fit gave about 5.5%, while an unmodeled mixture still miscalibrates inference. This is a synthetic negative control, not a measured anomaly.
- Direct two-detector ion time-of-flight at moderate boost is a stronger route than high-gamma inferred speed. Require independent speed, synchronized timing, cause-labeled decay/loss or ground-state controls, calibrated efficiency, held-out checks and pre-registered null/alternative tests.
- Status: retrospective educational audit, literature and prospective synthetic design only. No accepted violation of special relativity, no biological ageing exemption and no cosmological correction established.

**Local disposition:** Prioritize a direct two-TOF speed measurement on the same isotope/state in two moderate-beta settings; independently calibrate losses and clocks. Do not use p/E as independent beta.

## MIDDLEGROUND MG02 — independent local audit (2026-12-19)

[Common-rate and clock identifiability review](../reviews/middleground-mg02-2026-12-19.md) reproduces the scoped D1-074/082/127 argument, independently checks the conditional analytic strip candidate on issue #45, and reproduces the conformal-density, path, shell and calibration-rank counterexamples. Focused native tests passed (39), with the full native release gate not executed. The general D1-077 question and independently calibrated two-speed acquisition remain open. No claim status or release changes are made by this review.

[Deferred multiband and pencil audit](../reviews/middleground-mg02-multiband-2026-12-19.md) independently verifies the two candidate periodic-spectrum obstructions under explicit branch and derivative-limit assumptions. It also reproduces the conformal clock/volume synthetic design and finds two very weakly identified temporal directions away from the zero baseline. D1-077 and actual material-clock calibration remain open.

### Authorized intake boundary (2026-12-19)

The MIDDLEGROUND source evidence snapshot is `SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time/mg-evidence-manifest-2026-12-19.json` SHA-256 `9fbd67941f208ea970d08d7e19976967dc17001b9893fd9250a0f9033075b7b6`. The relevant native reviews are linked above. Preserve the seed-30 calibration-transfer mismatch and the still-open independent path/gain/volume calibration gate. No graph update index, spectral gap or phenomenological rate is promoted as physical time.

## MIDDLEGROUND II MG2-08

[Calibration-transfer version audit and identifiability](../reviews/middleground-mg2-08-2026-12-19.md). The seed-30 archive and all remaining archived rows reproduce with the locked numerical dependencies. The system numerical environment gives a different seed-30 observation sample and six changed grid memberships. Both environments return 67 wins in 100 eligible cases. The native targeted test passes with locked dependencies, while physical calibration and full-suite verification remain open.

**Publication verification:** the full Time Matters pytest suite subsequently completed with exit code 0 (813 collected, optional skips) using isolated locked numerical dependencies, and the native documentation build check passed. The archive's environment dependence remains documented.

[Permanent findings register](../FINDINGS.md) indexes the native registry and cumulative research reviews with provenance.


## NEXT-96 source intake — 2026-12-20

[TM-NEXT96-2026-12-20](../reviews/middleground-next96-2026-12-20.md) records the scoped source results and proposed discriminating test. Native claim status and gate accounting remain as previously recorded.

## MG III / R02 · 2026-12-31

[Readout swaps, smooth drift and the missing calibration](../reviews/mg3-clock/README.md) gives exact prospective schedules and controls for [issue 50](https://github.com/clickbytes/time-matters/issues/50). D1-085 still lacks an independent second matched ratio. D1-092 supplies separate calibration cases. A bias following the carrier before the switch remains indistinguishable from a physical speed effect without bounded transfer from an independent reference. The next acquisition needs a test of that transfer, alongside matching of speeds, preparations and loss controls.

The [promethium-142 cooler control](../reviews/mg3-clock/CURRENT.md) compares electron capture to positron emission across two charge states and two currents at one nominal boost. The interaction from the printed rates is 1.00629, with unity already inside the rounding envelope. The full covariance of the fitted channels is missing.
