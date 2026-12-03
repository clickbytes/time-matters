# Protocol of the uneven-field study (issue #4)

Frozen on 2026-12-03, before any lattice run and before any bound was
computed. Rough estimates made by hand in the session of that day are in
issues #3 and #4; they decide nothing here. Changes after the first result
are dated addenda at the end of this file.

## Question

The author's intuition of 2026-12-03: space-time may be uneven at small
scales, and we fly through it. In the model the field b(x) of D1-096 sets
the rest phase of every carrier, theta(x) = q b(x). What does a carrier show
when b has a small static random part and the carrier moves through it? Can
such unevenness act as a rule for events, by removing the interference of
heavy objects and leaving that of light ones? What do existing experiments
allow?

**Core questions it bears on.** ARC-042 (single outcomes), ARC-043 (the arrow
of time), ARC-044 (a prediction not put in by hand) and the author's question
D1-064.

**Outcome that would change the text of the hypothesis.** A loss of
interference whose dependence on the direction of our motion through the
cosmic rest frame is not in the literature and can be measured. That would be
a proposal for 0.11 and the author's decision. The opposite outcome closes
the idea as a rule for events (decision rules below).

## Assumptions

They are assumptions to be bounded, not statements of the hypothesis, and
enter the registry with kind `assumption`.

- **A1, the uneven field.** b(x) = 1 + eps(x), where eps is a stationary
  Gaussian random field with zero mean, variance sigma^2 and correlation
  function C, static in the rest frame of the lattice. The field acts as in
  D1-096: it scales the gap and nothing else.
- **A2, the frame.** The rest frame of the lattice is the frame in which the
  dipole of the cosmic microwave background vanishes. The laboratory moves
  through the pattern with the velocity w of the Sun in that frame, taken from
  `literature.md`. The yearly and daily changes of w are not used.

sigma and the correlation length are not fitted to anything. The study
reports what values measurements allow.

## Part L: the walk

### Model

One track is a ring of N = 4096 sites. One tick is U = S C(theta_x): the coin
exp(-i theta_x X) on every site, then the shift (upper component one site to
the right, lower one site to the left), as in `paradoxes/P04/model.py`. The
rest phase is theta_x = theta0 (1 + eps_x).

In momentum space the uniform step is W(k) = exp(-i k Z) exp(-i theta0 X),
with eigenphase omega in (0, pi), cos(omega) = cos(k) cos(theta0), group
velocity v = sin(k) cos(theta0) / sin(omega) and rate D = tan(theta0) /
tan(omega) (D1-043, D1-060).

The initial packet is on the positive branch (eigenvalue exp(-i omega)):
psi0(x) = sum over k of g(k) chi(k) exp(i k x), g(k) proportional to
exp(-(k - k0)^2 s^2) exp(-i k x0), with s = 64 sites and x0 = 512, normalised.

Patterns, with independent standard normal numbers eta_x:

- `white`: eps_x = sigma eta_x. Its structure factor is Chat(q) = 1.
- `smooth`: eps = sigma (g * eta) / norm, the periodic convolution with
  g(x) = exp(-x^2 / lc^2), lc = 8 sites, with norm chosen so that the variance
  of eps_x is sigma^2. Its correlation is C(x) = exp(-x^2 / (2 lc^2)) and its
  structure factor is Chat(q) = sum over x of C(x) cos(q x), computed from the
  kernel actually used.
- Two tracks with correlation rho: eps_B = rho eps_A + sqrt(1 - rho^2) eps',
  with eps' an independent pattern of the same kind.

Random numbers come from `numpy.random.default_rng([20261203, case, stream])`
with the case index of the results table.

### Quantities

A carrier is put on two tracks A and B in equal superposition, with the same
packet on each. There is no hopping between tracks.

- c_r(n) = <psi_A(n) | psi_B(n)> for realisation r, summed over sites and
  both components.
- Visibility V(n) = | mean over r of c_r(n) |, from 400 realisations.
- Fitted rate: least squares of -ln V(n_j) = Gamma n_j through the origin,
  over the sample ticks n_j = 50, 100, ..., 2000 at which the predicted
  exponent is at most 2.5. Its standard error is the standard deviation of the
  fit over 200 bootstrap resamples of the realisations.
- Reflected weight R(n): the weight of psi_A on the positive branch at
  k < 0, sampled every 10 ticks.

### Predictions, fixed here

To second order in sigma:

- forward rate Gamma_f = theta0^2 sigma^2 D^2 Chat(0) / v;
- backward rate Gamma_b = theta0^2 sigma^2 Chat(2 k0) / v, with matrix
  element |<chi(-k)| X |chi(k)>|^2 = 1, which follows from the unit vector of
  D1-060;
- **L1, side by side.** V(n) = exp(-(1 - rho) (Gamma_f + Gamma_b) n).
- **L2, reflection.** On one track, R(n) = Gamma_b n while Gamma_b n is small.
- **L3, in line.** Two packets on one track, the second d = 256 sites behind
  the first, compared after shifting the second forward by d:
  c_r(n) = <psi_A(n) | T_d psi_B(n)>. With the smooth pattern the visibility
  does not decay; it stays at the plateau exp(-Gamma_f d / v).
- **L4, control in time.** A field uniform along each track and redrawn at
  every tick, delta theta_A(t) = theta0 sigma xi_A(t), tracks correlated by
  rho: V(n) = exp(-(1 - rho) theta0^2 sigma^2 n) exactly, for any packet.
- **L5, no gap.** For theta0 = 0 the step does not contain the field and
  c_r(n) = 1 to rounding.

All rates are evaluated at the central momentum k0.

### Grid

| Set | theta0, k0 | Pattern | sigma | rho |
|---|---|---|---|---|
| L1 smooth | (0.1, 0.05), (0.1, 0.2), (0.2, 0.1), (0.2, 0.4) | smooth | 0.05, 0.1 | 0, 0.5 |
| L1 white | the same four | white | 0.1, 0.2 | 0 |
| L2 | the same four | white | 0.1, 0.2 | one track |
| L3 | (0.1, 0.2) with sigma 0.2; (0.2, 0.4) with sigma 0.1 | smooth | as stated | one track, d = 256 |
| L4 | (0.1, 0), (0.1, 0.2), (0.2, 0) | uniform, redrawn each tick | (0.1: 0.25), (0.2: 0.125 and 0.25) | 0, 0.5 |
| L5 | (0, 0.2) | white | 0.2 | 0 |

The two cases of L3 are chosen so that Chat(2 k0) is below one hundredth of
Chat(0): the smooth pattern then does not reflect the carrier, and the test
isolates the phase.

A case of L1 is eligible if its predicted exponent at tick 2000 is at least
0.5 and at least five sample ticks enter the fit. A case of L2 is eligible if
at least three sample ticks have Gamma_b n at most 0.1; its fit is
R(n) = Gamma n through the origin over those ticks.

### Requirements

- **L1.** Every eligible case: | Gamma_fit - Gamma_pred | at most the larger
  of 0.10 Gamma_pred and three standard errors.
- **L2.** Every eligible case: | Gamma_fit / Gamma_b - 1 | at most 0.15.
- **L3.** For every sample tick n at least 2 d / v: | V(n) - plateau | at
  most the larger of 0.05 and three standard errors of V(n). And the ratio of
  the in-line visibility to the side-by-side visibility of the same case at
  tick 2000 (rho = 0, from the prediction L1) is at least 3.
- **L4.** Every case: | Gamma_fit - Gamma_pred | at most the larger of
  0.05 Gamma_pred and three standard errors.
- **L5.** | c - 1 | below 1e-12 for every realisation and tick.

A requirement that fails is reported as it is. No grid value, threshold or
fit window is changed after a run.

Compute limit: the whole of Part L within 40 minutes on one thread
(`OPENBLAS_NUM_THREADS=1`).

## Part C: the continuum

The same assumptions in three dimensions, for a point mass m at rest in a
laboratory that moves at velocity w through a static Gaussian field with
<eps(r) eps(r')> = sigma^2 exp(-|r - r'|^2 / (2 l^2)). The Hamiltonian is
m c^2 (1 + eps) + p^2 / 2m, the ray limit of D1-096. To be proved in a
written proof and checked by numerical quadrature:

- **C1.** Two paths a vector d apart, held for a time T much longer than l / w:
  the variance of their phase difference is
  2 (m c^2 / hbar)^2 sigma^2 sqrt(2 pi) (l T / w) (1 - exp(-d_perp^2 / (2 l^2))),
  where d_perp is the part of d transverse to w, and the visibility is the
  exponential of minus half of it. The part of d along w does not enter.
- **C2.** The momentum diffuses only transverse to w:
  d<p_i p_j>/dt = (m c^2)^2 sigma^2 sqrt(2 pi) / (l w) (delta_ij - w_i w_j / w^2),
  so the heating per unit mass is h = c^4 sigma^2 sqrt(2 pi) / (l w).
- **C3.** C1 for d_perp much larger than l is the lattice rate Gamma_f of
  Part L with rho = 0 and D = 1, after the change of units.

## Part B: what measurements allow

Inputs come only from entries of `literature.md` that were verified from the
full text or the abstract. They are entered in `experiments.toml`, each number
with its source, and committed before `bounds.csv` is computed.

- **B1, matter-wave interferometers** named in `literature.md`: mass m, time
  in superposition T, path separation d, the size of the particle, and the
  least ratio f of observed to expected visibility. If the paper gives only
  the observed visibility, f is that visibility. The bound is
  variance (C1) at most 2 ln(1 / f), with d_perp = d / sqrt(2) as the
  convention for an orientation that changes during the day. For a grating
  interferometer, T is the flight time from the first to the last grating and
  d is the delocalisation the paper states, or the grating period if it
  states none. C1 holds the two paths at a fixed separation, which a grating
  interferometer does not do, so B1 is an estimate of the order of magnitude.
- **B2, heating of free cold atoms**: a measured upper bound h_max on the
  heating per unit mass. The bound is h (C2) at most h_max.
- Bulk matter is not used: the response of bound matter to a pattern swept
  at w is not derived here.

Grid: l from 1e-9 m to 1e-3 m in half decades (13 values). For each l:

- sigma_max(l), the smallest of the bounds, and which experiment sets it;
- M_1s(l) = (hbar / c^2) sqrt(w / (sqrt(2 pi) l sigma_max^2)), the mass of a
  point object that at sigma_max loses its interference in one second when
  held on two paths transversely more than l apart;
- flags: `point_ok` is true when the interfering particle of the bounding
  experiment is smaller than l; `point_like` is true when a sphere of mass
  M_1s and density 2000 kg/m^3 has a radius of at most l / 2. Rows with a
  false flag are reported and take no part in the decision;
- the equivalent collapse rate per nucleon,
  lambda_eq = (m0 c^2 / hbar)^2 sigma_max^2 sqrt(2 pi) l / w with m0 the atomic
  mass unit, for comparison with published exclusion plots (r_C = l / sqrt(2)).

## Decisions

1. **The laws of the walk** hold if every eligible case of L1 to L5 passes.
2. **Novelty of the direction dependence** (C1 and C2). `known` if
   `literature.md` finds it stated for collapse models, random gravitational
   potentials or any noise frozen in a preferred frame. `new` only if the
   recorded search finds no such statement and a second, independent search
   agrees; this is not a claim of priority. Everything else in the study is
   expected to be `known` or `reformulation`.
3. **The idea as a rule for events**, from the rows of Part B with both flags
   true:
   - *open and within reach* if M_1s is at most 1e9 atomic mass units for
     some l;
   - *open, out of reach* if M_1s is below 1e-9 kg for some l but above 1e9
     atomic mass units for all;
   - *closed* if M_1s is at least 1e-9 kg for every l.
   In every case the noise removes interference and does not select one
   outcome; the study says so.
4. Nothing here changes `HYPOTHESIS.md`. Adopting A1 or A2 would be a change
   of formulation.

## What the study does not do

- The origin of the unevenness. A1 is an input; a field made by matter is
  issue #9.
- A field that scales the whole step (D1-102), in which light is affected.
- Unevenness that changes in time by itself, except as the control L4.
- Bodies larger than the correlation length, and bound matter.
- The yearly and daily modulation in numbers (only the dependence on d_perp).

## Files

| File | Content |
|---|---|
| `src/hrcm/uneven_field.py` | the walk with a pattern, the predictions, the continuum formulas and the bounds |
| `tests/test_uneven_field.py` | analytic checks, small reproducible slices of the tables |
| `directions/d1-duration/uneven-field/run.py` | writes `lattice.csv`, `visibility.csv`, `bounds.csv` |
| `directions/d1-duration/uneven-field/experiments.toml` | inputs of Part B with sources |
| `directions/d1-duration/uneven-field/replication.py` | an independent implementation of three to five numbers |
| `directions/d1-duration/uneven-field/README.md` | the study note |

## Addendum 1 (2026-12-03, before any bound was computed)

The literature note is complete. This addendum fixes the inputs of Part B and
corrects one decision rule. No lattice result had been seen and `bounds.csv`
did not exist when it was written.

1. **Velocity.** w = 369.82 km/s (Planck 2018, Table 3).
2. **B1 uses one interferometer**, Fein et al. 2019. Mass 26,777 Da. T is the
   coherence time the Letter states, 7.5 ms. The Letter states no path
   separation, so d is the grating period, 266 nm. The Letter gives the ratio
   of observed to expected visibility as 0.93 +- 0.06; f is that value less
   two standard errors, 0.81. The size of the molecule is not in the Letter;
   it is taken as the diameter of a homogeneous sphere of that mass at
   1000 kg/m^3, 4.4e-9 m. That is an estimate, and the molecule is not a
   sphere.
3. **The half-metre atom interferometer** (Kovachy et al., Nature 528, 530) is
   not used. Only its abstract could be read, and the atom and the time in
   superposition are not verified. Its separation of 54 cm would bound large
   correlation lengths far better than item 2 does.
4. **B2 uses one bound**, the free rubidium cloud of Kovachy et al., Phys.
   Rev. Lett. 114, 143004: a heating rate of 20 +- 30 pK/s, taken at two
   standard errors, 80 pK/s. By C2 a measured direction at the angle alpha to
   w heats at k_B dT/dt = m h sin^2(alpha). With the convention of B1 for an
   orientation that changes during the day, the mean of sin^2 is one half, so
   h_max = 2 k_B (dT/dt) / m = 1.53e-8 W/kg for m = 86.909 u. The trapped
   caesium condensate of Laloe et al. is not used, because it is not free.
5. **Correction of decision rule 3.** As frozen, the rule would call the idea
   "within reach" on the strength of a large correlation length, where an
   object would have to be held on two paths more than that length apart: a
   millimetre at the top of the grid. That is not within reach of any
   experiment. The words "for some l" in the first two cases of rule 3 now
   mean: for some l of the grid that is at most the separation already shown
   for molecules, 266 nm. The third case, *closed*, is unchanged and uses all
   rows with both flags true. The rule was changed after rough estimates made
   by hand and before any computed bound; the change makes the first case
   harder to meet.
6. **Novelty.** The literature note finds the direction dependence stated in
   words (Adler 2018: the noise of collapse models at rest in the frame of
   the cosmic background, with a direction dependence "that has not been
   systematically incorporated into phenomenological studies") and no
   calculation of it. By decision rule 2 the transverse-only law is therefore
   not labelled `new`.

## Addendum 2 (2026-12-03, after the lattice run and the replication)

Nothing above is changed. This addendum records the outcome of the frozen
requirements and what was added after it.

1. **Outcome.** The run took 1234 s on one thread. Of 43 cases 36 were
   eligible; 32 passed and 4 failed:
   - L1, smooth pattern, (theta0, k0) = (0.1, 0.05), sigma 0.1, rho 0: fitted
     rate 0.005695 against 0.006860, 17 percent low, standard error 0.000207;
   - L2, (0.1, 0.05), sigma 0.2: fitted over predicted 0.593;
   - L2, (0.2, 0.1), sigma 0.1: fitted over predicted 0.798;
   - L3, (0.1, 0.2), sigma 0.2: the visibility is not flat. It is 0.57 at
     tick 500 and 0.49 at tick 2000 against a plateau of 0.605; the largest
     deviation is 0.123. Its ratio to the side-by-side prediction is 18.
   L4 passed in all 8 cases and L5 to 2.2e-16. By decision rule 1 the laws of
   the walk, as frozen, do not hold in every eligible case.
2. **Replication.** An independent code (shift in momentum space, pattern
   built from its structure factor, its own seeds, 200 realisations) ran seven
   cases. Six passed. The L2 case (0.1, 0.05), sigma 0.2 failed there too, at
   0.587. The values of the two codes agree within three combined standard
   errors in every case compared.
3. **Added after the result, and no requirement.** `second_order` in
   `src/hrcm/uneven_field.py` evaluates the same second-order perturbation
   theory at a finite number of ticks, without the long-time limit that the
   predictions of Part L took. The requirement L2 used the long-time rate in a
   window that ends at tick 110, while the limit needs a number of ticks large
   against 2 pi over the distance of the eigenphase from its band edge: 534
   ticks for (0.1, 0.05) and 270 for (0.2, 0.1). At finite time the same theory
   gives 0.62 and 0.86 of the long-time rate in the two failed cases and
   between 0.98 and 1.00 in the five that passed. In all seven the lattice is
   4 to 8 percent below it. The fault is in the protocol, which stated the
   long-time law without its condition.
4. **The failed L1 case.** Up to an exponent of one half the measured
   exponent follows second order at finite time within 10 percent in the four
   cases examined, this one included. Second order has a slow onset, 0.14 at
   tick 50 where the long-time rate gives 0.34, followed by an overshoot, and
   the two cancel in its fit through the origin. The lattice shows the onset
   and not the overshoot: at the end of the window of seven sample ticks,
   exponent 2.5, it is 19 percent below second order. The scattering rate of
   this case is 0.58 of the distance to the band edge, so an expansion in weak
   scattering is not safe there; but the case with the same pattern and
   rho = 0.5 passes at 1.002. The cause is not established.
5. **The failed L3 case.** The protocol chose the cases of L3 with Chat(2 k0)
   below one hundredth of Chat(0) and called the reflection negligible. In
   the failed case Gamma_b n reaches 0.11 by tick 2000; in the case that
   passed it is 2e-8. The decline of the visibility after tick 500 is of that
   size. This reading is not tested either.
6. **Files added.** `tests/test_uneven_field_bounds.py`,
   `tests/test_uneven_field_finite_time.py`, `tests/test_uneven_field_outcome.py`
   and `tests/test_uneven_field_replication.py`.
7. **What the failures do not touch.** Part C is a separate derivation,
   checked by quadrature. For an atom in the laboratory the distance to the
   band edge is its kinetic energy against the cosmic frame over hbar, about
   1e20 per second, and the rates of Part B are of the order of one per second.
   The lattice runs do not reach that regime and do not test it.
