# Frozen design: finite-range bound-pair inertia (#14)

Prepared 2026-12-04 under the [approved programme](../../../reviews/quantum-time/programme.md).
No numerical results existed when this protocol was written. Freeze is the
commit containing this file and its independent review. Later changes require
a dated addendum committed before its results; failed checks stay failures.

## Question and references

Does composite rest-energy/inertia disagreement arise from discretization,
the specified interaction, or both? This constrains ARC-041 and ARC-044 through
D1-100..102. A nonunit continuum factor rejects this candidate interaction's
composite equivalence. Convergence to one supports only these test families.
Neither second order nor any result here restores empirical atom bounds.
The reference pack is [baseline-controls](../../../reviews/quantum-time/baseline-controls.md),
[relativity-sources](../../../reviews/quantum-time/relativity-sources.md) and
[quantum-sources](../../../reviews/quantum-time/quantum-sources.md).

## Exact model and normalization

Use units `a0=tau0=hbar=1`, hence limiting one-particle speed one.
`lambda=1,1/2,1/4,1/8,1/16,1/32`, `a=tau=lambda`,
`theta=(0.2,0.4)*lambda`. Two distinguishable walks in the even relative
sector with basis `(++,+-,-+,--)`, relative shifts `s=(0,1,-1,0)`,
centre shifts `v=(1,0,0,-1)` and coin
`C=exp(-i*theta1*X) tensor exp(-i*theta2*X)`.
For integer relative sites j on the centred periodic ring,
`U[j,alpha;l,beta]=exp(-i*(K*v_alpha+phi_j))*C[alpha,beta]`
when `j=l+s_alpha (mod N)`, zero otherwise. The phase is applied after the
shift. `r_j=2*lambda*j`; the factor two is mandatory.
`phi_j=lambda*V(r_j)`, `V(r)=-0.04*B(r/R)`, `R=8,16`,
`B(s)=exp(1-1/(1-s*s))` inside `abs(s)<1` and zero otherwise.
All these inputs are test-model choices from the approved plan, not fits.

Physical total momentum is `P=K/lambda`, energy `E=w/lambda`,
physical inverse inertia `E''(0)=lambda*w''(0)` and
`Q=E(0)*E''(0)=w0*J`, `J=w''(0)` in dimensionless K.
The formal continuum operator from this exact ordering is
`H(P)=P*diag(v)-2i*diag(s)*d/dr+0.2*X1+0.4*X2+V(r)*I`.
Worker C independently derives and checks it, including the algebraic
components where s vanishes, and matches decaying exterior solutions.
Do not replace it with a relativistic bound-body dispersion.

## State selection and validity

At P=0 choose the highest isolated localized eigenphase below
`theta1+theta2` and above the mixed-band top `abs(theta2-theta1)`.
Selection occurs before testing inertia or binding. Binding fraction must be
in `[0.001,0.10]`, J positive; failure means ineligible, never pick another
state to pass. Search phase shifts `edge*(1-f)` with
`f=(0.00001,0.0001,0.001,0.003,0.01,0.03,0.06,0.10)` and retrieve
four closest eigenpairs at each shift. Deduplicate within `1e-10*lambda`;
ambiguous distinct candidates or inability to certify the highest level is
unresolved. Transfer/exterior matching independently checks level selection.
The shift search is candidate generation only. Acceptance additionally needs
a justified complete count of discrete levels between the candidate and the
upper edge (including poles and even-multiplicity roots in matching), or an
equivalent exhaustive spectral argument. Root sign scans alone do not suffice.
At nonzero P determine all signed free bands on the Floquet circle and their
moving edges; do not reuse P=0 edges or the fixed-relative-momentum dispersion.
Use the same selected branch on every momentum and ring. Minimum modulus
overlap for adjacent momenta is 0.95 (normalized states); compare rings by
central embedding and renormalization on their common physical interval.
Report bound-state rms physical separation and binding energy `(edge-w0)/lambda`.

## Three independent implementations

A: sparse ring operator, `N=256/lambda` and `512/lambda`, cap 16384.
At physical momenta `P=+-0.01,+-0.005,+-0.0025`, measure group velocities
`dw/dK=<diag(v)>` and central differences to obtain physical curvature;
multiply by E0 for Q. Richardson-remove the quadratic momentum error:
`R(h)=(4*D(h/2)-D(h))/3`, report the finest extrapolation and
`abs(R(0.005)-R(0.01))` as differentiation error. Report both raw and
extrapolated estimates. Eigensolver normalized residual at most `1e-12`.

B: independently derive the local transfer recurrence, eliminate the two
nonpropagating components, match decaying modes across the finite interaction,
and locate all roots in the selected gap. No import of A's operator, solver
or curvature. Five-point physical energy curvature
`[-E(2h)+16E(h)-30E(0)+16E(-h)-E(-2h)]/(12*h*h)` at
`h=0.005,0.0025,0.00125`, with fourth-order Richardson comparison.
For stencils C(h), use `(16*C(h/2)-C(h))/15`; report the finest extrapolation
and the difference between adjacent extrapolations. For absolute energy
error uE at each point, propagate the absolute stencil coefficients
`(1,16,30,16,1)/(12*h*h)` and then absolute Richardson coefficients
`(16,1)/15`. A matching residual alone is not uE: use a justified root bracket
or a derivative bound. A small successive difference is only an empirical
convergence indicator; retain amplified roundoff/root/integration errors.
Check lambda `1,1/8,1/16,1/32` for R=8,16. Singular elimination,
ambiguous roots or insufficient resolution must be recorded literally.

C: continuum derivation and independent exterior-decay matching, with
integration tolerances `1e-10` then `1e-12`; root tolerances `1e-12` then
`1e-14`; use B's stated momentum grid/energy stencil, but independently written
code. Match through `[-R,R]`, no finite artificial outer boundary. Target
absolute Q uncertainty `1e-7`, also checked by differences between tolerances
and curvature steps. Explain symmetric-step conjugacy/formal expansion
separately; formal splitting is not a spectral convergence theorem.

Workers seal their implementation, own tests and report before reading others'
code or numerical outputs. Only common definitions, protocol and prior
published controls may be shared. Coordinator records comparison afterwards.
When comparing rings centre both at j=0, restrict the larger state to the
smaller ring's signed j coordinates, normalize, and demand overlap at least
0.95. At different refinements use independent level selection; any resampled
overlap is diagnostic only and never replaces the complete count.

## Error budget and required controls

For A retain normalized residual rho and spectral distance delta to other
computed eigenvalues and free-band edges. Require `delta>100*rho`.
That observed distance is diagnostic only until an independent complete
spectral count or justified exclusion bound establishes a lower gap bound.
Use the lower bound in the error estimate, for every used P. The continuum
solver has the same completeness and isolation obligations. If a method cannot
justify level completeness, moving thresholds or a lower gap, report its
numerical estimates as exploratory with status unresolved; do not certify its
error or use it for an order/continuum-offset decision. The study may end with
this explicit execution limit after its two attempts.
The cut defect is `eta=2*norm(psi at the two opposite ring sites)`;
require `eta<=min(1e-10,delta/100)` at every used momentum.
For each normalized eigenvector use conservative velocity uncertainty
`u_v=4*(rho+eta)/delta`; propagate the sum of endpoint velocity errors divided
by `2*h` and Richardson coefficients to Q. Phase uncertainty is `rho+eta`;
include its contribution to Q and E0. Sum this estimate, absolute Q difference
between the rings, and differentiation error; require total `u_Q<=1e-7`.
Missing reliable isolation, tail, tracking, root or error estimate means
unresolved, not an accepted Q. B and C likewise include root/integration and
stencil amplification; roundoff must not be hidden by a small difference.
The two discrete methods must agree within `2e-7` in Q and `1e-8` in E0.

Unit tests use small controls, not this full grid:

- Sparse-step unitarity to `1e-12`; free single-carrier
  `w=acos(cos(K)*cos(theta))`, `J=cot(theta)`.
- Free pair at fixed zero relative momentum:
  `J_fixed=(cot(theta1)+cot(theta2))/4`; minimizing over relative momentum:
  `J_edge=1/(tan(theta1)+tan(theta2))`. These are different preparations.
  Phase checks use `1e-12`, curvature controls `1e-6` absolute with an analytic
  derivative or a stencil whose truncation meets that tolerance.
- A one-site profile reproduces `contact_pair.operator` to `1e-12`.
- Reproduce saved D1-102 row family 0.2:0.4, inverse lambda 1, phi -0.2,
  ring_2N1: rest phase to `1e-9`, Q to `1e-4` (historical stencil accuracy,
  not this study's acceptance accuracy). Keep historical data unchanged.
- B substitution into the original four-component eigen-equations to `1e-10`
  on a small nonsingular control; C free exterior dispersion and matching
  residual to `1e-10`. Each implementer chooses controls before study runs.

## Decisions, failures and artifacts

Report separately `1-Q_lambda`, `Q_cont-Q_lambda` and `1-Q_cont` with errors.
Use lambda `1/8,1/16,1/32` for convergence. Adjacent order is
`log2(abs(delta_i/delta_next))`; propagate intervals using numerator and
denominator error endpoints. Require a constant sign and signal exceeding
five times numerical error. Both order intervals must lie in `[0.8,1.2]`
for first order or `[1.7,2.3]` for second order; otherwise unresolved.
Continuum offset is resolved only when `abs(1-Q_cont)>5e-7`, `u_Q<=1e-7`
and independent lattice convergence succeeds. A first-order result is reported
to the author. All failures and ineligible points stay in tables with reasons.
Classify each R separately. Errors on `Q_cont-Q_lambda` add their absolute
uncertainties, including the shared continuum error in both adjacent ratios
(interval bounds are conservative). A continuum offset below threshold means
unresolved within this accuracy, not proof of equality to one. No family-wide
verdict is inferred when either R is unresolved or the ranges disagree.
No larger rings or expanded model grids: after at most two attempts unresolved
requirements receive an execution-limit report.

Generate with `reproduce.py --out DIR`; independent `verify.py --data DIR`
uses fresh tables. Store parameters, raw estimates, errors, checks, status and
decision reason. Replay file tolerance is the existing check interface's
separate `atol=1e-10, rtol=1e-9` for floating columns (counts and keys exact).
Do not silently relax this tolerance to pass a replay.
The registry claim and tools/studies.toml entry are coordinator-owned.
Interpretation as falling assumes the D1-102 ray prescription, and does not
verify packet motion in a spatially varying field or locality of `U^b`.
