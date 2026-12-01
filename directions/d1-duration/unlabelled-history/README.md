# Is time in the walk only a convention?

**D1-048 to D1-052.** The author asked on 2026-12-01 whether time exists at
all, or is only a convention with no clock at its root (D1-048). This study
removes the labels from a history of the walk and asks what the bare set of
states still fixes. The labels, the origin, the unit and the direction of
time are not in it. The order of the states, up to reversal, and the ratios
of durations are, unless the history repeats exactly. Dilation survives as
a relation between two processes: in the weak-coupling limit the return of
a moving sample is the return of a resting sample raised to the power
$D=\sqrt{1-v^2/\cos^2\theta}$. [Proofs: D1-049](../../../proofs/D1-049.md) · [D1-050](../../../proofs/D1-050.md).

## Question and decision

Every D1 study so far counts steps, so a time variable was put in by hand.
Which statements depend on that variable, and which only on the states the
history passes through?

**Decision.** Inside one history of a closed quantum system the time
variable is dispensable, and part of what it encodes is a convention. The
succession of states is still an input: the set was produced by repeating
one step. D1-048 stayed open at this release for what the set cannot show.
It was closed in 0.10.22, when the author set the position aside (D1-064).

## Entities

| Entity | Definition |
|---|---|
| History and pile | The history is $\psi_n=U^n\psi_0$. Its pile is the set of rays it visits, without labels, order or direction. |
| Transition probability | $\lvert\langle\psi\vert\phi\rangle\rvert^2$ for two states of a pile. It depends only on their separation in the history. |
| Ordering with one step size | A listing of the pile in which all consecutive pairs have the same transition probability, as they must if one step produces each state from the last. |
| Joint history | Two non-interacting D1-007 excitations with the same parent, one at rest and one moving, advanced by the same steps. |
| Relation between two processes | The set of pairs of parent return probabilities, one pair per state of the joint pile. |

## Proved

| Feature of time | Fixed by the pile? | Reason |
|---|---|---|
| Labels and origin | No | The pile is a set. |
| Unit | No | Rescaling the generator and the durations inversely gives the same path (D1-049, item 5). |
| Direction | No | The same set is the history of the inverse step from the last state (item 3). |
| Order, up to reversal | Yes, if no two separations have the same transition probability | The step is the separation shared by the most pairs (item 2). |
| Number of steps between two states; ratios of durations | Yes, under the same condition | Counting in the recovered order; in continuous time the Fubini–Study length is the energy spread times the duration (items 2 and 5). |
| Order and number of completed periods of a history that closes after $T$ steps | No | Stepping by any $j$ coprime to $T$ lists the same pile as a history of $U^j$ (item 4). |
| Relation between two carried processes | Yes | It is the image of the pile under a fixed map (D1-050, item 1). |

For gap coupling that relation is $p_2=P_0(D\,P_0^{-1}(p_1))$ within the
bound of D1-010, and $p_2=p_1^{\,D}$ in the limit of D1-011. For the
independent coupling it is $p_2=p_1$. Per step the state of the moving
process travels the fraction $D$ of the path of the resting one, in the
limit of a narrow spectrum.

## Computed (D1-051)

The source is the 1024-level star of the earlier studies at gap 0.3, with
one excitation at rest and one at momentum 0.45, over 401 states. The labels
are hidden by a seeded permutation and the order is asked of the transition
probabilities alone. [Pairs of returns](relation.csv) · [Summary](results.json).

| Preparation of the direction | One step | Largest later value, at separation | Orderings with one step size | Hidden order recovered |
|---|---:|---:|---:|---|
| One branch for each excitation | 0.99961 | 0.99858 at 2 | 1 | yes, up to reversal |
| A generic spinor for both | 0.67515 | 0.80621 at 11 | 1 | yes, up to reversal |

With the generic spinor the state after eleven steps is closer to the start
than the state after one. Sorting by nearness would misorder the history;
the rule of D1-049 does not use nearness.

| Resting return | Moving return, gap coupling | Rest curve at the dilated step | Power law $p^D$ | Moving return, independent coupling |
|---:|---:|---:|---:|---:|
| 0.90 | 0.9664 | 0.9664 | 0.9465 | 0.90 |
| 0.75 | 0.8701 | 0.8688 | 0.8606 | 0.75 |
| 0.50 | 0.7075 | 0.7085 | 0.6965 | 0.50 |
| 0.25 | 0.4920 | 0.4899 | 0.4851 | 0.25 |

Here $D=0.5219$. The moving return stays within 0.0024 of the rest curve at
the dilated step and within 0.0237 of the power law. Along the weak-coupling
sequence of D1-011 the largest distance from the power law is 0.133, 0.073,
0.038 and 0.020.

The ratio of the step angles of the moving and the resting process is
0.5207 for the star and 0.5218, 0.5218 and 0.5219 when its spectrum is
narrowed by the factors 0.3, 0.1 and 0.03. For the independent coupling it
is one. A resting excitation whose phases are multiples of $2\pi/12$ has
twelve rays however long it runs, and two cyclic orderings with one step
size: steps of one and steps of five.

## What this does not establish

1. **Succession is still an input.** The pile is the orbit of one step. A
   rule without succession that singles out such a set has not been given.
2. **These are properties of the description.** Transition probabilities
   between two states of one history are not measured inside that history.
3. **The pairing of separated processes belongs to the lattice.** The joint
   pile pairs the two excitations at equal step. Simultaneity of separated
   events is the standard example of a convention in special relativity,
   while comparisons at a meeting are facts (D1-052).
   [Conventionality of simultaneity](https://plato.stanford.edu/entries/spacetime-convensimul/).
4. **The direction stays open.** It is not in the pile, which is ARC-043.
5. **The power law is a limit.** At the coupling of the benchmark it is off
   by up to 0.024.

## Literature and novelty

The position that time is not fundamental has a long record: duration as an
abstraction from change, a universe described as a set of configurations,
and mechanics as relations between variables. The length of a quantum path
as the energy spread times the duration is the result of Anandan and
Aharonov, and the quantum counterpart of ARC-023. Evolution read from
correlations inside a stationary state is the mechanism of Page and
Wootters, already used in `hrcm.clocks`. The statements of D1-049 and D1-050
are elementary and are recorded as reformulations. The search of 2026-12-01
was limited to the sources named here.
[Barbour](https://arxiv.org/abs/0903.3489) · [Rovelli](https://arxiv.org/abs/0903.3832) ·
[Anandan and Aharonov](https://doi.org/10.1103/PhysRevLett.65.1697) ·
[Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885) ·
[Smith and Ahmadi](https://arxiv.org/abs/1904.12390).

## Reproduce

~~~sh
uv run --locked python directions/d1-duration/unlabelled-history/reproduce.py
uv run --locked pytest tests/test_histories.py
~~~

## Decision and next branches

Record the time variable of the walk as a labelling. Keep the order of
states as a fact of a non-repeating history, and the ratio of two processes
as the content of dilation. D1-048 stayed open at this release.

| Direction | First test | Decision criterion |
|---|---|---|
| **Prioritise a pile without succession.** | Write the constraint whose solutions are the histories of a short walk, with a register or a second excitation in place of the step label, and compare its solutions with the pile used here. | If the constraint singles out the pile and its order, succession is derived inside the model. If the constraint already contains a neighbour relation on the register, record that as the assumption that replaces time. |
| Comparisons that survive a change of description (D1-052) | Two excitations on a ring that part and meet again. Compare their returns at the meeting, and under the boosts of D1-042. | If the comparison at the meeting is a function of the pile and the comparison at a distance is not, the convention is located in the pairing. |
| Consolidate the literature for D1-008 to D1-040 | Search decay laws of moving unstable states, Dirac automata, quantum clocks in motion and moment-problem bounds. | Thirty-three claims have no recorded search. |
| A limiting speed for all gaps (D1-047) | Limiting speeds of split-step walks and of a four-component walk. | Whether D1-042 can hold for all excitations of one walk. |
