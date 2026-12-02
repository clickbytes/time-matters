# How does a bound pair of walkers fall?

**D1-100 · 0.10.48.** In the model of D1-090 a pair of walkers bound by a contact phase follows none of the three readings of D1-073. At the frozen cases its fall factor, weight times inverse inertia in a field that scales the gaps, is 0.58 to 0.77, where the readings give 0.88 to 0.99 and general relativity gives 1. When the gaps shrink at a fixed contact phase, which is the limit of a small step, the deviation from 1 halves with every halving of the gaps: it is of first order in the step, 0.03 to 0.05 at gaps of 0.025 and 0.05, where every reading predicts 0.002 or less. The red shift of the pair is not universal either and approaches the universal one at the same order. Scaling the contact phase with the field makes things worse and not better. So neither step bound of D1-098 is selected, and both rest on a second-order law that this bound state does not obey.

**Core question named before the study:** ARC-041 (equivalence principle), ARC-044 (a prediction not put in by hand), via D1-073; outcome that would change HYPOTHESIS.md: which bound of D1-098 on the step applies.

Frozen protocol (committed before any pair was computed): [protocol.md](protocol.md). Addendum for the small step, written after the first result and frozen before its numbers: [protocol-scaling.md](protocol-scaling.md), data [scaling.csv](scaling.csv). Code: `src/hrcm/composite_fall.py`, tests `tests/test_composite_fall.py`, data [results.csv](results.csv).

## What was computed

The pair of D1-090: two distinguishable walkers with gaps (θ₁, θ₂), a contact phase φ at zero separation, the even separation sector, total momentum K = k₁ + k₂ (conjugate to a common shift of both walkers by one site, so dw/dK is the speed of the centre), rings of 16, 32, 64 and 128 sites for the relative coordinate. w is the tracked bound eigenphase with its sign fixed positive at K = 0.

- Weight in variant A (contact phase not scaled by the field): W_A = θ₁ ∂w/∂θ₁ + θ₂ ∂w/∂θ₂.
- Weight in variant B (the binding scales like the gaps): W_B = W_A + φ ∂w/∂φ.
- Inverse inertia J = ∂²w/∂K² at K = 0. Fall factor F = W J.
- Red-shift exponent E = d ln C / d ln b at b = 1, with C = b × (response of |w| to an internal phase increment shared by the two gaps).

Derivatives are exact (Hellmann-Feynman for the first, second-order perturbation theory for the second in K) and were cross-checked against central differences at two step sizes. Controls: one carrier gives W = θ, J = cot θ, F = θ cot θ and E = 1 to 1e-8 or better; the free pair (contact phase 0) gives W = θ₁ + θ₂ and J = (cot θ₁ + cot θ₂)/4. Flipping the sign of w together everywhere leaves F and E unchanged.

All eight cases (gaps (0.2, 0.2) and (0.2, 0.4), contact phases ±π/3 and ±π/2) pass the module's isolation test at K = 0 on ring 64 and have a connected isolation radius of at least 0.4 in output/contact-pair.json; none is excluded. Opposite contact signs give identical numbers.

## Results (ring 128)

Uncertainty u of F: the larger of the 64-to-128 difference (at most 1.2e-7) and the exact-versus-finite-difference gap (which dominates). References: F(w0) = reading (i), F(θ₁+θ₂) = reading (i'), (θ₁+θ₂)/(tan θ₁ + tan θ₂) = reading (ii).

| gaps | \|φ\| | w0 | variant | W | J | F | u | F − 1 | F(i) | F(i') | F(ii) | outcome | E | u(E) |
|:--|:--|--:|:--|--:|--:|--:|--:|--:|--:|--:|--:|:--|--:|--:|
| (0.2, 0.2) | π/3 | 0.1691 | A | 0.14167 | 4.8348 | 0.6850 | 1.6e-3 | −0.315 | 0.9905 | 0.9461 | 0.9866 | neither | 0.658 | 1e-7 |
| (0.2, 0.2) | π/3 | 0.1691 | B | 0.30177 | 4.8348 | 1.4590 | 3.5e-3 | +0.459 | 0.9905 | 0.9461 | 0.9866 | neither | 1.640 | 1e-7 |
| (0.2, 0.2) | π/2 | 0.2537 | A | 0.23341 | 3.2929 | 0.7686 | 8.6e-4 | −0.231 | 0.9785 | 0.9461 | 0.9866 | neither | 0.887 | 1e-6 |
| (0.2, 0.2) | π/2 | 0.2537 | B | 0.01145 | 3.2929 | 0.0377 | 4.5e-5 | −0.962 | 0.9785 | 0.9461 | 0.9866 | neither | −0.065 | 2e-6 |
| (0.2, 0.4) | π/3 | 0.2802 | A | 0.21588 | 2.6999 | 0.5829 | 4.6e-4 | −0.417 | 0.9737 | 0.8770 | 0.9592 | neither | 0.081 | 2e-7 |
| (0.2, 0.4) | π/3 | 0.2802 | B | 0.38830 | 2.6999 | 1.0484 | 8.3e-4 | +0.048 | 0.9737 | 0.8770 | 0.9592 | neither | 1.929 | 5e-7 |
| (0.2, 0.4) | π/2 | 0.3947 | A | 0.36203 | 1.9377 | 0.7015 | 2.9e-4 | −0.298 | 0.9475 | 0.8770 | 0.9592 | neither | 0.880 | 2e-8 |
| (0.2, 0.4) | π/2 | 0.3947 | B | 0.07794 | 1.9377 | 0.1510 | 6.2e-5 | −0.849 | 0.9475 | 0.8770 | 0.9592 | neither | −0.370 | 4e-7 |

Each row stands for both signs of the contact phase. Decision per case: neither reading (every F is at least 0.04 away from every reference, more than 10 times the tolerance max(3u, 1e-4)). Overall: variant A, no reading supported; variant B, no reading supported. Red shift: E differs from 1 in every case by 0.1 to 1.4, far beyond u; the pair has no universal red shift in either variant.

The numerical uncertainty is dominated by the finite-difference cross-check at steps 0.01 and 0.02 in K (truncation of the difference formula, not an error of the exact derivative).

## The limit of a small step (addendum)

In one space dimension a contact coupling has no unit, so when the step shrinks the gaps θ = m c² τ/ħ shrink with it and the contact phase stays. The gaps are λ(0.2, 0.2) and λ(0.2, 0.4) with λ = 1, 1/2, 1/4, 1/8, on rings of 32/λ and 64/λ sites. The prediction written down beforehand: the weight of variant A tends to the rest phase w0, the inverse inertia to 1/w0, so F_A and E_A tend to 1.

| gaps / λ | φ | 1 − F_A at λ = 1 | 1/2 | 1/4 | 1/8 | order p | (1 − F_A)/w0 at 1/8 | largest 1 − F of a reading at 1/8 | 1 − E_A at 1/8 |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| (0.2, 0.2) | π/3 | 0.315 | 0.166 | 0.0848 | 0.0429 | 0.98 | 1.75 | 0.0008 | 0.043 |
| (0.2, 0.2) | π/2 | 0.231 | 0.127 | 0.0668 | 0.0343 | 0.96 | 0.99 | 0.0008 | 0.032 |
| (0.2, 0.4) | π/3 | 0.417 | 0.204 | 0.1009 | 0.0502 | 1.01 | 1.19 | 0.0019 | 0.078 |
| (0.2, 0.4) | π/2 | 0.298 | 0.160 | 0.0840 | 0.0433 | 0.96 | 0.79 | 0.0019 | 0.049 |

The order p is log₂ of the ratio of the deviations at λ = 1/4 and 1/8. At λ = 1/8 the weight over the rest phase and the inverse inertia times the rest phase are each below 1 by about half of the deviation (0.979 and 0.978 in the first row). In variant B the fall factor at λ = 1/8 is 1.85, 0.18, 1.54 and 0.33: scaling a coupling without a unit does not restore free fall.

**Outcome by the frozen rule.** Step 1 required a deviation below 0.02 at λ = 1/8. It is 0.034 to 0.050, so by the letter of the rule the limit F_A → 1 is not established, and steps 2 and 3 (order, reading) are not reached. The threshold was set expecting second order. What the numbers show is a deviation that halves at each halving, which is what a first-order approach to 1 looks like; the limit itself is extrapolated and not proved. The red-shift deviation of the last row rises from 0.120 to 0.128 at the first halving before it falls, so the monotonic condition fails there too. The two rings differ in F_A by up to 0.0031 for the equal pair at π/2, above the 0.001 of the addendum; those three points are unresolved at that level, and the ring difference is ten or more times smaller than the deviation.

## What it implies for the step bound of D1-098

The bounds 5.58e-34 s (every atom one carrier) and 4.03e-29 s (separate constituents) assume that the fall factor deviates from 1 by a third of the square of a rest phase. For this bound state the deviation is of first order and about one rest phase in size. Neither bound is selected, and the law behind both does not hold for it.

An illustration and not a bound: if every atom fell with a deviation equal to its own rest phase, the MICROSCOPE limit would put the step below 3.5e-41 s, about 650 Planck times and seven orders below the atom bound of D1-098. Nothing here shows that atoms behave so. The first-order term may come from the range of the binding, which is one site here (the lattice step over the size of the pair is proportional to the gap); that is a conjecture. An interaction with a range of its own, as in an atom, was not computed.

## Limits

- The ray limit for the centre is assumed (the field varies slowly over the size of the pair). It is not verified by a two-particle simulation in a gradient.
- The pair lives on a line with a contact interaction; it is not an atom, and its binding is a contact phase and not a force with its own scale.
- Only the even separation sector is treated, with distinguishable walkers, the gaps (0.2, 0.2) and (0.2, 0.4), four contact phases and K = 0.
- Whether the contact phase is scaled by the field is an assumption with two variants (A and B); nothing in D1-096 fixes it. The results for the two differ widely.
- E uses the response to an internal increment multiplied by b, as in D1-097 part 1; it is computed by central differences in ln b at two steps, not exactly.
- The tracked state is deeply bound. For equal gaps its rest phase tends to (θ₁ + θ₂) sin(|φ|/2) as the gaps shrink (0.196 and 0.278 against 0.200 and 0.283 at λ = 1/8, a numerical observation), so it goes to zero with the contact phase and grows out of the band in which one walker has a positive and the other a negative frequency. Half or more of the rest phase of the pair is binding; in an atom it is 1e-8 to 1e-3. A weakly bound state near the sum of the gaps exists for unequal gaps (rest phase 0.1477 at gaps 0.05 and 0.1 and contact phase 0.2, ring 256, one exploratory run) and was not studied.
- The tracked band is the isolated state of D1-090 with most weight at contact at K = 0, certified only through the isolation test of that module (ring 64).

## Literature

Bound pairs of quantum walkers with a contact interaction, their bound bands and isolation from the free spectrum are known: Ahlbrecht et al., [arXiv:1105.1051](https://arxiv.org/abs/1105.1051), the prior work for the model. Novelty of this computation: unknown. No literature search was made for this study.

Added in 0.10.51: the general lesson, that energy which contributes to passive and inertial mass differently breaks free fall for composites and makes the red shift depend on the clock, is known (Schiff's conjecture, Nordtvedt, Haugan; see the [screen for refuting work](../literature-common-time/screen.md)). Novelty in the registry: reformulation.

## Deviations from the protocol

For the addendum: the cross-check of the inverse inertia used difference steps of 0.01λ and 0.02λ in K on the smaller ring and is not saved (it agrees with the exact value to 0.25 percent or better); the exponents use one difference step, 1e-3. The outcome of its rule is given above as it is.

For the protocol: none in the definitions, cases, tolerances or decision rule. One implementation change after the first run, with no effect on any value: the logarithm in the exponent E uses the absolute value of the response, so that the sign-flip test is defined.

## Decision and next branches

Decision: D1-073 is answered for the contact-bound state of D1-090 as "none of the readings". Its fall deviates from the general-relativistic one at first order in the step, and its red shift is not universal at the same order. The bounds of D1-098 hold for single carriers and for free constituents; for bound matter they are not established in either direction.

1. **A weakly bound pair.** Binding small against the gaps, near the sum of the gaps, with the contact phase small or the interaction spread over several sites. Outcome that decides: whether the first-order term stays when the size of the pair is no longer set by one site. This needs the bound-state condition on the infinite line, since the pair grows as the binding weakens.
2. **Two-particle packets in a gradient** of the field of D1-091, to test the ray limit for the pair.
3. **The split-step walk**, whose clock deviation is of first order already for one carrier (D1-080).

Recommended next: branch 1, before the paper states any bound on the step for atoms.

~~~sh
uv run --locked context D1-100
uv run --locked check D1-100
~~~

## Co to dla nas znaczy

Sprawdziliśmy, jak w naszym modelu spada para cząstek związanych ze sobą, a nie pojedyncza cząstka. Para nie spada ani jak jedna cząstka o jej masie, ani jak jedna o sumie mas, ani jak dwie osobne cząstki. Gdy zmniejszamy krok sieci, odstępstwo od wzoru Einsteina maleje, ale tylko proporcjonalnie do kroku, a nie do jego kwadratu, jak dla pojedynczej cząstki. To znaczy, że dla materii związanej nasze dotychczasowe ograniczenia na krok sieci nie są jeszcze uzasadnione: gdyby atomy zachowywały się jak ta para, pomiary spadania wymuszałyby krok bliski najmniejszej skali, o jakiej mówi fizyka. Tego jednak nie wiemy, bo badana para jest związana bardzo mocno i tylko w jednym punkcie, a atom jest związany słabo i na odległość. Następny krok to para związana słabo.
