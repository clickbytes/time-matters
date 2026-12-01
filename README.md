# HRCM — the relational time of matter

**Current version:** 0.8.0 · **Status:** research programme, not a confirmed theory

HRCM began with the question of whether time is a property of matter rather
than of spacetime. It has grown into a programme that tries to recover time,
space, matter and measurement from a more fundamental structure of relations,
provisionally called *binding*, without a privileged observer. This repository
holds the hypothesis, its history, the computations that check it and the
directions in which it is being developed.

## Read first

| File | Contents |
|---|---|
| [HYPOTHESIS.md](HYPOTHESIS.md) | the current formulation (versioned) |
| [CHANGELOG.md](CHANGELOG.md) | how the hypothesis changed from 0.1 to now |
| [WORKFLOW.md](WORKFLOW.md) | branches, version numbers, registry rules |
| [docs/HRCM_0_1-0_8_full_record.md](docs/HRCM_0_1-0_8_full_record.md) | full record of versions 0.1–0.8 |

## Directions

| Id | Direction | Branch |
|---|---|---|
| D1 | [Duration from change](directions/d1-duration/README.md) | `d1-duration` |
| D2 | [Interacting quantum clocks](directions/d2-quantum-clocks/README.md) | `d2-quantum-clocks` |
| D3 | [What part of time can belong to matter](directions/d3-time-and-matter/README.md) | `d3-time-and-matter` |
| D4 | [When relations look like space](directions/d4-emergent-space/README.md) | `d4-emergent-space` |
| D5 | [Subsystems without a privileged split](directions/d5-subsystems/README.md) | `d5-subsystems` |

## Registry of claims

Every claim of the programme has a permanent id and a status: assumed,
derived, reproduced, computed, reported, open, refuted or withdrawn.

```
uv run python -m hrcm.registry          # summary by direction and status
uv run python -m hrcm.registry --list   # every claim
```

## Computational backend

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
