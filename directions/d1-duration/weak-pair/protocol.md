# Protocol of the weakly bound pair study (D1-073, D1-100, claim D1-101)

Frozen before any number of this study was computed. Changes after the
first result are listed in the README under "Deviations from the protocol".

## Question

In D1-100 the tracked state of the contact-bound pair is deeply bound and
its fall factor F_A deviates from 1 at first order in the scale lambda of
the gaps (fixed contact phase phi). For the state that grows out of the
lower edge theta1 + theta2 of the band in which both walkers have positive
frequency (a weakly bound pair), in variant A (contact phase not scaled by
the field): (1) what is the order in lambda of 1 - F_A at fixed phi; (2) how
does the first-order coefficient depend on the binding, i.e. on phi; does
1 - F_A tend to the second-order value of reading (ii), 1 - (theta1 +
theta2) / (tan theta1 + tan theta2), as phi -> 0; the same for E_A.

## Model and definitions

Everything of `hrcm.contact_pair` and `hrcm.composite_fall` is reused:
the operator, K = k1 + k2, the eigenvalue exp(-i omega), the observables
W_A = theta1 dw/dtheta1 + theta2 dw/dtheta2, J = d^2 w / dK^2 at K = 0,
F_A = W_A J, and the red-shift exponent E_A = d ln C / d ln b at b = 1 with
C = b * (response of |w| to an internal increment shared by the two gaps),
the contact phase not scaled. Here the positive branch is used (w = omega
> 0), the state is called weakly bound with binding eps = theta1 + theta2 -
w0 > 0 and the binding fraction f = eps / (theta1 + theta2).

## State selection

At K = 0, on the ring of the relative coordinate with `size` sites, among
the eigenstates localized at contact, the weakly bound state is the one
with the largest w below theta1 + theta2. A candidate counts only if
(a) w < theta1 + theta2 - 1e-12; (b) it lies above the top of the two
free difference bands (w1 - w2 and w2 - w1) of the module's continuum at
K = 0, so that it is not the state of mixed origin; (c) the tail of its
eigenvector, twice the norm on the two sites opposite the contact (the
module's `cut_residual`), is at most min(1e-6, eps / 10). The attractive
sign of phi is determined by the model: both signs +-|phi| are searched
with this rule and the sign for which a state exists is attractive; if
both have one, both are reported and the one with the smaller eps is used;
if neither has one the case is reported as "no weakly bound state".

Connection to the threshold: at lambda = 1, gaps (0.2, 0.4), |phi| = 0.05,
0.1, 0.2, 0.4, 0.8 the state is followed from the smallest |phi| upward
with the previous eigenvalue as the shift; the selected state is the same
as the one found by the rule above at every |phi|, eps decreases
monotonically with decreasing |phi| and eps / phi^2 changes by less than
15 percent between the two smallest |phi|. If this fails, it is reported.

## Cases

Gaps lambda * (0.2, 0.4) with lambda = 1, 1/2, 1/4, 1/8 (fixed contact
phase: a contact coupling has no unit in one dimension); |phi| = 0.2, 0.4,
0.8, and 0.1 where affordable (a point with 0.1 is dropped if the ring
needed exceeds 20000 sites; dropped points are listed). Equal gaps lambda *
(0.2, 0.2) are added only if time allows, after the main table, and
reported separately. Per case: eps / (theta1 + theta2), w0, W_A / w0,
J w0, F_A, 1 - F_A, E_A, 1 - E_A, the references (i) f(w0), (i') f(theta1 +
theta2), (ii) (theta1 + theta2) / (tan theta1 + tan theta2), and ring
convergence.

## Numerical method

One eigenpair of the sparse unitary on `size` relative sites (4 size
unknowns) by shift-invert (`scipy.sparse.linalg.eigs`) with shifts below the
threshold on a geometric grid of distances from it, or another method for
one eigenpair. Exact first derivatives from the normalised eigenvector
(Hellmann-Feynman for a unitary, as in `composite_fall`). J by central
differences in K at the steps 0.01 w0 and 0.02 w0 (the value reported is
that of the smaller step). E_A by central differences in ln b with the
steps 1e-4 and 1e-3 (the value of the smaller step). Rings: the smallest
size N1 in the sequence 256, 512, 1024, ... that meets the tail rule (c),
and 2 N1; the reported values are those on 2 N1. Uncertainty u of F_A
(of E_A): the larger of the difference between the two rings and the
difference between the two difference steps.

Validation before use: the sparse path agrees with
`composite_fall.pair_solution` on ring 32 for gaps (0.2, 0.4), phi = pi/3 (all
of w, d1, d2, dphi, response to 1e-8, J to 1e-4 relative); the free pair
(phi = 0, the p = 0 state) gives W = theta1 + theta2 and J = (cot theta1 +
cot theta2) / 4 to 1e-6.

## Decision rule

(a) Order in lambda at fixed phi from the two smallest lambda (1/4 and
1/8): p = log2(D(1/4) / D(1/8)) for D = 1 - F_A and separately for D =
(1 - F_A) - (1 - F_ii) = F_ii - F_A, and the same two for E_A with D = 1 -
E_A. "First order" if 0.8 <= p <= 1.2, "second order" if 1.7 <= p <= 2.3,
else "unresolved" (also if D does not keep one sign).

(b) First-order coefficient c(phi) = ((1 - F_A) - (1 - F_ii)) / lambda at the
smallest lambda. Its dependence on |phi| by the log-log slope s_phi between
the two smallest |phi| of the table, and on the binding fraction by s_f
(slope against f), both reported with all consecutive slopes. "c vanishes
with the binding" if c decreases when |phi| decreases (is monotonically
increasing in |phi|) and s_phi >= 0.8. Classes: "like the binding fraction"
if |s_f - 1| <= 0.2; "like |phi|" if |s_phi - 1| <= 0.2; "not at all" if s_phi
<= 0.2; else "other power". If two classes hold, "ambiguous". (The
coordinator's wording "decreases monotonically with |phi|" is read as the
statement that c becomes smaller as |phi| becomes smaller.)

(c) Reading (ii) "is the weak-binding limit" if at |phi| = 0.2 and every
lambda |F_A - F_ii| <= 0.2 (1 - F_ii) + 3u. Report the literal outcome.

Hypothetical form 1 - F_A = c f^s w0: fitted by least squares of ln[(1 -
F_A) / w0] on ln f over all |phi| at lambda = 1/8, with the standard error
of the slope and intercept; "supported" only if (i) at least three |phi|
exist at both lambda = 1/4 and 1/8, (ii) the rms residual in ln is at most
0.1, (iii) the slopes at 1/4 and 1/8 differ by at most 0.2. Otherwise "not
supported". No bound on the step is computed in this study.

## Limits stated in advance

The ray limit for the centre is assumed and not verified by a two-particle
simulation in a gradient. The pair lives on a line with a contact
interaction (range one site) and is not an atom. Only the even separation
sector, K = 0 and variant A are treated. The ring is a finite ring of
relative sites; the bound state is localized and converged between two
sizes, but no infinite-line bound-state condition is solved.
