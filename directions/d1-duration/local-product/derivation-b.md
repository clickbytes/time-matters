# Independent proof B of the two-split-step exclusion (#16)

**Exact exclusion of the frozen simplex family.** This proof uses momentum
harmonic growth, not a sampled coefficient search. It was prepared from
the [frozen protocol](protocol.md) and prior claims D1-074 and D1-082,
without reading the other new derivations or implementations.

## Half trace from the closed two-state paths

Put `c_x=cos(xm)` and `s_x=sin(xm)` for `x∈{a,b,c,d}`. Traverse the
product from right to left so that the coins occur in order `a,b,c,d`,
with one diagonal shift after each coin. For the trace the spin must
return to its initial value. A coin contributes `c_x` if it preserves
spin and `−i s_x` if it flips it. Every even flip pattern has two
complementary spin paths.

Let `n_−` count minus spins among the four positions immediately after
the coins. The exponent in the product of the four diagonal shifts is
`i k (n_−−2)`: the two negative shifts contribute `−i k` on plus spins,
and the two positive shifts contribute `i k` on minus spins. Thus:

| Flipped coins | Minus count of the complementary paths | Momentum factor in the half trace |
|---|---|---|
| None | 0 and 4 | `cos(2k)` |
| Two, adjacent on the cycle `a,b,c,d` | 1 and 3 | `cos k` |
| Two, opposite on the cycle | 2 and 2 | 1 |
| All four | 2 and 2 | 1 |

It follows exactly that

```text
u(k,m) = L(m) cos(2k) - M(m) cos(k) + T(m)
L = c_a c_b c_c c_d
M = s_a s_b c_c c_d + c_a s_b s_c c_d
  + c_a c_b s_c s_d + s_a c_b c_c s_d
T = s_a s_b s_c s_d - s_a c_b s_c c_d - c_a s_b c_c s_d.
```

In the trace formula a zero coin coefficient simply kills terms containing
its sine and replaces its cosine by one. No division by a coin coefficient
is used. The clocks and shifts are unitary for real parameters, and the
shift determinants cancel in each split step. Thus the product has
determinant one and eigenphase trace relation `cos ω=u`. At rest the
coins commute, so their angles sum to `m` and `u(0,m)=cos m`. At zero
mass all coins are identities and `u(k,0)=cos(2k)`.

## One simple complex branch point suffices

Assume the rate law `ω_m=F(ω_k)` on a nonempty regular real open patch.
By D1-074 and the chain rule for `cos ω=u`, the numerator

```text
N=(1−u²)(u_kk u_mm−u_km²)
  +u (u_kk u_m²−2u_km u_k u_m+u_mm u_k²)
```

vanishes there. The exact trace makes `N` real analytic on the entire
connected real `(k,m)` plane, even across points where the phase branch
is not regular. It follows that `N=0` on the plane. For each fixed real
`m`, `N` is entire in complex `k` and vanishes on the real axis, so it
vanishes for every complex `k` by the holomorphic identity theorem.
Neither identity step asserts a continuation of a real eigenphase
through a collision.

Evenness in `k` and the two exact axis values give the quadratic part
`u(k,m)-1=−2 k²−m²/2+O((|k|+|m|)^3)`. The function
`G(m,y)=(u(i m y,m)−1)/m²` extends holomorphically to a neighbourhood
of `(0,1/2)`: substituting `k=i m y` into the convergent Taylor series
leaves no term of order zero or one in `m`. Its restriction at zero is
`G(0,y)=2y²−1/2`. The zero at `y=1/2` has `G_y=2`, so the holomorphic
implicit function theorem gives a branch `y(m)` with `y(0)=1/2`.
Then `k_*(m)=i m y(m)` solves `u=1`. Its momentum derivative is
`u_k=(m/i)G_y` there and is nonzero for sufficiently small nonzero
`m`. Thus this is a locally simple `u=+1` root for every frozen
coefficient tuple, including vertices. There is no need to classify the
other roots or pass through a multiple root at nonzero `m`.

By D1-082, or by differentiating `u(k_*(m),m)=1` twice, the continued
identity implies `u_k³ k_*''=0` on the small positive real mass
interval. Hence `k_*` is affine there. Its analytic extension to
`m=0`, with `k_*(0)=0` and `k_*'(0)=i/2`, forces
`k_*(m)=i m/2` on that interval. Consequently the entire function
`m↦u(i m/2,m)-1` would vanish identically.

## The second momentum harmonic cannot cancel

For real `m`, the trace on this forced affine line is

```text
u(i m/2,m) = L(m) cosh(m) - M(m) cosh(m/2) + T(m).
```

The coefficients satisfy `|M|≤4` and `|T|≤3`. There is an unbounded
positive sequence of real masses `m_j` along which `L(m_j)→1`.
For completeness, write `x=(a,b,c,d)`. For each integer `n≥2`,
partition the four-dimensional unit cube into `n⁴` cubes of side
`1/n` and distribute the `n⁴+1` fractional-part vectors
`{q x}`, `q=0,…,n⁴`. A pair in the same cube supplies a positive
integer `q_n≤n⁴` for which each component of `q_n x` lies within
`1/n` of an integer. If the `q_n` are unbounded, take an unbounded
subsequence and put `m_j=2π q_{n_j}`. If they remain bounded, one
positive value occurs infinitely often and is an exact simultaneous
period, so use its positive integer multiples. Either way, all four
cosines tend to one along the resulting mass sequence. This reasoning
includes zero and rational coefficients without exceptions.

Dividing the trace by `cosh(m_j)` gives a limit of 1 on this sequence:
the lower harmonic and constant term vanish under that division. The
identically-one trace required by the affine branch would instead give
a limit of zero. This uses large real masses only to disprove an
analytic identity; it makes no claim that the physical rest branch
extends to those masses.

There is a shorter corroboration after deriving the same entire
identity. At `m=4πi`, the affine momentum is `−2π`, so periodicity
would yield `1=u(−2π,4πi)=u(0,4πi)=cosh(4π)`, impossible. Neither
argument requires a numerical quartic obstruction or a generic nonzero
parameter choice.

The rate law therefore fails on any regular open patch of the frozen
two-band family. This includes every nonnegative simplex boundary but
does not exclude arbitrary higher-range products, general finite-range
walks, other parameter dependences, or a spatially varying realization
of `U^b`.
