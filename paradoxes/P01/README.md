# P01: tunnelling time on the walk (study note)

Protocol: [protocol.md](protocol.md), frozen before any number. Code: `model.py`, `run.py`
(`uv run python -m paradoxes.P01.run`, about 35 s with one BLAS thread), tests `test_p01.py`.
Results: `results/*.csv` (deterministic; a rerun reproduces them byte for byte).
Numbers for the chapter: `numbers.toml` (macros `numPAB...`).

## Question

D1-064 asks whether time is strictly tied to matter. In the walk the clock a carrier holds is its
rest phase per tick. Q1: is the carried time inside a barrier non-negative? Q2: is it never larger
than the coordinate time spent there (tau_theta <= tau_y, the Larmor in-plane Buttiker time, not a coordinate time)? Q3: does any clock reading imply a signal
outside the light cone of the walk?

## Method

Exact stationary scattering of the step U = S C(theta_x) P_x at fixed omega. The state is propagated
from the transmitted side to the incident side with the exact two-site recursion, so t = 1/alpha is
accurate even for T = 1e-21. Eigenvectors are flux normalised with a real non-negative upper component;
t is read at site L, r at site 0 (the left wave is the free solution extended to site 0). Clocks are
central differences with h = 1e-6, repeated at 2h; all 108 cases of the main grid agree to the stated
tolerance, so none is excluded. The Dirac mass barrier of literature.md 6.2 is the C4 reference
(the code reproduces 3.161 and -0.836 of the note). Packets: Gaussian, sigma_k = 0.02, positive band,
ring of 4096 sites, detector 200 sites past the barrier, time centroid of the density at the detector
minus the same for the free walk.

## Controls (all pass)

| Control | Value | Threshold |
|---|---|---|
| C1 R+T-1 | 5.4e-15 | 1e-12 |
| C2 t, r in free case | 1.2e-14, 6.1e-15 | 1e-12 |
| C2 tau_phi, tau_D, tau_theta (relative) | 2.2e-10, 1.2e-14, 6.4e-10 | 1e-8 |
| C3 sum rule with tau_y (relative) | 2.2e-10 | 1e-8 |
| C3 sum rule with tau_theta, tau_S (relative) | 6.3e-10 | 1e-8 |
| C4 error ratio per halving of epsilon (second order): abs t, delay, mass response (smallest) | 3.98, 4.00, 4.00 | at least 1.8 |
| C5 probability beyond the light cone | 0 | 1e-15 |

At epsilon = 0.01 the relative errors against the Dirac reference are 6.9e-4 (|t|), 1.5e-5 (delay),
9.9e-5 (mass response): second order in epsilon.

## Decisions, literally against the frozen thresholds

| | Result | Outcome |
|---|---|---|
| D1 (tau_theta < 0) | 0 of 108 cases, 0 of 46 opaque; smallest tau_theta 0.111 (all), 0.428 (opaque) | Q1 holds |
| D2 (tau_theta > tau_y + 1e-9) | 0 of 108, 0 of 46 opaque; tau_theta/tau_y between 0.104 and 0.911 | Q2 holds |
| D2 report, opaque | tau_theta/tau_y divided by omega/theta_b lies between 0.797 and 0.994 (no threshold) | reported |
| D3 apparently faster than light | tau_phi < L in 54 cases (43 opaque), tau_D < L in 75, tau_y < L in 75 of 108 | reported |
| D3 packets (16 cases, T > 1e-3) | delay within 10 % of tau_phi - L/v in 3 of 16 (worst error 3.46) | see Protocol issues |
| D3 light cone (C5) | leak exactly 0 | Q3 holds |
| D4 Hartman, f = 0.5, T(16) < 1e-2 | 5 pairs, tau_phi(32)/tau_phi(16) at most 1.0023 (carried 1.0052, tau_y 1.0029) | saturation in 5 of 5 |
| D5 identification, opaque | max relative gap of tau_theta to tau_y 0.73, to tau_D 0.73, to tau_phi 0.86; fraction above 1 % is 1.00 for each | distinct |

Selected cases (f = 0.5, ticks): for theta0 = 0.1, theta_b = 0.5 and L = 32, T = 8.5e-12, free flight
L/v = 34.0, tau_phi = 4.16, tau_D = tau_y = 3.01, tau_theta = 1.70, tau_theta/tau_y = 0.566 against
omega/theta_b = 0.600. For theta0 = 0.2, theta_b = 0.8, L = 32: T = 8.4e-20, tau_phi = 2.93,
tau_D = tau_y = 2.07, tau_theta = 1.10, ratio 0.531 against 0.625. The carried clock never exceeds
the Larmor clock in the grid, and approaches the evanescent weight omega/theta_b from below.

## Verdict the rules imply

All controls pass, Q1, Q2 and Q3 hold, so the rule gives **known**: the walk reproduces the paradox
(the phase time saturates with L and is shorter than free flight in 43 of 46 opaque cases) while the
front respects the light cone exactly. The carried time is the mass-coupled Buettiker clock, novelty
*reformulation*, with the D2 ratio as its content. D1-064 is not qualified by this grid.

## Protocol issues and uncertainties

1. **D3 packet agreement.** With the frozen sigma_k = 0.02 the delay agrees within 10 % in only 3 of
   16 cases. The packet is not narrow in energy: the barrier filters the spectrum, the mean momentum of
   the transmitted packet shifts, and 200 sites of dispersive flight turn that shift into a time error.
   A diagnostic outside the rule (sigma_k = 0.005, columns `*_narrow` in packets.csv) agrees in 12 of 16
   with errors about six times smaller for the better cases (worst 0.45), as expected from an error
   scaling with sigma_k squared. The frozen rule makes Q3 depend on C5 only, so the verdict does not
   change, but the "must agree within 10 %" sentence is not met as written. "Centroid at a detector" was
   read as the time centroid of the density at the detector site.
2. **D2 tolerance.** "1e-9 tolerance" was applied as tau_theta - tau_y > 1e-9 max(1, tau_y). No case is
   within 8 % of the limit, so the choice does not matter.
3. **C2 frequencies.** The protocol gives no omega for the free control: omega in {0.25, 0.5, 1.0}, theta0
   in {0.1, 0.2} and all six L were used.
4. **C4 free flight.** Each side subtracts its own flight (L/v on the lattice, L E/k in the continuum).
   -tau_theta is compared with d arg t/d mu_b directly because k outside does not depend on theta_b.
   h = 1e-6 is used unscaled. The literature reference t is the one with the full phase (1/D).
5. **Reflection phase.** The phase of r depends on where the left wave is referred (site 0 by free
   continuation); it affects tau_phi^R only by a constant per omega, not the sum rules or any decision.
6. **D4.** Five of six theta pairs are opaque at L = 16; (0.2, 0.3) has T(16) = 0.018, above 1e-2, and is not tested.
7. tau_y equals tau_D to 1e-9 in the opaque cases because R is 1 to many digits, so the D5 gaps of
   tau_y and tau_D coincide.
8. `tests/test_supplement.py::test_the_protocol_is_committed_before_the_first_result` fails while the
   protocol is committed and the results are not (empty `min`); it clears once the results are committed.

## Review addendum (wave 6)

Q1-Q3 follow from the definitions: |psi^dagger X psi| <= psi^dagger psi gives tau_S <= tau_D, the
evanescent weight tan(omega)/tan(theta_b) lies in (0, 1), and Q3 is the strict light cone of the step.
They are checks of the definition, not independent tests. `summaries.py` writes `results/review.csv`
(aggregates of grid.csv): over the 46 opaque cases tau_thetaz/tau_z lies between 1.13 and 3.69, tau_theta
is at most 0.31 of the Buttiker modulus sqrt(tau_y^2 + tau_z^2), and the small-angle weight omega/theta_b
is off by 0.6 to 20 percent. The dwell time is not counted as superluminal (not a velocity). Reshaping
(Landauer-Martin, Chiao-Steinberg) and Winful's stored-energy view are separate resolutions; neither is tested.
