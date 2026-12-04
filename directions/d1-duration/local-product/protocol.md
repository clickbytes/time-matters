# Frozen design: two mass-linear split steps (#16)

Programme #32, 4 December 2026. Questions D1-077, ARC-065, ARC-046 and
ARC-044. This analytic study tests one specified continuous family, not all
strictly local walks or the locality of spatially varying `U^b`.

## Model and branch

Use the existing repository convention with Pauli X,
`C(x)=exp(-i*x*X)`, `S_+(k)=diag(1,exp(i*k))` and
`S_-(k)=diag(exp(-i*k),1)`. Define
`W_ab=S_+ C(b*m) S_- C(a*m)`, `W_cd=S_+ C(d*m) S_- C(c*m)`
and `U=W_cd W_ab`.
Coefficients a,b,c,d are real nonnegative constants, independent of k and m,
with a+b+c+d=1. Include the boundary faces and vertices of this simplex;
do not infer them from a generic interior argument without justification.
At rest U(0,m)=exp(-i*m*X). Select the regular positive eigenphase continued
from omega(0,m)=m for 0<m<pi. Exclude band collisions and nonsmooth branches.
The rate is omega_m at fixed k; velocity is omega_k.

## Question and exact decision rule

Does any choice in this family admit `omega_m=F(omega_k)` on a nonempty
two-dimensional regular open patch, for a continuously differentiable F?
D1-074 gives Hessian determinant zero
as a necessary condition, and local sufficiency where omega_kk is nonzero.
Derive u=tr(U)/2 and the numerator from D1-082:
`N=(1-u*u)*(u_kk*u_mm-u_km*u_km)
+u*(u_kk*u_m*u_m-2*u_km*u_k*u_m+u_mm*u_k*u_k)`.
On a regular branch N=(1-u*u)^2 det(Hess omega).

Test the D1-082 route: simple complex roots of u=+1 or -1 must have affine
momentum as a function of m on locally simple implicit root branches if N
vanishes identically. Establish real-analytic identity on the connected real
(k,m) plane and the holomorphic continuation in k needed for this implication.
Establish the roots,
simplicity, analytic continuation and identity-theorem step actually used.
A formal low-order expansion or a sampled parameter search is not a family
proof. If a necessary condition gives an obstruction, show it covers every
permitted coefficient tuple, including degenerate coins.

Allowed outcomes are an exactly verified example, an exact exclusion of this
family, or a precise unresolved gap after at most two attempts. An example
must satisfy all frozen assumptions and establish an identity on an open
set, not a few numerical zeros. An exclusion must state its scope and cannot
close D1-077 or a general finite-range question. No parameter tuning, family
extension, or replacement of analytic equality by a numerical tolerance.

## Independent work and controls

A derives the half trace and follows independence of exponential functions.
B independently derives the half trace and studies harmonic growth and
cancellation. Each seals a proof or gap report before reading the other new
derivation. They may read this protocol and prior D1-074, D1-082 and D1-089.
C independently checks unitarity, determinant one, rest normalization and
the small-(k,m) expansion with exact symbolic arithmetic. The coordinator
compares all three and obtains an independent technical review after seals.

Tests verify the exact algebraic identities and the premises of the proof;
numerical examples may be sanity controls only. Use existing registry proof
and evidence conventions, without artificial CSV tables. Document assumptions,
normalization, failed routes and the limits of the result. Full tests and
book/index checks precede the patch release. No change of a hypothesis
principle is authorized. The next programme step is the reviewed #9 proposal.
