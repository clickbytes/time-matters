# HRCM — current formulation

**Version:** 0.10.66 · **Date:** 2026-12-04 · **Status:** research programme, not a confirmed theory

This file is the versioned text of the hypothesis. It changes only on `main`,
and every change bumps the version (see [WORKFLOW.md](WORKFLOW.md)). The
history of earlier formulations is in [CHANGELOG.md](CHANGELOG.md), and the
full record of versions 0.1–0.8 is in [docs/HRCM_0_1-0_8_full_record.md](docs/HRCM_0_1-0_8_full_record.md).
The [guide to the source documents](docs/README.md) lists the later archive,
whose version numbers are not releases of this repository.

## Statement

> There may exist a more fundamental structure, independent of any
> distinguished observer, provisionally called *binding*. We do not prejudge
> its nature, nor do we regard time, space, matter, the wave function, the
> division into systems or even dynamics as fundamental in advance. We
> investigate whether their known properties can be recovered from consistent
> rules of admissible states, processes or histories. The aim is not only to
> reproduce the laws of physics, but also to explain where the possibility of
> physical measurement and of a common description of reality comes from.
> Every concrete realisation must have explicit assumptions, mathematical
> consequences and conditions for rejection.

## Central question

> What structure of reality could exist independently of any observer, and at
> the same time lead to the emergence of observers, their measurements and all
> the laws of physics known to them?

## The founding idea, settled (new in 0.9)

The programme began with the question: is time a property of matter rather
than of spacetime? Within general relativity this now has a precise answer
([D3](directions/d3-time-and-matter/README.md)).

- **What matter can carry: the rate of clocks.** A change of units, the metric
  by Ω² and every mass and clock frequency by 1/Ω, changes no count of clock
  cycles (D3-001). In a static field it can make time run uniformly everywhere;
  the whole gravitational redshift and the fall of a body at rest are then
  carried by a position-dependent scale of matter (D3-002). In a homogeneous,
  isotropic, spatially flat FLRW universe it can replace expansion by growth
  of matter scales on a non-expanding flat background (D3-006).
- **What matter cannot carry: the shape of the light cones.** The bending of
  light, the Sagnac effect, gravitational waves and all curvature of empty
  space are the same in every such description (D3-003, D3-004, D3-005). The
  claim that all of gravity is a property of matter is refuted.
- **A convention, unless matter has more than one scale.** As long as every
  kind of matter shares one scale, "time dilation belongs to matter" and "time
  dilation belongs to geometry" predict the same observations. The idea becomes
  a physical claim only if different kinds of matter define different scales
  (D3-008). Nothing in the programme distinguishes kinds of matter, so it
  predicts no such difference, and clock comparisons find none to about
  3·10⁻⁷ (D3-009). In its present form the founding idea has no observable
  content of its own.

The founding idea is therefore replaced by this narrower statement:

> The rate of clocks can be assigned to matter. The causal structure cannot.

## Principles

1. **No privileged observer.** A human, a detector and a particle are subject to the same fundamental laws.
2. **No distinguished measurement in the postulates.** Measurement is to be reconstructed as a physical interaction.
3. **No privileged representation.** Coordinates, labels, units and the choice of mathematical language do not by themselves define reality. *New in 0.9:* a quantity that changes under an admissible change of description is not a property of the world; claims about the world are to be stated through what stays the same.
4. **No imposed division.** The division of the world into matter, objects and subsystems is not put in by the describer. *New in 0.10:* where the dynamics fixes a division, that division is a fact about the world; where the dynamics is degenerate and fixes none, no division is preferred.
5. **Reconstruction of knowability.** The theory should explain how a physical part of reality can obtain information about other parts of it.

## Organising principle (new in 0.9)

Each direction studies one kind of change of description and asks what it
leaves unchanged. The results so far:

| Change of description | Direction | Stays the same | Depends on the description |
|---|---|---|---|
| Units: metric by Ω², masses and frequencies by 1/Ω | D3 | counts of clock cycles, light cones, the Weyl tensor, the Sagnac one-form, differences of scale between kinds of matter | whether geometry or matter carries time dilation; whether a homogeneous universe expands |
| Reference clock: every clock described relative to one of them | D5 | the energy levels and their probabilities; the return amplitude; the frequencies of each of the n + 1 elementary flips; the form "single-clock plus pairwise terms" | which n flips are called clocks; the gaps and couplings; whether the clocks interact; the contrast of a clock and its entanglement with the others; whether dilation is universal |
| Labelling of time along a history | D1 | the path in configuration space and the duration computed from it; for a quantum history that does not repeat, the order of its states up to reversal, the ratios of durations and the relation between two carried processes; the decay of a moving excitation and its decay length when the history is restated as one stationary state | the parameter, its origin, unit and direction; the order of a history that repeats exactly; whether a decay is read along steps or along sites; the reading of a subsystem clock, which depends on the energy it is credited with and on whether it measures its path or counts its periods |
| Labels of the elements of a structure | D4, parked | not yet studied | not yet studied |

The change of reference clock is a freedom of diagonal dynamics only. If every
clock can change its own level, exactly one of the n + 1 readings keeps the
Hamiltonian a sum of single-clock and pairwise terms (D5-009): the dynamics
then fixes which degrees of freedom are the clocks. This is the result behind
the wording of principle 4.

## What can be proved

The statement at the top describes a programme. As it stands it cannot be
proved or refuted. What can be decided are precise claims inside concrete
models, and the directions exist to produce them.

### Decided so far

- **The founding idea (D3).** The weak form is true (D3-002). The strong form
  is false for an isolated mass (D3-003); the flat-background rewriting holds
  for homogeneous, isotropic, spatially flat FLRW cosmology (D3-006).
  It has no observable version of its own: only a difference of scale
  between kinds of matter would be observable, and the programme predicts none
  (D3-008).
- **Clocks in a network (D5).** A network of n ≥ 4 pairwise-coupled clocks has
  exactly n + 1 readings (D5-004). They agree on the energy levels and on the
  frequencies of each elementary flip, and disagree on which clocks interact,
  lose contrast or are entangled (D5-007, D5-008). Tunnelling of every clock
  leaves a single reading (D5-009); each other reading stays valid for as long
  as its reference clock does not tunnel (D5-010). Dilation is the same for all
  kinds of clocks exactly when the coupling is between their energies (D5-012).
  D5-013 independently verifies the frozen rotor and four-qubit comparison:
  bounded agreement need not give a rank-one rate matrix, and transported
  physical probes keep their predictions across the five chosen descriptions.
- **Good clocks (D1).** Read from the length of its path, a subsystem is a good
  clock when its kinetic energy stays away from zero (D1-004). Read by counting
  periods, when its period is insensitive to its energy (D1-005).
- **Prepared basis records (D5).** D5-014 verifies readable copied symbols
  under diagonal storage and the specified leakage bound under transitions.
  Transported physical effects preserve predictions; agreement of different
  coordinate bits need not retain the symbol. Joint coherence remains, so
  this result does not select a unique measurement outcome.
- **Phase and survival (D1).** Two unitary models share the whole rest survival
  curve and free propagation, yet give different moving survival after two
  steps (D1-009). Coupling internal evolution through the gap gives a finite-time
  error bound (D1-010). In a dense, weakly coupled flat product band the free
  phase derivative fixes the limiting moving-to-rest half-survival ratio
  (D1-011). The coupling itself is an input.
- **Selecting the coupling (D1).** A relative spectral beat identifies which
  of the two proposed couplings operates when two internal modes can be
  resolved (D1-014). Predicting parent survival also requires the parent
  weights. D1-015 gives sufficient rest data and a three-mode example in
  which identical line positions and rest survival allow different predictions.
- **Coupling and relativity (D1).** In the family spanned by the two
  couplings, the rest data leave exactly these two and their mirror images.
  Only gap coupling gives a carried process the rate of a moving clock under
  the relativity requirement D1-042, and that rate is Lorentz's formula with
  the limiting speed of the excitation, the cosine of its gap (D1-043,
  D1-044). The requirement is an assumption. An excitation of a different
  gap has a different limiting speed.
- **Time without labels (D1).** The set of states of a history, without
  labels, does not contain the origin, the unit or the direction of time. It
  does fix the order up to reversal and the ratios of durations, unless the
  history repeats exactly (D1-049). Dilation remains as a relation between
  two processes: in the weak-coupling limit the return of a moving sample is
  the return of a resting one raised to the power of the rate (D1-050). The
  succession of states is still an input.
- **One state without succession (D1).** The walk can be stated in a single
  stationary state. In it the decay of a moving excitation is a relation
  between its internal state and its site: the rest curve, stretched by a
  decay length that for gap coupling is proportional to momentum (D1-054).
  An excitation at rest shows no decay there. The order of sites takes the
  place of the order of steps, and in the rule the two differ only through
  the gap, in one space dimension (D1-055). The predictions are unchanged,
  so this does not decide whether time exists.
- **Rate and binding (D1).** The coin of the walk binds the two directions
  in which an excitation can move. The rate of a gap-coupled process is the
  expectation of the coin's generator, and Lorentz's factor is the unit
  length of one vector on the direction register (D1-060). Rest data leave
  the internal generator acting through that operator or on the step alone.
  The author's hypothesis that time results from the binding with space,
  read as the assumption D1-059, selects the first, as the relativity
  requirement D1-042 does (D1-061). Both are assumptions, the coin and its
  strength are inputs, and the succession of steps is not produced.
- **Rate and inertia (D1).** The rate of a carried process and the group
  velocity of its carrier are the two first derivatives of one eigenphase.
  A process is therefore slowed by motion exactly as much as its energy
  changes the motion of the carrier, whatever the dispersion, and internal
  energy without inertia runs on absolute time (D1-065). This ties the rate
  of time to matter as an identity. That all internal energy has inertia
  is assumed (D1-059, D1-042) and agrees with a weighing and two timings
  (D1-066). The order of events is not tied to matter (D3-003).
- **A common time (D1).** Several processes share a common time when their
  rates under several conditions factorise (ARC-058). Processes carried by
  one excitation of the walk do so exactly when they have the same share of
  internal energy without inertia (D1-068). Carriers of different gaps do
  not: their squared rates are the special-relativistic ones minus the
  product of a factor of the carrier and a factor of the speed, a matrix of
  rank two (D1-069). No model of the programme explains a common time: it
  is assumed inside a carrier and built into the Dirac control. With one
  lattice step for all matter, an assumption (D1-071), the deviation grows
  with the square of the mass (D1-072).
- **One time for all rest phases (D1).** Carriers of all rest phases are
  slowed alike at equal speed exactly when the dispersion is a developable
  surface over momentum and rest phase; the limiting speed is then common
  and the inertial mass is proportional to the rest phase up to an offset
  (D1-074). A split-step walk with one fixed coin has a common limiting
  speed and still no common time (D1-075), and no two-band family of the
  form $\cos\omega=A(m)\cos k-B(m)$ has one (D1-076). How the deviation
  grows with mass differs from walk to walk.
- **Two readings of a common time (D1).** The test of a common time is made
  of comparisons of two clocks at one place and needs neither an observer
  nor a signal. If a common time is exact, every two-band walk of degree
  one allows only an absolute one, which motion does not change (D1-079).
  If it holds only as far as it has been measured, the single-step and the
  split-step walk both pass, with deviations of opposite sign that grow
  with the second and the first power of the rest energy (D1-080). Which
  reading holds is not decided (D1-078).
- **Locality against an exact common time (D1).** The rate of the walk is
  the special-relativistic one times the cosine of the momentum, so its
  deviation depends on the momentum of the carrier alone (D1-081). A step
  that hops to every distance has Lorentz's law for every rest phase
  (D1-084); the simplest local steps have no common time but an absolute
  one (D1-079). D1-089 excludes three specified two-split-step products and
  one tested four-component family. D1-127 extends the two-step exclusion
  to all nonnegative mass-linear coin coefficients summing to one, including
  the boundary. The general finite-range question (D1-077) is open. The tests in
  D1-083 use one kind of clock each. Electron-capture rates for two ions at
  one nominal speed give a moving ratio with 3.4% uncertainty (D1-085).
  D1-092 gives separate primary pion and muon bounds, at different speeds.
The stored ions need an independently calibrated effective carrier.
Their common-time comparison needs an independent second condition and
  much better moving precision at the lithium benchmark.
- **Free fall in a field that scales the gap (D1).** If a static field
  multiplies the gap of every carrier by one function, an assumption
  (D1-096), every resting clock is slowed alike and carriers fall
  differently: the acceleration is the general-relativistic one times
  $\theta\cot\theta$, so the heavier carrier falls more slowly by
  $\theta^2/3$ (D1-097). This is a difference between kinds of matter of
  the sort that D3-008 requires, obtained in a model and not put in. The
  measured fall of titanium and platinum alloys bounds the step at
  5.6e-34 s if an atom is one carrier, 34,000 times below the clock bound,
  and at 4.0e-29 s if its constituents keep gaps of their own (D1-098).
  The field is an input, light is not deflected by it, and the mechanism
  is known for modified dispersions. These bounds hold for single carriers
  and free constituents. A pair bound by a contact phase follows neither
  reading: its fall deviates at first order in the step, by about one rest
  phase, and its red shift is not universal at the same order (D1-100).
  That state is deeply bound and its contact has the range of one site;
  A weakly bound pair deviates at first order too (D1-101). In both
  cases the field scales the gaps and not the binding, and the red shift
  of the pair misses the binding. A field that acts on matter only through
  its rest phase does not treat bound matter as the equivalence principle
  requires. Whether a field acting on the whole step does is the next
  question, and such a field would act on motion, as geometry does.
  Read in the ray limit, a field that scales the whole step does make the
  red shift universal for bound matter. It leaves a smaller first-order
  deviation of the fall, in the inertia of the binding (D1-102). Free fall
  of bound matter thus favours a field acting on motion, the geometric
  reading, over one acting on the rest phase alone. This lesson is known
  in general (Schiff's conjecture, Nordtvedt, Haugan). The walk is a
  lattice instance of it. Read as a fundamental lattice, the walk faces
  two threats that are not computed here. One is radiative Lorentz
  violation with interactions (Collins et al. 2004). The other is
  anisotropy in three dimensions (Mlodinow and Brun 2025).
- **Calibration under acceleration and binding (D1).** A phase clock
  calibrated at rest predicts the survival of a sample carried with it
  after smooth changes of speed, within 0.14 percentage points for ramps of
  32 steps, and misses it by 9.29 points after a ramp of one step (D1-093).
  In bound clusters of bosons two probes of the rate disagree more for four
  particles than for three in four of nine tested cases; five are
  unresolved (D1-094). Both are computations in prescribed models, and
  they show that a rest calibration has to be checked on the actual motion
  and on the actual probe.
- **The convention for one quantum particle (D3).** The change of units
  stays exact for one quantum particle: the Hamiltonian with internal
  energy is one function in both descriptions, the conformally coupled
  scalar and the two-dimensional Dirac equation transform into themselves,
  and a clock held on two paths loses its interference in the same way
  (D3-015). The time carried by matter can be written as a fifth
  coordinate conjugate to the rest phase; it gives a geometric reading of
  the common-time criterion and no new observable (D1-099).
- **Duration from records (D3).** Irreversible records order two snapshots
  of one history. A duration is a function of the records exactly when a
  combination of the responses of the markers is constant over the
  admissible activities; for power-law responses this needs as many kinds
  of marker as there are levels of activity (D3-011, D3-013). With fewer,
  histories of different length leave records with the same law (D3-012),
  and on a range of activities the smallest worst-case relative error of
  any reading is $1/T_J(\kappa)$. An interval without activity leaves no
  record unless some process runs unconditionally. The responses are
  inputs and the mathematics is known.

### What remains

D1-018 partially answers D1-017. For gap coupling and known narrow spectral
support, noisy rest samples enclose moving survival even when individual lines
are unresolved. D1-020 extends that interval to a calibrated spectral tail
through the lifetime scale in the weak flat-star limit. D1-021 shows that
the finite-data bound can still be inconclusive. For the 266-step benchmark,
D1-022 exhibits at least three steps of ambiguity under the single tail cap. D1-023 and
D1-024 give a finite upper crossing from the original calibration, tighter
multiband bounds and a finite-count design. Under the full seven-band observation
D1-025 exhibits a one-step ambiguity. D1-026 and D1-027 constrain the first
crossing to steps 220 through 347 and reduce the sufficient count budget for
the benchmark to 5,205,000. D1-028 shows that alternating saturated errors
in the deterministic benchmark tightly constrain rest probabilities. For
the seeded finite-count record, D1-029 exhibits two compatible spectra
whose moving crossings differ by twelve steps. They predict distinguishable
moving return probabilities at step 265. Across the 63 candidates of D1-029,
D1-030 evaluates the additional moving readout. Its worst-case probability
of reducing the crossing width to six steps is 9.56% at 265 and 28.78% at
the best scanned step, 538. On 100 new records at the same generator,
D1-031 finds step 538 improves worst-case resolution on 67 records; the
median paired gain is 2.56 percentage points. D1-032 splits the same
budget across both times and compares joint counts against the better
calibration-selected single step. The split wins on 53 of 100 fresh
records, below the pre-specified evidence threshold. D1-033 obtains 90.50%
coverage at six cell centres versus 96.33% at matched grid controls. A
compatible off-grid spectrum crosses at 318 while its calibration retains
only grid crossings from 320 to 328. D1-034 bounds survival throughout
parameter cells. For the same record D1-035 finds the enclosing interval
316–328 in the continuous warp–tilt family, with witnesses at both ends.
Performance on fresh records and transfer beyond this family remain open.
D1-036 independently reproduces the conditional benchmark. On the same
source the independent-channel model crosses at 165. For this calibration
the two couplings have disjoint predicted step-265 return bands even under
the broader D1-026 certificate. Independent moving observations are needed
to assess the coupling. D1-037 compares the couplings across 56 new
synthetic calibrations. Their count bands at 26,249 trials stay disjoint
through a clock window of 265 ±12 on each record. At ±24 every pair of
count bands overlaps. D1-038 propagates independently calibrated trigger
errors through both rest and moving observations. For this simulated clock,
39 of 56 fresh calibrations separate the model count bands at 26,249 moving
trials. The result assumes discrete evolution steps and the same stationary
trigger response in both experiments. D1-039 uses the observed delay
histogram and the D1-040 timing bound to separate both count predictions
on all 56 of those records and all 56 held-out calibrations at the larger
budget. The held-out observations simulate the same seven sources and
a stationary clock. Transfer of the clock response to motion remains open.
D1-044 answers D1-041: inside the family spanned by the two couplings, a
relativity requirement on one excitation (D1-042) leaves gap coupling.
D1-042 is assumed and no principle above implies it. D1-047 asked whether
any walk gives excitations of different gaps one limiting speed; D1-075
answers that one does.
D1-048 records the author's question whether time is only a convention.
D1-049 and D1-050 answer it in part for one history. D1-054 and D1-055
answer D1-053: the succession of states can be left out for a moving
excitation, with the order of sites in its place, and it is not derived.
Open are the pairing of separated processes (D1-052), the direction
(ARC-043) and what a resting excitation is compared with (D1-057).
D1-086 gives the two-probe control. D1-087 certifies a 4,096-level finite
clock for the survival observable of D1-056. Its additive exactly stationary
version is flat, so an unprescribed stationary decay clock is still open.
A stationary finite clock with additive dynamics needs a matching energy
difference to carry a resting probe's conditional phase. A fixed matched
preparation gives an explicit transfer error after detuning. Reconstructing
a full resting decay curve with a clock of specified resolution remains open.
D1-060 and D1-061 answer D1-058 for the walk: the rate of a carried
process is the binding of the two directions of motion, under the
assumption D1-059. For a preparation on one branch the two couplings of
D1-041 become one number, the share of a process that runs on the step,
and D1-088 answers D1-063 for the frozen synthetic calibration. The
endpoint test does not provide a useful 0.05 upper bound on that share.
The author has set aside the position that time does not exist, and
D1-048 is closed; the walk does not refute that position. D1-065 answers
D1-064 for the rate of time. In the slow prescribed scalar field of D1-091,
the carried phase and motion converge to their ray laws, with a finite-gap
acceleration correction. Gapless transport is unchanged. This does not
derive the field or the light cones.

D3-013 decides the experiment queued after D3-012 and closes the marker
series. Within its prescribed model it bears on questions 1 and 4 of the
matrix (ARC-061, ARC-064): records made by change measure change, and the
time of an interval in which nothing changes is not in them. It does not
answer either question. The follow-ups of D1-093 (the shape of the ramp)
and D1-094 (larger rings) are parked. The queue returns to the common time
of different kinds of matter: the general question of strictly local walks
(D1-077) and what the measured free fall of different materials allows in
the field of D1-091, where the acceleration of a carrier depends on its
gap. The [review of 0.10.45](reviews/0.10.45.md) gives the reasons.

D1-097 and D1-098 carry out the free-fall iteration for single carriers.
D1-100 shows that a bound state need not follow them: for the contact-bound
pair the deviation is of first order in the step. Whether that holds for a
weakly bound body, or for a binding with a range of its own, decides how
strongly free fall constrains the walk. D1-101 and D1-102 test weak contact
binding. D1-126 records the finite-range execution limit: the frozen tail
and uncertainty checks do not establish an order or continuum offset. The
current programme queue and remaining certificates are in TODO.md.

The author's question D3-014 is answered for one quantum particle (D3-015):
the convention of the founding idea survives. For quantum fields it stays
open. No published treatment covers a change of units with rescaled masses
on a fixed background; for quantum matter on a classical background the
descriptions agree when the measure is transformed too, and the papers with
a dynamical metric disagree. The author's question D1-095 is answered for
one band (D1-099): a second time conjugate to mass is a description and
predicts nothing new there.

The author's hand-over document of 2026-12-01 brings a new approach, the
transfer of possibility and responsibility. It reverses twenty usual
dependences, one question each (ARC-061 to ARC-080), and states six working
hypotheses (ARC-051 to ARC-056) and a test of a common time: the rates of
several processes under several conditions must factorise (ARC-058).
D1-068 and D1-069 carry the test out in the walk. D1-074 to D1-076 answer
D1-047: a common limiting speed exists and is not a common time. Open are
a strictly local walk with a developable dispersion (D1-077), the gap
of a general composite (D1-073), and the author's question whether a common time
is exact or only as exact as it has been measured (D1-078). Question 3 is the founding idea and is answered above; the other
nineteen are open, and the [intake note](reviews/0.10.24.md) says what the registry
holds for each. The statement and the central question at the top are
unchanged. The author's newer sentences, ARC-055 and ARC-050, are recorded
as claims and would enter this file only as a change of formulation.

The first seven outstanding archive questions are:

| Claim | Question |
|---|---|
| ARC-040 | the full geometry and dynamics of general relativity |
| ARC-041 | the equivalence principle; mass, charge and spin |
| ARC-042 | the quantum rules and single outcomes |
| ARC-043 | the thermodynamic arrow of time |
| ARC-044 | a prediction not put in by hand |
| ARC-045 | what selects three dimensions |
| ARC-046 | a universal limiting speed |

ARC-047 (subsystems) is answered only for clock networks. In D1 a finite
measurement window can merge distinct difference frequencies. The next
comparison asks how much this matters through the first half-survival time.
The model-specific results leave ARC-044 open.

Smaller questions inside the existing models, for when they are wanted:

- a proved bound for readings under off-resonant tunnelling (D5-011 is only computed);
- local descriptions outside the n + 1 readings, such as the Kramers–Wannier dual of a chain;
- many clocks at once: Barbour's criterion that good clocks agree with each other;
- the change of units for fields that are not static.

## Method

- Every assumption can be questioned, including the original hypothesis of material time.
- What was assumed is kept apart from what was derived. The registry of claims records which is which.
- Known laws are reference points and tests, not mandatory postulates.
- No parameter is introduced only to fit an expected result.
- Negative results are kept and count as progress.
- The target is a dimensionless, representation-independent prediction that could refute a concrete realisation.

## State of evidence

ARC-105 bounds both composition couplings in the passive ARC-104 model
using two Earth-source comparisons. It does not infer a source law.

The registry in `registry/` lists every claim with its status and says whether
it is known physics. A claim is `derived` only when a written proof is in
`proofs/`. To print the registry:

```
uv run python -m hrcm.registry          # summary by direction
uv run python -m hrcm.registry --list   # every claim
```

In short:

- **Proved, with a written proof:** every result of the directions listed
  under "Decided so far", and every result of the archive that is a theorem
  (the clock network of 0.3, the eliminative results about graphs and lattices,
  the duration recovered from a path).
- **Recomputed from the archive:** the numerical tables and the three
  simulations (the history state of three clocks, the coupled pair, the lattice
  fields), and seventeen exact results of archive 0.36–0.67 (ARC-082 to
  ARC-104, as marked).
- **Only reported:** the optimisation runs of 0.7, which cannot be reproduced,
  the force law from volume and walk dimensions, the measured bounds quoted
  from the literature, and the results of archive 0.36–0.65 that were not
  recomputed (ARC-081, ARC-083 to ARC-085, ARC-094, ARC-101, ARC-102).
- **Shown false:** all of gravity as a property of matter, for an isolated mass
  (D3-003). A variable lapse on flat space as a description of gravity gives
  half the light deflection and is not a vacuum solution (ARC-011, ARC-012).
- **Withdrawn:** the cubic correction to Schwarzschild (ARC-014).

**Novelty.** Almost all of the results that have been checked against the
literature are known physics or reformulations of it, and the registry
marks them so. Forty results are marked `unknown`: ARC-098 and thirty-nine
results of D1 between D1-009 and D1-094. Each has a recorded
[screen](directions/d1-duration/literature-common-time/screen.md) that found
related work and not the statement as posed. Most are numbers or bounds
specific to the models of this repository, and `unknown` is not a claim of
novelty. Three elementary results were not found in a
literature search: D5-009, D1-002 and D1-004. The other claims marked `new`
are numerical values computed for the models of this repository, and the
withdrawn ARC-014. The results taken from archive 0.36–0.67 are known
physics used as controls. The six working hypotheses ARC-051 to ARC-056
were screened against named precedents and stay `unknown`. The marker
results D3-010 to D3-013 are reformulations of known mathematics. No
result predicts anything that standard physics does not. The dependence of the limiting speed on the
gap (D1-043) is a known property of the assumed walk, not a prediction of
the hypothesis.

## Directions

| Id | Direction | State | Question |
|---|---|---|---|
| D5 | [Reference clocks and subsystems](directions/d5-subsystems/README.md) | active; ARC-047 remains open beyond the clock-network model | Does the dynamics fix which degrees of freedom are the clocks? |
| D1 | [Duration from change](directions/d1-duration/README.md) | active | When do different processes measure the same duration, and what fixes their coupling to motion? |
| D3 | [What part of time can belong to matter](directions/d3-time-and-matter/README.md) | completed; follow-up records D3-010 to D3-013 closed in 0.10.44 | Which part of dilation can be moved into matter? |
| D4 | [When relations look like space](directions/d4-emergent-space/README.md) | parked | When do different probes agree on one geometry? |
| D2 | [Interacting quantum clocks](directions/d2-quantum-clocks/README.md) | closed | Its results are known; continued in D5. |
