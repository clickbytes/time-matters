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
