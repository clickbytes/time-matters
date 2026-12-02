# How does a weakly bound pair fall?

**D1-101.** The first-order deviation of D1-100 does not belong to deep binding by a one-site contact alone: a weakly bound pair, whose binding is 0.2 to 13 percent of the sum of its gaps, also deviates from free fall at first order in the scale λ of the gaps, and the second-order value of reading (ii) is not its limit at any contact phase tried. At fixed contact phase 1 − F_A halves with λ (order 1.00 to 1.10 between λ = 1/4 and 1/8 for all four phases). The first-order coefficient does vanish with the binding, but like |φ| (log-log slope 1.03) and not like the binding fraction (slope 0.62), because the binding fraction itself grows as |φ|^1.7: (1 − F_A) − (1 − F_ii) = 0.26 |φ| λ to within 5 percent. The red-shift deviation 1 − E_A does not shrink with λ at fixed φ (order unresolved); it is 0.3 to 0.6 of the binding fraction. The model is one-dimensional with a contact of range one site.

**Core question named before the study:** ARC-041, ARC-044, via D1-073 and D1-100; outcome that would change HYPOTHESIS.md: whether the first-order deviation of D1-100 belongs to bound matter or to deep binding by a one-site contact.

Frozen protocol (committed before any number of this study was computed): [protocol.md](protocol.md). Code: `src/hrcm/weak_pair.py`, tests `tests/test_weak_pair.py`, data [results.csv](results.csv).

## What was computed

The pair of D1-090 and D1-100 (distinguishable walkers, contact phase φ at zero separation, even separation sector, K = 0), gaps λ(0.2, 0.4) with λ = 1, 1/2, 1/4, 1/8 and the contact phase fixed, |φ| = 0.1, 0.2, 0.4, 0.8, variant A. The state is the one just below the lower edge θ₁ + θ₂ of the band in which both walkers have positive frequency, above the top of the difference bands. Binding ε = θ₁ + θ₂ − w₀; binding fraction f = ε / (θ₁ + θ₂).

**Which sign of φ binds.** Both signs have a state in the window in some cases. The frozen rule takes the one with the smaller binding. In 15 of the 16 (λ, |φ|) cases that is the negative sign, so the eigenvalue factor e^{-iφ} with φ < 0 is the attractive one for the positive-frequency band (a potential +φ in the phase). The positive sign has a state too, but it is of a different kind: at gaps (0.05, 0.1) and φ = +0.2 it has w₀ = 0.1477 (the state of the exploratory run), f = 0.015, and F_A = 0.34, E_A = −1.06. These positive-sign states are listed in results.csv (`primary` false) and are not interpreted. Two literal consequences of the rule: at λ = 1 and |φ| = 0.8 the smaller binding belongs to the positive-sign state (F_A = −0.17, inverse inertia negative), so that row is "primary" but is not a weakly bound pair of the kind asked about; and at λ = 1, φ = +0.4 the positive-sign state was not converged between the two rings (tail 0.13) and was dropped, which makes the negative sign primary there. None of these rows enters rules (a), (b) or (c).

**Method.** Sparse step on a ring of N relative sites (4N unknowns), one eigenpair by shift-invert, shifts on a geometric grid below the threshold on the first ring and around the previous eigenvalue afterwards. Rings N₁ (the smallest of 256, 512, ... whose tail, twice the norm on the two sites opposite the contact, is at most min(1e-6, ε/10)) and 2N₁, up to 16384 sites. First derivatives from the eigenvector (Hellmann-Feynman); J by central differences in K at the steps 0.01 w₀ and 0.02 w₀; E_A by central differences in ln b. Validation: against the dense `composite_fall.pair_solution` at ring 32 (gaps (0.2, 0.4), φ = π/3) w and all derivatives agree to 1e-8 and J to 1e-4 relative (tests); the free pair (φ = 0) gives W = θ₁ + θ₂ and J = (cot θ₁ + cot θ₂)/4 through the same path. The values of N₁ and 2N₁ agree to 1.4e-10 or better in F_A for every primary point, so the uncertainty u of F_A (7e-5 or less, 2e-3 for the positive-sign rows) is the difference between the two K steps, that is the truncation of the central difference.

## Results (negative sign of φ, ring 2N₁)

| λ | φ | binding fraction | w₀ | 1 − F_A | 1 − F_(ii) | 1 − E_A |
|--:|--:|--:|--:|--:|--:|--:|
| 1 | −0.1 | 0.0038 | 0.5977 | 0.0525 | 0.0408 | 0.0007 |
| 1 | −0.2 | 0.0133 | 0.5920 | 0.0745 | 0.0408 | 0.0028 |
| 1 | −0.4 | 0.0429 | 0.5743 | 0.1224 | 0.0408 | 0.0111 |
| 1 | −0.8 | 0.1278 | 0.5233 | 0.2031 | 0.0408 | 0.0407 |
| 1/2 | −0.1 | 0.0034 | 0.2990 | 0.0190 | 0.0100 | 0.0006 |
| 1/2 | −0.2 | 0.0112 | 0.2966 | 0.0325 | 0.0100 | 0.0037 |
| 1/2 | −0.4 | 0.0351 | 0.2895 | 0.0584 | 0.0100 | 0.0167 |
| 1/2 | −0.8 | 0.1066 | 0.2680 | 0.1022 | 0.0100 | 0.0537 |
| 1/4 | −0.1 | 0.0028 | 0.1496 | 0.00828 | 0.00250 | 0.0010 |
| 1/4 | −0.2 | 0.0090 | 0.1487 | 0.01520 | 0.00250 | 0.0047 |
| 1/4 | −0.4 | 0.0282 | 0.1458 | 0.02809 | 0.00250 | 0.0158 |
| 1/4 | −0.8 | 0.0908 | 0.1364 | 0.05124 | 0.00250 | 0.0409 |
| 1/8 | −0.1 | 0.0023 | 0.0748 | 0.00386 | 0.00063 | 0.0012 |
| 1/8 | −0.2 | 0.0072 | 0.0745 | 0.00722 | 0.00063 | 0.0041 |
| 1/8 | −0.4 | 0.0235 | 0.0732 | 0.01367 | 0.00063 | 0.0109 |
| 1/8 | −0.8 | 0.0810 | 0.0689 | 0.02567 | 0.00063 | 0.0248 |

The rings used run from 512 / 1024 sites (λ = 1, |φ| = 0.4) to 8192 / 16384 (λ = 1/8, |φ| = 0.1). At λ = 1 and |φ| = 0.8 the row shown is the negative sign, which is not the primary one by the rule (see above).

## Outcomes by the frozen rules

**(a) Order in λ** (from λ = 1/4 and 1/8, at fixed φ):

| φ | 1 − F_A | F_(ii) − F_A | 1 − E_A |
|--:|:--|:--|:--|
| −0.1 | 1.10, first order | 0.84, first order | −0.27, unresolved |
| −0.2 | 1.07, first order | 0.95, first order | 0.19, unresolved |
| −0.4 | 1.04, first order | 0.97, first order | 0.53, unresolved |
| −0.8 | 1.00, first order | 0.96, first order | 0.72, unresolved |

Literal outcome: first order for the fall factor, for every φ, with and without the second-order value of reading (ii) subtracted. The red-shift deviation has no order in λ by this rule.

**(b) First-order coefficient** c(φ) = ((1 − F_A) − (1 − F_ii)) / λ at λ = 1/8: 0.0259, 0.0527, 0.1044, 0.2004 for |φ| = 0.1, 0.2, 0.4, 0.8 (c / |φ| = 0.259, 0.264, 0.261, 0.250). Binding fractions 0.0023, 0.0072, 0.0235, 0.0810. Log-log slope in |φ| between the two smallest values: 1.03 (consecutive 1.03, 0.98, 0.94); against the binding fraction: 0.62. c increases monotonically with |φ| and s_φ ≥ 0.8, so "c vanishes with the binding" holds. Class by the rule: "like |φ|" (|s_φ − 1| ≤ 0.2); "like the binding fraction" does not hold (|s_f − 1| = 0.38). I read the coordinator's wording "decreases monotonically with |φ|" as "becomes smaller when |φ| becomes smaller" (see protocol).

**(c) Reading (ii) as the weak-binding limit** at |φ| = 0.2: does not hold. |F_A − F_(ii)| is 0.034, 0.022, 0.0127 and 0.0066 at λ = 1, 1/2, 1/4, 1/8, against tolerances of 0.2 (1 − F_ii) + 3u of 0.0082, 0.0023, 0.0007 and 0.0004. Even at the smallest binding, |φ| = 0.1, λ = 1/8, 1 − F_A is six times 1 − F_(ii). The limit φ → 0 at fixed λ is not reached in the range computed; the coefficient extrapolates to zero linearly in |φ|, so reading (ii) is the φ → 0 limit only by extrapolation, which was not tested below |φ| = 0.1.

**Connection to the threshold** (λ = 1, |φ| = 0.05 to 0.8, one ring of 4096 sites): the tracked state is the one of the rule at every φ, ε increases monotonically with |φ| (0.00062 at 0.05 to 0.077 at 0.8), and ε / φ² changes by 7.9 percent between the two smallest |φ|: passed.

## Hypothetical form (not a bound)

Fit of ln[(1 − F_A) / w₀] on ln f over the four |φ|: at λ = 1/8, 1 − F_A = c f^s w₀ with s = 0.553 ± 0.002 and c = 1.49 ± 0.01; at λ = 1/4, s = 0.552 ± 0.006 and c = 1.40 ± 0.04. The rms residual in ln is 0.003 and 0.012 and the two slopes agree to 0.0001; the rule's conditions hold, so the form is supported over this table. The errors are the formal ones of the regression and do not include a model error: c differs by 6 percent between λ = 1/4 and 1/8, which shows the λ-dependence is not exactly absent. Since f grows as |φ|^1.7 in this range, the form is the same statement as c ∝ |φ|; it does not say that the deviation depends on a binding fraction in a model with another range of binding. No bound on the step is computed here.

## Limits

- The ray limit for the centre is assumed and not verified by a two-particle simulation in a gradient.
- The pair lives on a line with a contact of range one site; it is not an atom. Binding fractions here are 0.2 to 13 percent, atoms have 1e-8 to 1e-3, and the smallest binding computed (0.0023 at |φ| = 0.1) is far from them. The conclusion about first order is for a contact of range one site: an interaction with a range of its own was not computed.
- A contact coupling has no unit in one dimension, so φ is held fixed while the gaps shrink; the binding fraction then does not vanish with λ (about |φ|^1.7). Another scaling (φ shrinking with λ) was not computed.
- Only variant A (the contact phase not scaled by the field), K = 0, the even separation sector, and gaps in the ratio 1 : 2. Equal gaps (0.2, 0.2) were not run (time budget).
- The positive sign of φ also binds, with different and anomalous numbers; they are saved but not interpreted. Which sign is the physical attraction is read from the smaller binding by the frozen rule and from the sign of the phase factor.
- Ring convergence is by the tail rule and two sizes; the K step 0.01 w₀ gives J to about 3e-5 relative by truncation, which is the stated uncertainty. E_A uses central differences in ln b at steps 1e-4 and 1e-3 (the first is reported); the table does not list their difference, at most 1e-5.
- The decision rules apply to the negative-sign states only. The two points that depart from the smaller-binding sign (λ = 1, |φ| = 0.8 positive sign; λ = 1, φ = +0.4 dropped) lie outside the rules.

## Literature

Bound pairs of quantum walkers with a contact interaction and their bound bands are known: Ahlbrecht et al., [arXiv:1105.1051](https://arxiv.org/abs/1105.1051), the prior work for the model. Novelty of this computation: unknown. No literature search was made for this study.

Added in 0.10.51: the general lesson, that energy which contributes to passive and inertial mass differently breaks free fall for composites and makes the red shift depend on the clock, is known (Schiff's conjecture, Nordtvedt, Haugan; see the [screen for refuting work](../literature-common-time/screen.md)). Novelty in the registry: reformulation.

## Deviations from the protocol

1. Tracking the connection to the threshold used the previous eigenvalue moved by the weak-coupling law ε ∝ φ², among the four nearest states the one with the largest overlap with the previous eigenvector; with the previous eigenvalue itself as the shift the first run followed a continuum level and failed. The first run's result is not kept.
2. The 2N₁ ring is required to meet the tail rule as well (added after the first run, in which one non-converged positive-sign point passed unchecked); that point is now reported as having no converged state.
3. Equal gaps were not run (the protocol made them conditional on time). The 0.1 phase was affordable at every λ (largest ring 16384).
4. The ring convergence column is not saved separately in the csv; the two rings are in separate rows.

## Reading of the red shift (added by the coordinator at the merge)

That 1 − E_A stays at about half the binding fraction as the step shrinks is what variant A puts in. The field scales the gaps and leaves the contact phase alone, so the part of the rest phase that is binding is not slowed by the field. This is the lattice form of a binding energy that does not gravitate. An illustration, and not a result about atoms: if the clock exponent of real matter differed from 1 by half of a nuclear binding fraction, 1e-3 to 1e-2, clocks of different elements would disagree by that much. Measured comparisons (D3-009) allow about 3e-7. Variant B scales the contact phase as well and does not restore free fall (D1-100). Neither variant therefore gives a field that acts on bound matter as the equivalence principle requires. A conjecture to test next is that only a field acting on the whole step does, including the shifts that move the walkers. That would be a field acting on the motion, as geometry does.

## A field that scales the whole step (D1-102, from the saved table)

Branch 0 below can be read off without a new computation, in the ray limit. Take a field that multiplies every phase of the step by b(x), the local form of U^b. The motion and the binding are then slowed along with the gaps. The pair then has the ray Hamiltonian b(x) w(K). Two consequences follow:

- **Red shift.** The rate of every carried process is b times its rate without the field, so the red shift is universal for any bound state.
- **Fall.** From rest the pair accelerates by −b b′ w0 J. For a static metric N² dt² − dx² with N = b, general relativity gives −b b′. The fall factor is therefore w0 J: the rest phase times the inverse inertia.
- **Light.** A gapless excitation moves at the speed b, the coordinate speed of light of that metric. The field now acts on motion, as a lapse does.

So under such a field the question is only whether the inertia of a bound pair equals its rest phase. The saved table answers it for these states. Write 1 − w0 J for the shortfall of the pair and θ cot θ for one carrier with the same rest phase. At λ = 1/8 the pair falls short of one carrier by 0.0012, 0.0032, 0.0066 and 0.0129 for |φ| = 0.1, 0.2, 0.4 and 0.8. For |φ| = 0.4 and 0.8 this excess halves with λ (orders 0.93 and 0.99), so it is first order. For the two weaker phases it has not yet reached that regime: it still rises from λ = 1/4 to 1/8 at |φ| = 0.1. A field that scales the whole step removes the red-shift problem and leaves a smaller first-order deviation of the fall, in the inertia of the binding.

On a lattice the rest mass and the kinetic mass of a bound state are known to differ, and the binding energy enters them differently. Lattice QCD handles this as the difference between rest and kinetic masses of heavy-quark bound states: El-Khadra, Kronfeld and Mackenzie, Phys. Rev. D 55, 3933 (1997), and Kronfeld on binding energies in lattice effective theories. Both are recalled from memory and were not checked here. The deviation found here is that effect, in this walk.

## Decision and next branches

Decision: in this model the deviation of the fall of a bound pair from the general-relativistic one is first order in the step also for weak binding, and its coefficient is proportional to the contact phase. So the first-order deviation of D1-100 does not belong to deep binding alone; it belongs to bound states of a one-site contact at least down to a binding of 0.2 percent. For atoms, with a binding of 1e-8 to 1e-3 and a range of their own, neither bound of D1-098 is confirmed or excluded.

0. **The inertia of a bound pair** (after D1-102). Whether w0 J tends to 1 at second order for a pair whose size is many sites, with an interaction of a range of its own. Under a field that scales the whole step that is the only remaining question for free fall. If the shortfall stays of first order, a lattice step must be bounded through bound matter. If it is second order, the bounds of D1-098 are restored for a field that acts on motion.
1. **Smaller binding and a range.** An interaction spread over several sites or a contact phase shrinking with λ, to see whether c ∝ |φ| becomes c ∝ binding fraction when the pair is much larger than a site. This is the test of the conjecture that the first-order term comes from the range.
2. **Equal gaps and variant B** with the same machinery.
3. **Two-particle packets in a gradient** to test the ray limit for a pair.

~~~sh
uv run --locked context D1-101
uv run --locked check D1-101
uv run --locked check D1-102
~~~

## Co to dla nas znaczy

Sprawdziliśmy parę cząstek związaną słabo, bo poprzednio para była związana bardzo mocno. Okazało się, że odstępstwo jej spadania od wzoru Einsteina nadal maleje tylko proporcjonalnie do kroku sieci, a nie do jego kwadratu, jak dla pojedynczej cząstki. Odstępstwo jest proporcjonalne do siły wiązania (fazy kontaktu), więc zanika, gdy wiązanie znika, ale bardzo powoli. Zegar takiej pary też zwalnia inaczej niż zegar pojedynczej cząstki, o ułamek rzędu połowy ułamka energii wiązania. To nadal jednowymiarowy model z oddziaływaniem na jednym węźle, a nie atom, więc nie wiemy, czy prawdziwe atomy zachowują się podobnie. Dlatego ograniczenia na krok sieci dla atomów dalej nie są rozstrzygnięte.
