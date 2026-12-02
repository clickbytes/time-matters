# Do different kinds of matter fall alike in the walk?

**D1-096 to D1-098 · 0.10.47.** No. In a field that scales the gap of every carrier, resting clocks of all carriers are slowed alike, and the carriers fall differently: the acceleration is the one of general relativity times θ cot θ, with θ the rest phase of the carrier. The heavier carrier falls more slowly by θ²/3. The measured free fall of titanium and platinum alloys then bounds the step of the lattice at 5.6·10⁻³⁴ s if an atom falls as one carrier. [Proof](../../../proofs/D1-097.md)

**Core question named before the study** (rule of 0.10.45): the equivalence principle (ARC-041), a prediction not put in by hand (ARC-044), and the observable content of the founding idea, which needs a difference between kinds of matter (D3-008). An outcome that changes HYPOTHESIS.md: a model in which the time of matter gives such a difference, and what the data leave of it.

## The task: two clocks at different heights

Can the difference of two clocks at different heights be computed without writing in Einstein's formula? In the walk, partly.

- **Derived.** Suppose only that the field multiplies the gap of every carrier by b(x) (D1-096). Then the rate of every resting clock is proportional to b, and a carrier falls with the acceleration −c² (ln b)′ θ cot θ. For small rest phases this is the relation of general relativity between red shift and free fall. With the measured fall of 9.80665 m/s², two clocks one millimetre apart differ by 1.09·10⁻¹⁹ in rate, the general-relativistic value.
- **Not derived.** The field itself. Nothing here says how the mass of the Earth produces b(x). The number above comes from the measured fall, not from the mass of the Earth. A gapless excitation is not deflected, so this is not a model of the bending of light (D3-004).
- **Deviation.** The red shift inferred from the fall of a carrier of rest phase θ is larger than the general-relativistic one by the factor 1/(θ cot θ) ≈ 1 + θ²/3. Different carriers disagree about it.

## Result in the model

| Quantity at rest | Value | Depends on the carrier |
|---|---|---|
| Rate of a resting clock | proportional to b(x) | no |
| Weight | θ (ln b)′ | yes, proportional to the rest phase |
| Inertia | tan θ | yes |
| Acceleration | −(ln b)′ θ cot θ | yes, through θ cot θ = 1 − θ²/3 − … |

For rest phases 0.2 and 0.4 the accelerations differ by 4.20%. Packets of the full walk in the field of D1-091 give 0.2%, 3.4% and 3.8% for fields of scale 128, 256 and 512 and approach the ray value as the field slows.

In the notation of D3-008 every clock has the same exponent, so comparisons of resting clocks of different kinds (D3-009) do not test this model. Free fall does.

## What the measurements allow

Under D1-071 the rest phase of a carrier of mass m is θ = m c² τ/ħ, with τ the step. The answer depends on what counts as one carrier, the open question D1-073.

| Reading of "one carrier" | Data | Largest step τ |
|---|---|---:|
| Each atom (D1-071 as written) | MICROSCOPE, titanium alloy against platinum alloy, contrast within 6.9·10⁻¹⁵ | 5.6·10⁻³⁴ s (1.7·10⁻²⁵ m) |
| Each atom | Eöt-Wash, beryllium against titanium, within 3.8·10⁻¹³ | 1.6·10⁻³² s |
| Protons, electrons and neutrons separately; binding energy with any coupling | Bound on x of ARC-105, 3.63·10⁻¹² | 4.0·10⁻²⁹ s |
| Hydrogen atoms and neutrons separately | same | 5.7·10⁻²⁹ s |
| For comparison: one moving lithium ion as one carrier, clock agreement 2.3·10⁻⁹ (D1-080) | | 1.9·10⁻²⁹ s |

In the reading in which the clock bound was obtained, free fall is stronger by a factor of 34,000. The deviations of the single-step walk grow with the square of the step, so the largest deviation left for the lithium clock is 2.0·10⁻¹⁸ and for the muon lifetime 3.4·10⁻¹⁸, nine orders below the present tests. In the reading with separate constituents free fall is weaker than that clock bound, but the clock bound has not been computed in that reading.

A whole test body cannot be one carrier: a rest phase below π/2 for one kilogram needs a step below 1.8·10⁻⁵¹ s, seven orders under the Planck time.

## Limits

The field is prescribed and enters only through the gap. The bounds use the leading term θ²/3, a two-sided Gaussian limit with the MICROSCOPE errors added in quadrature, and nominal alloy recipes; the mean of the squared atomic mass changes by less than 0.1% when the platinum isotopes are resolved. For separate constituents the weights and inertias are added, an assumption about composition. Quarks and gluons are not considered. The split-step walk is not treated.

## Literature

That a modified dispersion makes free fall depend on the mass and is bounded by MICROSCOPE is known ([arXiv:2404.18811](https://arxiv.org/abs/2404.18811), [arXiv:1303.1256](https://arxiv.org/abs/1303.1256), abstracts). **Novelty: reformulation**, for the dispersion of the walk.

## Decision and next branches

Decision: under D1-096 and D1-071 the single-step walk is tested by free fall and not by clock comparisons. What a composite carrier is (D1-073) changes the bound by five orders of magnitude and is now the question on which the size of every deviation depends.

1. **Composite carriers (D1-073).** First calculation: the bound pair of D1-090 in the field of D1-091, its weight and its inertia against the two readings above. An outcome between the readings would fix the bound.
2. **The split-step walk in the same field.** Its deviation in clocks is of first order in the rest phase (D1-080). Whether its fall is too decides which walk free fall constrains more.
3. **A source for the field.** How matter produces b(x); without it nothing is predicted from the mass of the Earth (ARC-040).

Recommended next: the quantum question D3-014, as queued, then branch 1.

~~~sh
uv run --locked context D1-097
uv run --locked check D1-097
~~~

## Co to dla nas znaczy

W naszym modelu sieciowym wszystkie zegary w spoczynku zwalniają w polu jednakowo, ale ciała spadają trochę różnie: cięższa cząstka wolniej. To jest pierwsze miejsce, w którym pomysł „tempo czasu należy do materii” daje w modelu coś mierzalnego bez dopisywania niczego ręcznie. Zależność między spowolnieniem zegarów a spadaniem wychodzi sama, więc różnicę tempa dwóch zegarów odległych o milimetr (około 1,1·10⁻¹⁹) dostajemy z pomiaru spadania. Nie dostajemy jej z masy Ziemi, bo model nie mówi, skąd bierze się pole. Pomiary satelitarne spadania tytanu i platyny są tak dokładne, że „krok sieci” musi być mniejszy niż około 6·10⁻³⁴ s, jeśli atom spada jako całość. Wtedy żadne dzisiejsze porównanie zegarów nie zobaczy odstępstwa. Jeśli jednak protony, neutrony i elektrony spadają osobno, ograniczenie jest sto tysięcy razy słabsze. Dlatego najważniejsze staje się teraz pytanie, czym w modelu jest ciało złożone.
