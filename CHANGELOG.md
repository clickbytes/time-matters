# Changelog of the hypothesis

Versions number the **hypothesis**, not the code; the rules are in
[WORKFLOW.md](WORKFLOW.md). Every released version has a git tag `hrcm-X.Y.Z` on `main`.
Entries for 0.1–0.8 summarise the archive in `docs/`; they predate the repository
and have no tags.

## Unreleased

- **Sibling repositories as submodules ([#40](https://github.com/clickbytes/time-matters/issues/40)).** SPECIAL-THEORY-OF-OBJECTIVITY, mass-confusion, SEED, time-matters-paradox-studies, dessert and quasars are git submodules under `related/`, read-only here and fetched one level deep; WORKFLOW.md gives the relation of each to this programme. Tests, the generated pages, the book and CI do not read them. Nothing changes in the hypothesis.

## 0.10.66 — 2026-12-04

- **Exact restricted-locality exclusion ([#16](https://github.com/clickbytes/time-matters/issues/16), D1-127).** Two independently sealed proofs and exact symbolic checks exclude every coefficient tuple of the frozen mass-linear two-split-step family, including its boundary. A simple complex branch point would have to move along k=i*m/2, contradicting the entire trace's periodicity and rest normalization; independent exponential and harmonic-growth arguments agree. No sampling substitutes for proof. General D1-077 and locality of spatially varying U^b remain open.
- **Programme completed and source proposal prepared ([#32](https://github.com/clickbytes/time-matters/issues/32), [#9](https://github.com/clickbytes/time-matters/issues/9)).** D1-126 records the finite-range execution boundary, D5-013 separates bounded agreement from a common rate factor, D5-014 states readable-record conditions and counterexamples, and D1-127 settles the bounded analytic family. The independently reviewed source brief compares classical expectation and operator-energy candidates, distinguishes the test models and gives a concrete next protocol. It recommends a bounded operator benchmark; no field-source postulate is adopted. #19 applies only to a mapped stochastic component and #30/PR31 stays separate.

## 0.10.65 — 2026-12-04

- **Readable basis-symbol records ([#8](https://github.com/clickbytes/time-matters/issues/8), D5-014).** Independent matrix-exponential and spectral implementations verify 60 calibrations, 2880 conditional channels and 5760 record descriptions. Fixed physical decoders preserve copied symbols under diagonal storage, all eligible leakage bounds pass, and changing the source can break current agreement while keeping the original record. Agreeing coordinate bits can carry no original information; joint coherence survives controlled reversal. Includes independent fresh-table verification and the context/check recipe. No arbitrary-state cloning or unique-outcome rule is inferred.
- **Next analytic package ([#16](https://github.com/clickbytes/time-matters/issues/16)).** Freezes the independently reviewed continuous family of two split steps, including simplex boundaries and regular-branch assumptions, before any new calculation or proof result.

## 0.10.64 — 2026-12-04

- **Bounded clock agreement and rate factors ([#17](https://github.com/clickbytes/time-matters/issues/17), D5-013).** Independent implementations verify 196 rotor rows, 180 quantum rows and 42 rank matrices. All eligible rotor bounds pass, while differential rates lack a common factor. Physical clock predictions survive all five transported descriptions; a single-probe coupling defect breaks rank-one compatibility, and collective coordinate flips measure different clocks. Includes independent fresh-table verification and the existing context/check interface. Freezes the reviewed basis-symbol record protocol for #8 before its calculations.

## 0.10.63 — 2026-12-04

- **Finite-range pair execution limit ([#14](https://github.com/clickbytes/time-matters/issues/14), D1-126).** Three independently sealed methods reproduce 24 sparse-ring, 8 transfer and 36 continuum samples. All eight discrete comparisons pass the numerical agreement tolerances, but 17 primary rings fail the cut-tail rule, numerical spectral/error enclosures are absent and both continuum error indicators exceed the frozen target. Both ranges remain unresolved; no order, continuum-offset verdict or atom bound is inferred. Includes an independent fresh-table verifier and a `context`/`check` replay recipe.
- **Approved programme ([#32](https://github.com/clickbytes/time-matters/issues/32)).** Preserves #14 → #17 → #8 → #16 → a source proposal for #9, verified source notes, the actual D3-006 cosmological scope and the restricted scope of the two-band exclusion. Freezes the independently reviewed #17 protocol before its calculations. No field-source postulate is adopted; PR #31 remains separate.

## 0.10.62 — 2026-12-03

- **Correction of the mechanical bounds (WP4 step 1, [#19](https://github.com/clickbytes/time-matters/issues/19)).** Checked against the original papers, three numbers of the uneven-field literature note (section A4) did not hold: the bulk heating bound is 3.1e-11 s^-1 in its source (the 2022 review prints 3.3e-11); the cantilever bound of 2.0e-10 s^-1 is not stated in its source (only a force-noise limit and a curve); the LISA Pathfinder bound of 3.8e-9 s^-1 is in no source read. The note of [D1-117](claims/README.md#d1-117) carried a comparison computed from those numbers, now corrected. The claim and its numbers are unchanged. The choice of mechanical bound for the decision is for the author ([#19](https://github.com/clickbytes/time-matters/issues/19), `needs-author`).

## 0.10.61 — 2026-12-03

- **Time operators of the walk (WP8, [#7](https://github.com/clickbytes/time-matters/issues/7); [D1-121](claims/README.md#d1-121), [D1-122](claims/README.md#d1-122)).** With no rest phase the shift has the position as a time operator: `U^dagger T1 U = T1 + 1` exactly, and the arrival tick at an absorbing site is the site minus the initial position. For a rest phase in (0, pi/2) no self-adjoint operator can satisfy the covariance `U^dagger e^{isT} U = e^{is} e^{isT}`, because the spectrum of the walk has a gap around 1 and that covariance forces the whole circle. Both results are `known`: Proposition 2.6 and Example 2.7 of arXiv:1901.10665 (Funakawa et al., 2019), read in full text. The weak (commutator) form for a rest phase is open and has its own issue.

## 0.10.60 — 2026-12-03

- **Missing source texts (WP3, [#21](https://github.com/clickbytes/time-matters/issues/21)).** Kovachy et al. 2015 (Nature 528, 530) and Fein et al. 2019 (Nature Physics 15, 1242) are closed access: no preprint in arXiv or INSPIRE, no open copy in Semantic Scholar or Unpaywall. Their numbers are not taken from summaries; the bounds of D1-117 stand as computed.
- **A written proof of the evanescent clock rate (WP7, [#10](https://github.com/clickbytes/time-matters/issues/10), [D1-120](claims/README.md#d1-120)).** On the walk the carried time of a barrier obeys the sum rule `T tau^T + R tau^R = N` (the scalar dwell for the mass, the ordinary dwell for the potential) with no symmetry assumed, the phases of the transmitted and reflected waves are locked for a mirror-symmetric barrier, and the weight of the decaying and the growing mode is `tan(omega)/tan(theta_b)`. The ratio of the carried time to the Buettiker time of a uniform barrier is exactly `(w + eps)/(1 + w eps)` and tends to `w` with an error of order `L T`. The statement of D1-104 is therefore derived (`proofs/D1-120.md`, 12 tests); D1-104 itself is not edited. Every part was derived twice by two independent agents. Novelty `reformulation`, never `new`: the identity is the generalized Wigner-Smith relation (abstract-level search only).

## 0.10.59 — 2026-12-03

- **The daily signal of the uneven field (WP2, [#20](https://github.com/clickbytes/time-matters/issues/20), [D1-119](claims/README.md#d1-119)).** The loss of interference predicted by D1-115 follows the angle between an axis of the apparatus and our direction of flight, once per sidereal day: for a horizontal east-west axis in Vienna the visibility of the molecule of Fein et al. would run between 0.99 and 0.82 at the largest strength the measurements allow, for a vertical axis between 0.85 and 0.82. Two independent implementations (rotation matrices and spherical triangles) agree to 1e-6; one check of the frozen protocol had a sign wrong and was corrected by a dated addendum before any table existed. Not `new`.
- **Dirac mass barrier papers read (WP6, [#11](https://github.com/clickbytes/time-matters/issues/11)).** Viana Gomes and Peres (2008) and Matulis et al. (2012) define no time and state no weight E/m; the novelty of D1-104 stays `unknown`.
- **Decision briefs for the author (WP9, [#18](https://github.com/clickbytes/time-matters/issues/18), [#9](https://github.com/clickbytes/time-matters/issues/9), [#15](https://github.com/clickbytes/time-matters/issues/15)).** Options, what each changes in HYPOTHESIS.md and a recommendation for each decision that waits for the author; nothing decided.
- **Question D1-118 read (WP18, [#25](https://github.com/clickbytes/time-matters/issues/25)).** The author's intuition that time may be only motion is, in the walk, the theorem D1-060: the rate of a clock and the forward motion of its carrier share one budget, `D^2 + v^2 / cos(theta)^2 = 1`, known as Feynman's checkerboard and the Dirac walk. At rest the carrier still turns, so the rate comes from motion alone only if turning counts as motion. A test repeats the identity to 1e-12. Whether the core becomes looser is the author's decision (#18).

## 0.10.58 — 2026-12-03

The first work package of the plan for smaller agents ([#24](https://github.com/clickbytes/time-matters/issues/24)) and one new question of the author. No result of the hypothesis changes.

- **Second literature search for the direction dependence (WP1, [#21](https://github.com/clickbytes/time-matters/issues/21)).** Citations of Adler (2018), of Riedel and Yavin (2017) and of Bilardello et al. (2016), phrase searches of abstracts and the text of three papers: no calculation of how a decoherence or heating rate depends on the direction of the laboratory's velocity through a noise field frozen in the cosmic frame. The novelty of D1-115 stays `reformulation`; the limits of the search are in Section G of the [literature note](directions/d1-duration/uneven-field/literature.md).
- **Question D1-118 ([#25](https://github.com/clickbytes/time-matters/issues/25)).** The author's intuition that time may be only motion, kinetic and potential energy, and that the core of the hypothesis may be looser. Recorded as an open question and scheduled as WP18.
- **Plan for smaller agents.** Work packages WP0 to WP18 in [#24](https://github.com/clickbytes/time-matters/issues/24) and in [TODO.md](TODO.md), with sizes, dependencies and decision rules fixed in advance.

## 0.10.57 — 2026-12-03

The release workflow of 0.10.56 stopped at the offline book: a formula in the literature note of the uneven-field study was read by Markdown as a link with no target. The formula is now a code span, and [WORKFLOW.md](WORKFLOW.md) asks for the book check before a tag ([#23](https://github.com/clickbytes/time-matters/issues/23)). The tag `hrcm-0.10.56` has no release files; this release carries them. Nothing else changes: the results are those of 0.10.56.

## 0.10.56 — 2026-12-03

Work is now kept in [GitHub issues](https://github.com/clickbytes/time-matters/issues): every idea, piece of knowledge, study and follow-up has one, and [AGENTS.md](AGENTS.md) says how they are used and how worker agents are coordinated from them. The first study run this way is [issue #4](https://github.com/clickbytes/time-matters/issues/4), on a question of the author. Nothing changes the hypothesis.

- **An uneven field ([D1-115](claims/README.md#d1-115)).** The author asked whether space-time is uneven at small scales along the path we fly ([D1-111](claims/README.md#d1-111)). Taken as an assumption: the field that sets the rate of matter has a small random part, frozen in the rest frame of the lattice ([D1-113](claims/README.md#d1-113)), and that frame is the rest frame of the cosmic background, through which the laboratory moves at 369.82 km/s ([D1-114](claims/README.md#d1-114)). Then a heavy object loses its interference at a rate proportional to the square of its mass, only between paths separated across our direction of flight; free matter is heated only across it; light is not touched. For a point particle it is the decoherence formula of the CSL collapse model with the separation replaced by its transverse part. Each realisation is unitary, so interference is lost in the mean and no outcome is selected. The direction dependence is stated in words by Adler (2018) and was not found calculated; the claim is recorded as a reformulation.
- **On the walk ([D1-116](claims/README.md#d1-116)).** 32 of 36 test cases of the frozen protocol passed and four failed. The control in time and the carrier without a gap hold in every case. Paths in line keep a visibility of 0.63 and 0.49 where paths side by side are predicted to keep 0.04 and 0.03. Two reflection tests failed because the protocol applied a long-time rate at short times; one plateau test failed where the pattern still reflects; one rate is 17 percent low for a cause not established. An independent code reproduced six of seven cases and the same failure.
- **What measurements allow ([D1-117](claims/README.md#d1-117)).** The heating of free cold atoms and a molecule interferometer allow a random part of at most 1.7e-22 at a grain size of 100 nm, about fifteen times the tilt of the Earth's field over that length. At that value an object of 5,000 atomic mass units would lose its interference in a second. By the frozen rule the idea is open and within reach as a rule for events. Bulk bodies, which bound collapse models 10 to 1,000 times more tightly, are not yet applied ([#19](https://github.com/clickbytes/time-matters/issues/19)).
- Three questions of the author enter the registry: motion backward in time at the lowest level ([D1-109](claims/README.md#d1-109)), the rest frame of the lattice ([D1-110](claims/README.md#d1-110)) and the unevenness of the field (D1-111). One conjecture is recorded without proof: the gap forbids a sharp count of ticks ([D1-112](claims/README.md#d1-112)).

## 0.10.55 — 2026-12-03

An outside referee read the supplement of 0.10.54 and asked for a major revision ([reviews/0.10.55.md](reviews/0.10.55.md), 39 findings, 38 accepted). No new calculation was needed and nothing changes the hypothesis.

- P01: the three questions on the carried clock (positive, below the Larmor time, no signal outside the light cone) follow from the definition of that clock and from the step; the chapter now says so and gives the two-line argument. The Larmor time is no longer called coordinate time, the out-of-plane times are reported, and the reshaping resolution is credited to Landauer and Martin and to Chiao and Steinberg.
- P14: the law of Zych et al. holds for packets at rest, a weak test; for moving packets it fails as frozen. The frozen verdict (new) and the verdict after review (known from the literature on clock interferometry) are given side by side, with an addendum to the protocol.
- P02: the formula 2v/(1+v) is attributed to the absorbing-walk literature as elementary. P03: the history state holds on periodic rings, and the sign convention is fixed. P04: the uniform-error echo is described as dephasing in an integrable walk.
- The supplement gains a section on the model and notation, defines its four verdicts and lists only cited works, with titles that keep their capitals. Claims D1-104 to D1-108 have corrected notes.

## 0.10.54 — 2026-12-03

The supplement on open paradoxes gets its first results: five paradoxes computed on the walk and nine chapters on paradoxes the model cannot reach, in [paradoxes/](paradoxes/README.md), one folder per paradox with its code, data, tests, literature and LaTeX chapter. Each computation followed a protocol committed before any number and was replicated by an independent method.

- **Tunnelling time (P01, [D1-103](claims/README.md#d1-103), [D1-104](claims/README.md#d1-104)).** The clock a carrier holds, its rest phase, keeps running under a barrier: it is never negative and never faster than coordinate time, and in an opaque barrier it runs at tan(omega)/tan(theta_b) of coordinate time, the mirror of tan(theta)/tan(omega) in free flight. The phase time saturates (Hartman effect) and looks faster than light while the front respects the light cone exactly. Verdict known; the carried clock is a mass-coupled Buettiker clock.
- **Time of arrival (P02, [D1-105](claims/README.md#d1-105)).** The distribution of detection times depends on the coupling of the detector, so the ticks of matter do not fix it without a detector model. A detector that measures at every tick catches a plane wave with probability 2v/(1+v) and reflects the rest, the lattice form of the Zeno reflection. Verdict known.
- **Problem of time (P03, [D1-106](claims/README.md#d1-106)).** The walk is a Page-Wootters history and the memory construction of Giovannetti, Lloyd and Maccone answers Kuchar's objection on it. The fifth coordinate of D1-099 is the Page-Wootters clock read in the rest phase for a carrier at rest only. Verdict known.
- **Arrow of time (P04, [D1-107](claims/README.md#d1-107)).** The walk is exactly reversible; reversing the clock of matter with an error destroys the echo in the known Gaussian and golden-rule regimes. Verdict out of reach.
- **Quantum twin paradox (P14, [D1-108](claims/README.md#d1-108)).** A carrier with two rest phases loses interference visibility by the difference of carried times, as Zych et al. predict; a first disagreement for a moving packet was traced by the replication to wave-packet kinematics that the frozen prediction omitted. Verdict known.

Three frozen requirements were not met and are reported as they are (a packet-delay agreement in P01, a narrow-packet control in P02, an entropy slope in P04); none changes a verdict. Nothing here changes the text of the hypothesis. The work was delegated to smaller agents (literature, computation, replication, LaTeX) and verified by the coordinator. The supplement moved from `paper/supplement/` to `paradoxes/` with a catalogue entry and number definitions per folder, a fourteenth paradox, pgfplots figures and a bibliography of about 200 checked references.

## 0.10.53 — 2026-12-03

A [supplement on open paradoxes](paradoxes/README.md) starts, written in LaTeX with every number generated from Python. Its catalogue lists thirteen paradoxes: four get a chapter with a calculation or a reading (tunnelling time, time of arrival, the problem of time in quantum gravity, the arrow of time), seven are out of reach of the lattice model, two are solved. Each chapter names the question of the hypothesis it bears on and ends with a verdict: new, known or out of reach. No calculation has run yet. Releases now attach the paper as PDF and the supplement as PDF, and a workflow compiles both on every push that touches `paper/`.

## 0.10.52 — 2026-12-02

[The paper](paper/paper.md) replaces the draft of 0.9.7. It sets out what is
true, what is a convention, what is refuted and what is known, from the
change of units to free fall of bound matter in the lattice model. It
carries the version of the release and is attached to every release from now
on. Pushing a tag `hrcm-X.Y.Z` now publishes a GitHub release with the paper
as Markdown and HTML, the offline book and the changelog section. The top
of the README carries a status block generated by `build.py`. A pre-push
hook (`git config core.hooksPath tools/hooks`) and CI refuse a push while it
is stale. The paper was drafted by a delegated writer from the registry and
the study notes, and reviewed before the release.

## 0.10.51 — 2026-12-02

[Screen for refuting work](directions/d1-duration/literature-common-time/screen.md#screen-for-refuting-work-01051).
At the author's request a delegated reader looked for work that refutes the
programme. None negates it as a whole. The lessons of D1-100 and D1-101 are
the known link between the equivalence principle, energy conservation and
the red shift (Schiff, Nordtvedt, Haugan), and their novelty is changed from
unknown to reformulation. Notes on D1-071 and D1-098 record the two serious
threats to the walk as a fundamental lattice. Collins et al. find radiative
Lorentz violation with a preferred frame unless fine-tuned. Mlodinow and
Brun bound a three-dimensional automaton through a first-order anisotropy.
Their gamma-ray bound does not apply to this one-dimensional walk, whose
gapless excitation has no dispersion.

## 0.10.50 — 2026-12-02

[D1-102 — A field that scales the whole step makes the red shift universal and leaves free fall to the inertia of the binding](directions/d1-duration/weak-pair/README.md). Read off the saved table of D1-101 in the ray limit, without a
new simulation. A field that multiplies every phase of the step by b(x)
gives every bound state the universal red shift. It moves a gapless
excitation at the speed b. It makes a state at rest fall with the
general-relativistic acceleration times w0 J. For the weakly bound pair the
shortfall of w0 J beyond one carrier is 0.0012 to 0.0129 at the smallest
step, and of first order where it is resolved. On a lattice the rest and
kinetic masses of a bound state are known to differ (lattice QCD).

## 0.10.49 — 2026-12-02

[D1-101 — A weakly bound pair also falls with a deviation of first order in the step, proportional to the contact phase](directions/d1-duration/weak-pair/README.md). The first branch of D1-100, computed by a delegated agent under
a protocol committed before its numbers and checked before the merge. A
pair bound by 0.2 to 13 percent of its summed gap still deviates from
free fall at first order in the step. The excess over separate
constituents is 0.26 |φ| times the scale of the gaps. Its red-shift
exponent misses about half the binding fraction at every step, which is
what a field that slows the gaps and not the binding puts in. The note
records the coordinator's conjecture that only a field acting on the whole
step, motion included, can make bound matter fall and tick as one carrier.

## 0.10.48 — 2026-12-02

Three results, computed in parallel by delegated agents and checked before
the merge.

[D3-015 — For one quantum particle the change of units is exact when its wave equation is conformally covariant](directions/d3-time-and-matter/quantum-units/README.md). Answers part (a) of the author's question D3-014. The
Hamiltonian of a particle whose mass contains its internal energy is one
function in both descriptions. The scalar wave operator transforms into
itself at the conformal coupling and has a computed residual otherwise,
about 3e-76 J for a caesium atom at minimal coupling near the Earth. The
Dirac equation in two dimensions is covariant. A clock on two paths has the
same visibility in both descriptions. Part (b), quantum fields, stays open:
six papers were read and none treats a change of units with rescaled masses
on a fixed background. Novelty: known.

[D1-099 — The time carried by matter as a fifth coordinate: a common time is the absence of independent spreading in it](directions/d1-duration/fifth-coordinate/README.md). Answers the author's question D1-095 for one band. The
covariance of a packet in position and carried time is exactly
Sigma^-1/4 + t^2 Cov(grad omega). No new observable. Novelty: reformulation.

[D1-100 — A contact-bound pair falls by none of the readings of a composite carrier, with a deviation of first order in the step](directions/d1-duration/composite-fall/README.md). The second iteration of the queue. The protocol was
committed before the computation. No reading of D1-073 fits. An addendum,
written after that result and frozen before its numbers, takes the limit of
a small step at a fixed contact phase: the deviation of the fall factor from
1 is 0.034 to 0.050 at one eighth of the gaps and halves with them. The
threshold of the addendum, set expecting second order, is not met, and this
is recorded. The bounds of D1-098 on the step are therefore not established
for bound matter.

## 0.10.47 — 2026-12-02

[D1-097 — In a field that scales the gap, the red shift is universal and free fall is not](directions/d1-duration/free-fall/README.md). The first iteration of the queue of 0.10.45. D1-096
records as an assumption that a static field multiplies the gap of every
carrier by one function b(x). D1-097 then proves that the rate of a resting
clock is proportional to b for every carrier, that a carrier weighs θ and
has the inertia tan θ, and that it falls with the general-relativistic
acceleration times θ cot θ. Two carriers differ by (θ_B² − θ_A²)/3. D1-098
reads the Earth-source contrasts through it: 5.58e-34 s for the step if each
atom is one carrier, against 1.90e-29 s from the lithium clock of D1-080,
and 4.03e-29 s if protons, electrons and neutrons keep their own gaps. The
relation between red shift and fall is derived; the field is not. The
mechanism is known for modified dispersions, and the claims are recorded as
reformulations.

D1-095 records the author's question of 2026-12-02 whether there is a second
time and a five-dimensional description. In the walk the time carried by
matter is conjugate to the rest phase, as position is to momentum (D1-065).
The idea has precedents: Greenberger's proper time conjugate to mass,
Wesson's fifth coordinate as rest mass, Bars' two-time physics. Open is
whether the fifth coordinate gives an observable that the four-dimensional
description lacks. Not scheduled on its own; the calculation for D3-014
touches it.

## 0.10.46 — 2026-12-02

D3-014 records the author's question of 2026-12-02: spacetime and a time of
matter may be interchangeable only at some levels, and the quantum level may
need a different view. Read against D3-001: is the change of units still an
exact equivalence for quantum matter, for one particle with an internal
clock in a superposition of paths, and for quantum fields, where the
rescaling can be anomalous? For fields the published answers disagree
(Kamenshchik and Steinwachs; Falls and Herrero-Valea; Pandey and Banerjee).
Nothing is decided. The question enters the queue after the free-fall
iteration.

## 0.10.45 — 2026-12-02

A consolidating iteration. The [literature screen](directions/d1-duration/literature-common-time/screen.md#results-of-01033-to-01044)
now covers the eight results that had no recorded search. D3-010 to D3-012
become reformulations, with D3-013: known mathematics and a known
measurement idea. D1-088, D1-090, D1-091, D1-093 and D1-094 have named
precedents and stay `unknown`, because the statements as posed were not
found. HYPOTHESIS.md gains the results of 0.10.40 to 0.10.44 under
"Decided so far" and a corrected count of unscreened results: forty stay
`unknown`, each with a recorded screen. The [review](reviews/0.10.45.md)
sorts the lines of work by their relation to the statement, sets a rule
for starting a study, and orders the queue: free fall of different
carriers in the field of D1-091, then the general question of strictly
local walks (D1-077). The formulation is unchanged.

## 0.10.44 — 2026-12-02

[D3-013 — Marker banks needed to identify a duration, and the error with too few](directions/d3-time-and-matter/marker-identifiability/README.md). For the responses a/64, a²/64, …, a^J/64 and K positive activity levels the duration is a function of the hazards exactly when J ≥ K. On the range [1, 2] the smallest worst-case relative error of any reading is 1/3, 1/17, 1/99 and 1/577 for one to four banks, and the two extremal histories for two banks are the pair of D3-012. With a cubic bank the reader (13/6)S₁ − (3/2)S₂ + (1/3)S₃ returns 32 and 36 for that pair, which decides the queued experiment without sampling. The mathematics is known (Chebyshev, Markov, Krein); the claim is recorded as a reformulation.

## 0.10.43 — 2026-12-02

[D3-012 — A third activity shifts the two-bank duration reading from 32 to 36](directions/d3-time-and-matter/third-activity/README.md). With 256 markers per bank and 4096 independent histories per activity, the old reader reports a mean of 36.0449 at constant activity 1.5 for 32 units. Its design-based interval is [35.2998,36.7900]. The controls at activities 1 and 2 give means of 32.0386 and 31.8390.

## 0.10.42 — 2026-12-02

[D3-010 — Two calibrated marker populations identify active duration](directions/d3-time-and-matter/trace-clocks/README.md). A one-channel endpoint has identical laws at activity 1 for 16 units and activity 2 for eight units. For activity restricted to 1 and 2, the integrated hazards give duration as 32 times the difference between three times the first hazard and the second. Inserting a silent interval leaves both records invariant.

## 0.10.41 — 2026-12-02

[D1-094 — A fourth bound boson can increase the disagreement between two probes](directions/d1-duration/boson-probes/README.md). At U/J=2 and common speed 0.107933 the absolute difference between the normalized one-site and two-site hopping probes grows from 0.01308 for three bosons to 0.06488 for four. The increase exceeds the sum of the two ring-size uncertainty estimates.

## 0.10.40 — 2026-12-02

[D1-093 — A matched journey clock can miss the rest survival prediction](directions/d1-duration/matched-journeys/README.md). At g=0.022 the single-plateau journey with a one-step ramp reads 64.126 rest steps. Its parent survival is 0.374885 against a rest prediction of 0.467793. The largest actual-age residual falls below 0.00770 and 0.00140 for eight- and 32-step ramps.

## 0.10.39 — 2026-12-02

[ARC-105](directions/d3-time-and-matter/fall-composition.md). The MICROSCOPE TA6V/PtRh10 and Eot-Wash Be/Ti Earth-source matrix has rank two, condition number 27.84 and whitened condition number 1695. Under independent effective Gaussian errors and the baseline composition envelope, the joint 95 percent region lies inside |x| <= 3.64e-12 and |y| <= 2.44e-10. Doubling the mass-fraction allowances still bounds both parameters.

ARC-105 answers ARC-059 within the two-parameter passive model and explicit composition envelope. Complete sample assays were not available.

## 0.10.38 — 2026-12-02

[D1-092](directions/d1-duration/stored-ion-rates/pion-muon.md). The pion and muon tests have speeds 0.912774 and 0.999418 with normalized flight/rest precision 0.00246 and 0.000911. At the lithium benchmark the larger allowed signal across these speeds is only 2.48e-7. The tests give separate conditional bounds and neither match speed nor resolve a joint two-carrier fit.

This follows D1-085 and assumes the D1-080 mapping for each separate bound. A composite pion or ion needs independent effective-carrier evidence.

## 0.10.37 — 2026-12-02

[D1-091](directions/d1-duration/rate-and-inertia/field.md). The archive phase-to-acceleration correction ratio tends to 0.28125 at speed 0.6. For gaps 0.2 and 0.4 and gradient scales 128, 256, 512 the full walk approaches both ray predictions. At scale 512 the early acceleration discrepancies are below 1 percent and the phase envelope errors per step are below 0.00261. A gapless sector translates by one site per step, independently of the field.

D1-091 answers D1-067 for the stated scalar profile: the acceleration to logarithmic clock-gradient ratio has the finite-gap factor theta cot(theta). It does not derive gravity or light bending.

## 0.10.36 — 2026-12-02

[D1-090](directions/d1-duration/common-time/contact-pair.md). For distinguishable walkers with phases (0.2,0.2) or (0.2,0.4) and contact phases plus or minus pi/3 or pi/2, isolated spectrum is certified near selected bands through |K|=0.60, except for the unequal pi/3 case where the connected enclosure reaches 0.4822. Neither the summed rest phase nor the measured rest phase determines both group velocity and response to a symmetric internal phase shift.

D1-090 answers the tested D1-073 composite models, not general composition. Ion extrapolation needs a calibrated effective carrier.

## 0.10.35 — 2026-12-02

[D1-089](proofs/D1-089.md). The three tested split-step products have non-affine complex branch points, excluding an identically vanishing Hessian on smooth resting branches with 0 < m < pi. In a four-component step with a specified mixing coin and one- and two-site shifts, the coefficient of k^2 in the Hessian determinant is -70-44 sqrt(2) at m=pi/8. The simple resting branch on 0 < m < pi/4 cannot be developable on an open patch.

D1-089 excludes specified local families. The general existence question D1-077 remains open.

## 0.10.34 — 2026-12-02

[D1-088](directions/d1-duration/weighted-trigger/share.md). Across 56 frozen D1-039 holdouts the median upper bound on the share spans 0.65 to 0.80 at 1000 trials and 0.55 to 0.70 at 26249 trials when the nominal share is zero. The uniform-record probability of a nonempty bound below 0.05 is about 1.52e-48 and 10^-898.43 respectively.

D1-088 answers the synthetic D1-063 design for this conservative continuous-share certificate, not the optimal attainable limit.

## 0.10.33 — 2026-12-02

[D1-087](directions/d1-duration/fixed-clock/decay.md). A 4096-level ladder is the smallest tested that certifies survival error below 0.01 through step 192, including between ticks. At preparation its error bound is 0.001255, while the observable-independent certificate first succeeds at 65536 (0.00546). The first ideal tick at or below half is 139, with first continuous passage in [138.1667, 138.2032]. Exact energy dephasing leaves the fixed return 0.0144300.

D1-057 remains open for an unprescribed, exactly stationary preparation. D1-087 answers only the finite additive ladder benchmark.

## 0.10.32 — 2026-12-02

D1-086 derives the energy-difference condition for conditional probe
coherence and the trace-distance error after transferring a finite phase
clock between two resting oscillations. D1-057 remains open for decay.
The optional book build now compiles all versioned Markdown to offline
HTML, checks local links, and packages the supporting files for download.
[Study](directions/d1-duration/fixed-clock/README.md) · [Build guide](manuscript/README.md).

## 0.10.31 — 2026-12-02

The stored Pr-140 and Pm-142 electron-capture rates give a moving Pm/Pr
ratio of 2.329 ± 0.078 under independent quoted errors (D1-085). In the
sources examined, both ion-frame rates use the same Lorentz conversion.
Even an ideal independent rest ratio leaves the moving precision short
by factors of about 160,000 and 6.3 million for the two walks at the
lithium benchmark. [Study and sources](directions/d1-duration/stored-ion-rates/README.md).

## 0.10.30 — 2026-12-02

A consolidating iteration for both readings of a common time. The paper of
Apadula, Bisio, D'Ariano and Perinotti, read in part, uses the D1-007 walk
itself with the gap as a variable conjugate to proper time; it gives no
walk with a common time for all rest phases, and D1-077 stays open. From
its null vector D1-081 proves that the rate of the walk is
$\sqrt{1-v^2}\cos k$: a carried process is slow against special relativity
by $1-\cos(pa/\hbar)$, which depends on the momentum of the carrier alone.
D1-082 proves a necessary condition for two bands of any range: the branch
points of a developable dispersion move in straight lines as the rest phase
changes. D1-084 shows that the exact reading has a lattice model, the step
$\exp(-i(ckZ+mX))$ with Lorentz's law for every rest phase, whose hops
reach every distance with an amplitude that falls as the inverse distance.
For the measured reading, D1-083 reads three published tests of time
dilation through both laws of deviation; each uses one kind of clock, and
one search found no comparison of two kinds at one speed. The bounds of
Mlodinow and Brun on lattice spacings concern massless particles and do not
bound these laws; earlier notes that said otherwise are corrected.
[Literature note, proofs and table](directions/d1-duration/literature-common-time/README.md).

## 0.10.29 — 2026-12-02

Both readings of D1-078 are analysed. The author added that what can be
observed is limited by light and by perception; the cross ratio of the
test of a common time depends on neither, because it is built from
comparisons of two clocks at one place. For the reading in which a common
time is exact, D1-079 proves that every two-band walk of degree one, with
any coins, any dependence of its parameters on the rest phase, a moving
momentum of rest and an added phase, allows no common time except an
absolute one that motion does not change. For the reading in which it is
only as exact as measured, D1-080 puts the two walks side by side: the
single-step walk runs slow against special relativity by the second power
of the rest energy, the split-step walk runs fast by the first power, the
same ion clock bounds the step of each, and the muon lifetime may then
deviate by at most 4.0e-9 in one and 2.5e-7 in the other. Two kinds of
matter at one speed could tell the laws apart; one kind at several speeds
cannot. D1-078 stays open.
[Study and proof](directions/d1-duration/two-readings/README.md).

## 0.10.28 — 2026-12-02

D1-078 records the author's position of 2026-12-02 and the question it
raises for the test of a common time. Relativity assumes a spacetime and
speaks through observers, every confirmation of it has finite precision,
and observers do not occur naturally. So is the common time of different
kinds of matter an exact fact that a model must reproduce exactly, or an
agreement of the processes of matter known only as far as it has been
measured? Under the second reading the walks of D1-069 and D1-075 are
bounded by the measured agreement of clocks and not refuted by it, and a
law of deviation with a scale is what a model of matter can be tested on.
Nothing is decided.

## 0.10.27 — 2026-12-02

A correction to the tests of 0.10.26. One comparison of a saved table with
a recomputed rate, at the rest phase 0.001 of the split-step walk, held to
1e-10 on one platform and missed it by 1e-10 on another, because the rate
is steep in the momentum near the gapless end and the root finder limits
the agreement. The root finder is tightened and the comparison is made to
1e-7. No claim and no number of the study changes.

## 0.10.26 — 2026-12-02

D1-047 is answered. D1-075 proves that the split-step walk with one fixed
coin gives every rest phase up to twice the angle of that coin the same
limiting speed, so a limiting speed that does not depend on the gap exists.
It is not a common time: the rate of a carried process follows the coin
that carries the energy, $R^2=1-v^2/\cos^2(m-\varphi)$, the squared rates
still have rank two, and a carrier at its limiting speed still ages. D1-074
proves the criterion: carriers of all rest phases are slowed alike at equal
speed exactly when $\omega_{kk}\omega_{mm}=\omega_{km}^2$, that is when the
dispersion is a developable surface over momentum and rest phase. Then the
limiting speed is the same for all rest phases, the inertial mass at rest
is an affine function of the rest phase, and a smooth even band on a
lattice can keep the law only on a window of rest phases. D1-076 checks by
exact symbolic computation that no family $\cos\omega=A(m)\cos k-B(m)$
meets the criterion. The deviation from Lorentz's law is of first order in
the rest phase for the split-step walk and of second order for the
single-step walk, so the square law of D1-072 belongs to that walk and not
to the class. D1-077 asks whether a strictly local walk with a larger
register can have a developable dispersion.
[Study, proofs and tables](directions/d1-duration/all-gaps/README.md).

## 0.10.25 — 2026-12-02

The author's test of a common time (ARC-058) is carried out in the walk and
the question is answered there. D1-068 proves that processes carried by one
excitation share a common time exactly when they have the same share of
internal energy without inertia: the minors of the matrix of rates are
$(b_i-b_k)(D_l-D_j)$. A common time inside one carrier is therefore the
assumption behind D1-065 and nothing more. D1-069 proves that carriers of
different gaps share none: their squared rates are
$(1-v_j^2)-v_j^2\tan^2\theta_i$, a matrix of rank two, and the carrier with
the larger gap is always slowed more at the larger speed. The Dirac control
has a common time in both cases. D1-070 gives the matrices of the benchmark
and reads four rates from returns. Under the assumption of one lattice step
for all matter (D1-071), D1-072 reads two measurements through the square
law: a clock on lithium ions bounds the step at 1.9e-29 s, 706 times below
the muon bound of D1-046, and then allows the muon lifetime a deviation of
at most 4.0e-9. D1-073 asks what the gap of a composite is. The results are
known physics stated for the walk and for the author's test; none is a
prediction of the hypothesis.
[Study, proofs and tables](directions/d1-duration/common-time/README.md).

## 0.10.24 — 2026-12-01

The author handed over the record of the conversation-based research up to
archive version 0.67 together with a new approach, the transfer of
possibility and responsibility. The Polish sources are stored without loss
in two new files, and a guide says how they relate to the archive already
here. The registry gains 54 records. They are the author's newest central
question (ARC-050), six working hypotheses (ARC-051 to ARC-056), a proposed
structure of admissible transformations (ARC-057), a test of a common time
as rank one of the matrix of rates (ARC-058), the unfinished step on the
free fall of atoms (ARC-059), the twenty questions of the matrix (ARC-061
to ARC-080) and 24 results of archive 0.36–0.67 (ARC-081 to ARC-104).
Seventeen of those results are recomputed from their definitions and agree
with the archive; seven are recorded as reported. Question 3 of the matrix
is answered within general relativity by D3, and the other nineteen are
open. The formulation is unchanged: the new central statement and the new
central question are recorded as claims and await the author's decision.
Archive version numbers above 0.8 are not releases of this repository.
[Intake note](reviews/0.10.24.md) · [guide to the sources](docs/README.md).

## 0.10.23 — 2026-12-01

A consistency review of 0.10.18 to 0.10.22 before new material is taken in.
The paragraph on novelty in the hypothesis now says that thirty results,
D1-009 to D1-040, have no recorded literature search. The README states
that the research note in PDF predates D1-043, which answers its closing
question. Notes that still called D1-048 open name the release that closed
it, and the note of direction D1 states its present questions. The review
records what the five iterations establish and what they leave open.
[Review](reviews/0.10.23.md).

## 0.10.22 — 2026-12-01

The author set aside the position that time does not exist and asked for a
proof that time is strictly tied to matter (D1-064); D1-048 is closed.
D1-065 proves the tie for the rate of time: the rate of a carried process
and the group velocity of its carrier are the two first derivatives of one
eigenphase, so a process is slowed by motion exactly as much as its energy
changes the motion of the carrier. On the line of D1-061 the share on the
step is the part of the internal energy that has no inertia. D1-066 checks
that weighing by packets and timing by returns give one number on the walk
and quotes three measurements of the share. That all internal energy has
inertia stays an assumption, and the order of events is not tied to matter
(D3-003). D1-067 asks whether the tie holds in a field.
[Study, proof and tables](directions/d1-duration/rate-and-inertia/README.md).

## 0.10.21 — 2026-12-01

D1-058 records the author's hypothesis that time results from the binding
with space, and D1-059 its form in the walk: a carried process advances
only through the operator that binds the two directions of motion. D1-060
shows that the rate of a gap-coupled process is the expectation of the
generator of the coin, that Lorentz's factor is the unit length of the
direction vector, and that the gap enters a path through its turns. D1-061
extends D1-044: rest data leave the internal generator acting through that
operator or on the step alone, and the binding assumption selects the same
coupling as the relativity requirement. D1-062 gives the numbers for the
benchmark and bounds from two published measurements. D1-063 asks how
tightly calibrated records bound the share on the step. D1-059 is an
assumption of the study and not a principle, and the result is known
physics stated for the walk. [Study, proofs and tables](directions/d1-duration/binding-rate/README.md).

## 0.10.20 — 2026-12-01

D1-053 records the author's question what follows if time does not exist.
D1-054 removes the succession of states from the walk: one stationary state
contains the decay of a moving excitation as a pattern along position, the
rest curve stretched by a decay length. For gap coupling the length is
proportional to momentum, and for the independent coupling it is capped. An
excitation at rest shows no decay in any stationary state. D1-055 reads the
rule along sites: the order of sites replaces the order of steps, and the
two differ only through the gap. D1-056 gives the half-distances for the
benchmark. D1-057 asks what a resting excitation can be compared with. The
predictions are those of the history, and the result is known physics
stated for the walk. [Study, proofs and tables](directions/d1-duration/stationary-state/README.md).

## 0.10.19 — 2026-12-01

D1-048 records the author's question whether time is only a convention.
D1-049 shows what the set of states of a history fixes once the labels are
removed: the order up to reversal and the ratios of durations, unless the
history repeats exactly, and neither the origin, the unit nor the
direction. D1-050 states dilation as a relation between two processes
without a time variable. D1-051 reorders a shuffled history of the
benchmark. D1-052 asks which comparisons between separated processes
survive a change of description. The succession of states remains an input.
[Study, proofs and results](directions/d1-duration/unlabelled-history/README.md).

## 0.10.18 — 2026-12-01

D1-041 asks whether a requirement fixes the coupling of D1-007 before any
moving measurement. D1-044 answers it inside the family spanned by the two
couplings: under the relativity requirement D1-042 only gap coupling
remains. D1-043 shows that its rate is Lorentz's formula with the
excitation's own limiting speed, the cosine of the gap. D1-042 is an
assumption, and the result is known physics stated for a walk. D1-047 asks
whether a walk can give all gaps one limiting speed. The moving-readout
design is parked. [Study, proofs and tables](directions/d1-duration/coupling-selection/README.md).

## 0.10.17 — 2026-12-01

D1-039 resolves 17 earlier overlaps at 26,249 moving trials and checks
the delay-weighted predictions on 56 new calibrations. D1-040 derives
an error bound for uncertain delay weights shared by rest and motion.
[Comparison and code](directions/d1-duration/weighted-trigger/README.md) · [Proof](proofs/D1-040.md).

## 0.10.16 — 2026-12-01

D1-038 calibrates a simulated oscillator on independent trigger records and
propagates its uncertainty through rest and moving observations. The competing
count bands separate on 39 of 56 fresh calibrations at the larger trial budget.
[Study and reproducible comparison](directions/d1-duration/oscillator-clock/README.md).

## 0.10.15 — 2026-12-01

D1-037 tests both moving couplings on fresh records with a finite-resolution
clock label, sampling uncertainty and readout bias. [Study, code and outcomes](directions/d1-duration/clock-window/README.md).

## 0.10.14 — 2026-12-01

A top-down review reproduces D1-035 and identifies a held-out comparison
of two rest-compatible moving dynamics (D1-036). [Review](reviews/0.10.14.md).

## 0.10.13 — 2026-12-01

D1-034 derives within-cell bounds for rest, tails and moving survival.
D1-035 recovers the off-grid crossing on calibration 11026 and exhibits
spectra attaining both bounds, 316 and 328. [Proof and reproduction](directions/d1-duration/continuous-cells/README.md).

## 0.10.12 — 2026-12-01

D1-033 tests crossing coverage for intermediate spectra and matched grid
controls. Four off-grid calibration intervals already exclude the true
crossing before the moving readout. [Study and protocol](directions/d1-duration/off-grid/README.md).

## 0.10.11 — 2026-12-01

D1-032 evaluates a fixed split of 26,249 moving trials with independent
joint count inversion. The split wins on 53 of 100 fresh calibration
records. [Protocol, results and next branches](directions/d1-duration/split-readout/README.md).

## 0.10.10 — 2026-12-01

D1-031 tests two fixed moving readout times on 100 new calibration records.
Step 538 wins on 67 records and step 265 on 33. The next comparison splits
the same shot budget between both steps. [Study and protocol](directions/d1-duration/calibration-transfer/README.md).

## 0.10.9 — 2026-12-01

D1-030 inverts held-out moving counts for every D1-029 candidate and every
possible count at step 265. Scanning 0–623 at fixed budget selects step
538 for worst-case resolution. [Study and results](directions/d1-duration/moving-readout/README.md).

## 0.10.8 — 2026-12-01

The consistency review reconciles the D1 and D5 direction summaries with the
work queue and the registry, and adds the extended Polish archive as a source.
The general subsystem question ARC-047 remains open. See the [review](reviews/0.10.8.md).

## 0.10.7 — 2026-12-01

D1-028 derives a finite-difference bound for alternating saturated rest
readouts. D1-029 exhibits spectra with moving crossings at 259 and 271 for
the same finite-count calibration and specifies a discriminating readout.
[Witnesses, proof and reproduction](directions/d1-duration/spectral-witnesses/README.md).

## 0.10.6 — 2026-12-01

D1-025 exhibits two spectra compatible with the full seven-band observation.
D1-026 bounds moving survival using a continuous pair-kernel residual.
D1-027 narrows the crossing interval to 220–347 and reduces the sufficient
95% design budget to 5,205,000 independent preparations.
[Proof, study and reproduction](directions/d1-duration/pair-certificate/README.md).

## 0.10.5 — 2026-12-01

- D1-022 exhibits indistinguishable rest preparations with different moving
  crossings. D1-023 sharpens the original bound by centring a phase remainder
  and combining spectral bands. D1-024 applies it to the 266-step benchmark
  and estimates the budget for synthetic count data at 95 percent coverage.
  [Study, code and counts](directions/d1-duration/finite-counts/README.md).

## 0.10.4 — 2026-12-01

- D1-020 bounds the effect of spectral tails on unresolved survival and
  connects the bound to the weak flat-star lifetime limit. D1-021 records
  four finite star controls, including two inconclusive upper crossings.
  [Proof and numerical study](directions/d1-duration/spectral-tails.md).

## 0.10.3 — 2026-12-01

- D1-018 bounds moving survival from finitely many noisy rest readings when
  the parent spectrum lies in a calibrated bin. D1-019 gives an interval
  of 496–572 steps for the first half-survival crossing in a synthetic
  example. The [iteration report](directions/d1-duration/unresolved-survival.md)
  identifies the extension to spectral tails as the next priority.

## 0.10.2 — 2026-12-01

- **Independent spectroscopy (D1-013 to D1-017).** A relative beat of two
  resolved modes distinguishes the two unitary couplings before observing
  moving survival. A second proof recovers parent weights on a known support
  with distinct difference frequencies and exhibits a repeated-gap ambiguity
  of exactly 1/18 in moving probability. The [study](directions/d1-duration/mode-spectroscopy/README.md)
  holds out moving-parent observations in eight synthetic comparisons.
  D1-017 asks what remains inferable when the spectrum is too dense to resolve.

## 0.10.1 — 2026-12-01

- **Phase and survival (D1-007 to D1-013).** Two closed walks share all rest
  survival data and uncoupled propagation but separate after two steps. The
  gap-coupled walk admits a finite-time error bound and a weak-coupling
  theorem through the first half-survival time. A fixed even bath can prevent
  a half-crossing altogether. The [study](directions/d1-duration/phase-survival/README.md)
  includes three proofs, the Python experiment, 22 numerical controls and
  the open question of selecting the coupling independently (D1-013).

## 0.10.0 — 2026-12-01

**The formulation changes:** principle 4 is narrowed.

- **Principle 4, before:** "No imposed division. Matter, objects and subsystems
  themselves may be emergent."
- **Principle 4, after:** the division is not put in by the describer; where the
  dynamics fixes a division, that division is a fact about the world; where the
  dynamics is degenerate and fixes none, no division is preferred.
- **Reason:** D5-004 and D5-009. A network of clocks with a diagonal
  Hamiltonian has n + 1 equally valid divisions into clocks, and a tunnelling
  term on every clock leaves exactly one. "May be emergent" did not say which
  of the two situations the principle is about.
- **Scope of the evidence:** networks of two-level clocks and the n + 1
  divisions that are relabellings of configurations. Whether a Hamiltonian
  fixes the division into subsystems in general is disputed in the literature.

## 0.9.7 — 2026-12-01

A reviewing iteration and a writing iteration. The principles are unchanged.

- **Review of the whole programme** after 0.9.0 to 0.9.6, recorded in
  `reviews/0.9.7.md`. No error was found in a proof or a test. `HYPOTHESIS.md`
  had drifted: it still listed proved results as "checked by tests", and its
  queue hid the fact that the active directions have answered their own
  questions. Both sections were rewritten from the registry.
- **Where the programme stands, stated plainly.** The founding idea is settled
  and turns out to be a choice of units. The models of the archive are proved
  or recomputed in full. Nothing predicts anything that standard physics does
  not, and the seven open claims of the archive are untouched by the active
  directions.
- **D5-012, proved.** Dilation is the same for all kinds of clocks exactly when
  the coupling is between their energies. Known; it answers ARC-048 within the model.
- **D3 is completed.** New direction state `completed`.
- **First draft of a paper** in `paper/draft.md`: the results on changes of
  units and on clock networks, with a short section on clocks made of subsystems.

## 0.9.6 — 2026-12-01

The question whether the founding idea has an observable version is answered. The principles are unchanged.

- **D3-008, proved.** Only a *difference* of scale between kinds of matter is
  observable. A scale common to all matter is either a convention or a
  different law of redshift, which every description assigns as it likes.
- **D3-009, reported.** Comparisons of clocks of different kinds find no such
  difference, to about 3·10⁻⁷ for hydrogen against caesium.
- **Question D3-007 answered: no.** Nothing in the programme distinguishes
  kinds of matter, so it predicts no difference, as general relativity does.
  In its present form the founding idea has no observable content of its own.
  `HYPOTHESIS.md` now says so.

## 0.9.5 — 2026-12-01

A consolidating iteration: written proofs for the archive claims that were only checked by tests.

- **Ten archive claims upgraded to `derived`:** ARC-018, 019, 020 (clock
  networks), ARC-021, 028, 029, 030, 031 (graphs and lattices), ARC-023
  (duration from a path), ARC-026 (boosts). No claim is left with status `checked`.
- **ARC-031 sharpened.** On a vertex-transitive graph two sources interact with
  the energy (q_a q_b / 2κ)·R_ab, with R the effective resistance. "Like sources
  attract" is exact in this sense; on other graphs position-dependent
  self-energies come in.
- **ARC-028 stated for maximum degree 6** in both parts, which is what the proof gives.
- Still only `reported`: ARC-032 (optimisation runs that cannot be reproduced)
  and ARC-033 (force law from volume and walk dimensions), both in the parked D4.

## 0.9.4 — 2026-12-01

Second set of results of D1. The formulation is unchanged.

- **D1-004, proved.** A clock read from the length of its path is good when its
  kinetic energy stays above some T_min and its energy stays within ΔE of the
  nominal value: the error is at most about ΔE/(2·T_min) of the elapsed time.
- **D1-005, proved.** A clock that counts its periods runs at the rate
  P(E0)/P(E): it is good when its period is insensitive to its energy. The
  harmonic oscillator is exact at every energy. This is classical horology.
- **D1-006, computed.** In the coupled pair of archive 0.7 the counting clock
  runs slow by 0.57 %, because the binding changes the oscillator's potential.
- **Question D1-003 answered:** what makes a good clock depends on how the
  clock is read.

## 0.9.3 — 2026-12-01

A consolidating iteration: literature search for the claims whose novelty was unknown.

- **Known or reformulations:** D5-002, D5-004 and D5-007 rest on the folded
  cube and its automorphism group, which are in the literature (Mirafzal).
  D5-010 uses a standard bound.
- **Not found in the search, marked `new`:** D5-009 (tunnelling selects the
  reading) and D1-002 (an oscillator is a square-root clock). `new` means "not
  found in a recorded search", not a claim of priority; both are elementary.
- **Caveat added to D5-009:** outside the n + 1 readings other local
  descriptions can exist, for example by the Kramers–Wannier duality.
- No claim is left with novelty `unknown` except open questions.

## 0.9.2 — 2026-12-01

Third set of results of D5, and the way the programme iterates. The formulation is unchanged.

- **D5-004, proved (was a conjecture).** A network of n ≥ 4 pairwise-coupled
  clocks has exactly n + 1 readings. The relabellings that keep the pairwise
  form are the automorphisms of the folded cube, the graph that joins
  configurations related by an elementary flip. For three clocks that graph is
  K_{4,4}, which explains the exception D5-003.
- **D5-010, proved.** With tunnelling, the reading relative to clock k remains
  a valid local description up to an error g_k·t: for as long as clock k does
  not change its own level.
- **D5-011, computed.** Off resonance the error stays near 2g/ω for times up
  to about ω/g².
- **`WORKFLOW.md` describes the iterations:** four kinds, who decides what,
  what the novelty labels mean. New tool `tools/release.py`.

## 0.9.1 — 2026-12-01

Second set of results of D5. The principles are unchanged; a paragraph on how
to read principle 4 is added.

- **D5-007, proved.** A network of n clocks has n + 1 elementary flips: one per
  clock and the flip of all clocks. A reading is a choice of n of them. The
  frequencies of each flip are the same in every reading.
- **D5-008, proved.** The contrast of a clock and its entanglement with the
  others depend on the reading. Free clocks never entangle in the original
  reading and are periodically maximally entangled in a relative one. The
  moment at which a clock of archive 0.3 becomes unreadable belongs to one
  reading only. Every reading agrees on the energy levels, their probabilities
  and the return amplitude.
- **D5-009, proved.** If every clock can change its own level, exactly one of
  the n + 1 readings keeps the Hamiltonian a sum of single-clock and pairwise
  terms. The freedom of reading belongs to diagonal dynamics only. Within the
  readings compared, this meets the refutation criterion of D5.
- **Questions D5-005 and D5-006 answered.** New registry status `answered`.
- **ARC-017 upgraded to `derived`:** the contrast formula now has a written proof.

## 0.9.0 — 2026-12-01

Results of D3. **The formulation changes:** the founding idea is replaced by a
narrower statement, principle 3 is extended, and an organising principle is added.

- **The founding idea is settled within general relativity.**
  - *Weak form, proved (D3-001, D3-002).* A change of units changes no count of
    clock cycles. In a static field it makes time uniform and puts the whole
    redshift and the fall of a body at rest into the scale of matter.
  - *Strong form, refuted (D3-003).* The light cones cannot be moved into
    matter: light bending, the Sagnac effect, gravitational waves and all
    curvature of empty space stay in the geometry.
  - *Classification (D3-004, D3-005).* Descriptions with a single scalar give
    half the light deflection or none; the Sagnac effect comes from a one-form
    that no rescaling changes.
  - *Cosmology (D3-006).* For a homogeneous universe the strong form holds:
    expansion can be described entirely as growth of the scale of matter.
- **New statement:** "The rate of clocks can be assigned to matter. The causal
  structure cannot." It is a convention unless different kinds of matter have
  different scales (D3-007, open).
- **Principle 3 extended:** claims about the world are to be stated through
  what stays the same under a change of description.
- **Organising principle added:** each direction studies one kind of change of
  description (units, reference clock, labelling of time, labels of elements).
- **Archive claims upgraded to `derived`:** ARC-011, ARC-012, ARC-013.
- All D3 results are known physics. Their role is to delimit the hypothesis.
- New module `hrcm.conformal`.

## 0.8.3 — 2026-12-01

First results of D1 (duration from change). The formulation is unchanged.

- **D1-001, proved.** A subsystem that reads a duration from its own path, with
  a fixed nominal energy, runs at the rate (1 + (E0 − E)/T)^(−1/2) relative to
  the duration of the whole. The original conjecture of D1 was the first-order
  form of this identity.
- **D1-002, proved.** Turning points decide the quality of such a clock. An
  oscillator that misjudges its energy by a fraction ε undercounts each period
  by about (2/π)·sqrt(ε); a body in free motion only by about ε/2.
- **Caution recorded with the proofs.** These results concern the reading of
  duration from the length of the path, not the counting of periods.
- **Open:** which subsystems are good clocks, and under which reading (D1-003).
- New module `hrcm.subclocks`.

## 0.8.2 — 2026-12-01

First results of D5 (reference clocks and subsystems). The formulation is unchanged.

- **D5-001, proved.** Describing every clock of a network relative to one of
  them keeps a pairwise-coupled network pairwise. A network of n clocks
  therefore has at least n + 1 readings as n pairwise-coupled clocks. Free
  clocks, read relative to one of them, look coupled to it: whether clocks
  interact depends on the reading.
- **D5-002, proved with computer assistance.** Four clocks have exactly five readings.
- **D5-003, computed.** Three clocks are exceptional: 24 readings, or 48 for
  the chain of archive 0.3.
- **Open:** whether n + 1 is exact for every larger n (D5-004), what is the
  same in every reading (D5-005), and which terms select a single reading (D5-006).
- These are the first claims with status `derived` and the first files in `proofs/`.
- New module `hrcm.readings`.

## 0.8.1 — 2026-12-01

Corrections after a second review of the whole programme. The formulation is unchanged.

- **Registry is honest about proofs.** The new status `checked` means "verified
  by tests". `derived` now requires a written proof in `proofs/`. All twelve
  archive claims that were marked derived are now checked.
- **Direction set revised.**
  - D2 (interacting quantum clocks) is closed: its three planned results are
    known from the literature on decoherence and on the quantum equivalence
    principle. Its claims and its remaining question move to D5.
  - D5 becomes "Reference clocks and subsystems" and is the main bet.
  - D4 (emergent space) is parked.
  - D3 states the weak form (to prove) and the strong form (to refute) of the
    founding idea; one ill-posed task was replaced.
  - D1 asks which subsystems are good clocks; its original conjecture turned
    out to be an identity that fails at turning points.
- **`HYPOTHESIS.md` says what can be proved.** The statement is a programme;
  the decidable claims are the ones the directions produce.
- **Claims corrected.** ARC-026 now covers only what is tested. The
  clock-network claims cite the literature they repeat.
- **Licences added:** CC BY 4.0 for text, MIT for code.

## 0.8.0 — 2026-12-01

Repository created. The formulation is unchanged from archive version 0.8.

- Archive 0.1–0.8 imported: Polish original and English translation.
- Computational backend `hrcm` added: every number in the archive that can be
  recomputed from a formula or an explicitly described computation is pinned by a test.
- Details the archive did not record were recovered: the initial data of the
  0.7 coupled pair, the shell scheme of the 0.3 uniform ball, the central
  difference used for the 0.5 lattice fields.
- Registry of claims started: 40 claims from the archive (6 assumed, 12 derived,
  10 reproduced, 2 reported, 9 open, 1 withdrawn).
- Five research directions opened as branches: D1–D5.

## 0.8 — Physics without a privileged observer

- The privileged observer, the distinguished measurement and the privileged
  representation are removed from the postulates.
- Subsystems and knowability are to be reconstructed, not assumed.
- New central question: what structure could exist independently of any
  observer and yet lead to observers and their laws?

## 0.7 — From relations to physics

- States and relations get a joint dynamics. In the computed two-system model,
  time is recovered from the path.
- Space is reformulated as the agreement of different probes.
- Eliminative results:
  - the degree of a graph does not fix its dimension;
  - rewards for short loops favour clusters;
  - a common substrate does not give a common limiting speed.
- Volume and walk dimensions are proposed as the bridge to the Newtonian force law.

## 0.6 — Space and binding

- Space is treated as the organisation of underlying connections.
- "Binding" is declared an open name: it is not identified with a graph or with
  any specific relation.

## 0.5 — A programme for reconstructing physics

- The goal becomes a reconstruction field by field (mechanics, gravity,
  relativity, quantum theory, thermodynamics, cosmology).
- Jacobi's principle provides a mechanics without a fundamental clock.
- A local lattice rule gives the flux law.
- First synthesis: relational network mechanics (RMS).

## 0.4 — Resetting the assumptions

- Every postulate becomes revisable, and competing hypotheses H1–H6 are listed.
- Two new results: the conformal representation of dilation, and the Sagnac
  effect showing that a scalar rate is insufficient.
- New methodology: no parameters fitted only to the expected picture.

## 0.3 — A network of quantum clocks

- An explicit clock network is built with a history state, contrast and the
  many-source limit, plus the GHZ counterexample.
- The static graph field and the zero-mode problem are worked out.
- Strict negative result: a lapse on flat space is not a vacuum solution.
- The cubic correction to Schwarzschild is withdrawn.

## 0.1–0.2 — Six iterations of the model

- The hypothesis is first formulated: time emerges from relations between
  states of matter and fields.
- Phase clocks, the lapse as a clock-rate field, black holes as the limiting
  case and the Page–Wootters mechanism.
- Ten postulates, all later made revisable.
