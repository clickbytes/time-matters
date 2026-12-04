# Frozen design: readable and persistent basis-symbol records (#8)

Programme #32; depends on the physical-observable conventions of #17.
Core questions ARC-042 and ARC-047. Test readability and persistence under
specified unitary operations; no rule selecting one measurement outcome is
introduced. The quantum formalism, tensor factors, preparations and effects
are inputs. All numerical constants below are test-model choices.

## Hilbert space, copy pulse and storage

Four qubits ordered `(C,A,B,S)`, most significant bit first, hbar=1. Source C
has gap 0.7, registers A,B gaps 1,1.31, auxiliary S gap 1.73. Use the #17
diagonal Hamiltonian with source/probe names permuted:
`H0=sum(a_i*n_i)-sum(J_ij*n_i*n_j)`,
`J_AB=0.057`, `J_AS=0.083`, `J_BS=0.12`, and
`J_Ci=(1/16)*0.7*a_i` for i=A,B,S.

Prepare A=B=0. Source preparations are `0`, `1`, `+ = (0+1)/sqrt(2)` and
the equal incoherent mixture of 0 and 1. S is independently in 0,1 or +.
During the unit-time copy pulse turn off H0 and all storage transitions.
Use `Hcopy=pi/2*n_C*((I-X_A)+(I-X_B))` and `Ucopy=exp(-i*Hcopy)`.
The two controlled flips commute. Include a no-copy control using the identity
instead of Ucopy; all later preparations, storage and decoders are unchanged.

After the pulse evolve for `t=0,0.25,1,4` under either
`H=H0+g*X_C` (source transitions) or
`H=H0+g*(X_A+X_B)` (register transitions), with `g=0,0.001,0.01`.
These are separate modes, not simultaneously active. Preserve both labelled
g=0 controls. The complete grid has 576 physical cases: 4 source preparations,
3 S preparations, 2 copy choices, 2 transition modes, 3 strengths and 4 times.

## Calibration and fixed decoders

Before storage tests, calibrate from the two input symbols 0/1 with the ideal
copy pulse, g=0 and t=0. Equal symbol priors. For each S preparation, register,
description and observable family record both conditional binary output laws.
Choose the maximum-likelihood symbol for each outcome; ties, including an
unseen outcome, decode to 0. Freeze this map before any nonzero storage time.
The same map applies to all times, strengths, modes and no-copy controls.
Do not refit a decoder later. This includes coordinate-bit controls that are
already uninformative at calibration; report that failure openly.

For source 0/1 cases measure each fixed decoder's correct-symbol probability.
For a coherent source do not invent a hidden original classical symbol:
label original-symbol decoding not applicable and use the separately prepared
0/1 conditional channel for that setting. For the mixture, average the two
current 0/1 correct-symbol probabilities at the same storage setting with
equal priors, using the fixed calibration maps; do not average the original
calibration scores. Every conditional channel matches S preparation, copy
choice, mode, g, t, description and observable family. Also report total variation
distance between the conditional binary distributions, which is 1 for disjoint
supports and 0 for no information. A binary decoder's optimal equal-prior
accuracy is `(1+TV)/2`; distinguish that diagnostic from the frozen decoder.

## Separate observables

For each physical case retain:

- Register agreement, probability A=B.
- Original-symbol decoding from each register, on the applicable source cases.
- Agreement with the current source, probabilities A=C and B=C.
- Global purity and the global distinction of the coherent source from its
  corresponding mixture (trace distance); a local loss of contrast is not
  loss of global coherence under a unitary.
- After applying Ucopy inverse alone (identity in the no-copy arm), the
  complex reduced source coherence and X_C expectation. At t=0 this must
  distinguish the copied + preparation from its mixture.
- A separate reversible echo control: undo the entire known storage unitary,
  then undo copying. X_C must return 1 for + and 0 for the mixture. This
  explicitly controlled reversal is not a spacetime causal loop.

For the global coherent/mixture comparison use identical S state, copy choice,
mode, g and t. It measures the full density operators, not a local marginal.
The full-state trace distance must retain its initial value to `1e-10`.
Purity must equal its initial value within `1e-10`, trace must equal one
within `1e-12`, and maximum-entry Hermiticity error must be at most `1e-12`.
Positivity requires minimum eigenvalue at least `-1e-12`. These are numerical
controls, not a collapse theory. Report reduced coherence as `<0|rho_C|1>`
(real and imaginary parts), with `X_C=2*Re(rho_C[0,1])`. Give copy-only inverse
and full echo separate columns; a copy-only inverse at nonzero t is not
required to recover initial coherence, because storage phases remain.

## Five descriptions and the different-observable control

Use identity and the four canonical XOR reference maps from #17. Transport
the density matrix, Hamiltonian, pulse and all physical effects/decoders with
the same permutation. Every physical probability and echo prediction must
agree to `1e-10` across descriptions.

Separately read the new local coordinate bits A and B without transporting
the original register effects. These are different observables; apply their
own pre-storage frozen calibration maps. At reference C, the ideal copied
symbols become A'=B'=0, so local agreement can survive while the original
symbol is unreadable from either local coordinate bit. Check rather than
assume this control on both symbols and all three S preparations.
Record agreement, conditional distributions, TV and frozen-decoder accuracy
for each description and each observable family (physical versus coordinate).
Compare effect matrices to identify observables: identity and some other
descriptions can retain the same effect. Coincident probabilities alone do
not identify two distinct physical observables.

## Acceptance, bounds and independent verification

At g=0 with copying, the diagonal storage Hamiltonian must preserve disjoint
conditional supports and physical decoding to `1e-10`, even when the source
or S is coherent. No-copy can have agreeing registers but no information;
its original-symbol retention bound is not applicable because a record was
never prepared. A failed support/decoder check is a failed result, not fixed
by a new calibration.

For copied basis-symbol preparations the original-symbol failure probability
of each physical register is at most
`min(1,t*t*(sum(abs(g_terms)))**2)+1e-10`, where the sum is g in source mode
and 2g in register mode. Derive this using the interaction-picture norm bound
around diagonal H0. The comparison applies only to initial states in the
relevant correct-record subspace. Also check the analogous leakage from the
initial agreement subspaces, recording the current-source agreement
separately. Do not equate loss of current-source agreement with loss of the
original record. All probabilities use tolerance `1e-10`; pure matrix/unitary
identities and copy-action controls use `1e-12`.

Gate every leakage comparison by the support immediately after the pulse,
separately for the tested projector: initial failure probability must be at
most `1e-12`, checking exact support implied by the frozen preparation. This
is not an extension of the theorem to arbitrary approximately supported
states. Basis-symbol original-record projectors are A=z and B=z;
mixture decoding is their equal conditional average, and coherent-source
original-symbol decoding is not applicable. Agreement projectors are A=B,
A=C and B=C. The no-copy arm always has A=B initially, so that agreement
leakage bound still applies; no-copy original-record retention is ineligible.
Apply the bound only to physical effects, transporting the same projector
in every description. Coordinate observables have separate diagnostics and
no automatic physical-retention verdict.

A uses matrix exponentials/density evolution. B independently constructs the
copy truth table and spectral storage evolution, then verifies fresh tables
without importing A's evolution, reduction, calibration or decision functions.
Cross-worker probabilities, trace distances and purities agree to `1e-10`.
A third worker independently proves the diagonal-support and leakage bounds
and audits physical-observable transport. Seal independent reports before
comparison. No shared new implementation or results before sealing.

Use reproduce.py --out DIR and independent verify.py --data DIR, with an
existing tools/studies.toml recipe. Retain the full case inventory, all failed
checks, fixed calibration tables, raw observables, errors/status and reasons.
Keep the existing replay tolerance `rtol=1e-9, atol=1e-10` distinct from the
scientific checks. At most two attempts; no parameter or threshold changes
after results. A failed mandatory check gives a scoped unresolved result.

The result is a condition for readability and durability, with counterexample
controls. It copies orthogonal symbols in a specified basis, not arbitrary
unknown quantum states, and does not derive unique outcomes. The next
programme package is the analytic locality test #16.
