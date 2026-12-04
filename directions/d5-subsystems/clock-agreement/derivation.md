# Analytic checks for bounded agreement and common factors (#17)

Independent derivation from the [frozen protocol](protocol.md) for [issue #17](https://github.com/clickbytes/time-matters/issues/17). No study code or output was used.

## Rotor readings and error bounds

For unit inertia, the kinetic energy is `qdot²/2`. Free motion in the specified direction has constant speed `sqrt(2 T_i)`. The unwrapped path has length `sqrt(2 T_i) t`; division by the nominal speed gives `tau_i=t sqrt(1+s_i epsilon)`. Since `1+s_i epsilon ≥ 1-epsilon > 0` and `DeltaE/T_i ≤ epsilon/(1-epsilon) ≤ 1/3` on the frozen grid, every rotor satisfies the strictly positive kinetic-energy and small-mismatch hypotheses of [D1-004](../../../proofs/D1-004.md). This gives `abs(tau_i-t)≤b_i`; the triangle inequality gives `abs(tau_i-tau_j)≤b_i+b_j`. These inequalities do not require equal rates. The oscillator control has `T=0` at the starting endpoint of every interval and is ineligible.

In the rate matrix (rows epsilon, columns clocks), the common perturbation has three identical columns and exact rank one. The mixed perturbation has baseline row `(1,1,1)` and, for positive epsilon, rows `(sqrt(1-epsilon),1,sqrt(1+epsilon))`, which are not proportional to the baseline. In fact it has exact rank three. Subtract the baseline from each nonzero row and use the ratio of the two nonzero components, `-(sqrt(1+epsilon)+1)/(sqrt(1-epsilon)+1)`. The ratio is strictly decreasing for positive epsilon, so any two distinct positive rows have linearly independent differences. This creates a controlled distinction between bounded agreement and exact common-factor agreement. Repeating times does not add conditions, since each calibrated rate is constant in time.

## Physical transition and covariance

In each probe experiment let `z0` have the prescribed source bit `s` and all probe bits zero. Let `z1=z0 XOR e_i`. The two levels differ only by occupation of probe `i`. For Hamiltonian scale `g` (one or two), the frequency is

~~~text
omega_i = g (a_i - J_iS s).
~~~

The probe–probe terms vanish at both endpoints. On the equal superposition, the off-diagonal matrix element `<z1|rho(t)|z0>` is `exp(-i omega_i t)/2`; its signed frequency is minus the slope of its unwrapped phase. The endpoint populations are each one half and all other populations are zero. Evolution preserves norm. These checks are independent of whether the calibrated rate matrix has rank one.

For a canonical map `P`, the transported endpoints are `P z0,P z1` and the transformed evolution is `exp(-i H' t)=P exp(-i H t) P†`. Thus the full complex coherences and each corresponding physical population agree exactly by conjugation; transported covariance is not just agreement of slopes. The XOR map is invertible and self-inverse. The physical difference `e_i` maps to `e_i` for `i≠k`, and to the all-ones vector for `i=k`. The identity and four reference maps are available as chosen representatives even at exceptional couplings. Neither their use nor the result rests on a generic exhaustive count at those points. [D5-001](../../../proofs/D5-001.md), [D5-004](../../../proofs/D5-004.md).

## Signed coordinate control

The coordinate control starts at `u=P z0` and ends at `v=u XOR e_i`, whether the mapped probe coordinate starts at 0 or at 1. Its separately prepared coherence uses that order, so its slope reports `E'(v)-E'(u)`, not the frequency magnitude or the reversed ordering. For identity or `k≠i` this is the same local physical transition. For `k=i` the inverse map takes `v` to the complement of `z0`, namely all probes excited and source bit `1-s`. With `A=sum_probe a_i`, `J_pp=sum_{i<j, probes} J_ij`, and `J_pS=sum_probe J_iS`, its signed frequency is

~~~text
omega_collective = g [A - J_pp + (1-2 s) a_S - (1-s) J_pS].
~~~

This includes all pair couplings present at the complemented endpoint. In particular with the source excited initially, the final source is off and the signed collective frequency has no dependence on the source couplings, even with the defect. With source initially off, the complemented endpoint has all source couplings active. With the frozen gaps, the collective frequency exceeds each corresponding physical probe frequency in the whole grid: before the factor `g`, a lower bound for the source-on collective is `A-J_pp-a_S>max_i a_i`; for source-ground, `J_pS≤A a_S/16` gives `A-J_pp+a_S-J_pS>max_i a_i`. These strict separations exceed the frozen frequency-difference tolerance. A changed coordinate transition does not violate covariance of the transported local probe.

## Exact rank predictions

The columns remain divided by the original `a_i`, including for the uniform-scale control. The physical standard rows are `(1-lambda*a_S)(1,1,1)`, ground-source rows are `(1,1,1)`, and uniform-scale rows are twice standard, so each has exact rank one in every description. In the defect case `(1,1,1)-lambda*a_S*(2,1,1)` has exact rank two, including its baseline. The shift-only matrix, proportional to `lambda*(2,1,1)`, would miss this failure. This is the single-source specialization of [D5-012](../../../proofs/D5-012.md), not a mechanism deriving the energy coupling.

The coordinate matrices in the identity and source-reference descriptions equal the physical matrices since neither substitutes a reference-bit flip for a measured probe. In a probe-reference description one column is replaced by the collective frequency divided by that probe's original gap. In the three source-on preparations the replaced column is constant and nonzero while the other two vary with lambda. In the source-ground preparation it is the replaced column that varies, while the other two are constant and nonzero. The baseline and the slope vector are therefore independent in each probe-reference description, and all such coordinate matrices have exact rank two. Every statement about exact rank is an analytic benchmark. The frozen SVD thresholds and labelled failure rules still apply to the independently computed numerical verdicts.
