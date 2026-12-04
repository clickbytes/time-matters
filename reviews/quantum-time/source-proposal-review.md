# Independent review of the #9 source proposal

Reviewed [issue #9](https://github.com/clickbytes/time-matters/issues/9),
[programme #32, step 9](programme.md), and the draft intended for
[the source decision brief](source-proposal.md). Links in this review
assume its final publication beside that brief in `reviews/quantum-time`.
No model was run and no postulate was adopted.

**Disposition: the synthesis passes. Clarify the observable and frequency
rules before freezing the proposed experiment.** The two-site operator
model is a reasonable scoped test of source-position response and
branch-conditioned clock phases. It is not a new field law, a model of
energy transfer into the probe gaps, or a route to unique outcomes.

## What survives review

- The evidence map correctly distinguishes the elementary walk,
  the interacting pair, and the quantum-clock and record controls
  from the weak-field relativistic benchmark. D1-126 is an execution
  limit rather than evidence for a continuum factor or discretization
  order. D1-127 excludes its frozen family only. D5-013 is a comparison
  of transported physical clocks with deliberately different coordinate
  transitions. D5-014 controls preservation of record information and
  global coherence, not outcome selection. The statuses agree with
  [the D1 registry](../../registry/d1.toml) and
  [the D5 registry](../../registry/d5.toml).
- A prescribed self-independent field has no reciprocal response.
  The specified reciprocal expectation closure is nonlinear as a
  coupled state equation but can conserve its variational energy.
  The gradients of the stated functional with respect to the two
  reduced densities are exactly the two stated effective Hamiltonians.
  Differentiating the functional therefore gives the sum of two
  traces of each Hamiltonian against its own commutator with its
  density, which vanish. The interaction is counted once. This
  checks the analytic conservation identity for the proposal, not
  numerical conservation over the proposed time grid.
- The operator model can give reciprocal conditional phases at zero
  hopping. To change the chosen source-position population requires a
  term that fails to commute with that population, supplied here by
  `h X_R`. A controlled comparison with the same hopping and zero
  coupling separates ordinary coherent hopping from probe-dependent
  response. The two-site interaction does not provide a causal field
  or demonstrate how the source produces a spatial potential.
- The offsets are fixed internal-energy increments, not absolute
  masses. Adding rest-energy constants inside the interaction changes
  its physics. Agreement of fractional clock shifts does not match
  rest, inertial and passive gravitational operators, and the scoped
  [Zych–Brukner comparison](relativity-sources.md) does not give an
  active source equation.
- The four-by-four source preparation inventory, seven probe
  preparations and the coupling/hopping/time choices give 1,792
  cases per model as stated. The fixed-grid model comparisons, method
  refinement and five-times-indicator decision are suitable as
  **numerical diagnostics of selected observables**, not certified
  enclosures or rejections for untested states. Failed controls must
  remain unresolved for the affected comparison. The amendment is
  properly separated as an author decision, and the #19 and #30
  limitations are appropriate.

## Clarifications needed before a protocol freeze

1. **Declare the frequency observable and use only a supported estimate.**
   In the zero-hopping source-position and source-energy eigenstate
   controls, the relevant gap is `omega_i = a_i (1 - K E_S)`.
   Compare `omega_i/a_i` with the original uncoupled gap as
   calibration. If using phase as the numerical check, fix a signed
   coherence convention and use the ratio between times zero and
   one, where the model's single probe-band phase advance is below
   pi. Cross-check against the energy difference. Do not unwrap
   phase across the wide later gaps as though those snapshots were
   a uniform fast-sampled series. The four times are appropriate
   for comparing complex snapshots, not for estimating a
   multi-frequency marginal spectrum. Any reported conditional
   frequencies outside the single-rate controls need an explicit
   spectral construction or a separately frozen, justified time
   grid. Otherwise leave the scalar frequency inapplicable.
2. **Name what is conserved and what reacts.** In this model both
   `E_S` (internal source energy) and `E_P` commute with the
   total operator Hamiltonian. Changes in the source hopping energy
   can balance changes in the interaction energy; this does not
   transfer energy between probe occupation levels or give a
   dynamical field-energy ledger. State this beside the reaction
   claim so that 'energy balance' is not read as a demonstration of
   energy exchange with a propagating field. Compare source-position
   probabilities at nonzero hopping across different probe
   basis-energy preparations, with the matched zero-coupling
   control, to operationalize the proposed response.
3. **Fix comparison objects for the non-joint controls.** Use the
   product of the evolved source and probe density operators when
   defining model-wide observables for the two controls. The mixed
   preparation in the nonlinear closure is one mixed input density
   evolved by the stated equations, not an average of trajectories
   obtained by replacing it with a pure-state decomposition.
   Global mutual information detects total correlations, not
   entanglement by itself. Specify which raw probabilities,
   components of complex coherences, and global quantities enter
   the five-times-indicator test and how to treat failed checks.
   For any additionally reported mean-field reversal, reverse the
   coupled flow (and report its own error), rather than invoking a
   state-independent adjoint. The stated exact joint echo need not
   be extended to mean field.

These are pre-freeze specifications, not requests to enlarge the proposed
grid or run it now. An explicit entanglement witness and an absolute
error enclosure would be useful only if a later claim required them.
No release or hypothesis wording depends on those optional follow-ups.

## Final disposition after revision

**PASS. The revised brief is ready for the author's decision.** The
frequency check uses the signed, unaliased phase increment from time
zero to one only in the single-frequency eigenstate controls, with
the original gaps as calibration. The later samples are not used to
infer a general spectrum. The brief now states which occupations are
conserved and what the source-position response does and does not
show. It defines the expectation models' joint product outputs and
mixed-density evolution, distinguishes mutual information from an
entanglement witness, and limits the required echo to the exact joint
unitary. The five-times rule remains a scoped diagnostic conditional
on valid controls, not evidence of equality when unresolved.

This sign-off approves the decision brief as a proposal. It does not
freeze or execute the protocol, adopt an amendment, or infer a new
source law.
