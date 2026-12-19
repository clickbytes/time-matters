# MIDDLEGROUND MG02 — independent multiband/pencil proof review and MG10 calibration audit

2026-12-19 · Conditional mathematical proof review and reproduction of existing controls, following [MG02 two-band and clock identifiability review](middleground-mg02-2026-12-19.md). Existing issues [#45](https://github.com/clickbytes/time-matters/issues/45), [#16](https://github.com/clickbytes/time-matters/issues/16), [#56](https://github.com/clickbytes/time-matters/issues/56), [#50](https://github.com/clickbytes/time-matters/issues/50). Their native status, registry and release remain unchanged by this worker review.

## Decision and scope

Both deferred analytic candidates in issue #45 pass the independent mathematical review within their stated hypotheses. The Hermitian pencil argument also supplies an explicit verification of the scaled derivative hypotheses for a simple leading eigenvalue of a local analytic Hermitian logarithm on an angular wedge. The property-L corollary can be proved by first-order compressed eigenvalues and trace of B², without an additional matrix-classification assumption. D1-077 remains OPEN for general finite-range walks and nonconical or nonsimple sectors that lack the required derivative limits. No novelty or physical conclusion follows from this review alone.

MG10's proposed synthetic calibration matrices pass their ten exact rank controls and analytic nonlinear common-scale null. The interval-specific gain rank is exact at the stipulated expansion point; the two additional temporal null directions need not persist away from it. A supplementary nonlinear-baseline diagnostic demonstrates extremely weak but numerically nonzero sensitivity in those directions, so practical independent gain calibration remains necessary. The empirical gate and infinite-dimensional metric reconstruction remain open.

## 1. Multiband radial-cone proof

Reviewed coordinator commit `c96ad181cee165a08cd98fbbf6365627efd26bcc`, [T03-MULTIBAND-RESULT](https://github.com/clickbytes/clickbytes/blob/c96ad181cee165a08cd98fbbf6365627efd26bcc/physics/campaign-2026-12-11/T03-MULTIBAND-RESULT.md), SHA256 `138e15a03c26613495f103a4b5daf0dda6a2ce582587a46e2a7bc5a3737e2f08`. Use the D1-074 necessary condition det(Hess ω)=0 for a common differentiable rate R=F(v) on a regular two-variable patch.

Let q=(xᵀAx)^(1/2), A symmetric positive definite, Δ=det A, x=(k,m). Direct differentiation gives Hess q=A/q−(Ax)(Ax)ᵀ/q³. Its kernel is the radial direction; in two dimensions direct entry expansion gives adj(Hess q)=Δxxᵀ/q³. If ω=ω*+ℓ+s q+Σ h_d with first nonzero homogeneous higher term h_d, d≥2, s=±1, the leading determinant cross term is s Δ xᵀHess(h_d)x/q³=s Δ d(d−1)h_d/q³ by Euler homogeneity. Its degree d−3 is strictly below degree 2d−4 of the quadratic perturbation determinant. Later seed terms have still higher degree. The assumed convergence and termwise second derivative control on compact angular subsectors makes the leading nonzero term incompatible with a zero determinant. This forces every h_d to vanish and ω exactly equals the tilted cone in the conical sector. The argument does not require each h_d to be a polynomial: homogeneous analytic angular factors suffice with the stated radial regularity. It does require the full expansion and derivative control; a finite fit or asymptotic remainder lacking differentiated bounds is insufficient.

Fix small real nonzero m so that the sector has a nonempty interval of k. Positive definiteness makes the tilted cone φ(k) real analytic for every real k at that m. The characteristic equation det(exp(−iφ(k))I−U(k,m))=0 on the interval extends along the whole real k-line by its real analyticity and connectedness. This continuation is of the characteristic equation, not of a chosen eigenvector of U through collisions. By periodicity the spectrum at k0+nL is always one finite set, hence ratios of successive comparator eigenphases belong to a finite set. Yet q''(k)=Δm²/q³>0 gives strictly increasing increments q(k+L)−q(k), converging to L√A11. The phase increments with tilt and sign remain strictly monotone and convergent. Their complex exponentials in a finite set must be eventually constant. Because real phase increments converge, eventual equality of exponentials entails equality of those real increments (they eventually lie in a window of width smaller than 2π). This is a contradiction. Both signs and a mixed quadratic term are covered.

**VERDICT — CONDITIONAL:** the candidate holds on a regular conical sector meeting the expansion hypothesis, and on a connected analytic eigenbranch continued into such a sector if its zero-Hessian identity propagates there. It excludes exact common phase-derivative rate in that class. It says nothing about another unrelated band, arbitrary clock readout, nonanalytic radial terms, finite-resolution approximate agreement, or an eigenbranch disconnected from the conical sector. It yields no positive lower bound on finite-energy deviations.

## 2. Hermitian-pencil argument

Reviewed [T03-PENCIL-RESULT](https://github.com/clickbytes/clickbytes/blob/c96ad181cee165a08cd98fbbf6365627efd26bcc/physics/campaign-2026-12-11/T03-PENCIL-RESULT.md), SHA256 `d2ee72ede6189a6a9ab68abc4a6f9a4ce4b86a0d04a9c05d9c5e3bb7901735a0`.

### Smooth characteristic rigidity

On k=mt, m>0, suppose the three stated limits hold locally uniformly, with e'' nonzero at some t. Choose a compact t interval strictly contained in the original wedge where e'' has constant nonzero sign and remains bounded away from zero. The derivative ∂_t v=mω_kk converges uniformly to e'', so at small m, t→v is strictly monotone with a common open subinterval J in its range. Uniform convergence v(mt,m)→e'(t) supplies convergence of the inverses to t0(v)=(e')^−1(v) on smaller compact intervals. At each m>0 the Jacobian ω_kk is nonzero, hence the transformation (k,m)→(v,m) has a C¹ inverse on J×(0,m1).

With det Hess ω=0, differentiation at fixed v shows ∂_m R|v=ω_mm−ω_mk²/ω_kk=0. Thus R=F(v) on that rectangle with F∈C¹. The inverse coordinate satisfies k_m|v=−v_m/v_k=−F'(v), so at fixed v it is affine in m. The wedge forces k→0 as m→0 (zero intercept) and k/m→t0(v) fixes the slope exactly. Therefore v=e'(k/m) on the smaller wedge t∈t0(J). Integrating in k gives ω=m e(k/m)+C(m), where C is C² since one can choose any fixed t in the interval to evaluate C(m)=ω(mt,m)−m e(t). Direct differentiation gives determinant e''(k/m) C''(m)/m, so C''=0. The value limit C(m)=ω0+o(m) forces the affine C to be constant ω0. All three limits and C² regularity are used; no global analyticity in m is needed.

### Sufficient local source of the derivative limits

Suppose a finite unitary U is analytic near (0,0), U(0,0)=exp(−iω0)I, and Hermitian log H is chosen on a local spectral neighborhood avoiding a log branch cut, with U=exp(−iH). Such a local analytic logarithm is Hermitian for real inputs by the spectral calculus, with H(0)=ω0 I after fixing the branch. Its local expansion is H(k,m)=ω0 I+kA+mB+O((|k|+|m|)²), with Hermitian A,B. Substitute k=mt and divide by m:

$$K(t,m)=\frac{H(mt,m)-\omega_0 I}{m}=tA+B+mC(t,m),$$

with analytic C at m=0 (factor m from the convergent Taylor series). Let e(t) be a simple eigenvalue of tA+B on an angular interval. The implicit function theorem applied to det(yI−K) gives an analytic eigenvalue branch E(t,m) with E(t,0)=e(t), on neighborhoods covering any smaller compact subsector with the isolated simple branch. Thus

$$\omega(k,m)=\omega_0+mE(k/m,m),\quad \omega_k=\partial_t E,\quad m\omega_{kk}=\partial_t^2 E.$$

Analyticity gives all three limits locally uniformly in t. It also supplies the earlier radial expansion (Taylor in m, with angular analytic coefficients), in cases where the leading eigenvalue is a nondegenerate quadratic cone with tilt. This is a sufficient condition for the proposed theorem, not an assertion that all finite-range lattice models possess such a branch. If the identity collision is only one spectral cluster of U, an analytic reduction to that isolated cluster is needed before applying this local logarithm argument; that reduction was not assumed silently.

### Periodic finite spectrum vs a nonaffine Hermitian leading eigenvalue

For one parameter t, Rellich's theorem gives analytic eigenvalue labels of tA+B through crossings (the label is allowed to lose its sorted eigenvalue index). A given local analytic label extends along the real t-line. At any fixed small positive m the comparator φ(k)=ω0+m e(k/m) is globally real analytic in real k. The characteristic identity from the rigid wedge again extends along real momentum since the actual U has the stipulated real-analytic dependence in k at fixed m.

For positive k→∞, the comparison eigenvalue of kA+mB equals k times one of the analytic eigenvalues of A+sB, s=m/k, with analytic labels at s=0 from the same one-parameter Hermitian theorem. The fixed comparator branch must agree with at least one of these finitely many analytic labels throughout a sufficiently large-k interval: the product of their analytic differences is identically zero, so some difference is identically zero on the connected interval. Consequently φ(k)=ak+b+g(1/k), where g(0)=0 and g is analytic at zero. If g≡0 then φ is affine at large k, hence everywhere along the real-analytic comparator, contrary to nonaffinity of e. The finite-spectrum and periodicity argument above makes actual increments eventually equal aL. Their analytic remainder g(z/(1+Lz))−g(z) must vanish at the sequence z_n=1/(k0+nL)→0. If g_j z^j is its first nonzero term, that difference starts as −jL g_j z^(j+1), contradicting analytic uniqueness. Strict monotonicity of increments is unnecessary in this extension. No complex m continuation is invoked.

The known one-parameter analytic Hermitian theorem was checked against [Reed and Simon, Methods of Modern Mathematical Physics IV, Theorem XII.3](https://api.pageplace.de/preview/DT0400.9780080570457_A26647241/preview-9780080570457_A26647241.pdf#page=21) (targeted theorem extract), and the [perturbation review, theorem 6](https://www.mdpi.com/2075-1680/7/2/39) (targeted extract). The argument uses real-analytic eigenvalue labels, not globally smooth labels ordered by magnitude. Any singular leading sector lacking a simple label or verified derivatives remains outside the proof. Smooth but nonanalytic momentum cutoffs and affine leading branches provide escape controls as in the source.

### Independent property-L commuting proof

Suppose all analytic leading branches of tA+B are affine. Then near real s=0 the eigenvalues of A+sB can be labelled a_i+s b_i. The property holds by leading branch rescaling (for s≠0, A+sB=s((1/s)A+B)); finite branch labels extend across s=0 analytically. Decompose A into distinct eigenspaces P_a. Rellich supplies analytic normalized eigenvectors u_i(s), with u_i(0) an orthonormal basis in the corresponding eigenspace. Differentiating (A+sB)u_i(s)=(a_i+s b_i)u_i(s) at s=0 and projecting with P_ai shows P_ai B P_ai u_i(0)=b_i u_i(0). Therefore {b_i} in each block is precisely the spectrum of the compressed B. Taking the coefficient of s² from Tr[(A+sB)²]=Σ(a_i+s b_i)² gives Tr B²=Σ b_i². Since B is Hermitian,

$$\operatorname{Tr}B^2=\sum_a\operatorname{Tr}[(P_aBP_a)^2]+\sum_{a\ne a'}\|P_aBP_{a'}\|_F^2,$$

and the first sum already equals Σb_i² by the compressed spectra. Every off-block term must vanish, hence B preserves all A eigenspaces and [A,B]=0. Conversely simultaneous diagonalization of commuting Hermitian A,B gives affine eigenbranches. This independently reproduces the Hermitian property-L corollary (known Motzkin–Taussky theorem, see [Kopáček 1967, stated theorem](https://www.dml.cz/bitstream/handle/10338.dmlcz/105126/CommentatMathUnivCarol_008-1967-3_8.pdf#page=2)).

The conditional application requires coverage of every nonaffine leading band by the preceding rigidity and periodicity hypotheses. It is not enough to find a single affine band. Commuting A and B do not ensure a relativistic cone or physical common clock rate. No novelty is asserted for the standard finite-dimensional matrix theorem.

## 3. Independent symbolic controls

Python 3.13.5 / SymPy 1.13.3, deterministic, single BLAS thread. Independently constructed mixed-cone adjugate formula; Euler contractions for homogeneous h=k^d+km^(d−1)+m^d, d=2…6; homogeneous phase with scalar offset Hessian identity; exact characteristic polynomial of source example A=diag(−1,0,2), B=[[0,1,0],[1,0,2],[0,2,0]]; second-order nondegenerate large-t correction =2/t; analytic increment leading coefficient for j=1…5. All passed. Minimal independent reproduction:

```python
import sympy as s
k,m,t,a,b,d,z,L,G=s.symbols('k m t a b d z L G', real=True)
x=s.Matrix([k,m]); A=s.Matrix([[a,b],[b,d]]); Q=(x.T*A*x)[0]; q=s.sqrt(Q); Delta=A.det()
H=A/q-(A*x)*(A*x).T/q**3
assert (H.adjugate()-Delta*x*x.T/q**3).applyfunc(s.simplify)==s.zeros(2)
for order in range(2,7):
    h=k**order+k*m**(order-1)+m**order
    lhs=s.trace(H.adjugate()*s.hessian(h,(k,m)))
    assert s.simplify(lhs-Delta*order*(order-1)*h/q**3)==0
E=s.Function('E'); C=s.Function('C'); omega=m*E(k/m)+C(m)
assert s.simplify(s.hessian(omega,(k,m)).det()-s.diff(E(t),t,2).subs(t,k/m)*s.diff(C(m),m,2)/m)==0
A0=s.diag(-1,0,2); B=s.Matrix([[0,1,0],[1,0,2],[0,2,0]]); y=s.symbols('y')
assert s.expand((y*s.eye(3)-t*A0-B).det()-(y**3-t*y*y-(2*t*t+5)*y-2*t))==0
assert B[0,2]**2/(2-(-1))+B[1,2]**2/2==2
for j in range(1,6):
    assert s.series(G*(z/(1+L*z))**j-G*z**j,z,0,j+2).removeO().expand()==-j*L*G*z**(j+1)
```

Finite checks corroborate the algebra and representative terms; the all-degree, wedge and finite-set arguments give the general proof. No source claim was upgraded, no new registry ID reserved, no full Time Matters release gate run, and no global literature priority audit completed.

## 4. MG10 clock-volume tomography audit

Reviewed local STO frozen protocol `clock-volume-tomography-protocol.md` SHA256 `63dca3d87470c5908130a10b37e1e7e431d34df04b6c1e7b8c16182428f1d369`, implementation `clock_volume_tomography.py` SHA256 `b5b2085ffe34ff2f812828f46b59077ed61cb66eac40b5e08a22143df9213d78`, result `clock-volume-tomography-results.json` SHA256 `c5f0afe5d6fb7ad713345546cc0e81ffd676fc9a0b20f7ebb3552755a17dc082`. STO base `f958ecc3deb1ab7de682359d01733fb88bff01ce`. Replay from STO `docs/material-time/`:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python clock_volume_tomography.py > /tmp/clock-volume-review.json
cmp clock-volume-tomography-results.json /tmp/clock-volume-review.json
```

Byte-identical JSON. Independent design computed from transformed interval midpoint values u,v∈{−2/3,0,2/3} and uniform third-interval second moment. In the transformed coordinate y=2t−1 or 2x−1, the average second Legendre polynomial is (3u²/2−4/9) on a third interval; at a point v it is 3v²/2−1/2. Therefore normalized volume and segmented clock row vectors are

```
V(u,v) = [1,u,v,3u²/2−4/9,uv,3v²/2−4/9]
C(u,v) = [1,u,v,3u²/2−4/9,uv,3v²/2−1/2]
P(v)   = [1,0,v,0,0,3v²/2−1/2]  # whole clock
```

These six polynomial columns span independent directions under the full 3×3 tensor grid; both V and C have rank 6. P has rank 3. For the common-gain design, volume responds linearly to 2θ+η, clocks to θ and gain, so the exact null vector is (δθ=e0, δη=−2e0, δg=−1). One absolute gain or density anchor removes it. For independent interval gains at the expansion point, the additional null directions are the time-only polynomial coefficients θ_t and θ_tt with δη=−2δθ and δg_i=−(Cδθ)_i; all three such directions (including common scale) absorb into the three interval gains at that expansion point. All three independent gain anchors remove them. Independent exact SymPy ranks from these formula rows:

| Design | Rank / unknowns |
|---|---:|
| Volume, free density |6/12|
| Volume, calibrated density |6/6|
| Whole clocks, known gain |3/6|
| Segmented clocks, known gain |6/6|
| Segmented clocks, common gain |6/7|
| Joint, common gain |12/13|
| Joint, gain anchor |13/13|
| Joint, density anchor |13/13|
| Joint, interval gains |12/15|
| Joint, interval anchors |15/15|

**Scope clarification:** these exact ranks apply at θ=η=g=0. A full local rank establishes finite-parameter local identifiability with the stated observation model, and does not guarantee global uniqueness or practical recovery under noise. Under common constant shift θ0→θ0+δ, η0→η0−2δ and g→g−δ, the exact nonlinear point-process intensity and integrated clock predictions remain unchanged: the former depends on 2θ+η pointwise, while the latter is multiplied by exp(δ) and compensated by the gain. The independent gain and density anchors are specified as direct log normalization measurements, with shifts −δ and −2δ algebraically (the script records these stipulated anchor shifts rather than simulating additional instruments). A nonconstant perturbation of θ and compensating η always preserves the same intensity; actual clock integrals change generically. The source nonlinear test demonstrates this distinction with the stipulated paths.

### Supplementary nonlinear local-rank diagnostic

The two extra temporal null vectors in the interval-specific gain design are base-point Jacobian nulls. They need not be exact nonlinear symmetries with nonzero spacetime cross coefficient, because the time weight exp(θ·φ) differs among stationary x paths. Independently form derivative rows for clocks at the source's fixed nonzero θ=(.04,−.03,.02,.01,−.02,.03). For each segment and x, the derivative of log integrated clock duration is weighted mean c_j=∫φ_j exp(θ·φ)dt/∫exp(θ·φ)dt. Subtract the row of x=1/6 from the rows of x=1/2,5/6 in each segment to remove its unknown gain. Drop the exact constant column, obtaining a 6×5 contrast matrix. High-precision integration and SVD (mpmath 1.3.0, 50 decimal digits) give singular values

```
2.64224085561190575
1.40702196977873774
1.00924500219948610
4.83028624591939820e-8
1.85779025728308950e-9
```

This numerically indicates five independent contrasts. Adding the three gain directions and six intensity directions gives numeric joint rank14/15 at this different baseline, with the exact common-scale ambiguity remaining. Direct 48-node Gauss–Legendre integration of the full 18×15 Jacobian independently gives two tiny lifted singular values 1.42510e−8 and 7.13431e−10; the remaining null ≈2.61e−16 in float64. These are supplementary model-dependent numerical sensitivities, with no change of the frozen base-point rank prediction and no claim of empirical identifiability. The near-zero values indicate that recovery of those temporal parameters without independent gain calibration would be very poorly conditioned in this particular nonzero fixture. Reproduction of the high-precision contrast calculation:

```python
import mpmath as mp
mp.mp.dps=50
th=list(map(mp.mpf,['.04','-.03','.02','.01','-.02','.03']))
xs=[mp.mpf(1)/6,mp.mpf(1)/2,mp.mpf(5)/6]
def f(t,x): return [mp.mpf(1),2*t-1,2*x-1,6*t*t-6*t+1,(2*t-1)*(2*x-1),6*x*x-6*x+1]
rows=[]
for i in range(3):
    interval=[mp.mpf(i)/3,mp.mpf(i+1)/3]; r=[]
    for x in xs:
        def wt(t): return mp.exp(sum(a*b for a,b in zip(th,f(t,x))))
        norm=mp.quad(wt,interval)
        r.append([mp.quad(lambda t,j=j:wt(t)*f(t,x)[j],interval)/norm for j in range(1,6)])
    rows.extend([[a-b for a,b in zip(r[j],r[0])] for j in (1,2)])
print(mp.svd(mp.matrix(rows),compute_uv=False))
```

### Infinite-dimensional obstruction

The reported off-path deformation f=t²(1−t)²∏(x−x_i)² is identically zero on all three stationary clock lines and at (t,x)=(1/2,1/3) equals 1/82944, reproduced symbolically. With Ω→Ωe^f and ρ→ρe^(−2f), causal order, Poisson intensity and the finitely specified durations are unchanged pointwise; metric away from the paths differs. Generic conformal changes of this kind also change curvature (the Laplacian/wave operator of the conformal log need not vanish). For finitely many compact piecewise-smooth trajectory images in a spacetime open set of dimension ≥2, their union has empty interior; the complement contains an open ball, so a smooth bump supported there supplies the generic path counterexample. This assumes free physical density and no dense path coverage or independent metric-scale standard. A successful finite basis reconstruction therefore cannot establish arbitrary continuum metric recovery from finitely many path clocks.

## 5. Handoff

Time Matters source revision `8042e316fd88268da5f8646624f7337155e86ede`. The deferred mathematical checks can close the independent-review subtask of issue #45, with its novelty and general D1-077 questions still open. To apply the pencil result to a candidate lattice mechanism, first verify its local isolated conical branch and derivative limits, its finite spectrum and fixed-m analytic momentum globally, and the actual response of the clock observable. The MG10 design is mathematically reproducible under its known-chart finite-parametric assumptions. For any proposed physical clock/volume mechanism, require independent density/scale and phase/gain references and explicit unmodeled covariance and response limits; simulated exact rank and near-nonzero singular values supply no empirical evidence. No issue, registry, release, source protocol or external repository modified by this worker audit.
