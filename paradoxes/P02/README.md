# P02: time of arrival on the walk

Protocol: [protocol.md](protocol.md) (frozen). Code: `model.py`, `run.py`, `test_p02.py`.
Run: `OPENBLAS_NUM_THREADS=1 uv run python -m paradoxes.P02.run` (about 65 s, one process).
Tests: `uv run pytest paradoxes/P02 -q` (a few seconds).

## Question

D1-064 and principle 2: does the walk alone fix when a carrier reaches a detector, with the detector
as one more physical interaction? Q1: does the first-detection distribution depend on the coupling
strength gamma? Q2: which candidate does it follow at weak and at strong coupling? Q3: is any
detection earlier than the light cone?

## Method

Walk U = S C(theta) on a ring of 16384 sites, detector site D = 0, packet centre x0 = -300, Gaussian
packet a(k) chi_+(k) as in the protocol (12 states: 8 single packets, 4 two-packet states). Detector:
both amplitudes of site D times sqrt(1 - gamma) after every tick, gamma in {0.01, 0.03, 0.1, 0.3, 1}.
References from the undetected evolution: exact lattice flux J(n) = |(C psi)_{u,D-1}|^2 - |(C psi)_{d,D}|^2,
rho_D(n), the Kijowski form Pi_K(n) (k-integral on a grid of step 1e-4 over k > 0 where v > 0), and
the local kinetic density |psi_D - psi_{D-1}|^2. F-hat, rho-hat, Pi_K-hat and the kinetic density are
normalised over the ticks run; J-hat is the positive part of J, normalised. Distances are total
variation, 0.5 sum |p - q|. Runs stop when detected + (probability on sites > D) reaches 0.999, or at
6000 ticks; the common length of a state is the longest of its runs, and the reference run is
evolved to that length.

Result files in `results/`: `summary.csv` (one row per state), `controls.csv`, `decisions.csv`
(decision, state, quantity, value; verdict as 1/0) and `distributions.csv` (per state and series, tick
and value; F_g* are removed probabilities per tick, J is raw, rho, PiK, kin are normalised; ticks with
|value| > 1e-4 all kept, otherwise every 50th tick while |value| > 1e-14).

## Controls

| Control | Result |
|---|---|
| C1, sum J = transmitted - initial right mass, tolerance 1e-10 | passes in all 12 states, worst 6.0e-13 |
| C2, detected + remaining = 1, tolerance 1e-12 at every tick | passes, worst 6.4e-13 |
| C3, F = 0 before the light cone, tolerance 1e-15 | passes, exactly 0 in all states |
| C4, means of J and Pi_K within 2 % of (D - x0)/v0 at sigma_x = 30 | **fails** in 3 of 4 states (see below) |

C4 deviations of the means (J and Pi_K nearly equal): theta 0.1, v0 0.3: 23.1 % and 21.4 %;
theta 0.1, v0 0.6: 4.5 %; theta 0.3, v0 0.3: 3.1 %; theta 0.3, v0 0.6: 0.38 % (passes). J and Pi_K
agree with each other to 1e-6 relative for theta 0.3 and to 0.2-1.4 % for theta 0.1; it is the
free-flight value that they miss. See Protocol issues.

## Decisions, literally against the frozen thresholds

- **D1 (Q1).** TV(F-hat_0.03, F-hat_1) exceeds 0.05 in 11 of 12 states; maximum 0.407
  (theta 0.1, v0 0.3, sigma_x 10); the only state below is theta 0.3, v0 0.6, sigma_x 30 with 0.014.
  Dependence is found. P_det grows with gamma (two-packet theta 0.1, sigma_x 10: 0.0218 at gamma 0.01
  to 0.5356 at gamma 1). Zeno ratio P_det(1)/P_det(0.1) lies between 1.67 and 4.87 (above 1: the
  strong detector detects more than the gamma = 0.1 one, so no Zeno suppression at this tick
  rate; the ratio is large for fast packets, small for slow ones).
- **D2 (weak coupling, gamma = 0.01).** In all 12 states rho-hat is the closest candidate, with
  distance 0.0009 to 0.016 (below 0.05) and far below half of the others. The weak-coupling
  distribution follows rho_D (the quantum clock) in every state. J and Pi_K are at 0.010 to 0.28.
  The negative mass of J is at most 2.5e-21 (no backflow even for the two-packet states).
- **D3 (strong coupling, gamma = 1).** In all 12 states no candidate satisfies the rule. The closest
  is J or Pi_K (0.005 to 0.16) or, for slow packets, the kinetic density (0.023 to 0.20), but the
  nearest distance is never below half of the next one: J and Pi_K are within 2 % of each other
  in their distance to F-hat, and the kinetic density is less than a factor of two from them or
  closest only by a margin below the ratio. The strong-coupling distribution follows none of the four.
- **D4 (Q3).** C3 holds. The earliest tick with F > 1e-12 is later than the light-cone tick
  D - x_right in every state and for every gamma; the smallest margin is 85 ticks.

## Verdict the rules imply

**known.** D1 finds dependence on gamma, so the walk needs a detector model, as in ordinary quantum
mechanics. The weak-coupling limit reproduces rho_D (first order in gamma this is F = gamma rho_D
by construction, so D2 is close to a tautology), the strong-coupling limit follows no single
candidate, and Q3 holds. This is the lattice instance of the first-detection literature; nothing is
proposed for 0.11.

## Protocol issues

1. **Rightmost initially occupied site.** A Gaussian has no last site. Sites with initial probability
   below 1e-20 are set to zero (and the state renormalised, a change of order 1e-18) so that C3 and
   D4 are non-vacuous; x_right then lies 21 to 208 sites left of D. This is the closest literal
   reading.
2. **C4 fails and the premise "narrow momentum distribution" is not met.** The mean of J and of
   Pi_K is the |a|^2-average of L/v(k) over k > 0 (not L/v0); with k0 as small as 0.03 to 0.23 and
   sigma_k = 1/(sqrt 2 sigma_x), the 1/v divergence at small k raises the mean by 0.4 % to 23 %.
   Nothing was tuned; the failure is reported. J and Pi_K agree with each other in these cases.
   The decisions are read with this noted.
3. **Run length.** "Detected or passed" is read as detected plus probability on sites > D. Reflected or
   left-moving probability never passes, so every state runs to the 6000-tick cap (the undetected
   remainder for gamma = 1 is 0.25 to 0.59 and is reported in `summary.csv` as `rest_*`). Heavy
   slow-momentum tails of Pi_K and J are therefore cut at 6000 ticks, the same for all candidates.
4. **Left-moving part.** The Gaussian reaches k < 0 in the positive band for small k0; this part never
   reaches D. It is absent from J-hat and rho-hat (they live at D) and excluded from Pi_K by v > 0, as
   the protocol's formulas say; `transmitted` in `summary.csv` shows it (0.70 to 1.0).
5. **distributions.csv** is thinned (see above) to stay under 5 MB (4.1 MB); the summary cells use
   the full series.
6. The test `test_the_protocol_is_committed_before_the_first_result` in `tests/test_supplement.py`
   fails while the results are uncommitted (its `min()` of an empty list); it passes once the results
   are committed after the protocol.

## Addendum 2026-12-03 (referee report)

The plane-wave result 2v/(1+v) (detected) and (1-v)/(1+v) (reflected) is elementary and likely implicit in the absorbing-walk literature (see literature.md); novelty is likely known, not new. The quantum clock of Maccone and Sacha is used in the point-detector limit; Cavendish et al. dispute its physical meaning. The absence of backflow holds for the chosen states only, whose components no longer overlap at the detector.
