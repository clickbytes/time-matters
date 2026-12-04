# Independent derivation of the basis-symbol records test (#8)

This derivation uses the [frozen protocol](protocol.md) for [issue #8](https://github.com/clickbytes/time-matters/issues/8), not either implementation or its results. Hilbert space, a selected basis and physical interactions are inputs.

## Copy pulse and initial support

The source projector `n_C` separates the pulse into its C=0 and C=1 blocks. The zero block has zero pulse Hamiltonian. For C=1 the target generators commute, and for either target `exp[-i π(I-X)/2]=X`: on the +1 and −1 eigenvectors of X the exponential is +1 and −1, respectively. Thus the unitary is exactly

~~~text
U_copy = |0><0|_C ⊗ I_ABS + |1><1|_C ⊗ X_A X_B ⊗ I_S .
~~~

It maps `|c,a,b,s>` to `|c,a XOR c,b XOR c,s>` with no branch phase and is its own inverse. On blank A,B the record is `|c,c,c>` in C,A,B. A coherent source goes to a superposition of `|000>` and `|111>`, not a product of independently copied source states. An incoherent mixture goes to the corresponding mixture. The independently prepared S state is not changed by the pulse.

At zero transition strength, storage is diagonal in this basis. It preserves probabilities of every configuration and the support of every prepared branch, even for coherent S. For each basis-conditioned copied input `c`, both registers give `c` with certainty, so the two conditional distributions have disjoint support and TV is one. The physical identity decoder calibrated initially continues to recover the symbol. The mixture score is the equal-prior average of the two matched conditional scores, not a reconstruction from the unconditional mixture marginal. For coherent C there is no classical original-symbol score. The matched basis-conditioned channel is still well defined, and register agreement, current-source agreement and phase-sensitive observables can be evaluated directly on the coherent state.

In the no-copy arm A=B=0 after the pulse, even for an initially excited source. At g=0 the two outputs remain constant with TV zero. This demonstrates that agreement need not be a record. The original-symbol retention bound is not applicable in the no-copy arm, including for the input accidentally matching the blank register. Under nonzero register transitions the measured conditional channel can change; the no-copy designation does not by itself prove zero information at every later time.

## Storage leakage from a prepared sector

Let `P` be a physical diagonal projector onto one correct condition and `Q=I-P`. Examples are `A=c` and `B=c` for copied conditional inputs, and `A=B`, `A=C` and `B=C` for agreement. For a post-pulse initial state with `P rho P=rho`, it suffices to bound the transition from a unit vector in the range of P and then apply that bound to a spectral mixture of such vectors.

Write `H=H0+W` and `U_I(t)=exp(i H0 t) exp(-i H t)`. Since `[P,H0]=0`, leakage into Q has the same norm in the laboratory and interaction pictures. Also `Q P=0`. Use the integral equation with `W_I(s)=exp(i H0 s)W exp(-i H0 s)` to obtain

~~~text
||Q U_I(t) P|| = ||-i integral_0^t Q W_I(s) U_I(s) P ds||
                ≤ integral_0^t ||W_I(s)|| ds
                = t ||W||.
~~~

Squaring and capping at one gives `Pr(Q) ≤ min(1,t² ||W||²)`. This implies the frozen bound using `||W||≤sum(abs(g_terms))`, equal here to `|g|` in the source mode and `2|g|` in the register mode. The modes do not act together. The numerical support gate checks the exact hypothesis; the estimate does not extend unchanged to an arbitrary approximately supported state. The added probability tolerance is a check allowance, not part of the mathematical bound.

With copying, A=B and each register equals current C immediately after the pulse for all source preparations, including coherent C. Without copying A=B still begins in its agreement sector, but A=C and B=C begin fully supported there only for C=0. In source-transition mode both physical register populations are constants because their projectors commute even with W. A register may therefore retain its original symbol perfectly while agreement with the current source falls. In register-transition mode C's populations are constants, but the register symbols can change. These are different failure mechanisms despite using the same general leakage estimate.

## What survives a change of description

For any canonical permutation P, write `rho'=P rho P†` and `H'=P H P†`. The time evolution and each pulse or inverse transform by the same conjugation, and `Tr(M' rho')=Tr(M rho)` when the physical effect is `M'=P M P†`. This includes the effects defining each binary marginal, their conditionally calibrated decoding sums, physical agreement and reduced-source coherence. The latter can be read with the transported off-diagonal operator on the source factor; a partial trace over the same numbered coordinates need not give the original physical source.

Reading the new coordinate register bits is not this operation in general. Relative to C the two copied branches have `A'=A XOR C=0` and `B'=B XOR C=0` irrespective of S. These coordinate outputs agree, yet each has TV zero and its frozen tie-to-zero decoder scores one half at equal priors. For the physical registers, the transported effects still distinguish both branches perfectly at g=0. The statements concern specific effects and are not an inference from any equality of probabilities.

## Global trace distance and the two inverses

Before the pulse, the coherent source and the incoherent mixture differ by `X_C/2` on C tensored with the common initial AB and S density operator. The two opposite source eigenvalues have magnitude one half. Multiplying by the common positive density operator of trace one leaves the trace norm of this difference equal to one, so the initial trace distance is one half. Under any of the paired comparisons both states evolve with the same unitary, which preserves the trace norm and therefore this distance. Individual purities are also invariant. A vanishing source marginal coherence after copying comes from tracing over the orthogonal record branches, not from making the global states equal.

At t=0 the inverse copy alone gives the initial state back, so `<0|rho_C|1>` is one half for the coherent source and zero for the mixture, and the respective X_C expectations are one and zero. At t>0 the inverse copy does not undo storage. For example, with g=0, let `E_c(s)` be the energy of the copied branch `|c,c,c,s>`. After the inverse copy, the coherent source off-diagonal entry is

~~~text
rho_C[0,1] = (1/2) sum_s Pr_initial(S=s) exp(i [E_1(s)-E_0(s)] t).
~~~

The phases can rotate the coherence or interfere upon tracing over S, so its real part need not be restored. For nonzero transition strengths the state can also move outside the original record branches. The full echo instead applies `U_copy† U_storage†` in that order of multiplication, undoing storage first and the copy second. It gives the initial state for all frozen arms, with the copy inverse replaced by identity in the no-copy arm. Both inverses use deliberately controlled unitary evolution. Neither proves spontaneous erasure, a spacetime causal loop, or selection of a unique outcome.
