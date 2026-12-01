# HRCM — the relational time of matter

**Current version:** 0.10.7 · **Status:** research programme, not a confirmed theory

HRCM began with the question of whether time is a property of matter rather
than of spacetime. It has grown into a programme that tries to recover time,
space, matter and measurement from a more fundamental structure of relations,
provisionally called *binding*, without a privileged observer. This repository
holds the hypothesis, its history, the computations that check it and the
directions in which it is being developed.

The founding question now has an answer within general relativity: the rate of
clocks can be assigned to matter, the causal structure cannot. See
[HYPOTHESIS.md](HYPOTHESIS.md).

## Read first

| File | Contents |
|---|---|
| [HYPOTHESIS.md](HYPOTHESIS.md) | the current formulation (versioned) |
| [CHANGELOG.md](CHANGELOG.md) | how the hypothesis changed from 0.1 to now |
| [WORKFLOW.md](WORKFLOW.md) | branches, version numbers, registry rules |
| [proofs/](proofs/README.md) | written proofs, one file per claim |
| [paper/draft.md](paper/draft.md) | first draft of a paper from the results on units and on clock networks |
| [Phase and survival](directions/d1-duration/phase-survival/README.md) | moving excitation, three proofs and reproducible computations |
| [Selecting the coupling](directions/d1-duration/mode-spectroscopy/README.md) | resolved spectral lines, parent weights and held-out moving survival |
| [reviews/](reviews/0.9.7.md) | records of the reviewing iterations |
| [docs/HRCM_0_1-0_8_full_record.md](docs/HRCM_0_1-0_8_full_record.md) | full record of versions 0.1–0.8 |

## Directions

| Id | Direction | State | Branch |
|---|---|---|---|
| D5 | [Reference clocks and subsystems](directions/d5-subsystems/README.md) | active; its questions are answered | `d5-subsystems` |
| D1 | [Duration from change](directions/d1-duration/README.md) | active; survival inference with unresolved modes is open (D1-017) | `d1-duration` |
| D3 | [What part of time can belong to matter](directions/d3-time-and-matter/README.md) | completed | `d3-time-and-matter` |
| D4 | [When relations look like space](directions/d4-emergent-space/README.md) | parked | `d4-emergent-space` |
| D2 | [Interacting quantum clocks](directions/d2-quantum-clocks/README.md) | closed | tag `closed/d2-quantum-clocks` |

## Registry of claims

Every claim of the programme has a permanent id and a status: assumed,
derived, checked, reproduced, computed, reported, open, answered, refuted or withdrawn.
"Derived" means a written proof is in `proofs/`; "checked" means tests only.

```
uv run python -m hrcm.registry          # summary by direction and status
uv run python -m hrcm.registry --list   # every claim
```

## Computational backend

The [finite-count study](directions/d1-duration/finite-counts/README.md)
tests how sharply calibration data constrain a moving half-survival time.
The [pair-kernel study](directions/d1-duration/pair-certificate/README.md)
narrows the seven-band crossing interval to 220–347 from the same measurements.
The [witness search](directions/d1-duration/spectral-witnesses/README.md)
finds two count-compatible spectra with crossings twelve steps apart.

The [unresolved survival study](directions/d1-duration/unresolved-survival.md)
documents the finite-data interval implemented in `hrcm.survival_interval`.

```
uv sync                 # environment in .venv (numpy, scipy, sympy, pytest)
uv run pytest           # all tests, including the registry check
uv sync --group plot    # adds matplotlib
```

| Module | Contents | Archive version |
|---|---|---|
| `hrcm.reference` | standard-physics targets: Schwarzschild lapse, Tolman factor, light deflection (PPN), Compton frequency | 0.1–0.4 |
| `hrcm.clocks` | networks of two-level clocks, Page–Wootters history states, contrast, many-source limit, GHZ | 0.3 |
| `hrcm.jacobi` | duration reconstructed from Jacobi's principle, coupled state/binding pair | 0.5, 0.7 |
| `hrcm.lattice` | Green's functions of periodic lattices, dispersion, uniform ball | 0.3, 0.5, 0.7 |
| `hrcm.graphs` | degree-6 graph families, distances, short cycles, graph Poisson equation | 0.6, 0.7 |
| `hrcm.symbolic` | symbolic derivations: static vacuum equations, photon sphere, Ignatowski transformations | 0.3–0.7 |
| `hrcm.readings` | readings of a clock network: relative readings, their group, elementary flips, states and operators in a reading, tunnelling | D5 |
| `hrcm.subclocks` | the duration a subsystem reads from its own path, its rate relative to the whole | D1 |
| `hrcm.survival` | spectral calculation of moving-parent survival, phase prediction and finite-time error bound | D1 / archive 0.30–0.35 |
| `hrcm.spectroscopy` | resolved-mode spacings, coupling discrimination and rest-spectrum weight inversion | D1 |
| `hrcm.conformal` | change of units: Weyl tensor, optical metric, mass-gradient acceleration, Sagnac one-form, light deflection in a medium | D3 |
| `hrcm.registry` | loading, validating and summarising the registry of claims | — |

Each module implements one concrete model and states in its header what it
assumes and what it does not derive.

### Reproduction notes

The archive did not record some details. These were recovered while reproducing it:

- coupled pair of 0.7: `x(0) = 0.3`, `x'(0) = 0.2`, `b(0) = b0`, `b'(0) = 0`, horizon `T = 40`;
- uniform ball of 0.3: shells of equal thickness out to radius `10a`, exact value imposed at the outer face;
- lattices of 0.5: field strength taken as a central difference along an axis;
- graphs of 0.7: triangular and cubic lattices with periodic boundaries.

Random rewired graphs agree with the archive only statistically, because the seed is unknown.

## Source documents

- `docs/HRCM_0_1-0_8_full_record.md` — the archive in English; the working reference.
- `docs/HRCM_0_1-0_8_pelne_opracowanie.md` — the Polish original, kept unchanged as the source of record.

## Licence

Copyright © 2026 Paweł Potępa.

| What | Licence | Text |
|---|---|---|
| Text: all `*.md` files, `docs/`, `directions/`, `proofs/`, `paper/`, `reviews/`, `registry/` | Creative Commons Attribution 4.0 International (CC BY 4.0) | [LICENSES/CC-BY-4.0.txt](LICENSES/CC-BY-4.0.txt) |
| Code and configuration: `src/`, `tests/`, `tools/`, `pyproject.toml`, `.github/` | MIT | [LICENSES/MIT.txt](LICENSES/MIT.txt) |
