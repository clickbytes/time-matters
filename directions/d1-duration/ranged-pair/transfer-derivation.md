# Independent discrete transfer match for #14

This derivation uses the [frozen protocol](protocol.md) only. It does not construct a finite-ring sparse eigensolver. The exterior boundary condition is exact decay for a homogeneous walk.

## Eliminate the stationary components

Use the source gauge `x_j=exp(i φ_j)ψ_j`. Then the outgoing components at site `j` equal `M_j x_j`, where `M_j=q_j diag(exp(-i K v)) C` and `q_j=exp(i(w-φ_j))`. The two stationary components of `x_j` are already outgoing components at their own site. Split the basis into stationary indices `a=(++,--)` and moving indices `b=(+-,-+)`. Their exact elimination and the two-channel scattering matrix are

```text
x_a = L x_b,  L = (I - M_aa)^(-1) M_ab
S = M_bb + M_ba L
(x_+ at j+1, x_- at j-1) = S_j (x_+ at j, x_- at j).
```

In the frozen grid, the norm of `M_aa` on the real axis is `cos(θ₂-θ₁)<1`. Its two unphased eigenvalues are `cos(θ₂−θ₁)` and `cos(θ₂+θ₁)`, and the diagonal phases multiply from the left. Thus the elimination has no real-axis poles. Unitarity of `M` gives unitarity of `S` because the unchanged stationary input/output norms cancel. Block determinant elimination gives `det S = det M · conj(det(I−M_aa))/det(I−M_aa)`. The determinant lift used in the code is `4(w−φ)−2 arg det(I−M_aa)`. Each factor `1−eigenvalue(M_aa)` has argument in `(−π/2,π/2)`, so the determinant's principal argument here is continuous.

Put `c_i=cos θ_i`, `a=c₁c₂`, and `D=det(I-M_aa)`. Expanding the stationary inverse in the `S_{++}` transmission gives

```text
S_{++} = q [a(1+q²)-q(c₁² exp(-iK)+c₂² exp(iK))]/D.
```

The bracket divided by `q` cannot vanish for nonzero `K` on this grid: the imaginary part is nonzero for unequal gaps and `sin K≠0`. At rest, `c₁²+c₂²>2c₁c₂` excludes zero. Thus both diagonal entries are nonzero and both off-diagonal entries have modulus below one on the real axis. This excludes real poles of the reflection maps below and excludes stationary or compactly supported eigenstates missed by the reduction.

## Exact moving free bands

The free signed eigenphases come from the two positive single-walk phases `ω_i`, with cosine `x_i=c_i cos((K±p)/2)`. Eliminating the signs gives `(cos w-x₁x₂)²=(1-x₁²)(1-x₂²)`, which is equivalent to membership in the union of all four signed bands on the Floquet circle. Expanding yields `A+B cos p+C sin p=0`, where

```text
A = 2 cos²(w)-2-2 c₁ c₂ cos(w) cos(K)+c₁²+c₂²
B = (c₁²+c₂²) cos(K)-2 c₁ c₂ cos(w)
C = (c₂²-c₁²) sin(K).
```

Real relative momentum exists exactly when `|A|≤hypot(B,C)`. The rest edges of interest are `|θ₂−θ₁|` and `θ₂+θ₁`. The band endpoints move by at most `|K|`, since the derivative of either signed sum with respect to `K` has modulus at most one. The code solves the moving equality near each edge, using this bound for initial brackets. An accurate floating root near each edge is still not an interval certificate.

## Locate the matching phase without sign scans

For `S=[[t,c],[b,u]]` and `d=det S=exp(iδ)`, a right load `r` with unit modulus is transformed across one site by

```text
r_in = b + u*r*t/(1-c*r) = d*r*conj(1-c*r)/(1-c*r).
```

Since `|c|<1`, the denominator is in the open right half-plane. Its continuous phase increment is therefore `δ−2 arg(1−c r)` and the recursion cannot hide a real pole. In the homogeneous exterior, solve the fixed-point equation `y²+(d−1)y−d|c|²=0`, where `y=c r`. The decaying root has `y=exp(iδ/2) z`, with

```text
z = -sgn(cos(δ/2)) sqrt(|c|²−sin²(δ/2)) - i sin(δ/2).
```

It is the one for which `|t/(1-y)|<1` in the open gap. The right and left exterior loads are respectively `y/c` and `y/b`; their product is `-z²/|c|²`. A fixed-half-plane argument lifts this starting product continuously throughout the open gap.

After composing all interaction sites, a bound root is exactly where the right load times the left exterior load is one. The lifted phase increases in the open gap. For a half-line with unit incident amplitude and reflected amplitude of modulus one, differentiate the local unitary equations with respect to `w`, contract with the outgoing vector, and sum over sites. Each site gives `||x_j||²` because `∂_w M_j=i M_j`. All internal-link terms cancel, including the stationary components. The contribution at infinity vanishes by exterior decay and the single uncancelled boundary term is the derivative of the reflected phase. The term is positive for nonzero input. Adding the two half-lines gives the derivative of the matching phase and enforces simple crossings. Thus exact one-sided phase lifts at the two free edges would give a complete count by counting multiples of `2π` in their strict interval. Adjacent crossing brackets and true edges could then bound the gap to the selected root.

## Scope of the implementation

The implementation evaluates the exact formulas in ordinary floating point, including a small inset from each numerical free edge. A tiny matching residual shows that a candidate approximately solves the four-component equations. It does not enclose the endpoint phase, exclude a crossing in the untested edge strip, establish a numerical lower gap, or propagate signed root error to the amplified curvature stencil. The module therefore reports the highest identified matching crossing only as an exploratory estimate and does not issue a scientific acceptance certificate. This distinction also applies if the two implementations happen to agree within the frozen tolerances.
