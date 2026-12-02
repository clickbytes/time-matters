# Is time strictly tied to matter?

**Follow-up D1-091.** D1-091 answers D1-067 for the stated scalar profile: the acceleration to logarithmic clock-gradient ratio has the finite-gap factor theta cot(theta). It does not derive gravity or light bending. [Study and reproduction](../../../directions/d1-duration/rate-and-inertia/field.md).

**D1-064 to D1-067.** On 2026-12-01 the author set aside the position that
time does not exist and asked for a proof that time is strictly tied to
matter (D1-064). The statement has several senses, and they have different
answers. For the rate of processes the tie is an identity: a process
carried by a moving body is slowed exactly as much as its energy changes
the motion of the body. For the order of events the tie fails, which D3
has shown. That no part of a process runs without inertia is an assumption,
measured three ways and not derived. [Proof: D1-065](../../../proofs/D1-065.md).

## Question and decision

Can it be proved that time is strictly tied to matter, and in which form?

**Decision.** The rate of time is tied to the inertia of matter by an
identity that needs neither relativity nor the reading of the coin as a
binding (D1-065). The strict form, that all internal energy has inertia and
no process runs on its own, is the assumption D1-059 or D1-042. Three kinds
of measurement agree with it. The position that time does not exist is set
aside by the author. The walk does not refute it (D1-054).

## Four senses of the statement

| Sense | Statement | Status |
|---|---|---|
| Rate | The rate of a carried process is fixed by the inertia of its internal energy. | Proved as an identity (D1-065). In a gravitational field the same tie is D3-002. |
| Existence | Without mass there is no rate: a moving carrier without a gap carries no process. | Proved in the walk, to first order (D1-060). |
| Strictness | No part of a process runs without inertia: the share $b$ is zero. | Assumed (D1-059, D1-042). Measured to $3.7\times10^{-8}$, $4.4\times10^{-7}$ and $7.1\times10^{-5}$. |
| Order | The causal order of events is carried by matter. | Refuted (D3-003, D3-005). |

## Entities

| Entity | Definition |
|---|---|
| Fibre energy | The eigenphase $\epsilon(k,x)$ per step of a carrier with quasi-momentum $k$ in the internal state of eigenvalue $x$. |
| Group velocity in an internal state | $v=\partial\epsilon/\partial k$: the speed of the centroid of a packet on one branch. |
| Rate of a carried process | $R=\partial\epsilon/\partial x$: the rate at which the relative phases of neighbouring internal levels advance. |
| Kinetic part | $T=\epsilon(k,x)-\epsilon(0,x)$, at fixed momentum. |
| Share without inertia | The number $b$ of D1-061. Of an internal energy $x$, the part $(1-b)x$ enters the gap and changes the motion; the part $bx$ does not. |
| Weighing and timing | Weighing reads $\partial v/\partial x$ from the positions of two packets. Timing reads $R$ from returns. |

## Proved (D1-065)

| Statement | Item |
|---|---|
| $\partial R/\partial k=\partial v/\partial x$. | 1 |
| $R(k)=R(0)+\partial T/\partial x$: the rate in motion is the rest rate plus the response of the kinetic energy to the internal energy. | 2 |
| The rate does not depend on the momentum exactly when the velocity does not depend on the internal energy. | 3 |
| On the line $a+b=1$ every member has the rest energy $\theta+x$ and moves as a free carrier with the gap $\theta+(1-b)x$. The rate is $b+(1-b)D$. | 4 |
| For the Dirac control the rest energy exceeds the mass by $bx$, and $v^2+(m/E)^2=1$ for every gap. | 4 |
| The return of a positive-branch preparation stays within the bound of D1-010, taken with $(1-b)x$, of $P_0(nR)$. | 5 |
| For any coupling operator, $\partial_k\langle b+a\cdot\sigma\rangle=\partial_x\langle Z\rangle$. | 6 |

The identity holds for any conserved internal generator and any smooth
dispersion. Galilean mechanics is the case without inertia of internal
energy and with absolute time. Relativistic mechanics is the case in which
all internal energy has inertia.

## Computed (D1-066)

The gap is 0.3. [Responses](response.csv) · [Summary](results.json).

| $k$ | Walk: $\partial R/\partial k=\partial v/\partial x$ | Dirac control |
|---:|---:|---:|
| 0.12 | −1.1119 | −1.0672 |
| 0.28 | −1.3124 | −1.2155 |
| 0.45 | −0.9696 | −0.8534 |
| 0.80 | −0.5100 | −0.3848 |
| 1.20 | −0.3336 | −0.1902 |

Both derivatives are taken by finite differences and agree with each other
and with the closed form within $10^{-8}$.

**Weighing against timing.** At momentum 0.45, two packets on one branch
whose internal energies differ by 0.04 are advanced for 800 steps by the
local rule, and their centroids give $\partial v/\partial x$. Separately, a
narrow three-level parent is timed by its half-return step at the momenta
0.40, 0.45 and 0.50, which gives $R$ and its slope.

| Share without inertia | Speeds of the two packets | Weighed $\partial v/\partial x$ | Closed form | Timed $R$ | Timed slope of $R$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.8329, 0.7941 | −0.9703 | −0.9696 | 0.5216 | −0.9709 |
| 0.3 | 0.8272, 0.8000 | −0.6796 | −0.6787 | 0.6652 | −0.6797 |
| 1 | 0.8136, 0.8136 | 0 | 0 | 1 | 0 |

Positions alone and returns alone give one number, within the accuracy of
the finite differences. With the share one the internal energy leaves the
motion unchanged and the process runs at the rest rate.

**Three measurements of the share.** In the Dirac control the share is one
minus the ratio of the change of inertial mass to the change of rest
energy. A direct comparison of mass differences with the energy released,
for isotopes of silicon and sulphur, gives
$(-1.4\pm4.4)\times10^{-7}$. The rate of an optical transition of moving
lithium ions gives $|b|\le3.7\times10^{-8}$ and the lifetime of stored
muons $|b|\le7.1\times10^{-5}$ (D1-062). The first weighs the energy and the
other two time a process, and they agree, as item 1 requires. All three are
quoted from the abstracts and not recomputed.
[Rainville et al.](https://doi.org/10.1038/4381096a) ·
[Botermann et al.](https://arxiv.org/abs/1409.7951) ·
[Bailey et al.](https://doi.org/10.1038/268301a0).

## What this does not establish

1. **Not the strict form.** The identity ties the rate to the inertia. It
   does not say that all internal energy has inertia. That is assumed
   (D1-059, D1-042) and measured.
2. **No derivation from the principles.** Nothing in the hypothesis implies
   D1-059 or D1-042.
3. **The order of events.** The causal structure is not carried by matter
   (D3-003). The statement concerns rates.
4. **The walk and $E=mc^2$.** On the walk the inertia $\tan u$ is not
   proportional to the rest phase $u$. At gap 0.3 it responds 1.096 times as
   strongly as the rest energy. The two agree to second order in the gap,
   and the limiting speed still depends on the gap (D1-047).
5. **Conditional comparisons.** A walk on a line is not a model of a
   nucleus, an ion or a muon.
6. **First order, conserved generator.** The rate is of first order in the
   spread of the internal spectrum, and the internal generator commutes
   with the step.
7. **Known physics.** That time dilation of internal dynamics follows from
   the contribution of internal energy to the mass is known.

## Literature and novelty

The search of 2026-12-01 covered the quantum formulation of the
equivalence principle and direct tests of the equivalence of mass and
energy. There the equality of the rest and the inertial internal energy is
local Lorentz invariance, tested by time dilation, and the equality of the
rest and the gravitational internal energy is local position invariance.
The share without inertia is the first of these, written for the walk. The
reciprocity is the equality of two mixed derivatives and is recorded as a
reformulation.
[Zych and Brukner](https://arxiv.org/abs/1502.00971) ·
[Rainville et al.](https://doi.org/10.1038/4381096a).

## Reproduce

~~~sh
uv run --locked python directions/d1-duration/rate-and-inertia/reproduce.py
uv run --locked pytest tests/test_inertia.py
~~~

## Decision and next branches

Record the tie between the rate of time and the inertia of matter as proved
in the form of D1-065, and the strict form as assumed and measured. Close
D1-048 as answered for the walk. The position that time does not exist is
set aside by the author's decision and not by a refutation.

| Direction | First test | Decision criterion |
|---|---|---|
| **Prioritise the tie in a field (D1-067).** | A walk whose gap rises slowly along the line. Release packets of two internal energies from rest, time a carried process at two places, and send a packet without a gap. | If the change of the rate with position equals the weight per unit of rest energy, and the packet without a gap is unaffected, the walk reproduces D3-002 and the limit D3-003 for one excitation: matter carries the rate and not the light cones. This completes the statement the author asked for, and it has priority over the items below for that reason. |
| The literature for D1-008 to D1-040 | Search decay laws of moving unstable states, Dirac automata, quantum clocks in motion and moment-problem bounds. Set every novelty field. | Thirty-three claims have no recorded search, and five iterations in a row found their result to be known physics restated. This has been deferred three times and should follow next. |
| Bound the share with the calibrated records (D1-063) | Carry members of the line through the delay-weighted rule of D1-039. | Whether the comparison of two couplings becomes an estimate of one number. |
| A limiting speed for all gaps (D1-047) | Look for a walk whose direction vector has no second component. | Whether the inertia of a walk can be proportional to its rest energy. |
