# D1 — Duration from change

**Branch:** `d1-duration` · **State:** active, current research priority · **Registry:** `registry/d1.toml` (ids `D1-nnn`)

## Question

Jacobi's principle reconstructs a duration from the path of the whole system
alone. A subsystem can try to do the same with its own path and its own energy.
Which subsystems are good clocks, in the sense that their own duration agrees
with the duration of the whole?

Since D1-007 the direction also studies a process carried by a moving
excitation of a quantum walk. Which couplings of an internal generator to
motion share the rest data, what selects one of them, and how is the rate
of such a process tied to the matter that carries it? The questions that
are open now are listed in the [research queue](../../TODO.md) and in the
[open questions](../../OPEN_QUESTIONS.md).

## Starting point on main

- ARC-003: configuration space, metric, potential and energy are assumed.
- ARC-023: the duration of a path is reconstructed without a time variable.
- ARC-024: a state and its binding share one dynamics; time is recovered from the path.

## Results so far

[D1-127 — Two mass-linear split steps](local-product/README.md).
Two independently sealed analytic arguments and exact symbolic checks exclude
an exact common-rate law for the full frozen coefficient simplex, including
its boundaries. General finite-range D1-077 and locality of spatially varying
`U^b` remain open. The programme now prepares the #9 source proposal.

[D1-126 — Finite-range pair execution limit](ranged-pair/README.md).
Three independent methods retain the full frozen grid. The discrete
comparisons agree, but tail, spectral-enclosure and continuum-accuracy
requirements fail; both ranges remain unresolved. No order or atom bound
is inferred. The approved programme proceeds to #17.

[D1-115 to D1-117 — An uneven field, seen by matter that flies through it, removes interference only across the motion](uneven-field/README.md). If the field that sets the rate of matter had a small random part, frozen in the cosmic rest frame through which the laboratory moves at 370 km/s, heavy objects would lose their interference at a rate proportional to the square of the mass, only between paths separated across our direction of flight, and light would not be touched. Free particles allow a random part of at most 1.7e-22 at a grain size of 100 nm; there an object of 5,000 atomic mass units would lose its interference in a second. The noise is of the kind collapse models use and selects no outcome; its direction dependence is stated in words in the literature and was not found calculated. On the walk 32 of 36 frozen test cases passed and four failed. Both assumptions are inputs; nothing changes in the hypothesis.

[D1-119 — The daily signal of the uneven field](daily-signal/README.md). If the uneven field exists, the loss of interference of a heavy object follows the angle between the axis of the apparatus and our direction of flight through the cosmic frame, once per sidereal day: for a horizontal east-west axis in Vienna the visibility of the molecule of Fein et al. would run between 0.99 and 0.82 at the largest strength the measurements allow, for a vertical axis only between 0.85 and 0.82. A table of predictions, computed twice by independent methods; not a result about nature.

[D1-102 — A field that scales the whole step makes the red shift universal and leaves free fall to the inertia of the binding](weak-pair/README.md). If the field slows the whole step, motion and binding included, every bound state has the universal red shift and falls with the factor w0 J. For the weakly bound pair this misses one carrier by 0.001 to 0.013 at the smallest step, at first order where it is resolved: the inertia of the binding.

[D1-101 — A weakly bound pair also falls with a deviation of first order in the step, proportional to the contact phase](weak-pair/README.md). With binding of 0.2 to 13 percent of the summed gap the fall factor of the contact pair still deviates at first order in the step, by 0.26 |φ| times the scale of the gaps. Separate constituents are not the limit. The red shift misses the binding, which the field does not slow.

[D1-100 — A contact-bound pair falls by none of the readings of a composite carrier, with a deviation of first order in the step](composite-fall/README.md). The bound state of D1-090 in the field of D1-096 has a fall factor of 0.58 to 0.77 where the readings of D1-073 give 0.88 to 0.99. As the gaps shrink at a fixed contact phase the deviation from 1 halves with them: first order in the step, about one rest phase in size. The step bounds of D1-098 are not established for bound matter. The state is deeply bound and its contact has the range of one site.

[D1-099 — The time carried by matter as a fifth coordinate: a common time is the absence of independent spreading in it](fifth-coordinate/README.md). The time carried by matter is the Fourier conjugate of the rest phase. A packet spreads in it as in position, and a common time (D1-074) means spreading in one direction only. No observable arises beyond the four-dimensional description.

[D1-097 — In a field that scales the gap, the red shift is universal and free fall is not](free-fall/README.md). Resting clocks of all carriers are slowed alike, and a carrier falls with the general-relativistic acceleration times θ cot θ. If each atom is one carrier, the measured fall of titanium and platinum alloys bounds the step at 5.6e-34 s, 34,000 times below the clock bound. With separate constituents the bound is 4.0e-29 s.

[D1-092](stored-ion-rates/pion-muon.md). This follows D1-085 and assumes the D1-080 mapping for each separate bound. A composite pion or ion needs independent effective-carrier evidence.

[D1-091](rate-and-inertia/field.md). D1-091 answers D1-067 for the stated scalar profile: the acceleration to logarithmic clock-gradient ratio has the finite-gap factor theta cot(theta). It does not derive gravity or light bending.

[D1-090](common-time/contact-pair.md). D1-090 answers the tested D1-073 composite models, not general composition. Ion extrapolation needs a calibrated effective carrier.

[D1-089](../../proofs/D1-089.md). D1-089 excludes specified local families. The general existence question D1-077 remains open.

[Claim-by-claim literature screen](literature-common-time/screen.md). Novelty stays unknown where the readings do not decide the full claim.

[D1-088](weighted-trigger/share.md). D1-088 answers the synthetic D1-063 design for this conservative continuous-share certificate, not the optimal attainable limit.

[D1-087](fixed-clock/decay.md). D1-057 remains open for an unprescribed, exactly stationary preparation. D1-087 answers only the finite additive ladder benchmark.

One 32-level clock reproduces the phases of two resting probes with
matched gaps. Keeping the clock and preparation fixed while detuning one
probe gives a calculable error in the inferred phase. Exact stationarity
requires an available clock energy difference for each marginal probe
coherence. [Fixed-clock study D1-086](fixed-clock/README.md).

The [literature note on a common time](literature-common-time/README.md)
reads what is published for both readings. The paper that treats the mass
of a Dirac walk as a variable uses the walk of this direction and does not
repair it; from its null vector the rate of the walk is the
special-relativistic one times the cosine of the momentum (D1-081). A
developable dispersion must have branch points that move in straight lines
(D1-082). Each of the three measurements reviewed in D1-083 uses one
kind of clock. A step that hops to every distance has an exactly common time
for all rest phases (D1-084). Electron capture by stored Pr-140 and Pm-142
gives a moving rate ratio to 3.4% at one nominal speed. Even an ideal rest
comparison would need far better moving precision to distinguish the walks.
[Stored-ion sensitivity, D1-085](stored-ion-rates/README.md).

The [two-readings study](two-readings/README.md) takes up the author's
objection that every confirmation of relativity has finite precision and
that observation is limited by light and perception (D1-078). The test of a
common time needs neither: it compares two clocks at one place. If a common
time is exact, two-band walks of degree one allow only an absolute one,
untouched by motion (D1-079). If it is only as exact as measured, both
walks pass, with deviations of opposite sign and different growth with the
rest energy (D1-080).

The [all-gaps study](all-gaps/README.md) asks whether another walk gives
all rest phases one time (D1-047). A common time for all rest phases is the
condition that the dispersion, over momentum and rest phase, is a
developable surface; it implies one limiting speed and an inertial mass
proportional to the rest phase up to an offset (D1-074). The split-step
walk with one fixed coin has one limiting speed for all rest phases and
still no common time, because the rate follows the coin that carries the
energy (D1-075). No two-band family of the form
$\cos\omega=A(m)\cos k-B(m)$ has one (D1-076). Strictly local walks with
larger registers remain open in general (D1-077); D1-089 excludes one four-band branch and the stated split products.

The [common-time study](common-time/README.md) carries out the author's
test of a common time (ARC-058): the rates of several processes under
several conditions must factorise. Inside one carrier they do exactly when
every process has the same share of internal energy without inertia
(D1-068). Between carriers of different gaps they do not, and the squared
rates miss it by one term, a product of a factor of the carrier and a
factor of the speed (D1-069). With one lattice step for all matter
(D1-071) the deviation grows with the square of the mass, so a clock on
ions bounds what a muon lifetime may show (D1-072). The effective gap of a general composite remains open (D1-073). Neither gap recipe works for the selected contact-pair bands (D1-090).

The [rate-and-inertia study](rate-and-inertia/README.md) takes up the
author's aim to prove that time is strictly tied to matter (D1-064). For
the rate of processes the tie is an identity: a carried process is slowed
by motion exactly as much as its energy changes the motion of its carrier
(D1-065). That all internal energy has inertia is assumed and measured, and
the order of events is not tied to matter (D3-003). The position that time
does not exist is set aside.

The [binding-rate study](binding-rate/README.md) goes back over the earlier
results with the author's hypothesis that time results from the binding
with space (D1-058). The coin of the walk binds the two directions of
motion, and the rate of a gap-coupled process is the expectation of its
generator (D1-060). Rest data leave the internal generator acting through
that operator or on the step alone, and the hypothesis, like the relativity
requirement, selects the first (D1-061). The two couplings become one
number, the share on the step (D1-063).

The [stationary-state study](stationary-state/README.md) takes up the
author's question what follows if time does not exist (D1-053). One
stationary state, with no succession of states, contains the decay of a
moving excitation as a pattern along position, and its lengthening as a
decay length proportional to momentum (D1-054). An excitation at rest shows
no decay there. The order of sites replaces the order of steps, and in the
rule the two differ only through the gap (D1-055).

The [unlabelled-history study](unlabelled-history/README.md) takes up the
author's question whether time is only a convention (D1-048). With the
labels removed, the set of states of a history still fixes the order up to
reversal and the ratios of durations, unless the history repeats exactly.
It does not fix the labels, the unit or the direction (D1-049). Dilation
remains as a relation between two processes (D1-050).

The [coupling-selection study](coupling-selection/README.md) answers D1-041
inside the family spanned by the two couplings of D1-007. Gap coupling is
the only member whose carried process runs at the rate of a moving clock
under the relativity requirement D1-042, and that rate is Lorentz's formula
with the excitation's own limiting speed (D1-043, D1-044). The requirement
is an assumption, and the limiting speed depends on the gap (D1-047).

The [delay-weighted comparison](weighted-trigger/README.md) resolves all 17
earlier count-band overlaps at 26,249 trials and checks the updated rule on
56 new calibrations with independent clock logs.

The [calibrated oscillator study](oscillator-clock/README.md) propagates the
same trigger error through rest and moving observations. At 26,249 moving
trials the model count bands separate on 39 of 56 fresh calibrations.

The [clock-window study](clock-window/README.md) compares both moving
couplings on fresh calibrations when the readout identifies a range of steps.

The [continuous-cell study](continuous-cells/README.md) encloses all warps
and tilts for the D1-033 failure record and checks both interval endpoints.

The [off-grid coverage study](off-grid/README.md) tests the selected single
step at intermediate spectra and exhibits a calibration that excludes the true crossing.

The [split-readout study](split-readout/README.md) compares joint moving
counts with the best calibration-selected single step at the same budget.

The [calibration transfer study](calibration-transfer/README.md) compares
the two fixed moving readout steps on 100 new records.

The [moving readout](moving-readout/README.md) tests step 265 against all
63 count-compatible spectra and compares single-step designs at fixed cost.

The [finite-count experiment](finite-counts/README.md) compares intrinsic
ambiguity, multiband enclosure and the shot budget for the 266-step crossing.
The [pair-kernel study](pair-certificate/README.md) narrows the seven-band
interval and tests translations against every calibrated tail.
The [spectral witness search](spectral-witnesses/README.md) exhibits a
12-step ambiguity for the same finite-count record and explains the special
constraints imposed by alternating saturated errors in deterministic data.

The [spectral-tail study](spectral-tails.md) extends unresolved survival
intervals to narrow resonances inside a broad product band (D1-020/021).

The [unresolved survival study](unresolved-survival.md) gives a finite-data
envelope and a certified first-crossing interval under narrow support.

The [phase and survival study](phase-survival/README.md) extends D1 to a
nonperiodic readout. D1-007 to D1-012 specify and test two closed models.
[Resolved-mode spectroscopy](mode-spectroscopy/README.md) answers D1-013:
two mode frequencies discriminate the couplings. D1-017 asks what remains
inferable with finite resolution in a dense product spectrum.

Code: `hrcm.subclocks`. Tests: `tests/test_subclocks.py`.

- **D1-001 (derived, [proof](../../proofs/D1-001.md)) — rate identity.** A
  subsystem with kinetic energy T and energy E(t), reading its own Jacobi time
  with a fixed nominal energy E0, runs at the rate (1 + (E0 − E)/T)^(−1/2)
  relative to the whole. To first order this is 1 + δE/(2T), with δE = E − E0.
  The first-order formula was the original conjecture of this direction; it is
  an identity, not a result. The reading does not exist where the potential of
  the subsystem reaches E0.
- **D1-002 (derived, [proof](../../proofs/D1-002.md)) — turning points break
  it.** An oscillator whose energy is misjudged by a fraction ε undercounts each
  period by (2/π)·arctan(sqrt(ε)), about (2/π)·sqrt(ε). A body in free motion
  undercounts only by about ε/2.
- **In the coupled pair of ARC-024** the state subsystem, reading time with its
  initial energy, has no reading on about 1.3 % of the trajectory, all of it
  near turning points.
- **D1-004 (derived, [proof](../../proofs/D1-004.md)) — good clocks read from
  the path.** If the kinetic energy stays above T_min and the energy within ΔE
  of the nominal value, the reading is off by at most about ΔE/(2·T_min) of the
  elapsed time. Free motion attains this.
- **D1-005 (derived, [proof](../../proofs/D1-005.md)) — good clocks that count
  periods.** The rate is P(E0)/P(E). A harmonic oscillator is exact at every
  energy; a pendulum is not.
- **D1-006 (computed).** In the coupled pair the counting clock runs slow by
  0.57 %, because the binding changes the oscillator's potential.
- **D1-003 (answered)** by D1-004 and D1-005: a good clock is one whose reading
  is insensitive to what it exchanges with the rest, and which property that
  requires depends on how the clock is read.

A caution that the proofs state as well: these results concern the reading of
duration from the *length of the path*. A clock that counts its periods reads
time differently, and the period of a harmonic oscillator does not depend on
its energy at all.

## Tasks

These tasks and the exit criteria below concern the subsystem clocks of
D1-001 to D1-006. The tasks of the walk studies are kept in the
[research queue](../../TODO.md), and each study note ends with its own next
branches.

1. ~~Record the findings above as claims with tests and proofs.~~ Done in 0.8.3.
2. ~~Characterise good clocks (D1-003).~~ Done in 0.9.4 (D1-004, D1-005).
3. ~~Test the condition on the coupled pair (ARC-024)~~ (D1-006). Still open:
   a small N-body system, where the clocks are orbits.
5. Many clocks: Barbour's criterion is that good clocks agree with each other.
   Show that subsystems satisfying D1-004 agree pairwise within the sum of their
   bounds, and find what a set of mutually agreeing clocks determines when none
   of them is known to be good.
4. Compare with Barbour's criterion that good clocks "march in step", and with
   the proposals for which change a Machian time should be abstracted from.

## Exit criteria

- **Result:** a theorem with an explicit bound, a class of subsystems it applies
  to, and a numerical check.
- **Refutation:** a family where subsystems that satisfy the condition still
  disagree at leading order.

## Out of scope

The arrow of time and the order of events (ARC-043). D1 concerns duration only.

## Literature

- J. Barbour, B. Bertotti, *Mach's principle and the structure of dynamical theories* (1982).
- J. Barbour, *The Nature of Time* (2009), [arXiv:0903.3489](https://arxiv.org/abs/0903.3489).
- *Jacobi's Principle and the Disappearance of Time*, [arXiv:0804.2900](https://arxiv.org/abs/0804.2900).
- E. Anderson, *Machian time is to be abstracted from what change?*, [arXiv:1209.1266](https://arxiv.org/abs/1209.1266).

[D1-093 — A matched journey clock can miss the rest survival prediction](../../directions/d1-duration/matched-journeys/README.md). Sharp switching gives a 9.29 percentage point rest-prediction error. All 20 eligible comparisons between moving routes lie below one point.

[D1-094 — A fourth bound boson can increase the disagreement between two probes](../../directions/d1-duration/boson-probes/README.md). Four of nine strength–speed combinations resolve an increase from three particles to four. The other five leave the trend unresolved.
