# Task for the next agent: can a strictly local lattice model give all kinds of matter one time?

## Current handover

[D1-102 — A field that scales the whole step makes the red shift universal and leaves free fall to the inertia of the binding](directions/d1-duration/weak-pair/README.md). The inertia of a large bound pair with an interaction of its own range; then the paper.

[D1-101 — A weakly bound pair also falls with a deviation of first order in the step, proportional to the contact phase](directions/d1-duration/weak-pair/README.md). A field that acts on the whole step, motion included: does a bound pair then fall and tick as one carrier? Then the paper.

[D1-100 — A contact-bound pair falls by none of the readings of a composite carrier, with a deviation of first order in the step](directions/d1-duration/composite-fall/README.md). A weakly bound pair, or an interaction with a range of its own, in the field of D1-096: does the first-order term of D1-100 stay? Then the paper.

[D1-097 — In a field that scales the gap, the red shift is universal and free fall is not](directions/d1-duration/free-fall/README.md). What a composite carrier is (D1-073) moves the bound by five orders of magnitude. Next: the quantum question D3-014, then the bound pair of D1-090 in the field.

D3-014, the author's question of 2026-12-02: does the change of units stay a convention for quantum matter? Open; second on the [queue](TODO.md).

[Consolidation at 0.10.45: literature, drift and the queue](reviews/0.10.45.md). Next: free fall of different carriers in the field of D1-091, then D1-077.

[D3-013 — Marker banks needed to identify a duration, and the error with too few](directions/d3-time-and-matter/marker-identifiability/README.md). The cubic-bank experiment is decided without sampling and the marker series is closed.

[D3-012 — A third activity shifts the two-bank duration reading from 32 to 36](directions/d3-time-and-matter/third-activity/README.md). Challenge a third marker bank with a cubic activity response on histories with identical first and second cumulative hazards.

[Three studies of common time and the next experiment](reviews/0.10.42.md).

[D3-010 — Two calibrated marker populations identify active duration](directions/d3-time-and-matter/trace-clocks/README.md). Challenge the two-channel duration calibration with an independently prepared third activity and predict the resulting bias before collecting records.

[D1-094 — A fourth bound boson can increase the disagreement between two probes](directions/d1-duration/boson-probes/README.md). Refine the momentum sampling at fixed speed and test the trimer-to-tetramer increase on larger rings.

[D1-093 — A matched journey clock can miss the rest survival prediction](directions/d1-duration/matched-journeys/README.md). Repeat the matched-clock test with a different ramp shape at fixed endpoints and check whether the sharp-switching residual persists.

[Earlier synthesis through 0.10.39](reviews/0.10.39.md).

[ARC-105](directions/d3-time-and-matter/fall-composition.md). ARC-105 answers ARC-059 within the two-parameter passive model and explicit composition envelope. Complete sample assays were not available.

[D1-092](directions/d1-duration/stored-ion-rates/pion-muon.md). This follows D1-085 and assumes the D1-080 mapping for each separate bound. A composite pion or ion needs independent effective-carrier evidence.

[D1-091](directions/d1-duration/rate-and-inertia/field.md). D1-091 answers D1-067 for the stated scalar profile: the acceleration to logarithmic clock-gradient ratio has the finite-gap factor theta cot(theta). It does not derive gravity or light bending.

[D1-090](directions/d1-duration/common-time/contact-pair.md). D1-090 answers the tested D1-073 composite models, not general composition. Ion extrapolation needs a calibrated effective carrier.

[D1-089](proofs/D1-089.md). D1-089 excludes specified local families. The general existence question D1-077 remains open.

[D1-088](directions/d1-duration/weighted-trigger/share.md). D1-088 answers the synthetic D1-063 design for this conservative continuous-share certificate, not the optimal attainable limit.

[D1-087](directions/d1-duration/fixed-clock/decay.md). D1-057 remains open for an unprescribed, exactly stationary preparation. D1-087 answers only the finite additive ladder benchmark.

The brief below is the historical handover. The [queue](TODO.md) gives the current next calculation.

- the two studies that lead here: `directions/d1-duration/common-time/README.md`
  and `directions/d1-duration/all-gaps/README.md`;
- the proofs: `proofs/D1-068.md`, `D1-069.md`, `D1-074.md`, `D1-075.md`;
- the code and tests: `src/hrcm/common_time.py`, `src/hrcm/dispersion.py`,
  `tests/test_common_time.py`, `tests/test_dispersion.py`;
- the registry of claims: `registry/d1.toml`; the open question is `D1-077`.

## 1. What you are asked to decide

There are two parts of equal weight.

**Part A, a question (D1-077).** Is there a family of *strictly local*
quantum walks on a line (finite range, finite internal register) whose
dispersion gives carriers of every rest mass in an interval the same
slowing at the same speed? Construct one, or prove that none exists and
state exactly which assumptions the proof needs.

- An example is the model the research should move to.
- An impossibility proof makes a deviation from a common time a property of
  every strictly local model of this kind, and then the form of that
  deviation is what such models can be tested on.

**Part B, a literature search.** The answer to Part A may already be
published. In addition, thirty-three earlier results of the repository
(D1-008 to D1-040) have no recorded literature search, and four later ones
(D1-074, D1-076, ARC-098 and the hypotheses ARC-051 to ARC-056) are marked
as unsearched. Almost everything checked so far turned out to be known
physics restated. Find out what is known.

Do Part B first: one paper named below may settle Part A.

## 2. Definitions you must use

**Family of steps.** A translation-invariant unitary step on a line with
eigenphase omega(k, m) per step. k is the quasi-momentum; m is the *rest
phase*, omega(0, m) = m, which plays the part of the mass. Units are one
site and one step.

**Speed and rate.**

- group velocity `v = d omega / d k`;
- rate of a carried process `R = d omega / d m`. This assumes that an
  internal energy of the carrier shifts its rest phase (gap coupling,
  assumption D1-059); R is then the rate at which the relative phase of two
  internal levels advances, and R = 1 at rest.

**Common time (ARC-058, the author's test).** For processes i under
conditions j, the matrix of rates R_ij has rank one: R_ij = a_i * c_j, all
2 x 2 minors zero, all cross ratios R_ij R_kl / (R_il R_kj) equal to one.
Here the conditions are *common speeds*: carriers that stay side by side.
A common time for all rest phases means R = F(v) with one function F.

**The walks in use.**

- Single step (D1-007): W(k, theta) = exp(-i k Z) exp(-i theta X),
  cos(omega) = cos(k) cos(theta), rest phase theta.
- Split step: W = T_down C(theta_2) T_up C(theta_1) with
  C(theta) = exp(-i theta X), T_up = diag(exp(-i k), 1),
  T_down = diag(1, exp(i k));
  cos(omega) = cos(k) cos(theta_1) cos(theta_2) - sin(theta_1) sin(theta_2),
  rest phase theta_1 + theta_2.
- Dirac control: omega = sqrt(k^2 + m^2), R = sqrt(1 - v^2) for every m.

## 3. What is established (verify independently; do not take it as given)

1. **Inside one carrier (D1-068, proved).** Processes carried by one
   excitation share a common time exactly when they have the same share of
   internal energy that enters through the gap. Minors:
   (b_i - b_k)(D_l - D_j).
2. **Single-step walk between carriers (D1-069, proved).**
   R_ij^2 = (1 - v_j^2) - v_j^2 tan(theta_i)^2: rank exactly two. Deviation
   from special relativity for small gaps: (theta^2 / 2) v^2 / (1 - v^2),
   second order in the rest phase.
3. **Criterion (D1-074, proved).** R = F(v) for all rest phases exactly when

       H = omega_kk * omega_mm - omega_km^2 = 0

   (the homogeneous Monge-Ampere equation: the dispersion is a developable
   surface over (k, m)). Consequences of R = F(v):
   - v and R are constant along the straight lines dk/dm = -F'(v);
   - the extremal speed in k does not depend on m;
   - the inertial mass 1 / omega_kk(0, m) is affine in m with slope
     -F''(0), which is 1 / c^2 for the Lorentz law;
   - a band with v = 0 at k = 0 and at k = pi can keep the law only on a
     window of rest phases of width at most pi / |F'(w)| for every attained
     speed w. This is a trade-off, not an impossibility.
4. **Split-step walk (D1-075, proved).** Its largest group velocity is
   min(|cos theta_1|, |cos theta_2|). Fix one coin at phi and let the rest
   phase be m = theta_1 + phi: every rest phase in (0, 2 phi) has the
   limiting speed cos(phi). But R^2 = 1 - v^2 / cos(m - phi)^2 exactly, so
   there is still no common time (rank two). At m = phi the law is exactly
   sqrt(1 - v^2). For small m the rate exceeds Lorentz's law with the common
   speed by the factor 1 + m tan(phi) beta^2 / (1 - beta^2),
   beta = v / cos(phi): first order in the rest phase.
5. **Two bands (D1-076, checked by exact symbolic computation, no separate
   written proof).** No family cos(omega) = A(m) cos(k) - B(m) has H = 0
   unless A and B are constant. The condition is a cubic in c = cos(k) with
   coefficients
   - c^3: A B (A A'' - A'^2)
   - c^2: (A^2 + B^2 - 1)(A'^2 - A A'') + A^2 (B'^2 - B B'')
   - c^1: A (A^2 B'' - 2 A A' B' + A A'' B + B^2 B'' - B B'^2 - B'')
   - c^0: (1 - B^2) A'^2 + 2 A A' B B' - A^2 B B''
6. **Quasi-local existence (a remark, not computed).** For analytic periodic
   omega_0(k) and analytic F with F(0) = 1, F'(0) = 0, the equation
   omega_m = F(omega_k) has an analytic solution near m_0
   (Cauchy-Kovalevskaya), and exp(-i omega(p, m)) is a unitary with
   exponentially decaying hopping. So the criterion can be met on a lattice
   if the step need not be strictly local.

## 4. What is open

- **Strictly local steps.** For finite range and a finite register,
  exp(-i omega) is a root of det(W(k) - lambda) = 0, a polynomial in lambda
  whose coefficients are Laurent polynomials in exp(i k). Use this
  algebraic constraint together with H = 0.
- **Two bands of degree one are closed (D1-079, release 0.10.29, proved).**
  For omega = alpha(m) + n k / 2 + Omega(k - q(m), m) with
  cos(Omega) = A(m) cos(kappa) - B(m), R = F(v) only if A and B are constant
  and alpha, q are affine; then R = alpha' - q' (v - n / 2), an absolute
  time. Verify it. Open: two bands with higher powers of exp(i k).
- **Four components and longer range.** H = 0 can be tested on the
  characteristic polynomial by implicit differentiation, without solving
  for omega.
- **Which F?** D1-074 allows any F. Is the Lorentz law the only one
  compatible with further requirements (a gapless limit, a group law for
  boosts)?
- **A written proof of D1-076.**
- **The window bound.** Is it sharp, and does combining it with strict
  locality give an impossibility?

## 5. What to do

1. **Literature** (cite exactly; say for each item whether you read it in
   full, only the abstract, or know it from a citation):
   - Apadula, Bisio, D'Ariano, Perinotti, *Symmetries of the Dirac quantum
     walk and emergence of the de Sitter group*, J. Math. Phys. 61, 082202
     (2020), arXiv:1806.03940. It treats the mass as a further degree of
     freedom and builds one walk for all masses. Does it give R = F(v) at
     equal group velocity? Is its step strictly local in the sense above?
   - Bisio, D'Ariano, Perinotti, *Special relativity in a discrete quantum
     universe* (arXiv:1503.01017); Bibeau-Delisle and others, *Doubly
     special relativity from quantum cellular automata* (arXiv:1310.6760);
     Bisio, D'Ariano, Tosini on the Dirac automaton (arXiv:1212.2839) and
     its uniqueness results.
   - Split-step walks as Dirac automata with a tunable speed (Kitagawa and
     others, Phys. Rev. A 82, 033429, 2010; Mallick and Chandrashekar 2016).
     Is the limiting speed min(|cos theta_1|, |cos theta_2|) stated there?
   - No-go results for exact Lorentz covariance of lattice dynamics.
   - Mlodinow and Brun, *Bounds on QCA lattice spacing from data on Lorentz
     violation*, Phys. Rev. D 112, 074513 (2025): which dependence of the
     limiting speed on mass do they use, and what bound follows?
   - Is the reduction of "one dilation law for all masses" to the
     Monge-Ampere equation in the literature on walks or on deformed
     relativity?
   - For D1-008 to D1-040: decay laws of moving unstable states (Giacosa
     2018; Khalfin; "decay law in flight"), quantum clocks in motion,
     moment-problem bounds on survival probabilities.
2. **Verify section 3 independently**, with your own derivations and code.
   Report any error plainly.
3. **Attack section 4**, in the order given.
4. **If the answer to Part A is no**, classify the deviation: for a strictly
   local family, what is the leading term of R / F_Lorentz - 1 in the rest
   phase, and which orders can occur?
5. **If time allows, composite carriers (D1-073).** Is a bound pair of two
   excitations one carrier with the rest phase of its total rest energy?

## 6. Rules of this programme (not optional)

- Keep what is **assumed** apart from what is **derived**. Gap coupling
  (D1-059), one lattice step for all matter (D1-071) and each walk are
  assumptions.
- **Record novelty honestly.** Say when a result is known. Never claim
  priority.
- **Do not introduce a parameter only to obtain the expected result.**
- **Negative results count.**
- Every theorem needs a written proof with its assumptions; every number
  needs runnable code with fixed parameters and a test. Report
  counterexamples and the limits of the evidence.
- Nothing here is a prediction of the hypothesis unless it follows without
  the assumptions above. So far nothing does.
- If you work in the repository: read `WORKFLOW.md` and `CLAUDE.md` first;
  repository text is English; new claims go into `registry/d1.toml` with ids
  following the last assigned id; `uv run pytest` must pass before every commit.

## 7. What to hand back

1. The answer to Part A in one paragraph, with its assumptions.
2. Proofs, or explicit counterexamples with numbers.
3. A table of the items of sections 3 and 4: confirmed, corrected, refuted
   or still open.
4. The literature: full reference, what it states, whether it already
   contains a result of section 3, and how you know.
5. For D1-008 to D1-040: a proposed novelty value for each (known,
   reformulation, new) with the reference.
6. What remains open, each item with the first calculation that would
   decide it.
7. One recommended next step, and why it comes first.

## 8. Two readings (D1-078, added at release 0.10.29)

The author holds that relativity is confirmed only to finite precision and
through observation, which light and perception limit. Both readings are
kept and you should serve both:

- *exact*: a common time is an exact fact. Part A is this reading.
- *as measured*: a common time holds as far as it has been measured. Then
  the walks are admissible and the task is their laws of deviation
  (D1-080): the single-step walk runs slow against special relativity by
  theta^2 g / 2, the split-step walk fast by m tan(phi) g, with
  g = beta^2 / (1 - beta^2). Add to Part B: which published experiments
  compare the time dilation of **two different kinds of clocks at the same
  speed**, and what does each bound for a deviation that grows with the
  first or the second power of the rest energy?

The cross ratio of the test needs no observer and no signal: it is built
from comparisons of two clocks at one place.

## 9. Added at release 0.10.30 (verify, then build on it)

- **Apadula and others was read in part** (abstract and about three fifths
  of the HTML text). It uses the single-step walk itself,
  cos(omega) = cos(mu) cos(k), makes the mass a variable conjugate to
  proper time, and finds a non-linear Poincare symmetry that changes the
  mass. It gives no walk with a developable dispersion. Read the rest
  (Section IV and Appendix B) and check this.
- **D1-081 (proved).** With E = sin(omega), P = cos(theta) sin(k),
  M = sin(theta): E^2 = P^2 + M^2, v = P / E and R = sqrt(1 - v^2) cos(k).
  The deviation of the single-step walk is 1 - cos(p a / hbar), a function
  of the momentum alone.
- **D1-082 (proved).** For two bands, cos(omega) = u(k, m):
  (1 - u^2)^2 H = (1 - u^2) H_u + u Q with
  Q = u_kk u_m^2 - 2 u_km u_k u_m + u_mm u_k^2. If H = 0, the complex
  momenta with u = +-1 move in straight lines in m. Use it as a filter for
  candidates of higher range.
- **D1-084 (proved, known physics).** The step exp(-i (P(k) Z + m X)) has
  R^2 + v^2 / P'(k)^2 = 1 and H = P^3 P'' / omega^4. P = c k on the zone
  gives Lorentz's law for every rest phase, with hopping c / n at distance
  n (the lattice derivative of Drell, Weinstein and Yankielowicz). So the
  exact reading has a lattice model with hops of unlimited range, and Part
  A is now precisely: finite range beyond degree one, or exponentially
  decaying hopping over the whole range of rest phases.
- **D1-083.** Three published tests of time dilation (lithium ions at
  speeds 0.338 and 0.064, muons at Lorentz factor 29.33) read through both
  laws. One search found no comparison of two kinds of clocks at one
  speed. Widen that search.
- **Mlodinow and Brun** bound a three-dimensional walk for massless
  particles (photon arrival times, isotropy of the speed of light), with a
  correction of first order in the spacing. They do not bound the two laws
  here. Their numerical bound was not verified.

## 10. Stored-ion comparison and the next search (D1-085)

Hydrogen-like Pm-142 and Pr-140 have measured electron-capture rates at
the same nominal speed. Their ratio in motion is 2.329 ± 0.078 under
independent quoted errors. The published ion-frame rates use the same
Lorentz conversion, so they cannot supply the independent rest ratio.
Even an exact rest ratio would leave the moving precision short by
factors of 160,000 and 6.3 million at the lithium benchmark, assuming
each ion acts as one carrier. [Calculation, sources and reproduction command](directions/d1-duration/stored-ion-rates/README.md).

For the next pair, look for a rate for each species under each of two
independently measured speed conditions, one of which may be rest. Record
the charge and internal states, the speed in each run, and the published
uncertainties and any shared calibration. Compare the uncertainty of the
double ratio with the shift for each walk before fitting either model.
A ratio uncertainty comparable to the shift would justify a closer look.
The exact common-time question for finite-range walks remains open under
D1-077. [Research queue](TODO.md).
