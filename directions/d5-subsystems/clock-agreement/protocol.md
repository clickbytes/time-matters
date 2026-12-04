# Frozen design: bounded agreement and common factors (#17)

Programme #32, 4 December 2026. Core questions ARC-047, ARC-065 and principle
4. This protocol separates D1-004 path-length clocks from D5-004 quantum
readings. A bounded agreement result is not a derivation of a universal time
law. Inputs below are test choices from the approved programme, with explicit
operational details fixed before calculation.

## A. Classical rotors

Three free unit-inertia rotors have nominal energies `E0=(1,2,4)`, actual
kinetic energies `T_i=E0_i*(1+s_i*epsilon)` and zero potential. Use
`epsilon=0,0.01,0.1,0.25`, times `t=0.25,1,2,4`, and patterns
`s=(1,1,1)` and `s=(-1,0,1)` separately. The unwrapped angle is
`q_i(t)=sqrt(2*T_i)*t`; the calibrated path-length reading is
`tau_i=abs(q_i(t))/sqrt(2*E0_i)`. No modulo reduction of rotor angle.

Use the actual hypotheses of D1-004: `T_min=T_i>0`,
`DeltaE=abs(T_i-E0_i)<=T_min/2`. Let `x=DeltaE/T_min` and
`b_i(t)=(x/2+4*(sqrt(2)-5/4)*x*x)*t`. Check every individual bound and
every pair `abs(tau_i-tau_j)<=b_i+b_j+1e-12`. A failed assumption is
ineligible, not a counterexample to the theorem. A failed bound with valid
assumptions is reported literally. Separately construct, for each s, the
4-by-3 matrix of calibrated rates `tau_i/t`, rows epsilon and columns clock.
Times repeat the same rate and are not separate physical conditions.
The individual comparison is `abs(tau_i-t)<=b_i+1e-12`. Cross-worker readings
and bounds must agree to `1e-12` absolute.

Turning-point control: a unit-frequency, unit-mass harmonic oscillator with
true energy 1, nominal energy 1.01, `q=sqrt(2)*cos(t)`,
`T=sin(t)^2`, `V=cos(t)^2`. Every tested interval starts at t=0 and therefore
has `T_min=0`. Record the failed D1-004 assumption; do not evaluate or claim
its bound there. The oscillator control is not a free rotor.

## B. Three probes and a source in a four-qubit network

Use hbar=1, bit order `(probe0,probe1,probe2,S)` with the first bit most
significant, gaps `a=(1,1.31,1.73,0.7)` and the existing convention
`H=sum(a_i*n_i)-sum(J_ij*n_i*n_j)`. Probe-probe couplings
`(J01,J02,J12)=(0.057,0.083,0.12)` and
`J_iS=lambda*a_i*a_S`, `lambda=0,1/64,1/16`.
No gravitational dynamics or motion is inferred from this diagonal model.

Freeze four preparation/control variants:

1. Standard: source in 1, other probes in 0.
2. Source-ground: source in 0, other probes in 0.
3. Single-probe defect: source in 1, only `J_0S` doubled; all other inputs fixed.
4. Uniform scale: standard preparation, entire H multiplied by 2, including
   every gap and every coupling; reference calibration remains the original a.

Measure each physical probe i in a separate experiment, prepared in `|+>`;
the other probes retain their specified ground states. The source is not an
extra co-located probe for the rate-rank test. All four degrees of freedom
are retained in every evolution and every change of reading.

Five canonical descriptions: identity and each of the four involutions
`z'_k=z_k`, `z'_i=z_i XOR z_k` for i not k. With permutation matrix P taking
old components into the new coordinates, transport `H'=P H P^dagger`,
`psi'=P psi`, `M'=P M P^dagger`, including preparation, physical probe
transition and population effects. D5-004 gives these representatives; its
generic exact count need not apply to a nongeneric control such as lambda=0.
We compare these five descriptions, not count every admissible reading there.

For every probe, variant, lambda and description compute its physical
frequency both as the energy difference between the specified physical basis
states and from phase evolution. Use time samples `0,0.01,...,1`, the complex
transition coherence, continuous phase unwrapping and its slope. Compare to
`1e-10` absolute; coherence magnitude must stay within `1e-12` of 1/2.
Use a documented sign convention so the excitation frequency is positive.
Check transported population/coherence predictions against the original to
`1e-12`, and unitary evolution norm to `1e-12`.

As a different-clock control, at the same transformed background compare
flipping the coordinate bit with the same index while other new bits stay
fixed. When that bit is the reference, this flips all four original clocks.
Compute this transition's signed energy difference and its phase independently
on the same time grid. Explicitly label it a collective transition, never a
failure of covariance for the transported probe. Relative reading with a
different reference has the corresponding ordinary local probe transition.
Precisely: start at `u=P*z0`, the mapped physical probe-ground endpoint; the
other endpoint is `v=u XOR e_i`. Prepare `(ket(u)+ket(v))/sqrt(2)` and use
signed frequency `E'(v)-E'(u)` without assuming the mapped bit begins at 0.
Compare coordinate and physical frequencies: a difference above `1e-8` is
resolved; at most `1e-10` is numerically compatible; between is unresolved.
Clock identity is determined by the transported transition, not by an
accidental equality of frequencies.

For each variant and description build a 3-by-3 matrix, rows lambda and
columns physical probe, containing `omega_i/a_i`. Use rates including the
baseline 1, not just the shifts (a rank-one matrix of shifts can conceal
probe-dependent coefficients). Record the same diagnostic for coordinate-bit
transitions separately; these need not be the same physical clocks.

## Rank decisions and failure handling

For every nonzero rate matrix compute `sigma2/sigma1` using SVD, invariant to
one common normalization. Ratio at most `1e-10` means compatible with rank one;
at least `1e-6` means resolved incompatibility; between means unresolved.
If sigma1 is zero, a matrix contains a nonfinite value, or a required
operational/phase control fails, its physical conclusion is unresolved.
The independent implementation must agree on every physical and coordinate
frequency to `1e-10`, and on normalized singular-value ratios to `1e-12`.
Failures are scoped: a physical preparation, transport or frequency failure
invalidates the physical matrix using that row; a coordinate-control-only
failure invalidates its different-clock comparison and coordinate matrix,
not an otherwise independently verified physical matrix. A failed rotor
comparison invalidates that bound result; no missing case is replaced.
Bounded agreement and a rank-one common factor are separate fields and
separate claims. No generic universality follows from these examples.

## Independent work and artifacts

A implements path/phase evolution and generates the full tables. B derives
the rotor law and diagonal energy differences independently and recomputes
phase evolution with an independently written method. Neither reads the
other new implementation/results until sealing its own report. They may use
the common protocol, D1-001/004 and D5-001/004/012 definitions and source pack.
A third worker reviews assumptions and transformed physical observables.

Use `reproduce.py --out DIR`, `verify.py --data DIR`, the existing context/check
recipe, and English documentation. Keep all parameters, raw frequencies,
phase differences, bound/assumption checks, matrix ratios, status and reasons.
Replay tolerance is the existing `rtol=1e-9, atol=1e-10`; it is separate from
the above scientific thresholds. Verification runs on fresh tables and rejects
missing rows and unsupported verdicts. Ordinary unit tests use small controls;
the complete table reproduction is separate. At most two attempts; no tuning
of gaps, coupling grid, rank thresholds or preparations after results.

Acceptance: every frozen case is retained, independently checked frequencies
meet their tolerances, transport checks pass, and the final map distinguishes
bounded agreement, exact/common-factor compatibility and different-clock
counterexamples. Failed cases remain explicit. This fixes the physical-record
transport conventions used next in #8; unique outcomes remain outside scope.
