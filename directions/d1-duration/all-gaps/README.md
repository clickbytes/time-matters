# Is there a walk in which all rest phases share one time?

**D1-074 to D1-077, answering D1-047.** The common-time study showed that
carriers of different gaps of the D1-007 walk are slowed differently at the
same speed. This study asks whether another walk avoids that. It finds a
criterion, a walk with one limiting speed for all rest phases, and a proof
that no walk of the two-band form has a common time.
[Proofs: D1-074](../../../proofs/D1-074.md), [D1-075](../../../proofs/D1-075.md).

## Question and decision

Is there a unitary walk with a finite direction register in which
excitations of different rest phases share one limiting speed (D1-047),
and are they then slowed alike?

**Decision.** They can share one limiting speed: the split-step walk with
one fixed coin has it for every rest phase up to twice the angle of that
coin (D1-075). They are still not slowed alike. A common time for all rest
phases is a condition on the whole dispersion, that its graph over
momentum and rest phase is a developable surface (D1-074), and no family
of the form $\cos\omega=A(m)\cos k-B(m)$ meets it (D1-076). Steps that are
not strictly local can meet it over a window of rest phases. Whether a
strictly local walk can is open (D1-077).

## Entities

| Entity | Definition |
|---|---|
| Family of steps | Steps with an eigenphase $\omega(k,m)$ and the rest phase $m=\omega(0,m)$. |
| Rate and speed | $R=\partial\omega/\partial m$ and $v=\partial\omega/\partial k$. The rate is that of a process whose energy shifts the rest phase (D1-059). |
| Common time for all rest phases | $R=F(v)$ with one function $F$: carriers of every rest phase are slowed alike at equal speed. |
| Developable dispersion | $H=\omega_{kk}\omega_{mm}-\omega_{km}^2=0$. |
| Split-step walk | $W=T_\downarrow C(\theta_2)T_\uparrow C(\theta_1)$: two coins, each followed by a shift of one component. |
| Inertial mass at rest | $1/\omega_{kk}(0,m)$. |

## Proved

**The criterion (D1-074).** $R=F(v)$ holds exactly when $H=0$. Then the
speed and the rate are constant along straight lines in the plane of
momentum and rest phase, the limiting speed is the same for every rest
phase, and the inertial mass at rest is an affine function of the rest
phase with slope $-F''(0)$, which is $1/c^2$ for Lorentz's law. A band
that is smooth and even on a lattice can keep the law only on a window of
rest phases, of width at most $\pi/|F'(w)|$ for every speed $w$ it reaches.

**The split-step walk (D1-075).**
$\cos\omega=\cos k\cos\theta_1\cos\theta_2-\sin\theta_1\sin\theta_2$, with
the largest speed $\min(|\cos\theta_1|,|\cos\theta_2|)$. Fix one coin at
$\varphi$ and put the rest phase into the other, $m=\theta_1+\varphi$. Then
all rest phases in $(0,2\varphi)$ have the limiting speed $\cos\varphi$,
and

$$R^2=1-\frac{v^2}{\cos^2(m-\varphi)} .$$

The rate law follows the coin that carries the energy and not the speed
limit.

## Checked (D1-076)

For $\cos\omega=A(m)\cos k-B(m)$ the condition $H=0$ reduces to a cubic in
$c=\cos k$ whose four coefficients must vanish:

| Power | Coefficient |
|---|---|
| $c^3$ | $AB(AA''-A'^2)$ |
| $c^2$ | $(A^2+B^2-1)(A'^2-AA'')+A^2(B'^2-BB'')$ |
| $c^1$ | $A\,(A^2B''-2AA'B'+AA''B+B^2B''-BB'^2-B'')$ |
| $c^0$ | $(1-B^2)A'^2+2AA'BB'-A^2BB''$ |

The first gives $B=0$ or $A=\alpha e^{\beta m}$. If $B=0$ the last is
$A'^2$, so $A$ is constant. If $A$ is an exponential, the second reduces
to $A^2(B'^2-BB'')$, so $B=\gamma e^{\delta m}$; the last becomes
$A^2(\beta^2-B^2(\beta-\delta)^2)$, which forces $\delta=0$, and the third
becomes $A^3\beta^2\gamma$. With $\delta=0$ the two leave $\beta=0$. Only
constant $A$ and $B$ remain: a dispersion that does not depend on the rest
phase.

## Computed

`reproduce.py` tabulates the split-step walk with $\varphi=0.6$.
[split_step.csv](split_step.csv), [results.json](results.json).

| Rest phase | Limiting speed | Rate at 0.2 | at 0.4 | at 0.6 | at 0.8 | Rate at the limiting speed |
|---:|---:|---:|---:|---:|---:|---:|
| 0.001 | 0.8253 | 0.9702 | 0.8749 | 0.6872 | 0.2485 | 0.037 |
| 0.2 | 0.8253 | 0.9761 | 0.9008 | 0.7587 | 0.4956 | 0.444 |
| 0.5 | 0.8253 | 0.9796 | 0.9156 | 0.7977 | 0.5946 | 0.559 |
| 0.6 | 0.8253 | 0.9798 | 0.9165 | 0.8000 | 0.6000 | 0.565 |
| 0.9 | 0.8253 | 0.9778 | 0.9081 | 0.7782 | 0.5466 | 0.504 |
| 1.1 | 0.8253 | 0.9737 | 0.8901 | 0.7298 | 0.4111 | 0.340 |

Lorentz's law with the common speed 0.8253 gives 0.9702, 0.8747, 0.6867
and 0.2459, which the lightest carrier follows. The squared rates have the
relative singular values 1, 0.0764 and below $10^{-10}$. At $k=0.45$ and
$m=0.5$ the determinant $H$ is 0 for the Dirac cone, $-0.308$ for the
D1-007 walk and $0.033$ for the split-step walk.

## What this does not establish

- **No model with a common time.** The study removes one defect of the
  walk, the limiting speed that depends on the rest phase, and shows that
  the defect that matters stays.
- **No impossibility for local walks.** D1-076 covers two bands with a
  fixed momentum of rest. Larger registers, longer range and a momentum of
  rest that moves with the rest phase are open (D1-077).
- **Quasi-local existence is a remark.** That steps with decaying hopping
  can satisfy the criterion follows from a classical existence theorem and
  was not computed.
- **Gap coupling is assumed.** The rate is defined by letting an internal
  energy shift the rest phase. In the split-step walk the energy could
  enter both coins; D1-076 covers every such choice.
- **No prediction.** Each walk here is an assumed model.

## Literature and novelty

The criterion is the homogeneous Monge–Ampère equation, whose solutions
are developable surfaces; the facts used are classical. The split-step
walk is known (Kitagawa and others, Phys. Rev. A 82, 033429, 2010), and
so is its Dirac limit with a tunable speed (Mallick and Chandrashekar,
2016; recalled, not checked in this iteration). D1-074 and D1-075 are
marked `reformulation`. No search was made for the criterion or for
D1-076 in the literature on quantum walks, and D1-076 is marked `unknown`.
The paper of Apadula, Bisio, D'Ariano and Perinotti (J. Math. Phys. 61,
082202, 2020), which treats the mass of a Dirac walk as a degree of
freedom, bears directly on D1-077 and has not been read. The literature
search for D1-008 to D1-040 is still owed.

## Reproduce

```
uv run --locked python directions/d1-duration/all-gaps/reproduce.py
uv run --locked pytest tests/test_dispersion.py
```

## Decision and next branches

The two-band trace family tested here does not give a common time; this does
not exclude arbitrary finite-range two-band walks (D1-077). A common limiting
speed is not the obstacle. The deviation from Lorentz's law is of second order in
the rest phase for the single-step walk and of first order for the
split-step walk, so its size is not a property of the class.

| Question | First calculation | What would decide it |
|---|---|---|
| Can a strictly local walk have a developable dispersion? (D1-077) | Read Apadula and others. Extend D1-076 to a momentum of rest that moves with the rest phase. Test the condition on the characteristic polynomial of a four-component walk. | An example is the model to move to. A proof of impossibility makes a deviation from a common time a property of every strictly local model. |
| Which D1 results are known? | The literature search for D1-008 to D1-040, starting from the bibliography of archive 0.36–0.40 and from the papers named above. | Every novelty field of D1 is set. |
| What is the gap of a composite? (D1-073) | A bound pair of two excitations and its limiting speed. | Which masses enter D1-072. |
| How well do counts establish equal shares? (D1-063) | Members of the line $a+b=1$ through the rule of D1-039. | An interval for the share from data. |

**Recommendation.** Do the literature search next, as a consolidating
iteration, with D1-077 as its first topic. Three iterations in a row have
ended in statements that are probably known, the search has been deferred
since 0.10.18, and the one paper that may answer D1-077 has not been read.
