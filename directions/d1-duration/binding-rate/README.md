# Does time result from the binding with space?

**D1-058 to D1-063.** On 2026-12-01 the author proposed to go back over the
earlier D1 results with one hypothesis in mind: that time results from the
binding with space (D1-058). In the walk this has an exact reading. The
coin of the step binds the two directions in which an excitation can move
along the line, and the rate of a process carried by the excitation is the
expectation value of that coin's generator. Lorentz's factor is the unit
length of one vector on the direction register. With the rest data, the
hypothesis selects the same coupling as the relativity requirement of
D1-042. [Proofs: D1-060](../../../proofs/D1-060.md) · [D1-061](../../../proofs/D1-061.md).

## Question and decision

D1-044 selected the coupling of the internal generator by a relativity
requirement that no principle of the hypothesis implies. Does the author's
hypothesis fix the rate of a carried process in the walk, and does it
select the coupling?

**Decision.** In the walk the hypothesis holds for the time of carried
processes, in the reading recorded as D1-059: a carried process advances
only through the operator that binds the two directions of motion. Its rate
is then the expectation of that operator, and the coupling is gap coupling.
The reading does not produce the succession of steps, and it does not
derive the coin. Whether D1-059 becomes a principle of the hypothesis is a
change of formulation and is left to the author.

## Entities

| Entity | Definition |
|---|---|
| Direction register | The two-component register of the D1-007 walk. $Z$ is the direction of motion along the line. |
| Binding operator and its strength | The coin of the step is $e^{-i\theta X}$. It exchanges the two directions. $X$ is called the binding operator and the gap $\theta$ its strength. |
| Direction vector | The expectations $(\langle X\rangle,\langle Y\rangle,\langle Z\rangle)$ in the eigenvector of the step. |
| Coupling operator | The operator $b+a\cdot\sigma$ on the direction register through which an internal eigenvalue $x$ enters the step, as $e^{-ix(b+a\cdot\sigma)}$ after the coin. |
| Turn | A step at which a path changes its direction of motion. The coin keeps the direction with the factor $\cos\theta$ and turns it with $-i\sin\theta$. |
| Share on the step | The number $b$ on the line $a+b=1$: the part of a carried process that advances with the steps, whatever the motion. |

## Proved

| Statement | Claim |
|---|---|
| In the eigenvector of the step, $\langle Z\rangle=v$, $\langle X\rangle=D$ and $\langle Y\rangle=v\tan\theta$. | D1-060, item 1 |
| $D^2+v^2/\cos^2\theta=1$ is the unit length of that vector. | D1-060, item 2 |
| A process coupled through $b+a\cdot\sigma$ has the rate $\langle b+a\cdot\sigma\rangle$. For gap coupling that is $\langle X\rangle$, exactly, in every fibre. | D1-060, item 3 |
| The gap gives a path the phase of one quarter turn per reversal of direction, and the amplitude-weighted number of reversals per step is $\sin^2\theta-iD\sin\theta\cos\theta$. | D1-060, item 4 |
| At rest the direction vector is $(1,0,0)$. Without a coin a moving excitation has no rate. | D1-060, item 5 |
| Among all coupling operators, rest data leave $\pm X$ and $\pm1$. | D1-061, item 1 |
| D1-059 and D1-042 select the same member, gap coupling. | D1-061, item 2 |
| For preparations on one branch, rest data leave the line $a+b=1$, with the rate $b+(1-b)D$. | D1-061, item 3 |

An excitation at rest is an equal superposition of its two directions and
is fully bound. In motion the direction register turns towards the
direction of motion and the binding is lost. What is not motion along the
line is binding.

## The earlier results, read again

| Earlier result | With the binding in mind |
|---|---|
| D1-009: two couplings share the rest data. | The internal generator multiplies the binding operator or the identity. For a preparation on one branch every mixture with $a+b=1$ shares them as well. |
| D1-010 and D1-011: the phase rate $D$. | $D$ is the expectation of the binding operator. |
| D1-043: Lorentz's formula with the limiting speed $\cos\theta$. | The unit length of the direction vector. The limiting speed falls below one because of its second component, $v\tan\theta$. |
| D1-044: relativity selects gap coupling. | The binding assumption selects the same member, and rest data alone exclude the other two axes. |
| D1-046: the storage-ring lifetime of muons. | It bounds the share on the step below $7.1\times10^{-5}$, under the conditions of D1-046. |
| D1-039: 26,249 moving trials separate the two couplings. | Under ideal conditions the same count resolves the share to 0.0096. With calibration and clock errors this is D1-063. |
| D1-054: the decay length $v/(b+aD)$. | The ratio of the expectations of the direction and of the coupling operator. |
| D1-055: only the gap tells steps from sites. | Without the binding a moving excitation has no rate, and the rule has no preferred direction. |

## Computed (D1-062)

The gap is 0.3. [Vectors](vectors.csv) · [Summary](results.json).

| $k$ | $\langle Z\rangle=v$ | $\langle X\rangle=D$ | $\langle Y\rangle=v\tan\theta$ | Turns per step, counted over paths |
|---:|---:|---:|---:|---:|
| 0.12 | 0.3609 | 0.9259 | 0.1116 | $0.0873-0.2614\,i$ |
| 0.28 | 0.6662 | 0.7167 | 0.2061 | $0.0873-0.2023\,i$ |
| 0.45 | 0.8149 | 0.5219 | 0.2521 | $0.0873-0.1473\,i$ |
| 0.80 | 0.9183 | 0.2759 | 0.2841 | $0.0873-0.0779\,i$ |
| 1.20 | 0.9491 | 0.1141 | 0.2936 | $0.0873-0.0322\,i$ |

The turns are counted by splitting the amplitude of 40 steps by the number
of reversals. The count agrees with $\sin^2\theta-iD\sin\theta\cos\theta$
within $10^{-11}$.

**Rest data.** Largest distance of the rest return from $P_0$ over 300
steps, for the 1024-level star.

| Coupling operator | Positive branch | Negative branch | Generic spinor |
|---|---:|---:|---:|
| $X$, $-X$, or the identity | $<10^{-12}$ | $<10^{-12}$ | $<10^{-12}$ |
| $Y$ | 0.723 | 0.723 | 0.723 |
| $Z$ | 0.723 | 0.723 | 0.723 |
| Tilted by 0.4 from $X$ | 0.032 | 0.032 | 0.032 |
| $0.5X+0.5$ | $<10^{-12}$ | 0.785 | 0.392 |
| $0.9X+0.1$ | $<10^{-12}$ | 0.085 | 0.043 |

**The share on the step.** On the line $a+b=1$ at momentum 0.45, the moving
return of the star at step 265 is 0.5013 for $b=0$ and falls by 0.322 per
unit of $b$. An ideal count of 26,249 moving trials resolves $b$ to 0.0096,
and one of 1,000 trials to 0.049, at one standard deviation. At step 538
the figures are 0.0080 and 0.041. The spectrum and the step are taken as
known.

**Two measurements.** The storage-ring lifetime of muons agrees with the
Lorentz factor 29.33 to $2\times10^{-3}$, which gives
$-7.05\times10^{-5}\le b\le7.07\times10^{-5}$. An optical transition of
lithium ions at 0.338 of the speed of light agrees with the Lorentz factor
to $2.3\times10^{-9}$, which gives $|b|\le3.7\times10^{-8}$. Both figures
are quoted from the abstracts and not recomputed. The agreement of the
second is taken as the relative agreement of the clock rate.
[Bailey et al.](https://doi.org/10.1038/268301a0) · [Botermann et al.](https://arxiv.org/abs/1409.7951).

## What this does not establish

1. **A reading, not a derivation.** The coin is called the binding of the
   two directions. Binding in the statement of the hypothesis has no fixed
   mathematical form (ARC-005), and the coin and its strength are inputs.
   Where the strength comes from is ARC-041.
2. **The steps remain.** The binding gives the rate of the processes that
   matter carries. It does not give the succession of steps.
3. **An assumption replaces an assumption.** D1-059 and D1-042 select the
   same coupling in this family. Neither follows from the principles.
4. **One family.** Couplings placed before the shift, couplings that do not
   commute with the internal generator and nonlinear dependence on it are
   outside D1-061.
5. **Known physics.** The mass term of the Dirac equation couples the two
   chiral components, and its expectation in a plane wave is the inverse
   Lorentz factor.
6. **The bounds are illustrations.** A walk on a line is not a model of a
   muon or of an ion, and the ideal counts ignore calibration and clock
   errors (D1-037 to D1-040).
7. **One dimension, one gap.** The limiting speed still depends on the gap
   (D1-047).

## Literature and novelty

The search of 2026-12-01 covered the zig-zag and checkerboard pictures of
the Dirac equation, automata built from two coupled Weyl automata, clocks
based on the rest phase, and storage-ring tests of dilation. The content of
D1-060 is known in the continuum: an electron as two massless parts that
turn into each other with the mass as the coupling, a propagator summed
over paths whose reversals bring factors of the mass, and the inverse
Lorentz factor as the expectation of the mass term. The statements for the
D1-007 walk, with the limiting speed $\cos\theta$ and the count of turns,
were not found as such. They are short consequences of the Hellmann–Feynman
theorem and are recorded as reformulations.
[Colin and Wiseman](https://arxiv.org/abs/1107.4909) ·
[Jacobson and Schulman](https://doi.org/10.1088/0305-4470/17/2/023) ·
[D'Ariano and Perinotti](https://arxiv.org/abs/1306.1934) ·
[Lan et al.](https://doi.org/10.1126/science.1230767) ·
[Zych and Brukner](https://arxiv.org/abs/1502.00971).

## Reproduce

~~~sh
uv run --locked python directions/d1-duration/binding-rate/reproduce.py
uv run --locked pytest tests/test_binding.py
~~~

## Decision and next branches

Record the author's hypothesis as the assumption D1-059 and keep it beside
D1-042 as a second way to select gap coupling. Treat the question of the
two couplings as the question of one number, the share on the step.

| Direction | First test | Decision criterion |
|---|---|---|
| **Prioritise the literature for D1-008 to D1-040.** | Search decay laws of moving unstable states, Dirac automata, quantum clocks in motion and moment-problem bounds. Set every novelty field. | Thirty-three claims have no recorded search. Four iterations in a row found their result to be known physics restated. |
| Bound the share with the calibrated records (D1-063) | Carry members of the line $a+b=1$ through the delay-weighted rule of D1-039 on the 56 held-out records. | If every record bounds $\lvert b\rvert$ below 0.05 at 26,249 moving trials, the comparison of two couplings becomes an estimate of one number. If not, the separation of D1-039 is specific to the two end points. |
| A resting excitation without succession (D1-057) | Stationary states of a resting excitation with a second system. | Whether a resting decay needs a clock. |
| Comparisons that survive a change of description (D1-052) | Two excitations on a ring that part and meet again. | Whether the convention is located in the pairing. |
| A limiting speed for all gaps (D1-047) | Look for a walk whose direction vector has no second component. | Whether D1-042 can hold for all excitations of one walk. |
