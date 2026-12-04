# Reproducing the analyses

[Restricted locality](../directions/d1-duration/local-product/README.md), D1-127, is an analytic proof with exact symbolic evidence: `context D1-127` and `check D1-127`. It has no artificial CSV replay. The [programme handover](../reviews/quantum-time/source-proposal.md) links all four studies and their limits.

[Persistent records](../directions/d5-subsystems/records/README.md), D5-014, provides `context D5-014` and `check D5-014 --release` for fixed calibrations, matched conditional channels and independent observation verification.

[Clock agreement](../directions/d5-subsystems/clock-agreement/README.md), D5-013, has `context D5-013` and `check D5-013 --release` recipes for all three tables and an independent fresh-data verifier.

The [finite-range pair study](../directions/d1-duration/ranged-pair/README.md)
has three independently sealed methods and explicit unresolved decisions.
Run `uv run --locked context D1-126` or `uv run --locked check D1-126 --release`
for the complete four-table replay and independent verifier.

The [simulation audit from the first studies through 0.10.39](simulation-audit.md)
lists which historical programs survive, which outputs agree on replay and
where an original study can only be reconstructed from its description.

The [finite-count study](../directions/d1-duration/finite-counts/README.md)
tests how sharply calibration data constrain a moving half-survival time.
The [pair-kernel study](../directions/d1-duration/pair-certificate/README.md)
narrows the seven-band crossing interval to 220–347 from the same measurements.
The [witness search](../directions/d1-duration/spectral-witnesses/README.md)
finds two count-compatible spectra with crossings twelve steps apart.

The [unresolved survival study](../directions/d1-duration/unresolved-survival.md)
documents the finite-data interval implemented in `hrcm.survival_interval`.

```
uv sync                 # environment in .venv (numpy, scipy, sympy, pytest)
uv run pytest           # all tests, including the registry check
uv sync --group plot    # adds matplotlib
```

### Reproduce a study

Run the commands from the repository root with the locked environment.

| Question | Command | Evidence |
|---|---|---|
| [D1-102 — A field that scales the whole step makes the red shift universal and leaves free fall to the inertia of the binding](../directions/d1-duration/weak-pair/README.md) | `uv run --locked check D1-102` | [Note](../directions/d1-duration/weak-pair/README.md) |
| [D1-101 — A weakly bound pair also falls with a deviation of first order in the step, proportional to the contact phase](../directions/d1-duration/weak-pair/README.md) | `uv run --locked check D1-101` | [Protocol](../directions/d1-duration/weak-pair/protocol.md) |
| [D1-100 — A contact-bound pair falls by none of the readings of a composite carrier, with a deviation of first order in the step](../directions/d1-duration/composite-fall/README.md) | `uv run --locked check D1-100` | [Protocol](../directions/d1-duration/composite-fall/protocol.md) |
| [D3-015 — For one quantum particle the change of units is exact when its wave equation is conformally covariant](../directions/d3-time-and-matter/quantum-units/README.md) | `uv run --locked check D3-015` | [Proof](../proofs/D3-015.md) |
| [D1-099 — The time carried by matter as a fifth coordinate: a common time is the absence of independent spreading in it](../directions/d1-duration/fifth-coordinate/README.md) | `uv run --locked check D1-099` | [Proof](../proofs/D1-099.md) |
| [D1-097 — In a field that scales the gap, the red shift is universal and free fall is not](../directions/d1-duration/free-fall/README.md) | `uv run --locked check D1-097` | [Proof](../proofs/D1-097.md) |
| [D3-013 — Marker banks needed to identify a duration, and the error with too few](../directions/d3-time-and-matter/marker-identifiability/README.md) | `uv run --locked check D3-013` | [Proof](../proofs/D3-013.md) |
| [D3-012 — A third activity shifts the two-bank duration reading from 32 to 36](../directions/d3-time-and-matter/third-activity/README.md) | `uv run --locked check D3-012 --release` | [Counts and intervals](../directions/d3-time-and-matter/third-activity/results.csv) |
| [D3-010 — Two calibrated marker populations identify active duration](../directions/d3-time-and-matter/trace-clocks/README.md) | `uv run --locked python directions/d3-time-and-matter/trace-clocks/reproduce.py` | [History statistics](../directions/d3-time-and-matter/trace-clocks/results.csv) |
| [D1-094 — A fourth bound boson can increase the disagreement between two probes](../directions/d1-duration/boson-probes/README.md) | `uv run --locked python directions/d1-duration/boson-probes/reproduce.py` | [Speed decisions](../directions/d1-duration/boson-probes/decisions.csv) |
| [D1-093 — A matched journey clock can miss the rest survival prediction](../directions/d1-duration/matched-journeys/README.md) | `uv run --locked --group plot python directions/d1-duration/matched-journeys/reproduce.py` | [Pair comparisons](../directions/d1-duration/matched-journeys/pairs.csv) |
| Earth-source free-fall contrasts bound both passive composition couplings | `uv run --locked python -m hrcm.fall_composition` | [ARC-105](../directions/d3-time-and-matter/fall-composition.md) |
| Separate time-dilation bounds from primary pion and muon data | `uv run --locked python -m hrcm.flight_dilation` | [D1-092](../directions/d1-duration/stored-ion-rates/pion-muon.md) |
| A slow coin gradient changes motion and the carried phase | `uv run --locked python -m hrcm.gradient_walk` | [D1-091](../directions/d1-duration/rate-and-inertia/field.md) |
| A contact-bound carrier is not determined by one rest phase | `uv run --locked python -m hrcm.contact_pair` | [D1-090](../directions/d1-duration/common-time/contact-pair.md) |
| Exact common time fails for selected higher-range local walks | `uv run --locked python -m hrcm.local_common_time` | [D1-089](../proofs/D1-089.md) |
| Finite-count bounds on the calibrated step share | `uv run --locked python directions/d1-duration/weighted-trigger/estimate_share.py` | [D1-088](../directions/d1-duration/weighted-trigger/share.md) |
| A fixed Fourier clock approximates the D1-056 rest decay | `uv run --locked python -m hrcm.decay_clock` | [D1-087](../directions/d1-duration/fixed-clock/decay.md) |
| Does one finite clock serve both resting probes? | `uv run --locked python -m hrcm.clock_transfer` | [Parameters, exact-stationarity control and tick errors](../directions/d1-duration/fixed-clock/README.md) |
| Can the GSI electron-capture pair test a common time? | `uv run --locked pytest tests/test_stored_ion_rates.py` | [Published inputs, error propagation and lithium-scaled sensitivity](../directions/d1-duration/stored-ion-rates/README.md) |
| What does the literature give for the two readings, and which lattice step has an exactly common time? | `uv run --locked pytest tests/test_dispersion.py` | [Literature note, proofs and the table of published tests](../directions/d1-duration/literature-common-time/README.md) |
| What do the two readings of a common time give: exact, and as far as measured? | `uv run --locked pytest tests/test_dispersion.py` | [Proof for two bands, and the two laws of deviation](../directions/d1-duration/two-readings/README.md) |
| Does another walk give all rest phases one limiting speed, and one time? | `uv run --locked python directions/d1-duration/all-gaps/reproduce.py` | [Proofs, the split-step table and the two-band condition](../directions/d1-duration/all-gaps/README.md) |
| Do the processes of the walk share a common time, and what do two measurements say when read through one step? | `uv run --locked python directions/d1-duration/common-time/reproduce.py` | [Proofs, matrices of rates, rates read from returns and the two measurements](../directions/d1-duration/common-time/README.md) |
| Do the exact results reported in archive 0.36–0.67 hold when recomputed from their definitions? | `uv run --locked pytest tests/test_archive_checks.py tests/test_sources.py` | [Intake note with the seventeen recomputed results](../reviews/0.10.24.md) and the [guide to the sources](../docs/README.md) |
| Is the rate of a carried process tied to the inertia of its internal energy? | `uv run --locked python directions/d1-duration/rate-and-inertia/reproduce.py` | [Proof, weighing by packets against timing by returns, and three measurements](../directions/d1-duration/rate-and-inertia/README.md) |
| Is the rate of a carried process the binding of the two directions of motion, and which coupling does that select? | `uv run --locked python directions/d1-duration/binding-rate/reproduce.py` | [Proofs, the direction vector, rest data for other coupling operators and the share on the step](../directions/d1-duration/binding-rate/README.md) |
| Can decay and its lengthening be read from one stationary state, with no succession of states? | `uv run --locked python directions/d1-duration/stationary-state/reproduce.py` | [Proofs, half-distances of beams and a pulse summed over its history](../directions/d1-duration/stationary-state/README.md) |
| What does a history fix once the labels of its states are removed? | `uv run --locked python directions/d1-duration/unlabelled-history/reproduce.py` | [Proofs, a reordered shuffle and the relation between two processes](../directions/d1-duration/unlabelled-history/README.md) |
| Does a requirement select the coupling, and which Lorentz factor does the simulated lifetime follow? | `uv run --locked python directions/d1-duration/coupling-selection/reproduce.py` | [Proofs, two tables and a measured lifetime](../directions/d1-duration/coupling-selection/README.md) |
| Does using the delay histogram resolve the 17 previous overlap cases? | `uv run --locked python directions/d1-duration/weighted-trigger/reproduce.py` | [Paired records, independent validation and proof](../directions/d1-duration/weighted-trigger/README.md) |
| Can the moving couplings be distinguished when the same calibrated trigger times both experiments? | `uv run --locked python directions/d1-duration/oscillator-clock/reproduce.py` | [Protocol, prediction bounds and all 56 records](../directions/d1-duration/oscillator-clock/README.md) |
| Can the moving couplings be distinguished with finite clock resolution? | `uv run --locked python directions/d1-duration/clock-window/reproduce.py` | [Protocol and decision probabilities](../directions/d1-duration/clock-window/README.md) |
| Does independent reconstruction reproduce the enclosure, and do the couplings predict different return probabilities? | `uv run --locked python directions/d1-duration/coupling-review/reproduce.py --broad` | [Independent implementation](../directions/d1-duration/coupling-review/README.md) |
| What range follows from every compatible warp and tilt on the failure record? | `uv run --locked python directions/d1-duration/continuous-cells/reproduce.py` | [Cell bounds and witnesses](../directions/d1-duration/continuous-cells/README.md) |
| Does the interval cover true lifetimes between grid points? | `uv run --locked python directions/d1-duration/off-grid/reproduce.py` | [Matched comparison and counterexample](../directions/d1-duration/off-grid/README.md) |
| Does splitting the moving budget between two times improve resolution? | `uv run --locked python directions/d1-duration/split-readout/reproduce.py` | [Joint count analysis](../directions/d1-duration/split-readout/README.md) |
| Does step 538 retain its advantage on fresh count records? | `uv run --locked python directions/d1-duration/calibration-transfer/reproduce.py` | [Protocol and paired results](../directions/d1-duration/calibration-transfer/README.md) |
| How often does one moving readout halve the crossing interval? | `uv run --locked python directions/d1-duration/moving-readout/reproduce.py` | [Count inversion](../directions/d1-duration/moving-readout/README.md) |
| When does a phase prediction agree with parent survival? | `uv run --locked python directions/d1-duration/phase-survival/reproduce.py` | [Phase and survival](../directions/d1-duration/phase-survival/README.md) |
| Can two spectra fit the same counts and cross at different steps? | `uv run --locked python directions/d1-duration/spectral-witnesses/reproduce.py` | [Witnesses and residuals](../directions/d1-duration/spectral-witnesses/README.md) |
| What crossing interval follows from seven bands? | `uv run --locked python directions/d1-duration/pair-certificate/reproduce.py` | [Continuum enclosure](../proofs/D1-026.md) |
| How many preparations suffice for a finite-count interval? | `uv run --locked python directions/d1-duration/finite-counts/reproduce.py` | [Study and saved counts](../directions/d1-duration/finite-counts/README.md) |
| Can a narrow resonance certify survival with a broad product band? | `uv run --locked python directions/d1-duration/tail_experiment.py` | [Calibration, tail-weight assumptions and D1-021 results](../directions/d1-duration/spectral-tails.md) |
| Which coupling fits resolved modes? | `uv run --locked python directions/d1-duration/mode-spectroscopy/reproduce.py` | [Mode spectroscopy](../directions/d1-duration/mode-spectroscopy/README.md) |

### Computational modules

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
| `hrcm.dilation` | group velocity and limiting speed of the walk, the family of couplings spanned by its two models, deformed boosts, the gap allowed by a measured lifetime | D1 |
| `hrcm.histories` | unlabelled histories: transition probabilities, orderings with one step size, states of carried processes, path lengths | D1 |
| `hrcm.stationary` | stationary states of the walk on a line: the step in position form, beams, parent weight along a beam, decay length, transfer matrix along sites | D1 |
| `hrcm.binding` | expectations on the direction register, rates of processes coupled through any operator on it, returns for such couplings, amplitudes split by the number of turns, the share on the step | D1 |
| `hrcm.inertia` | fibre energies, rates and group velocities on the line of couplings for the walk and its Dirac control, packets on one branch and their centroids | D1 |
| `hrcm.common_time` | matrices of rates, their minors, cross ratios and singular values for one carrier and for carriers of different gaps; rates read from the returns of a two-level process; a measured agreement turned into a bound on a common step | D1 |
| `hrcm.dispersion` | families of dispersions over momentum and rest phase: the determinant whose vanishing is a common time for all rest phases, the split-step walk with its speed, rate and limiting speed, and the condition for two-band families | D1 |
| `hrcm.conformal` | change of units: Weyl tensor, optical metric, mass-gradient acceleration, Sagnac one-form, light deflection in a medium | D3 |
| `hrcm.archive_checks` | independent recomputation of exact results of the archive: consistent processes and their copies, measures of histories, positive maps, order dimension, the tensor kinetic term, a level coupled to a band, a protected constraint, records and entropy, cubic graphs, square ice, created excitations, free fall of atoms | archive 0.36–0.67 |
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

For archive 0.36–0.65 the scripts are embedded in the
[continuation of the archive](../docs/HRCM_0_36-0_65_pelne_archiwum_prac.md).
The 0.10.24 intake used the following conventions for its independent
checks through archive 0.67. The later [simulation audit](simulation-audit.md)
also ran the embedded scripts.

- processes of 0.42 and 0.47: a two-bit value is `2 * first + second`, and the joint operations are the 24 permutations of the four values at each party;
- cubic graphs of 0.57: a graph weighs `trees ** (-n / 2)`, and the cubes are the connected bipartite graphs;
- toric code of 0.54: the share of violated constraints is the ground-state mean of `(4 - sum of stars) / 8`;
- square ice of 0.59: a transfer matrix between rows of vertical arrows;
- free fall of 0.66: atomic masses to six decimals as quoted by the source, and 931.494 MeV per atomic mass unit.

The operators of 0.37 are checked with gates chosen in the test, because the archive's figures belong to its own gates.
