# Independent symbolic checks for the two split-step product (#16)

This report follows the [frozen protocol](protocol.md) for [issue #16](https://github.com/clickbytes/time-matters/issues/16), without using either new analytic proof.

## Exact operator and half trace

Let `z=exp(i k)` and abbreviate `c_x=cos(x m)`, `s_x=sin(x m)`. In one split step the first row is

~~~text
(c_b c_a z^(-1) - s_b s_a,  -i (c_b s_a z^(-1) + s_b c_a)).
~~~

For real k and m the lower row has the form `(-conj(q),conj(p))` if the upper row is `(p,q)`. Multiplying the two steps gives the half trace as the real part of `p_cd p_ab - q_cd conj(q_ab)`. For the symbolic check, form the product directly as a Laurent matrix in z, rather than taking a complex conjugate at complex k.

The coefficient of `cos(2k)` is `A=cos(am)cos(bm)cos(cm)cos(dm)`. Collecting the `cos(k)` terms gives `-B` with `B=sin((a+c)m)sin((b+d)m)`. At k=0 the adjacent rotations about X commute and add. Thus, for `s=a+b+c+d`,

~~~text
u(k,m) = cos(s m) + A [cos(2k)-1] - B [cos(k)-1].
~~~

For real k every factor is unitary. Each coin has determinant one, and the two shifts have determinants z and `z^(-1)`, so each split step and their product have determinant one. At k=0 the shifts are identity, and the product is the coin of total angle `s m`. With s=1, on the X=+1 eigenstate the eigenvalue at rest is `exp(-i m)), giving the regular positive rest phase for `0<m<pi`. These identities do not divide by a coin coefficient, so they also hold on faces and vertices.

## Taylor premises

Expand the trace rather than the positive eigenphase at the collision `k=m=0`. Define `L=a²+b²+c²+d²+(a+c)(b+d)/2`. The joint Taylor polynomial through total degree four is

~~~text
u = 1 - 2 k² - s² m²/2 + (2/3) k⁴ + L k² m² + s⁴ m⁴/24
    + terms of total degree at least six.
~~~

The absence of odd powers and the Taylor remainder follow from analyticity and evenness of the trace in each variable. With s=1, along the formal line `k=i m/2` the quadratic term cancels, and the quartic coefficient is `1/12-L/4`. Its computation does not, by itself, establish that any simple branch lies on an affine line, or prove a family exclusion. In particular the regular positive branch is defined away from the rest collision; analytic continuation needed in the obstruction is an argument about the trace and the numerator, not a claim that `omega` is analytic at the origin.

The symbolic tests compare Laurent coefficients to the matrix product and differentiate a common scaling of k and m to check all Taylor orders through four. They also check the formal line on a boundary face and at a vertex. The symbolic formula is universal over the simplex, and these specializations are controls, not the coverage proof.

**Sealed check result:** all three focused symbolic tests passed in 2.1 s. The coordinator ran `uv run --locked pytest -q tests/test_local_product.py` with `OPENBLAS_NUM_THREADS=1`. No new analytic proof was read before sealing this report.
