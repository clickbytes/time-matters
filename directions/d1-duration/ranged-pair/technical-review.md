# Technical review of the sealed #14 calculations

Reviewed after the independent [primary](primary-report.md),
[transfer](replication-report.md), and [continuum](continuum-report.md)
reports were sealed. This is a joint-reading check of the derivations,
code, and saved tables against the [frozen protocol](protocol.md).
It does not rerun or certify the spectral calculations.

**Disposition: support the execution-limit report, not a physical
verdict.** No defect was found in the checked reductions that would
invalidate the exploratory comparison. The missing validated spectral
and error evidence is decision-critical. It cannot be supplied by
agreement between methods or by formal consistency of the continuum
limit.

## Transfer reduction

- **Gauge and reconstruction.** Writing the target-kick step as
  `U = D S C` with `D_j = exp(-i phi_j)`, the change
  `x = D^(-1) psi` gives `D^(-1) U D = S C D`. The phase is then
  evaluated at the departure site, and solving the eigen-equation
  gives the implemented factor `exp(i(w-phi_j))`. The recurrence
  correctly sends the two moving components in opposite directions.
  The stationary channels lift uniquely because the stationary coin
  block has norm `cos(theta2-theta1) < 1` under the left diagonal phase
  multipliers. Reconstruction restores the target gauge.
- **Free gap and possible poles.** The signed-band elimination gives
  the circle membership test `|A| <= hypot(B,C)` in
  [the derivation](transfer-derivation.md). This is a union test, not
  the fixed-relative-momentum dispersion. The perturbation bound
  `|Delta w| <= |K|` supplies the bracketing scale near the rest
  edges. Finding floating roots there does not enclose the true
  thresholds. The transmission numerator cannot vanish on this
  grid: for nonzero `K` its reduced imaginary part is proportional
  to the difference of squared gap cosines, and at rest their sum of
  squares strictly exceeds twice their product. The associated
  reflection denominators have strictly positive real part.
- **Exact count versus evaluated count.** The right exterior branch
  is chosen by the decaying multiplier, with the opposite exterior
  obtained by exchanging moving channels. The product phase is
  lifted in a fixed half-plane and each site adds a continuous
  increment. Differentiating the unitaries and summing the norm terms
  gives the derivative of each half-line reflection angle. In the
  open gap the infinite-boundary term vanishes by decay, leaving
  positive incident-normalized norms. Thus exact edge phases would
  count simple crossings without a root sign scan. The code only
  evaluates the lift at floating, inset edges. Neither the highest
  true crossing nor a numerical lower gap follows, even with a small
  reconstruction residual.

## Continuum reduction

- The sign of the relative derivative and factor two follow from the
  target component sampling its predecessor at `r - 2 lambda s`.
  The algebraic denominators `E - V(r) ± P` stay positive in this
  gap, including its endpoints. Adding and subtracting the moving
  components gives the implemented `f_plus`, `f_minus`, and the
  scalar gauge term `-0.12 P/((E-V)^2-P^2)`. Removing that gauge gives
  the real two-dimensional system used in the code.
- The signed free energies at fixed total momentum give the relevant
  gap `(hypot(0.2,P), hypot(0.6,P))`. The upper edge minimizes the
  sum at equal velocities, while the lower edge maximizes the
  positive difference at equal and opposite velocities. The
  corresponding real-system eigenvectors have the stated
  `±beta` phase angles and evanescent inverse length `kappa`.
  The norm and overlap formulas include the analytic exterior
  exponentials and the relative phase gradient.
- The unwrapped matching phase is strictly increasing with energy.
  Both scalar coefficients have positive energy derivative and the
  energy derivative of the left initial angle `-beta` is
  nonnegative. The inhomogeneous first-order variation of the
  terminal angle therefore has a positive integrating-factor
  solution. This is completeness of the exact gap-matching equation,
  not validation of the adaptive ODE signs or the computed bisection
  endpoints. The report maintains this distinction.
- The conjugacies to the symmetric product are exact because the
  scalar potential phase commutes with the coin. The logarithmic
  expansion is formal on smooth states. The generator is unbounded,
  and that identity alone neither rules out other lattice spectral
  structure nor proves convergence or quadratic error in derivatives
  of the selected eigenvalue. No such claim appears in the continuum
  derivation.

## Saved comparison and decision gates

All eight A/B pairs on B's grid, compared to A's larger rings, are
numerically inside the quoted comparison tolerances. The largest
differences are about `5.32e-8` in Q and `8.76e-14` in E0. This is
**diagnostic agreement only**. All saved B rows are unresolved, B
has no absolute root-error certificate to propagate through its
energy stencil, and A's observed spectral separation is not a
lower bound. The periodic-cut residual of B's reconstructed wave
is a substitution check, not an enclosure of infinite-line energy.

The 36 C rows are unresolved. C propagates an empirical per-energy
error through the absolute finite-difference and Richardson weights
and includes the uncertainty of the multiplicative E0. Its
coarse/fine disagreement and bracket widths are not reliable
enclosures. Even the resulting empirical total exceeds `1e-7`
for both ranges. Neither an order nor a nonunit continuum factor
can be accepted, even though the exploratory values are separated
from one.

The [decision helper](../../../src/hrcm/ranged_pair_decision.py)
correctly forms interval bounds for the adjacent log ratios, imposes
the signal and sign checks, and requires independent convergence
to resolve an offset. Its numeric agreement helper only checks
differences. **Integration must check row eligibility and certified
uncertainties before invoking a scientific decision.** Blank values
should be gated explicitly, not passed as numbers, and observed or
empirical error fields must not substitute for certified ones.

## Optional follow-up, not a release prerequisite

Validated free-edge and matching phase enclosures would address
the level count. Enclosing the adjacent roots would then support a
separation bound and absolute root-error propagation. For C, a
validated scalar ODE integration or a justified phase-error bound
would be needed before its bisection brackets could certify a root.
For A, an independent lower spectral-gap bound would still not
repair the absolute cut-cap failures on the frozen rings. No
larger ring, new grid, or further study calculation is proposed
inside this execution-limit report.
