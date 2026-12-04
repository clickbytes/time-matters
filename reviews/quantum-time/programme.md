# Quantum clocks, composites and Einstein equivalence

Approved programme of 4 December 2026; execution record for
[#32](https://github.com/clickbytes/time-matters/issues/32).
Baseline: `1f63730aa3ad9a9a362de0740b79c64f5e3c5d26`, main, release 0.10.62,
clean checkout, repository identity check PASS. The aim is reproducible
decisions, counterexamples or explicit execution limits, not an assumed
universal theory. Existing questions ARC-040/041/042/044/046/047/065 apply.

## Completion and handover

All four bounded studies have an independently checked result or a documented execution boundary, with their own releases 0.10.63–0.10.66. The [source proposal](source-proposal.md) compares their scope and specifies one next benchmark without adopting a new law. The unresolved finite-range certificates and general locality problem remain open. No unique-outcome mechanism, universal field equation or atom bound was obtained by combining the examples. PR31/#30 and the other #24 packages were not incorporated.

## Queue and ownership

| Order | Package | State | Protocol / dependency |
|---|---|---|---|
| 1 | [#14](https://github.com/clickbytes/time-matters/issues/14), extended pair | D1-126: execution limit, 0.10.63; question open | [Study](../../directions/d1-duration/ranged-pair/README.md), [protocol](../../directions/d1-duration/ranged-pair/protocol.md) |
| 2 | [#17](https://github.com/clickbytes/time-matters/issues/17), clock agreement | D5-013: independently verified, 0.10.64 | [Protocol](../../directions/d5-subsystems/clock-agreement/protocol.md) |
| 3 | [#8](https://github.com/clickbytes/time-matters/issues/8), records | D5-014: independently verified, 0.10.65 | [Study](../../directions/d5-subsystems/records/README.md), #17 controls passed |
| 4 | [#16](https://github.com/clickbytes/time-matters/issues/16), bounded locality test | D1-127: exact family exclusion, 0.10.66 | [Study](../../directions/d1-duration/local-product/README.md), general D1-077 open |
| 5 | [#9](https://github.com/clickbytes/time-matters/issues/9), source proposal | Reviewed proposal ready, 0.10.66 | [Decision brief](source-proposal.md), [review](source-proposal-review.md); author decides adoption |

The coordinator owns issues, queue, frozen protocols, exact worker file lists,
claim IDs, branches, merges and releases. Up to three workers work inside one
package: implementation, independent replication, and a separate derivation
or literature task. Default worker model: gpt-6.2-sol. Briefs contain the issue,
protocol, closed file list, checking command and completion criterion, without
conversation history. Replicators seal their work before reading implementation
or results. Workers do not commit, push or edit issues. They run only their own
tests with `OPENBLAS_NUM_THREADS=1`. No branch switch while workers run.
Each package has at most two attempts; an unresolved package then gets an
explicit block report, while independent packages may continue.

Shared documentation goes through main; D1 work uses `d1-duration` and
`d1/ranged-pair` or `d1/local-product`, D5 work uses `d5-subsystems` and
`d5/clock-agreement` or `d5/records`. The coordinator alone integrates.
PR [#31](https://github.com/clickbytes/time-matters/pull/31), associated with
#30, remains separate: do not merge it or reuse its D1-123..125 IDs.
Other #24 packages retain their states, especially blocked WP4/#19.
This approved programme supersedes only the order of WP14..17 and permits
continuing the next independent package after a documented limit.

## 1. Baseline

Read issues #14, #17, #8, #16, #9, #24, #30, #32 and current comments;
inspect checkout, branches and open PRs; record plan in #32 and cross-link
packages. Reconcile TODO and #24 to the single queue above, preserving other
work. Acceptance: one queue entry per action and no overwritten active work.

## 2. Shared source and assumption pack

Use the [relativity](relativity-sources.md), [quantum](quantum-sources.md)
and [baseline controls](baseline-controls.md) notes. Every dependency needs a
source or an explicit assumption. Verify relevant full text of Zych and Brukner
(arXiv:1502.00971), especially the same internal energy in rest, inertial and
gravitational mass. Mark depth of reading for quantum reference frames and
curved-background walks. Keep three references separate: a relativistic
internal-energy system, the continuum limit of the chosen interacting pair,
and the discrete walk. Continuous does not imply relativistic.
Audit D3-006 cosmological conditions and the actual scope of two-band exclusions.

## 3–5. Extended pair (#14)

Preserve the positive-frequency, even-separation sector of D1-101. Set
`a=lambda*a0`, `tau=lambda*tau0`, gaps `lambda*(0.2,0.4)`,
`lambda=1,1/2,1/4,1/8,1/16,1/32`, `r_j=2*a*j` and
`phi_j=-lambda*0.04*B(r_j/R)`, `R/a0=8,16`, where
`B(s)=exp(1-1/(1-s*s))` for `abs(s)<1`, otherwise zero.
These are test models, never fitted to a desired answer.
Select the highest isolated localized level below the two-positive-band
threshold and above mixed bands; require positive inertia and binding fraction
in `[0.001,0.10]`. Ineligible states are not replaced by convenient ones.

Measure rest phase `w0`, curvature `J=w''(0)`, `Q=w0*J`, binding and pair size,
plus independently derived `Q_cont`. Worker A uses sparse rings
`N=256/lambda,512/lambda` (cap 16384), predetermined subthreshold shifts,
branch overlap at least 0.95, velocity differences at physical momenta
`+-0.01,+-0.005,+-0.0025`, and Richardson control. Absolute target error in Q
is `1e-7`, including volume, differentiation, residual and isolation.
Worker B independently matches a transfer recurrence through the interaction,
uses five-point energy differences, checks lambda `1,1/8,1/16,1/32` for both
ranges, and imports neither A's operator nor curvature. Ambiguous level
selection or singular elimination is a failed check.
Worker C derives the same step's continuum limit and matches exterior decaying
solutions, target `1e-7`; a symmetric-splitting expansion is not a proof of
spectral convergence. Controls: unitarity, single carrier, both normalized free
pair curvatures, contact recovery and one saved D1-102 result.

Independent discrete methods must agree within `2e-7` in Q and `1e-8` in
physical rest energy `w0/lambda`. All used states pass isolation, tail and
tracking. Separately report `1-Q_lambda`, `Q_cont-Q_lambda`, `1-Q_cont`.
Use only the three finest meshes for order: same sign, signal above five times
numerical error, both adjacent order intervals inside `[0.8,1.2]` (first) or
`[1.7,2.3]` (second); otherwise unresolved. Resolve continuum offset only if
`abs(1-Q_cont)>5e-7`, required accuracy and independently confirmed convergence.
First order is reported to the author; second order does not reinstate atom
bounds. Falling remains conditional on the centre ray approximation of D1-102;
no full packet in a varying field is claimed. Product: decision tables, scoped
claims, study note, reproducible release, or explicit execution-limit report.

## 6. Clock agreement (#17)

Freeze a separate protocol. Part A: free rotors with nominal energies `(1,2,4)`,
actual `T_i=E0_i*(1+s_i*epsilon)`, epsilon `0,0.01,0.1,0.25`, times
`0.25,1,2,4`, common `s=(1,1,1)` and differential `s=(-1,0,1)`.
Check pairwise agreement against sums of D1-004 errors and separately the rank
of calibrated rate matrices. An oscillator turning point violates assumptions.
Part B: probe gaps `(1,1.31,1.73)`, source gap `0.7`, probe couplings
`(0.057,0.083,0.12)`, `J_iS=lambda*a_i*a_S`, lambda `0,1/64,1/16`.
Controls: ground-state source, doubling only one probe coupling, uniform scaling
of the entire Hamiltonian. Compare the five canonical D5-004 readings; compute
every frequency both from energy differences and phase evolution. Transport
the physical probe and its observable together; a collective transition is a
different clock. Normalized singular-value ratios `sigma2/sigma1<=1e-10`
support rank one, `>=1e-6` resolve failure, otherwise unresolved. Agreement
within errors and an exact common time factor are distinct conclusions.

## 7. Records (#8)

Freeze a protocol after #17 definitions. Four qubits C,A,B,S: copy orthogonal
symbols 0/1 into blank A,B by two controlled flips, storage dynamics off during
the unit-time pulse `H_copy=pi/2*P_C*((I-X_A)+(I-X_B))`.
Then switch on diagonal storage. Source preparations: 0,1, balanced coherent
superposition and its incoherent mixture; S: 0,1,balanced superposition.
Include no-copy control; add source or register transitions `g=0,0.001,0.01`
at times `0,0.25,1,4`. Fix the decoder from 0/1 calibration before storage.
Measure register agreement, information about the original symbol, agreement
with the current source, and global coherence separately. Transported physical
observables preserve probabilities; local bits in another split need not
identify the original symbol. Check disjoint conditional supports at g=0 and
loss bounded by `min(1,t*t*(sum(abs(g)))**2)` to `1e-10` with transitions.
Undo copying and measure coherence to distinguish superposition from mixture.
This copies basis symbols, not arbitrary quantum states, and selects no unique
measurement outcome. Product: durability/readability conditions and controls.

## 8. Bounded analytic locality test (#16)

Freeze the product of two existing split steps with angles `a*m,b*m,c*m,d*m`,
nonnegative constants independent of momentum and mass, `a+b+c+d=1`.
Use the regular branch from positive rest phase, excluding collisions and
failures of D1-074. Two independent derivations: A uses independence of
exponentials, B harmonic growth/cancellation. Derive half trace and zero Hessian
determinant condition and test D1-082 complex branch-point route. Third worker
checks unitarity, determinant, zero-momentum normalization and small mass
expansion symbolically. Allowed outcomes: exact example, exact family exclusion,
or explicit gap after two attempts. Sampling and numerical zero are not proofs.
D1-077 and locality of spatially varying `U^b` remain broader open questions.

## 9. Source decision brief (#9)

Independent review of a synthesis matrix: elementary system, bound pair,
different clocks, superposition, record, reading changes, locality. Mark each
cell established within scope, refuted by counterexample, assumed, or unresolved;
identify different test models. Compare classical density/expectation sourcing
with operator coupling of source and probe energies for superposition,
backreaction, energy balance, linearity, locality and weak-field limit.
Recommend a bounded operator benchmark linked to D5-012, give a draft next
protocol and rejection condition. Any hypothesis change remains a proposal.
#19 constrains an actually proposed random field component only; #30 concerns
record consistency and loop-closing rules separately. Neither agreement among
examples nor decoherence proves universality or outcome selection.

## 10. Reproduction, release and handover

Use existing `reproduce.py --out DIR`, independent `verify.py --data DIR`,
`tools/studies.toml`, `context` and `check`; no orchestration framework.
Store parameters, results, errors, status and reasons for every case, including
failed cases. Verify freshly reproduced tables. Analytical proofs use registry,
proof and tests without artificial CSVs. Replay tolerances differ from physical
decision thresholds. Full `uv run pytest` before every commit; `build.py --check`
before every push; registry validation and full offline book before release;
repo-check before commits and GitHub writes. Check remote commit, tag and CI.
Release each settled study independently. Update queue, decision index,
documentation and next-iteration handover. Completion means all four studies
have verified outcomes or documented execution limits, reproducible artifacts,
and a source proposal ready for the author. Reports to the author are in Polish;
repository and issues are English. No threshold/grid expansion after results,
no full expensive study in unit tests, no scientific novelty claim from a single
unsuccessful literature search.
