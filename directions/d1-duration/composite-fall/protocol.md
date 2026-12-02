# Protocol of the composite-fall study (D1-073, sharpened by D1-098)

Frozen before any weight, inertia or fall factor of a pair was computed.
Changes after the first result are listed in the README under
"Deviations from the protocol".

## Question

A single carrier of rest phase theta at rest, in a field that multiplies
its gap by b(x) (D1-096), has weight theta (ln b)', inertia tan(theta) and
the fall factor f(theta) = theta cot(theta) (D1-097). For a bound pair of
walkers, which reading does the fall factor follow?

- (i)  one carrier with the measured rest phase w0 of the pair: f(w0).
- (i') one carrier with the summed rest phase: f(theta1 + theta2).
- (ii) separate constituents with added weights and inertias:
  (theta1 + theta2) / (tan theta1 + tan theta2).
- or none of them.

## Model (reused from `hrcm.contact_pair`, D1-090)

Two distinguishable walkers with gaps (theta1, theta2), a contact phase phi
applied at zero separation of the relative coordinate, the even separation
sector, the operator `operator(size, K, gaps, phi)`, relative rings of
sizes 16, 32, 64 and 128. K is the total momentum k1 + k2: it is conjugate
to the common translation of both walkers by one site, so
v = d omega / d K is the velocity of the centre in sites per step. The
eigenvalue is exp(-i omega) with omega = -angle(eigenvalue), as in the
module. The bound state at K = 0 is chosen as in `trace_band`: among the
eigenstates whose distance from the free continuum exceeds the sampling
bound (separation > 0), the one with the largest probability at contact.
The sign of omega is fixed by s = sign(omega at K = 0) and the tracked
phase is w = s * omega, so w0 = w(K=0) > 0. All fall factors are
invariant under w -> -w applied consistently (W and J change sign
together); this is tested.

Cases: gaps (0.2, 0.2) and (0.2, 0.4); contact phases -pi/2, -pi/3, +pi/3,
+pi/2. The contact phase 0 has no bound band (module control) and is not
a case. A case is eligible if the module's isolation test on ring 64 at
K = 0 holds (`isolation_lower > 0`, from `trace_band`) and the saved
connected isolation radius (output/contact-pair.json) is at least 0.4.
Cases that are not eligible are listed and excluded.

## Observables (ray limit for the centre; assumed)

- Variant A (contact phase not scaled): W_A = theta1 dw/dtheta1 +
  theta2 dw/dtheta2 at K = 0.
- Variant B (contact phase scaled like the gaps): W_B = W_A + phi dw/dphi.
- Inverse inertia J = d^2 w / dK^2 at K = 0, K as above.
- Fall factor F = W J, F_A and F_B. For one carrier F = theta cot(theta).
  General relativity gives 1.
- Clock red shift: the internal response R = d|w| / d eps when each gap
  receives eps / 2 (the module's `rate`), evaluated at the gaps b*theta
  (variant A) or at gaps b*theta and contact b*phi (variant B). The
  response to an internal increment that is itself multiplied by b is
  C(b) = b R(b). Exponent E = d ln C / d ln b at b = 1. E = 1 is a
  universal red shift.

Single-carrier control: the 2 x 2 step diag(e^{-ik}, e^{ik}) coin(theta)
(`dispersion.split_step(k, theta, 0)`) with the same code path must give
W = theta, J = cot(theta), F = theta cot(theta), E = 1. A free-pair
control (contact 0, the p = 0 state of the ring, which has w = w1(K/2) +
w2(K/2)) must give W = theta1 + theta2 and J = (w1'' + w2'') / 4 with
w_i'' = cot(theta_i).

## Numerical method

Derivatives are exact from the eigenvector of the complex Schur form
(unitary, hence normal): dw/dx = Re[i conj(lambda) psi^† (dU/dx) psi];
the second derivative in K by second-order perturbation theory over the
other eigenstates (states with |lambda - lambda_n| < 1e-9 are skipped),
using the analytic dU/dK = D U with D = diag(-i * speed), d^2U/dK^2 =
-speed^2 U, dU/dtheta_j = U (I x (-i X_j)), dU/dphi = diag(-i [r = 0]) U.
Cross-check each derivative with central finite differences on the same
code with two step sizes: in K, h = 0.01 and 0.02 (second derivative); in
theta1, theta2, phi, h = 1e-4 and 1e-3 (first derivative); for E, in
ln b, h = 1e-4 and 1e-3 (E from central differences of ln C; no exact
form is claimed). The finite-difference state is the eigenvector of
largest overlap with the state at the centre point.

Numerical uncertainty u of F (and of E): the larger of
(a) |value(128) - value(64)| and (b) the largest difference between the
exact value and the finite-difference values at either step size. The
values reported are those on the largest ring (128).

## Decision rule

For each eligible case and variant, a reading X in {(i), (i'), (ii)}
fits if |F - F_X| <= max(3 u, 1e-4). Outcome per case: the unique fitting
reading; "ambiguous" if several fit; "neither" if none fits. Overall
decision per variant: a reading is supported only if it is the unique fit
in every eligible case of that variant; otherwise no reading is
supported. The three reference values and F - 1 are reported as plain
numbers for every case. Red shift: the deviation of E from 1 is reported
with its u; E = 1 is called met if |E - 1| <= max(3 u, 1e-4).

## Limits stated in advance

The ray limit for the centre is assumed and not verified by a
two-particle simulation in a gradient. The pair lives on a line with a
contact interaction and is not an atom. Only the even separation sector
is treated.
