# MIDDLEGROUND MG02 — local review of common-rate and clock identifiability

2026-12-19 · Independent mathematical audit and focused numerical reproduction. This work packet concerns existing issues [#16](https://github.com/clickbytes/time-matters/issues/16), [#45](https://github.com/clickbytes/time-matters/issues/45), [#56](https://github.com/clickbytes/time-matters/issues/56) and the separate empirical calibration question [#50](https://github.com/clickbytes/time-matters/issues/50). It reviews existing claims and candidate proofs; their native statuses and release are unchanged by this worker report.

## Source manifest and review criteria

- Time Matters: `8042e316fd88268da5f8646624f7337155e86ede`, [D1-074](../proofs/D1-074.md), [D1-082](../proofs/D1-082.md), [D1-127](../proofs/D1-127.md), [D3 registry](../registry/d3.toml).
- Coordinator: `c96ad181cee165a08cd98fbbf6365627efd26bcc`, [entire-trace candidate](https://github.com/clickbytes/clickbytes/blob/c96ad181cee165a08cd98fbbf6365627efd26bcc/physics/UNIVERSAL-CLOCK-NO-GO.md) and [stronger analytic strip candidate](https://github.com/clickbytes/clickbytes/blob/c96ad181cee165a08cd98fbbf6365627efd26bcc/physics/campaign-2026-12-11/T03-RESULT.md).
- Source checkpoint STO: `f958ecc3deb1ab7de682359d01733fb88bff01ce`, [relational clock readout](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/f958ecc3deb1ab7de682359d01733fb88bff01ce/docs/material-time/relational-clock-readout.md), [vacuum shell](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/f958ecc3deb1ab7de682359d01733fb88bff01ce/docs/material-time/relational-gravity-shell.md).

Read issue bodies and comments, native proofs, source protocols and scope. Check analytic continuation, cone regularity, Hessian composition, degree counting and periodic contradiction; verify positive and negative controls and explicitly identify assumptions of clock reconstruction. The numerical work is reproduction of already declared controls. Existing values and protocols remain fixed. Environment: Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3, SymPy 1.13.3, single BLAS thread.

## 1. Exact common-rate obstruction

**REPRODUCED (D1-074 necessary and local sufficient criterion).** Write v=ω_k and R=ω_m. If R=F(v), the chain rule gives R_k=F' v_k and R_m=F' v_m. Since R_k=v_m, the determinant of the Hessian is zero. Conversely, if it is zero and v_k≠0, holding v fixed gives ∂R/∂m|v=0. This local inversion is essential. The theorem concerns the phase derivative of a prepared process whose energy shifts m; without that mapping the derivative is a mathematical observable whose clock interpretation remains conditional.

**REPRODUCED (D1-082).** From ∇ω=f'∇u, Hess ω=f'Hess u+f''∇u∇uᵀ. The last matrix has rank one, hence its determinant vanishes. For f=arccos this gives the stated numerator N=(1−u²)det(Hess u)+u∇uᵀadj(Hess u)∇u. At a simple complex root u=±1 one obtains N=±Q, and two differentiations of the root equation give Q+u_k³k*''=0. With N=0, k*''=0 on the mass interval where analytic continuation in k is justified. Scope clarification: with only twice differentiable dependence on m, the conclusion applies for m in the projection of the original regular open patch (on the connected complex-momentum domain containing the real segment and root). A more distant mass interval needs a separate continuation argument or independent hypothesis; anisotropic or nonanalytic mass dependence cannot be silently included. D1-127 has globally entire dependence in both arguments and is unaffected.

**REPRODUCED (D1-127 exact exclusion).** The four linear rest-phase coins yield determinant one, 2π momentum periodicity, u(0,m)=cos(m), and a quadratic cone with speed v₀=2. The normalized root equation G(y,m)=(u(my,m)−1)/m² has G_y(i/2,0)=−2i, so the implicit root is analytic near m=0 and u_k=mG_y is nonzero for small nonzero masses. The vanishing numerator forces a locally affine root whose intercept and slope fix k*=im/2. The analytic function u(im/2,m)−1 then vanishes identically; at m=4πi periodicity gives cosh(4π)−1>0, a contradiction. Continuation concerns N and the composed trace, and does not require the eigenphase or simple root to remain regular all the way to the complex witness. The same proof of the coordinator's entire-trace formulation works with v₀>0 and witness m=2πiv₀. All coefficient faces are covered. No lower bound on finite-momentum deviation follows.

## 2. Issue #45 — independent review of analytic strip candidate

**CONDITIONAL.** For a real analytic u on the connected strip ℝ×(−a,a), periodic in k, with u=1−xᵀAx/2+O(|x|³) and real positive definite symmetric A, the stronger T03 argument is valid in the reviewed scope. This review addresses the T03 two-band result. The later multiband/pencil candidates on issue #45 have not been independently reviewed here.

Let u₀=cos√Q, Q=xᵀAx. Its analytic expansion starts with the same quadratic terms. By degree-one homogeneity the Hessian of √Q has x in its kernel away from the origin. Hence N[u₀]=0 on a punctured real neighbourhood, which implies its entire numerator vanishes. If u differs from u₀, let h_d be the first homogeneous Taylor difference, d≥3. A derivative decreases degree by one; in the numerator all terms quadratic in h_d have degree ≥2d−2>d. The degree-d cross terms with the constant/quadratic background are therefore exactly

```
δN = −2 det(A) h − Q tr(adj(A) K)
     +2 det(A) x·∇h + (Ax)ᵀ adj(K) (Ax),  K=Hess h.
```

For symmetric A,K of dimension two the last term equals Q tr(adj(A)K)−det(A)xᵀKx by entrywise expansion. Euler identities give δN=−det(A)(d−1)(d−2)h. This contradicts N[u]=N[u₀]=0 because the coefficient is nonzero. The real-analytic identity theorem propagates equality u=u₀ throughout the stipulated connected strip. It does not force the phase itself through collisions.

For any fixed real nonzero m in the strip, write Δ=det A and A₁₁=a₁>0, A₁₂=b₁. The comparator's zero Q at k*=(-b₁+i√Δ)m/a₁ is shifted by one period L to Q=a₁L²+2iL√Δm, nonreal. The entire comparator cannot have equal traces at these momenta: cos√Q=1 implies Q=(2πn)². Periodicity on real k would extend to complex k for this comparator. This is the contradiction and avoids entire analyticity in complex mass. A mixed quadratic term is harmless as long as A is positive definite.

Adversarial controls: nonperiodic continuum ω=√(k²+m²) has Hessian determinant zero; the periodic degenerate u=cos m has zero spatial cone coefficient and zero numerator. Both are excluded by explicit respective assumptions. The ordinary lattice trace u=cos k cos m has first numerator term −k²m², independently verified. Spatial finite range alone gives no mass analyticity; multiple bands, affine or degenerate cones, disconnected or nonanalytic mass domains, and approximate low-energy laws remain outside this result. D1-077 stays OPEN. No new priority claim or full novelty audit was attempted.

## 3. Clock and geometric identifiability

**REPRODUCED conditional mathematical controls.** For a positive spacetime conformal factor Ω, causal order is preserved and dV' = Ω^d dV. With compensating Poisson physical intensity ρ' = ρ Ω^(−d), every region has the same measure ∫ρ'dV'=∫ρdV. Because a Poisson point process is determined by that measure (including joint independent counts in disjoint sets), the joint point and order law is exactly equal, while τ' along a prescribed timelike path integrates Ωdτ. This is an observational degeneracy when the intensity standard itself is unknown. A metric-independent measure or calibrated density must enter to resolve it. It agrees with the separate common-scale representation equivalence D3-001, where all matter scales are transformed together, and D3-008, where distinct material exponents can leave invariant ratio changes. Changing a physical metric with compensation of event intensity does not automatically preserve every dimensionless clock observation: the physical clock mapping must be specified separately.

The supplied conformal Rindler fixture has Ω=e^(ax), a=.4, with Minkowski coordinates X=e^(ax)cosh(at)/a, U=e^(ax)sinh(at)/a. The stationary proper duration is ΩT, while the invariant separation of its endpoints is 2Ωsinh(aT/2)/a. Independent substitution at T=1 gives:

| x | Prescribed stationary duration | Endpoint maximal duration |
|---|---:|---:|
| 0 | 1 | 1.00668001270547 |
| 1 | 1.49182469764127 | 1.50179010557585 |

For a twin path from (0,0) through (.5,.4) to (1,0) in c=1 units, direct addition gives τ=2√(.5²−.4²)=.6 while endpoint maximal separation is 1. Any causal-set maximal chain or endpoint-only interval estimator must distinguish its target from a prescribed trajectory clock. Two unrelated chains of n=5000 elements each give comparable unordered-pair fraction 2 choose(n,2)/choose(2n,2)=.4999499949995, reproducing the misleading dimension-2 ordering fraction without manifold geometry. These calculations establish the existence of exact nonidentifiability and do not depend on Monte Carlo noise.

The regular vacuum interior of a static ideal Schwarzschild shell has a constant metric lapse N=√(1−2GM/(Rc²)) fixed by matching to asymptotically normalized exterior time. In the interior, local curvature, stress and proper acceleration all vanish. Varying compactness alters N relative to infinity, although t'=Nt removes it locally. Hence pressure, local density and curvature cannot determine that particular remotely compared rate. The statement assumes exterior normalization and is compatible with ordinary GR and D3-001; it makes no claim of an observable local slowdown in an isolated interior laboratory.

**REPRODUCED calibration rank.** For the two log-rate responses in the STO fixture, the design rows are (1,1/2,1,1/2) and (1,−1/2,1,−1/2), parameter order physical shared, physical differential, calibration shared, calibration differential. Exact rank is 2 and a null basis is (−1,0,1,0),(0,−1,0,1). A separately calibrated common or differential correction alone raises rank to 3; both raise rank to 4. Full rank is a necessary local identifiability control; it does not establish practical estimation uncertainty, data availability, or model correctness. A ratio removes a common factor by construction; it cannot measure that factor independently. Independent speed, preparation/reference rates and differential calibration are required for issue #50. No experimental material-clock universality result is changed here.

## 4. Reproduction commands and scope

Focused native commands from Time Matters root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=src python -m pytest -q tests/test_local_product.py tests/test_dispersion.py
```

All 23 tests passed. A separate command with the same environment and `tests/test_conformal.py` passed all 16 collected tests. This gives 39 focused tests across the two runs. This includes exact Laurent operator/half trace, rest normalization, fourth-order expansion and existing dispersion controls. The reproduction is a focused run, not the full upstream release gate. `uv` was unavailable in this environment.

An independently written symbolic check used five homogeneous perturbations h=k^(d−1)m+km^(d−1), d=3,…,7 with symbolic symmetric A. It verified the adjugate identity and the coefficient −det(A)(d−1)(d−2)h. For direct reproducibility, the core calculation is:

```python
import sympy as s
k,m,a,b,c,p,q,r=s.symbols('k m a b c p q r')
x=s.Matrix([k,m]); A=s.Matrix([[a,b],[b,c]]); K=s.Matrix([[p,q],[q,r]])
Q=(x.T*A*x)[0]; D=A.det()
assert s.expand((x.T*A*K.adjugate()*A*x)[0]-Q*s.trace(A.adjugate()*K)+D*(x.T*K*x)[0])==0
for d in range(3,8):
    h=k**(d-1)*m+k*m**(d-1)
    grad=s.Matrix([s.diff(h,k),s.diff(h,m)])
    K=s.hessian(h,(k,m))
    delta=-2*D*h-Q*s.trace(A.adjugate()*K)+2*D*(x.T*grad)[0]+(x.T*A*K.adjugate()*A*x)[0]
    assert s.expand(delta+D*(d-1)*(d-2)*h)==0
u=s.cos(k)*s.cos(m)
H=s.hessian(u,(k,m)); g=s.Matrix([s.diff(u,k),s.diff(u,m)])
N=(1-u*u)*H.det()+u*(g.T*H.adjugate()*g)[0]
assert s.diff(N,k,2,m,2).subs({k:0,m:0})/4 == -1
assert s.simplify(s.hessian(s.sqrt(k*k+m*m),(k,m)).det())==0
```

All checks passed. The finite symbolic controls supplement the analytic proof for arbitrary d. No random seed is involved. The Rindler, twin, two-chain and rank numbers are independently recomputable directly from the formulas above. The source Monte Carlo ensembles themselves are outside this focused independent mathematical replay; their estimates and uncertainty remain in the STO protocol/readout.

## 5. Handoff and next work

MG02 supplies a reviewed limitation packet: exact common-rate obstruction in the reviewed analytic two-band family; explicit clock/intensity degeneracy; endpoint/history distinction; local-shell boundary counterexample and calibration rank. The analytic strip candidate can proceed to issue #45's remaining novelty and scope mapping, and independent multiband review where appropriate. No physical time mechanism or non-SR prediction follows. The general existence of a fundamental relational dynamics, an independent volume and scale observable, and an operational clock mapping remains OPEN. For MG10, advance only after specifying the measurable clock process, a separately calibrated path and volume standard, and observable responses with independent nuisance rank. Source-reported empirical clock acquisition remains blocked on missing independently calibrated comparison cells. Registry, hypothesis, release and remote issue state have not been changed in this worker packet.

## Coordinator follow-up — broader suite diagnostic

A later direct `PYTHONPATH=src python -m pytest -q` run (one BLAS thread) reached beyond 44% before being stopped to respect the campaign time limit. `tests/test_calibration_transfer.py::test_transfer_and_discovery_control` failed and an isolated rerun reproduced the failure. In the archived calibration-transfer result, seed 30 has size 68; this environment produces 70, with three corresponding numerical fields differing. The held-out aggregate is unchanged: 100 eligible, 67 wins, zero ties and win interval [0.568827,0.760801]. Preserve the exact assertion and original archive; investigate numerical/environment sensitivity in the native issue before claiming a full release gate. This is separate from the 39 focused tests and from the mathematical proofs reviewed above. No native implementation, threshold or archive was modified.
