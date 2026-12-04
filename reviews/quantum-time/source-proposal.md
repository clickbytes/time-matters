# Source dynamics: a decision brief for #9

Proposal for [#9](https://github.com/clickbytes/time-matters/issues/9) under [programme #32](programme.md), independently [reviewed](source-proposal-review.md), not an adopted postulate. The author decides
whether a source rule enters the hypothesis. The current external field is
still an input. Recommend one bounded operator benchmark before attempting
a spatial gravitational field equation.

## Evidence map

Statuses are established within the stated scope, refuted by a counterexample,
assumed as input, or unresolved. More than one status in a row applies to
different assertions, not to an ambiguous verdict.

| System or requirement | Model and evidence | Status and remaining boundary |
|---|---|---|
| Elementary carrier | D1 single-particle walk; D1-060, D1-065, D1-069, D1-097 | Established: scoped carried-clock identities and responses to a prescribed field. Assumed: how internal energy enters the step. Refuted: exact unconditional agreement across different gaps in that walk. |
| Bound pair | D1 contact models D1-100–102; finite-range continuation D1-126 | Established: the scoped contact computations and redshift under whole-step scaling. Assumed: the field prescription and effective centre ray. Unresolved: certified finite-range continuum factor and refinement order; no reinstated atom bound. |
| Different clocks | D5-012, D5-013 rotors and diagonal four-qubit network | Established: bounded agreement and the tested rank decisions. Refuted: bounded agreement implies a common factor, or coupling defects preserve it. Assumed: the energy-proportional coupling, not a derived universal law. |
| Superposition | Quantum formalism is input; D5-014 joint coherent/mixture and echo controls | Established: joint unitary coherence survives the studied recording/storage operations. Unresolved: source dynamics of a gravitational field and selection of one outcome. A marginal contrast loss does not settle either. |
| Records | D5-014, fixed basis copying and calibrated conditional channels | Established: readability under diagonal storage and the supported leakage bound. Refuted: local agreement alone implies original-symbol information. Assumed: the factors, basis and preparations. |
| Change of reading | D5-007, D5-013, D5-014 | Established: transporting states, dynamics and physical effects preserves predictions. Refuted: every same-numbered coordinate bit is the same physical clock or record. Canonical controls do not assert an exhaustive count at nongeneric couplings. |
| Locality | D1-074, D1-082, D1-089 and the independently proved D1-127 | Established: exact exclusion of the frozen continuous two-split-step family, including boundaries. Unresolved: general finite-range D1-077 and locality of spatially varying U^b. This is not a no-go theorem for every local model. |
| Relativistic reference | Verified Zych–Brukner weak-field internal-energy model; source notes | Assumed as the comparison target: equality of rest, inertial and passive gravitational internal-energy operators. It is not derived by matching one clock shift, and the reference supplies no active source equation. |

These are not all one model. D1 uses a discrete spatial walk and its interacting
pair; the same interaction's continuum limit is distinct from the relativistic
reference. #17 and #8 share a four-qubit diagonal Hamiltonian after relabelling
and fixing lambda=1/16, but #8 adds a controlled copy pulse and noncommuting
storage perturbations. D3's scoped changes of units are another construction.
Agreement across these examples is not a single derived dynamics.

## Two candidate rules

Let E_S and E_P be source and probe energy operators on distinct factors,
and K a real symmetric spatial kernel or a bounded source-position operator.
The following comparisons concern specified finite-dimensional test models,
not a derivation of Einstein dynamics.

| Requirement | Classical density or expectation source | Operator energy coupling |
|---|---|---|
| Definition | An external field from fixed density is prescribed. A self-consistent variant uses the evolving expectation of source density to set the field. | A fixed Hermitian interaction `H_int=-K E_S E_P` acts on the joint source-probe state, with commuting factors or explicitly Hermitian ordering. |
| Source in superposition | An expectation source gives one averaged field. It removes branch-conditioned source-probe correlations at this approximation; it is not equivalent to the full operator model. | Evolution can correlate or entangle source and probe. A reduced probe can lose contrast while joint coherence remains. |
| Reaction on source | A one-way prescribed field has none. A reciprocal self-consistent mean-field model must evolve both source and probe and specify both equations. | Both factors enter the joint Hamiltonian. Diagonal interactions give reciprocal conditional phases; actual source motion also requires a noncommuting kinetic or hopping term. |
| Energy balance | A fixed field conserves probe energy for a time-independent probe Hamiltonian, but omits source work. A self-consistent variational mean-field model can conserve its total energy functional; this must be checked, not assumed to fail. | A fixed time-independent Hermitian total Hamiltonian conserves its total expectation by the commutator identity. Switching the interaction entails work that must be accounted for. |
| Linearity | Evolution in a prescribed field is linear. Closing it through the evolving state's expectation generally makes the state evolution nonlinear; its interpretation and approximation must be explicit. | Joint Schrödinger evolution is linear. Reduced dynamics need not be a closed unitary evolution. |
| Locality | An instantaneous Poisson kernel is a weak-field constraint approximation, not a causal propagation law. | A finite network or instantaneous kernel also does not supply a local causal field. A mediator or a controlled effective limit remains to be specified. |
| Weak field | On a source eigenstate, a suitable mean field can reproduce the same conditional fractional clock shift. This does not establish operator equality on superpositions. | D5-012 gives equal fractional probe shifts when the coupling is proportional to probe energy. Rest energy, inertia and weight still require separate comparison, including binding. |

The operator form is the clearer next benchmark because it keeps the source
state, reaction and correlations in one evolution and extends the tested
D5-012 algebra. It does not repair the unresolved bound-pair inertia, derive
spatial locality, or choose one measurement outcome. The common internal
energy benchmark and its weak-field/slow-motion restrictions are documented
in [the relativity source note](relativity-sources.md), verified against
Zych-Brukner equations 1–4. The [baseline audit](baseline-controls.md) and
[quantum sources](quantum-sources.md) record the other assumptions and reading
depth. Results: [finite-range pair](../../directions/d1-duration/ranged-pair/README.md),
[clock agreement](../../directions/d5-subsystems/clock-agreement/README.md),
[records](../../directions/d5-subsystems/records/README.md) and
[restricted locality](../../directions/d1-duration/local-product/README.md).

## Proposed next protocol, not yet frozen or executed

Use four qubits `(R,S,P0,P1)` where R is a two-site source-position register,
S its internal energy and P0,P1 two co-located probe energies. Set hbar=1,
`E_S=0.7*n_S`, `E_P=n_P0+1.31*n_P1`,
`K(R)=kappa_L*(1-n_R)+kappa_R*n_R`, and
`H=h*X_R+E_S+E_P-K(R)*E_S*E_P`.
Use `(kappa_L,kappa_R)=(0,0)` and `(0,0.01)`, `h=0,0.02` and
times `0,1,10,100`. These dimensionless test parameters are chosen for a
bounded model, not fitted to gravity. The largest conditional source-energy
factor is 0.007; the probe factor is at most 0.0231. There is no continuum,
light-cone or physical-distance claim.

This benchmarks internal-energy increments with the zero levels fixed as
part of the model. It does not model the absolute gravitational mass of a
ground-state body. Adding constant rest energies inside the interaction
changes physical phases and must be specified in a later mass-source model;
it is not merely dropping a constant from the total Hamiltonian. No Newtonian
spatial kernel or value of G is inferred from this two-site test. Evolution
parameter t, tensor factors, quantum rules and the chosen energy levels are
inputs; the benchmark does not derive their existence.

Prepare R and S independently in 0,1,+ and the corresponding equal mixture.
For probe-rate tests prepare one probe in + and the other in 0, in separate
experiments. Add both-probe + and all four 0/1 basis-pair controls for
reciprocal response: seven probe preparations in total. The Cartesian grid
has `4*4*7*2*2*4=1792` cases per evolution model, including repeated labelled
zero-coupling controls. The eventual freeze must retain this inventory.
Compare joint matrix-exponential evolution with an independently implemented
spectral evolution. At h=0, source position and energy eigenstates give
analytic conditional probe frequencies; compare normalized frequencies across
the two probes at `1e-10`. Define `c_i(t)=<1|rho_Pi(t)|0>` and use the
signed ratio `omega_i=-Arg(c_i(1)/c_i(0))` only for these single-frequency
controls, where the model gives `0<omega_i<=1.31<pi`. Thus the t=0 to t=1
increment is unaliased; do not unwrap the sparse later times to estimate a
slope. Normalize by the original gaps `(1,1.31)`, so the fractional shift is
`omega_i/a_i-1`. For superposed or moving sources report complex coherences
at the frozen times; do not assign a scalar frequency to a multi-frequency
marginal or infer a resolved spectrum from these four samples.

Measure source/probe reduced states, phase contrasts, source-position
probabilities, joint purity and source-probe mutual information (total
correlation, not an entanglement witness). Both probe occupations and E_S
commute with the full H: source hopping and interaction energy can exchange,
but there is no transfer of population energy into the probes in this model.
Reaction is probe-dependent source motion and reciprocal conditional phase,
not an unspecified energy-exchange process. Verify
Hermiticity and unitarity at `1e-12`, trace, positivity and constant total
energy at `1e-10`; compare independent probabilities and coherences at
`1e-10`. Check an explicit controlled reversal of the known evolution; it
tests retained global information, not a causal loop or measurement selection.
This echo is an exact joint-unitary control; no mean-field echo is required.
If later added, it must reverse the coupled nonlinear flow itself, not apply
the exact model's inverse to a different approximation.
Compare with (i) a frozen source expectation used as an external-field control
and (ii) a reciprocal variational product-state approximation generated by
the same energy functional. More precisely, write `A=K(R)*E_S`,
`H_S0=h*X_R+E_S`, and let rho_S and rho_P each act on the two associated
qubits. Control (i) evolves rho_S with H_S0 and rho_P with
`(1-Tr(A*rho_S(0)))*E_P`; that external Hamiltonian has no reciprocal response.
In (ii), evolve both density operators with the coupled commutator equations
generated by `H_S0-Tr(E_P*rho_P)*A` and
`(1-Tr(A*rho_S))*E_P`. Its conserved energy functional is
`Tr(H_S0*rho_S)+Tr(E_P*rho_P)-Tr(A*rho_S)*Tr(E_P*rho_P)`, counting the
interaction once. The reconstructed joint state in both expectation controls
is `rho_S(t) tensor rho_P(t)`, with the same initial joint product as the
operator model. Evolve each mixed preparation as its density operator under
the stated equations; do not replace nonlinear density evolution by averaging
pure-state trajectories. These are distinct prescriptions in general.
Energy checks refer to each model's own defined Hamiltonian
or functional, not to an omitted interaction in the external control.

For the proposed mean-field computation use DOP853 with absolute and relative
tolerances `1e-12` and maximum step `1/64`; repeat at `1e-13`, maximum step
`1/128`. Require every reported probability, coherence and energy functional
to change by at most `1e-10`, in addition to the stated norm/positivity tests.
These are convergence diagnostics, not rigorous interval enclosures. An
independent worker checks the variational conservation identity and repeats
the coupled evolution with RK45 at `atol=rtol=1e-13`, maximum step `1/128`,
using independently implemented commutator equations before comparing reports.

For each fixed observable set the diagnostic uncertainty to the maximum of
`1e-10`, the within-method refinement difference and the independent-method
difference. Reject a claim of operationally equivalent source rules on a
tested preparation if that observable differs by more than five times this
uncertainty, with all controls passed; otherwise report compatibility or an
unresolved calculation, not equality for all states. Reject the implementation if mandatory control errors exceed
their thresholds; retain the failed case. Reject a common conditional clock
factor in the h=0, source-position/energy eigenstate controls if the two
normalized probe shifts differ beyond `1e-10` with valid controls. For other
source preparations the scalar-rate test is not applicable unless a single
frequency is independently established. A zero difference at a particular preparation is compatibility
there, not proof for every state. At most two attempts; no tuning parameters
to erase a discrepancy. A successful benchmark permits a separate proposal
for spatial source dynamics; it does not license adoption automatically.

## Possible hypothesis amendment, held for author review

No amendment is needed to run a labelled test model. If the author later
chooses to promote it to a hypothesis assumption, a candidate sentence is:
“In the specified weak-field effective regime, source and probe energies
interact through a Hermitian energy-energy operator; the joint state, including
the source, evolves unitarily.” The kernel, kinetic dynamics, range of validity,
and relation to composite inertial mass must accompany that assumption.
It is a proposal for a separately approved minor release, not text adopted here.

## Scope of other issues

#19 constrains an actually proposed stochastic field component with its stated
spectral and coupling assumptions. This benchmark has no added random field,
so those bounds are not a prerequisite or a direct bound on its deterministic
coupling. Quantum variance of an operator is not by itself the classical
stochastic field specified in #19. Adding noise later requires its own
spectral mapping and source checks.
#30/PR31 concerns consistency of records under loop-closing rules and remains
separate. No loop rule is introduced by an ordinary unitary echo. The earlier
WP9 source brief is preserved as history; this proposal supersedes its next-step
recommendation only within the approved #32 programme.
