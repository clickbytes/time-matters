# A contact-bound pair as a clock carrier

**D1-090 answers D1-073 for the selected bands of this model.** Two
distinguishable walkers have rest phases $(0.2,0.2)$ or $(0.2,0.4)$.
In the even separation sector use $R=(x_1+x_2)/2$ and $r=(x_1-x_2)/2$.
One step applies both coins, shifts, then multiplies by
$e^{-i\varphi}$ if $r=0$. The phases are $0,\pm\pi/3,\pm\pi/2$.
The odd separation sector never meets and is not included.
The defect and relative-coordinate reduction are established methods.
We read Ahlbrecht et al., pp. 1–4 and Appendix A, for the construction
and isolation from the unperturbed spectrum. Their scalar contact
framework is prior work. Their explicit singlet illustration is not
the four-direction distinguishable example or the clock rate used
here. [Primary paper](https://arxiv.org/abs/1105.1051).

Diagonalize the relative rings of sizes 16, 32 and 64 at total
momenta $0,0.05,\ldots,0.60$. At rest start at the isolated
eigenphase with greatest probability of contact, then follow by
overlap. The control has no isolated band. The free continuum is
the union of the four sums of signed single-walk phases at
$(K+p)/2,(K-p)/2$. The free eigenvalues are 1-Lipschitz in $p$,
so subtract $\pi/4096$ from sampled distances. When the normalized
ring eigenvector is extended by zero at a cut opposite contact,
the infinite-unitary residual is bounded by twice the norm of the
two adjacent sites. A spectral point lies within this residual
of the computed eigenvalue; positive remaining margin implies a
discrete spectral point outside the free essential spectrum
(the contact factor is a finite-rank perturbation).
On a 0.005 momentum mesh subtract another $2|\Delta K|$ to extend
these pointwise isolation enclosures. This tests the existence of
isolated spectrum near the tracked state, not the uniqueness of
every eigenvalue in the gap.

Measure $v=\partial_K\omega$ and the derivative of $|\omega|$ when
each coin receives half a small total internal phase increment.
Unitary differentiation gives them directly from the eigenvector.
For a single carrier compare both $v(K)$ and the rate at the measured
$v$ using the summed rest phase or the measured pair rest phase.
Also compare the rate normalized by its own zero-speed response.

| Rest phases | Contact magnitude | Connected isolated interval within scan, $|K|$ | Pair rest phase magnitude | Pair rate at rest |
|:--|--:|--:|--:|--:|
| (0.2, 0.2) | $\pi/3$ | through 0.60 | 0.1691 | 0.3542 |
| (0.2, 0.2) | $\pi/2$ | through 0.60 | 0.2537 | 0.5835 |
| (0.2, 0.4) | $\pi/3$ | below 0.4822 | 0.2802 | 0.2101 |
| (0.2, 0.4) | $\pi/2$ | through 0.60 | 0.3947 | 0.5142 |

Outside the stated connected intervals the scan gives no claim of
absence of bound spectrum. In the unequal $\pi/3$ case the finite-ring
tracking near the continuum stops supporting a localized inference.
Changing the contact sign is equivalent to conjugation followed by a
diagonal (Z) on each coin to restore its sign, and relative reflection
with both directions reversed to restore the shift at fixed (K).
Thus phase and velocity change signs but these diagnostics agree. Ring 32 versus
64 shifts the equal-gap selected eigenphases by no more than
$1.7\,10^{-5}$ through $K=0.60$. For the unequal pair the 32-to-64
agreement is best well inside the isolated interval.

For example, at $(0.2,0.2)$, contact $+\pi/3$ and $K=0.4$, the
measured speed is about 0.883, while the two single-carrier curves
predict about 0.677 and 0.916. The normalized clock response is 0.151,
against about 0.28 and 0.44 for the two speed-matched single-carrier
predictions. At rest neither prescription recovers the raw response
of one per unit total phase increment. Rate normalization does not
rescue either prescription in the moving band.

~~~sh
uv run --locked python -m hrcm.contact_pair
uv run --locked pytest tests/test_contact_pair.py
~~~

[Rings, predictions and cut bounds](../../../output/contact-pair.json).
**Decision.** Neither rest-phase recipe reproduces the selected band
and its clock response. Do not use the single-excitation total mass
rule for ions as a deduction. First an effective isolated composite
band needs a calibrated internal perturbation and a tested dispersion
law. That condition carries into the measurement screen. The next
series calculation checks motion and phase in a spatial field.
