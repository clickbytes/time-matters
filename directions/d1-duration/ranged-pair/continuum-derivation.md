# Independent continuum matching derivation (#14)

This derives the continuum operator and matching equations from the [frozen discrete step](protocol.md). The continuum model below is an effective two-particle model with the prescribed instantaneous potential, not a relativistic bound-body dispersion.

## Exact ordering and formal limit

Let `S = diag(s)`, `D = diag(v)` and `C₀ = 0.2 X₁ + 0.4 X₂`. The output at relative coordinate `r` in component α takes its input from `r - 2 λ sα`. At fixed physical momentum `P`, the centre factor is `exp(-i λ P D)`. Thus on smooth functions sampled at the sites, the exact ordering is multiplication by `A = exp(-i λ V)`, then the shift and centre factor `B = exp[-i λ (P D - 2 i S ∂ᵣ)]`, then the coin `C = exp(-i λ C₀)`, written as the product `U = A B C` acting right to left. The generator read from `U = I - i λ H + O(λ²)` is

~~~text
H(P) = P D - 2 i S ∂ᵣ + C₀ + V(r) I.
~~~

The factor two follows from the spacing of the even relative sector. The relation between phase and energy is `w = λ E`, and `K = λ P` gives `λ w''(0) = E''(0)`.

The potential multiplier and coin commute. With `F = C A`, there are exact conjugacies `A⁻¹ U A = B F` and `F^(1/2) (B F) F^(-1/2) = F^(1/2) B F^(1/2)`, where the half-step is the exponential of half the original generator. Hence the symmetric product has a formal logarithmic generator `H + O(λ²)` on smooth functions at fixed physical scales. This is separate from spectral convergence. The shift generator is unbounded, the lattice has additional high-momentum structure, and a formal expansion does not show convergence of the isolated eigenbranch, its momentum derivatives, or gaps. In particular it does not prove a discretization order for `Q`.

## Algebraic channels and decaying exteriors

Set `e(r) = E - V(r)`. Write the four components as `(a,b,c,d)`. The first and fourth rows contain no derivatives and give

~~~text
a = (0.4 b + 0.2 c)/(e - P)
d = (0.2 b + 0.4 c)/(e + P).
~~~

The eliminated denominators do not vanish anywhere in the matching problem. In the gap `E > hypot(0.2,P) > |P|`, and `V ≤ 0` makes `e ≥ E`. This remains true at either gap endpoint. No solution is omitted by division there.

Define `u = (b+c)/√2` and `z = (b-c)/√2`. Substitution into the remaining equations gives

~~~text
2 u' = i (t u + f_minus z)
2 z' = i (f_plus u + t z)
f_plus  = e - 0.36 e/(e²-P²)
f_minus = e - 0.04 e/(e²-P²)
t       = -0.12 P/(e²-P²).
~~~

Set `u = exp(i g) x`, `z = i exp(i g) y`, `g' = t/2`. Then `x,y` can be real and obey `2 x' = -f_minus y`, `2 y' = f_plus x`. Outside the interaction `f_minus>0` and `f_plus<0` in the gap. The real system has eigenvalues `±κ` for `κ = sqrt(-f_plus f_minus)/2`; its right-decaying direction is `(cos β,sin β)` and its left-decaying direction is `(cos β,-sin β)`, with `β = atan2(sqrt(-f_plus),sqrt(f_minus))`. The exponential exteriors add no box boundary. The reconstructed four-channel solution has the scalar exterior phase gradient `t/2`. Norms, overlaps and the second moment include the exact exterior integrals.

For real relative wavenumber `k` the free eigenvalues are the four signed sums of `sqrt(0.2²+(P/2+k)²)` and `sqrt(0.4²+(P/2-k)²)`. The minimum of the positive sum occurs at equal velocities and is `hypot(0.6,P)`. For the positive difference (larger-mass energy minus smaller-mass energy) the stationary condition is equal and opposite velocities, giving its maximum `hypot(0.2,P)`; its two asymptotes are `±P`. The negated branches follow by sign reversal. Thus the relevant positive gap has precisely the moving thresholds used above, also obtained as the zeros of `f_minus` and `f_plus`; algebraic elimination introduces no pole between them. The fixed-`k=0` positive sum is not the moving upper threshold.

## Exhaustive phase equation and numerical limitation

Write `(x,y) = exp(ℓ)(cos θ,sin θ)`. The phase is unwrapped and obeys

~~~text
θ' = (f_plus cos² θ + f_minus sin² θ)/2
ℓ' = (f_plus - f_minus) sin θ cos θ/2.
~~~

Shoot from `θ(-R) = -β` to `R` and set `L(E) = θ(R) - β`. The exact root condition is `L(E)=nπ` for an integer `n`. Every square-integrable gap eigenfunction has the unique left exterior direction and must match the unique right exterior direction. Conversely a phase match has both decaying tails and yields an eigenfunction by algebraic reconstruction. No linear-slope pole or sign scan is involved.

Both `f_plus` and `f_minus` increase strictly with `E`, since the derivative of `e - M² e/(e²-P²)` is `1 + M²(e²+P²)/(e²-P²)²`. In the gap `β` decreases since `-f_plus` decreases and `f_minus` increases. The variational equation for `∂θ/∂E` has positive forcing and nonnegative initial value, so `L'(E)>0`. Therefore the exact count is the number of integer multiples strictly between the limiting edge phases. Roots in the open gap are simple, including those a signed determinant scan could miss. Threshold matches, if present, are not decaying gap eigenstates. The endpoint formulas for `β` are continuous.

This proves completeness of the phase condition, but counting numerical roots with certified endpoints requires bounds on the integrated phases. The implementation uses two adaptive tolerances and numerical bisection. The bisection brackets enclose zeros bracketed by the computed shooting signs, not necessarily those of the exact ODE. Without validated signs the numerical distances to other levels and thresholds are diagnostic, not certified lower spectral gaps. The same limitation applies to error propagation from the computed root intervals.
