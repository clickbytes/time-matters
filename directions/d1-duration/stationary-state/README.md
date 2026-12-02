# What if time does not exist?

D1-057 is now being studied as a question about a clock for a process at
rest. D1-086 settles the two-level spectral condition for an additive
Hamiltonian. Reconstructing the decay curve with a finite reference
remains open. [Fixed-clock study](../fixed-clock/README.md).

**D1-053 to D1-057.** The author asked on 2026-12-01 what follows if time
does not exist (D1-053). This study removes the succession of states from
the walk altogether and keeps one stationary state. In that state the decay
of a moving excitation is a pattern along position: the rest curve,
stretched by a decay length. For gap coupling the length is proportional to
the momentum, which is the lengthening of D1-043 stated with a ruler. An
excitation at rest shows no decay in any stationary state. The order of the
sites takes the place of the order of the steps.
[Proofs: D1-054](../../../proofs/D1-054.md) · [D1-055](../../../proofs/D1-055.md).

## Question and decision

The unlabelled history of D1-049 was still produced by repeating one step.
Can the decay of an excitation and its lengthening in motion be stated in a
single state, with no succession of states, and what is lost?

**Decision.** Yes for a moving excitation, no for one at rest. A stationary
state of the walk contains the decay of a moving excitation as a relation
between its internal state and its position. Succession is not derived: the
neighbour relation between sites replaces it. The two descriptions give the
same numbers, so the walk does not decide whether time exists (D1-048).

## Entities

| Entity | Definition |
|---|---|
| Stationary state | A bounded solution of $U\Psi=e^{-i\Omega}\Psi$ on the line of sites. It is one state. $\Omega$ is its quasi-energy. |
| Beam | A stationary state in which the fibre of each internal eigenvalue $x$ carries one wave $e^{ik(x)r}$ towards larger $r$, with $\cos k(x)\cos(\theta+ax)=\cos(\Omega-bx)$. |
| Parent weight along a beam | The probability $Q(r)$ that the D1-007 detector finds the parent, given the site $r$. |
| Decay length | $L=v/(b+aD)$: the number of sites per unit argument of the rest curve $P_0$. |
| Sum over a history | $\sum_ne^{i\Omega n}U^n\psi_0$ for a pulse $\psi_0$: every state of the history, added with a phase. |
| Pattern | The values $\psi(n,r)$ of a history on the lattice of steps and sites, regarded as one object. |

## Proved

| Statement | Claim |
|---|---|
| A beam is a stationary state, whatever the amplitudes of its fibres. | D1-054, item 1 |
| Along a beam prepared as the parent at one site, $\lvert Q(r)-P_0(r/L)\rvert$ is of first order in the width of the spectrum. | D1-054, item 3 |
| Gap coupling: $L=\tan k/\tan\theta=\cos\theta\,P/m$, unbounded. Independent coupling: $L=v<\cos\theta$. The ratio is $(1-v^2/\cos^2\theta)^{-1/2}$. | D1-054, item 4 |
| A stationary state that is uniform along the line, as for an excitation at rest, holds at most one internal eigenstate on each branch. Its parent weight is constant. | D1-054, item 5 |
| The sum over the history of a pulse is a beam. | D1-054, item 6 |
| Every history satisfies $\psi(n+1,r)+\psi(n-1,r)=\cos u\,[\psi(n,r+1)+\psi(n,r-1)]$. | D1-055, item 1 |
| Along sites a pattern whose quasi-energy lies in the gap grows as $e^{\kappa r}$, $\cosh\kappa=\lvert\cos\Omega\rvert/\cos u$. Along steps nothing grows. | D1-055, items 2 and 3 |
| Without a gap, exchanging steps and sites maps histories to histories. With a gap it does not. | D1-055, item 4 |
| A beam of quasi-energy $\Omega$ cannot carry the fibres with $\cos(\theta+ax)<\lvert\cos(\Omega-bx)\rvert$. | D1-055, item 5 |

The decay is thus a relation between two variables of one excitation, its
internal state and its site. The site stands where the reference clock
stands in the mechanism of Page and Wootters (ARC-016), and no clock was
added. An excitation at rest has no such second variable.

In the rule itself the two lattice directions differ only through the
gap. That statement holds for one space dimension.

## Computed (D1-056)

The source is the 1024-level star of the earlier studies at gap 0.3. Each
beam has the quasi-energy of one benchmark momentum, and the half-distance
is the first site at which the parent weight is one half, interpolated. The
rest curve reaches one half at step 138.18. [Beams](beams.csv) · [Summary](results.json).

| $k$ | Parent weight outside its band | Gap coupling: $L$ | Half-distance | Over $138.18\,L$ | Independent coupling: $L$ | Half-distance | Over $138.18\,L$ | Ratio of half-distances | $(1-v^2/\cos^2\theta)^{-1/2}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.12 | 0.0302 | 0.390 | 56.68 | +5.23% | 0.361 | 52.04 | +4.35% | 1.089 | 1.080 |
| 0.28 | 0.0008 | 0.930 | 128.47 | +0.008% | 0.666 | 92.55 | +0.53% | 1.388 | 1.395 |
| 0.45 | 0 | 1.562 | 215.83 | +0.019% | 0.815 | 112.71 | +0.09% | 1.915 | 1.916 |
| 0.80 | 0 | 3.329 | 461.60 | +0.36% | 0.918 | 126.89 | −0.001% | 3.638 | 3.625 |
| 1.20 | 0 | 8.315 | 1153.90 | +0.43% | 0.949 | 131.15 | −0.001% | 8.798 | 8.761 |

From momentum 0.28 upwards the half-distance of gap coupling is 446.7 sites
per unit of $\tan k$ within 0.43%, and the parent weight stays within 0.008
of the stretched rest curve up to 1.6 half-distances. The half-distance of
the independent coupling stays below $138.18\cos\theta=132.0$ sites at
every momentum. A ruler therefore separates the two couplings without a
clock: one length grows with the momentum, the other is capped.

**One momentum or one quasi-energy.** At one momentum the half-survival
step exceeds the first-order value by 0.08% to 0.51% (D1-045). At one
quasi-energy the half-distance exceeds it by 0.01% to 0.43% for momenta
from 0.28. At momentum 0.45 the two excesses are 0.45% and 0.02%. The
excess belongs to the preparation.

**Towards rest.** A slow beam loses the fibres above its quasi-energy.

| $k$ | Parent weight outside its band | Half-distance over the first-order value |
|---:|---:|---:|
| 0.12 | 0.030 | 1.05 |
| 0.06 | 0.132 | 1.20 |
| 0.03 | 0.333 | 1.77 |

**The sum over a history.** A pulse of width 8 sites at momentum 0.8, with a
five-level parent, is advanced for 1300 steps on a ring of 2048 sites by
the local rule alone. Its states are added with the phases
$e^{i\Omega n}$. On 400 sites behind the pulse the sum equals the beam of
D1-054, item 6: the amplitudes agree within $3\times10^{-12}$ of a largest
value 3.7, for both couplings.

## What this does not establish

1. **No new prediction.** The stationary state and the history are two
   descriptions with the same content. The study shows that succession can
   be left out. It does not show that time is absent from the world.
2. **Position replaces succession.** The stationary state is fixed by a
   rule between neighbouring sites. The line and its order are inputs, as
   the steps were.
3. **Rest is lost.** The rest curve appears in no stationary state of an
   excitation at rest. What a resting excitation can be compared with,
   without succession, is D1-057.
4. **The amplitudes are an input.** A beam prepared as the parent at one
   site and the sum over the history of a pulse differ in the weights of
   their fibres. Which one a source prepares is not derived.
5. **A beam is a conditional description.** It is not normalisable, and the
   parent weight is conditioned on the site. No measurement of position is
   modelled.
6. **One dimension, one gap.** The statement that only the gap tells steps
   from sites concerns this walk on a line. The limiting speed still
   depends on the gap (D1-047).

## Literature and novelty

The search of 2026-12-01 covered stationary scattering states and transfer
matrices of quantum walks, circuits that are unitary along both lattice
directions, formulations of quantum mechanics conditioned on position, and
the early measurements of the decay of moving muons. Stationary states of
walks are standard, and the passage from a pulse to a stationary state is
textbook scattering theory. A decay length proportional to momentum is the
form in which the lengthening was observed for cosmic-ray muons, by
comparing momentum ranges and by counting at two altitudes. The statements
for the D1-007 family were not found as such. They are short consequences
of known formulas and are recorded as reformulations.
[Tarasinski, Asbóth and Dahlhaus](https://arxiv.org/abs/1401.2673) ·
[Bertini, Kos and Prosen](https://arxiv.org/abs/1904.02140) ·
[Dias and Parisio](https://arxiv.org/abs/1605.03121) ·
[Rossi and Hall](https://doi.org/10.1103/PhysRev.59.223) ·
[Frisch and Smith](https://doi.org/10.1119/1.1969508) ·
[Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885) ·
[Barbour](https://arxiv.org/abs/0903.3489).

## Reproduce

~~~sh
uv run --locked python directions/d1-duration/stationary-state/reproduce.py
uv run --locked pytest tests/test_stationary.py
~~~

## Decision and next branches

Record that the walk can be stated without succession for moving
excitations, with position in its place, and that this leaves its
predictions unchanged. The question of the earlier queue, whether a rule
without succession singles out the history, is closed by its own criterion:
the rule contains a neighbour relation, between sites. D1-048 stayed open
at this release and was closed in 0.10.22 (D1-064).

| Direction | First test | Decision criterion |
|---|---|---|
| **Prioritise the literature for D1-008 to D1-040.** | Search decay laws of moving unstable states, Dirac automata, quantum clocks in motion and moment-problem bounds. Set every novelty field. | Thirty-three claims have no recorded search. The last three iterations each found their result to be known physics restated, and the workflow asks for a consolidation about every third iteration. |
| A resting excitation without succession (D1-057) | Stationary states of a resting excitation together with a second resting excitation, with a moving one, and with the reference clock of `hrcm.clocks`. | If the rest curve appears only when the second system resolves durations much shorter than the lifetime, a resting decay needs a clock, and the author's remark that time is not about a clock holds for moving excitations only. |
| Comparisons that survive a change of description (D1-052) | Two excitations on a ring that part and meet again. Compare their returns at the meeting, and under the boosts of D1-042. | If the comparison at the meeting is a function of the pile and the comparison at a distance is not, the convention is located in the pairing. |
| A limiting speed for all gaps (D1-047) | Limiting speeds of split-step walks and of a four-component walk. | Whether D1-042 can hold for all excitations of one walk. |
