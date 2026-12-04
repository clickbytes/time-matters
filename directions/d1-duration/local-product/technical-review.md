# Technical review of sealed #16 proofs

**Disposition: PASS.** Both derivations establish exact exclusion of the frozen simplex family on any nonempty regular two-dimensional open patch. This post-seal audit found no mathematical blocker. It does not extend the exclusion beyond the tested product.

## Shared steps

- Both half traces match the independent Laurent-matrix computation. Their coefficient of the second momentum harmonic is `A=cos(am)cos(bm)cos(cm)cos(dm)`. Their first harmonic is `-B` with `B=sin((a+c)m)sin((b+d)m)`: expanding B gives the four adjacent-flip terms in B and the four contributions in A. The constant follows from the separately checked rest value `u(0,m)=cos(m)`. The axis `u(k,0)=cos(2k)` is also correct.
- D1-074 requires only the necessary Hessian identity here. The determinant is unchanged if the local regular eigenphase convention differs by sign or an additive constant. The numerator N is real analytic on the full connected real plane, even though the chosen eigenphase is not. Vanishing on a real open patch gives an identity on that plane, then the one-variable identity theorem extends it to all complex k for each real m. Neither argument transports a regular phase branch through a collision.
- Rescaling the root equation by `k=m y` (or `k=i m y`) and dividing by `m²` gives a holomorphic extension across m=0. The simple root of the rescaled equation has tangent `k_*'(0)=i/2`. For sufficiently small nonzero m, the original equation has `u_k≠0`, since its derivative is proportional to m times the nonzero rescaled derivative. There is no claim of simplicity of the original equation at the collision.
- For real positive sufficiently small m, N=0 implies Q=0 at this `u=1` root. Twice differentiating the implicit equation gives `Q+u_k³ k_*''=0`. Thus the root is affine, with zero intercept and the stated tangent. The function `u(i m/2,m)-1` is entire in m and vanishes on an interval, so it would be identically zero. The implicit root itself need not extend globally.

## Independent contradictions

In A, expanding each trigonometric coefficient as a finite exponential sum is valid for real frozen coefficients. Grouping coincident frequencies does not erase the whole real-part-one group `exp(m) A(m)/2`, since `A(0)=1`. No smaller harmonic has that real part. Distinct complex exponents are linearly independent by the Vandermonde derivative argument, so the positive growth group cannot cancel.

In B, the fractional-part pigeonhole argument correctly gives unbounded positive masses at which all four cosines tend to one. If the approximating integers are bounded, a fixed repeating integer gives an exact simultaneous period, whose multiples suffice. Along that sequence the normalized second harmonic tends to one while the bounded lower harmonics divided by `cosh(m)` vanish. An identically-one trace instead gives zero on the same normalization, a contradiction.

The shorter secondary check in B is independently valid. At complex mass `m=4π i`, the forced affine momentum is `k=-2π`. The Laurent trace is `2π` periodic in k at this mass, and the rest identity holds for complex m, so the forced value one would equal `cosh(4π)>1`. It is only an evaluation of the entire trace identity, not an assertion about an allowable physical parameter or a regular real branch there.

Neither proof divides by a coin coefficient, assumes incommensurate angles, or assumes that other roots are simple. The leading axis terms and `A(0)=1` apply on every face and vertex. The arguments therefore include all boundary tuples, and no numerical observations or finite Taylor obstruction alone are used for exclusion. The three dedicated symbolic tests passed before this audit, verifying the exact operator premises, not substituting for these analytic arguments.

## Consolidated proof and study note: PASS

The [final proof](../../../proofs/D1-127.md) preserves the frozen family, regular-patch hypothesis and all boundary cases. Its compact trace agrees with both sealed routes and the symbolic checks. It retains the full rescaled implicit-function and affine-motion argument before using the periodicity contradiction. It links and accurately distinguishes the two independent growth contradictions. Its [study note](README.md) correctly identifies the exact symbolic tests as premise checks and leaves D1-077 and locality of spatially varying `U^b` open. No proof, claim or code corrections are needed.
