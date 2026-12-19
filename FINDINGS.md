# Findings register

This append-only register indexes significant findings, with dated evidence and unresolved questions. The detailed source records, reproduction commands and checksums remain authoritative. Corrections and changes of evidence status are added as dated entries. Existing native claims, releases and records retain their own status.

## Native historical records

[Claim registry](registry/), [generated claim index](claims/README.md), [Material Time index](docs/material-time.md), [changelog](CHANGELOG.md). The native `tools/findings.py` exporter derives claim status from the registry; the register also indexes scoped research reviews and numerical reproducibility evidence.

## 2026-12-19 — MG-REL-02 calibration and time intake

- **TM-MG2-01 — REPRODUCED.** The seed-30 discrepancy in calibration-transfer is environment dependent. NumPy 2.2.4/SciPy 1.15.3 gives 70 rather than 68 archived candidates. With locked NumPy 2.5.5/SciPy 1.18.1 all 100 archived rows reproduce, and both configurations give 67/100 wins.
- **TM-MG2-02 — COMPUTED / REPRODUCED.** Shared input probabilities and identical first 20 raw bit-generator draws give 277/327 different binomial and 7/7 differing multinomial counts. The independent trace arithmetic check reconstructs the frequencies; the thresholds agree. This identifies version-dependent distribution sampling rather than physical evidence.
- **TM-MG2-03 — OPEN.** Physical path, speed, phase, gain, losses and absolute calibration are not supplied for a common two-process measurement. Graph growth, diffusion and Hamiltonian parameter are distinct observables.

Evidence: [audit and exact reproduction commands](reviews/middleground-mg2-08-2026-12-19.md), [source manifest](reviews/mg-rel-02-session-01-manifest.json), [source review](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/2cbeb2ccd2e48b80dd60ed3a2625638687d2baf3/docs/material-time/mg-next/MG2-10/READOUT.md). Earlier [MG02 proof review](reviews/middleground-mg02-2026-12-19.md) and [multiband follow-up](reviews/middleground-mg02-multiband-2026-12-19.md) remain available. Full locked numerical pytest run exit 0 with 813 collected, optional skips, and build check passed. Preserve the system-environment failure; next physical question requires independent matched acquisition. Native registry claim statuses remain authoritative.
