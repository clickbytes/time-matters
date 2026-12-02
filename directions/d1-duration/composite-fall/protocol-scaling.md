# Addendum to the protocol: the limit of a small step

Written after the first result of the [protocol](protocol.md) (no reading
fits at the frozen cases, with deviations of tens of percent) and frozen
before any number of this addendum was computed. It is an addition made
with knowledge of that result, and is to be read as such.

## Why

The frozen cases have contact phases of pi/3 and pi/2 against gaps of 0.2
and 0.4, so most of the rest phase of the pair is binding. The bounds of
D1-098 concern a small step, where every rest phase is small. In one space
dimension a contact coupling has no unit: the phase phi per step on one
site stays fixed when the step shrinks, while the gaps theta = m c^2 tau /
hbar shrink in proportion to the step. The limit of a small step is
therefore gaps lambda * (theta1, theta2) with lambda -> 0 at fixed phi.

## Prediction to be tested (not assumed)

If the pair has a continuum limit, its rest phase w0 is homogeneous of
degree one in the gaps at fixed phi. Then the weight of variant A,
W_A = theta1 dw/dtheta1 + theta2 dw/dtheta2, tends to w0 by Euler's
relation, and if the pair moves as a relativistic particle its inverse
inertia J tends to 1 / w0. The prediction is F_A -> 1 and E_A -> 1 as
lambda -> 0. Variant B scales a coupling that has no unit and is not
expected to tend to 1; it is reported for the record.

## Computation

Same module and definitions as the protocol. Gaps lambda * (0.2, 0.2) and
lambda * (0.2, 0.4); contact phases pi/3 and pi/2 (the negative phases
gave identical numbers); lambda = 1, 1/2, 1/4, 1/8. Rings 32 / lambda and
64 / lambda (64 and 128 for lambda = 1). A point is kept only if the
tracked state is isolated from the free continuum on both rings and the
two rings agree in F within 1e-3; otherwise it is reported as unresolved.
Uncertainty u as in the protocol.

Reported for every point: w0 / lambda, W_A / w0, J * w0, F_A, E_A, F_B,
E_B, and the three references F_(i), F_(i'), F_(ii) at the scaled gaps.

## Decision rule

1. **Limit.** The prediction holds for a case if |F_A - 1| decreases at
   every halving of lambda and is below 0.02 at lambda = 1/8, and the same
   for |E_A - 1|. Otherwise it is refuted for that case: the pair does not
   fall as general relativity requires even for a small step.
2. **Order.** If it holds: p = log2 of the ratio of (1 - F_A) at
   lambda = 1/4 and 1/8. Second order means 1.7 <= p <= 2.3.
3. **Reading.** If second order: a reading X fits if (1 - F_A) is within
   15 percent of (1 - F_X) at both lambda = 1/4 and lambda = 1/8. The
   outcome per case is the unique fitting reading, "ambiguous" or
   "neither". A reading is supported only if it is the unique fit in all
   four cases.
4. If the order is not second, no reading is selected and p is reported:
   the bounds of D1-098, which assume a deviation of second order in the
   rest phase, then do not apply to a bound pair as they stand.
