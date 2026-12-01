# Claims and evidence

Generated from the [claim registry](../registry). Use the permanent ID to link to a record.

| direction | assumed | derived | reproduced | computed | reported | open | answered | refuted | withdrawn | total |
|---|---|---|---|---|---|---|---|---|---|---|
| core |  | 1 | 1 |  |  | 6 |  |  |  | 8 |
| d1 | 4 | 26 | 1 | 25 |  | 6 | 8 |  |  | 70 |
| d3 | 1 | 9 | 1 |  | 1 |  | 1 | 1 | 1 | 15 |
| d4 | 2 | 5 | 3 |  | 2 | 1 |  |  |  | 13 |
| d5 | 2 | 12 | 2 | 2 |  | 1 | 3 |  |  | 22 |
| all | 9 | 53 | 8 | 27 | 3 | 14 | 12 | 1 | 1 | 128 |

## CORE

### ARC-026

**One-parameter family of boosts** · theorem · derived · novelty known · since 0.5

The transformations x' = g (x - v t), t' = g (t - K v x) with g = (1 - K v^2)^(-1/2) reduce to Galilei for K = 0, preserve x^2 - t^2/K for K > 0, and compose velocities as (u + v)/(1 + K u v).

Exact symbolic check. That these are the only linear transformations compatible with homogeneity, isotropy and the relativity principle is Ignatowski's theorem; it is cited, not re-derived here.

Source · 0.5 section 4, Model C

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-026.md) · [test_ignatowski_family](../tests/test_symbolic.py)

### ARC-034

**Weak-field clock relations** · computation · reproduced · novelty known · since 0.2

Compton frequencies (electron 1.24e20 Hz, proton and neutron 2.27e23 Hz), fractional shifts g dh / c^2 (1.09e-19 per mm, 1.09e-13 per km) and the clock profile exponent (v/c)^2 = 5.38e-7 for a flat rotation curve at 220 km/s.

Source · 0.1-0.2 Iterations 1 and 2; Can flat galactic rotation curves be described?

[Record](../registry/archive.toml) · [test_compton_frequency](../tests/test_reference.py) · [test_height_shift](../tests/test_reference.py) · [test_flat_rotation_exponent](../tests/test_reference.py)

### ARC-040

**Full geometry and dynamics of general relativity** · question · open · novelty unknown · since 0.3

Recover lapse, shift, spatial metric, the constraint algebra and propagating vacuum degrees of freedom from relations, with the full light deflection.

Source · 0.3 sections 7-9; Synthesis, open direction 11

[Record](../registry/archive.toml)

### ARC-041

**Equivalence principle, mass, charge and spin** · question · open · novelty unknown · since 0.5

Explain why inertial and gravitational mass coincide and where mass, charge and spin of persistent excitations come from.

In the D1-007 walk the mass of an excitation is the strength of the coin that binds its two directions of motion, and the rate of the processes it carries is the expectation of that coin's generator (D1-060). The strength is an input there: the question where it comes from stays open.

Source · 0.5 sections 2 and 8; 0.7 Iteration 7

[Record](../registry/archive.toml)

### ARC-042

**Quantum rules, the CHSH bound and single outcomes** · question · open · novelty unknown · since 0.5

Derive interference, the probability rule, composition of subsystems and the bound 2 sqrt 2 from independently justified rules, or state quantumness as an assumption of the branch.

Source · 0.5 section 6; 0.7 Quantum mechanics: two competing branches

[Record](../registry/archive.toml)

### ARC-043

**Thermodynamic arrow of time** · question · open · novelty unknown · since 0.3

Find the mechanism of the asymmetry of records; reversible entanglement and revivals of coherence do not supply it.

Still open. D1-049 adds one negative fact: the set of states of a unitary history is the same for the history and for its reverse, so the direction of time is not a function of that set.

Source · 0.3 section 3; 0.5 section 7

[Record](../registry/archive.toml)

### ARC-044

**A prediction not put in by hand** · question · open · novelty unknown · since 0.2

Derive a dimensionless, representation-independent prediction that distinguishes a concrete HRCM realisation from GR and quantum mechanics and could refute it.

Source · 0.2 postulate 10; Synthesis, open direction 12

[Record](../registry/archive.toml)

### ARC-046

**A universal limiting speed** · question · open · novelty unknown · since 0.5

Explain why different kinds of excitation share the same limiting speed and full Lorentz symmetry.

Still open. ARC-030 shows that two wave sectors on one lattice have different speeds. D1-043 gives the walk form: the limiting speed of an excitation of the D1-007 walk is the cosine of its gap, so different gaps have different limiting speeds. D1-047 asks whether any walk avoids this. D1-044 uses a relativity requirement for one excitation as an assumption (D1-042) and does not explain it.

Source · 0.5 section 4; 0.7 Iteration 6

[Record](../registry/archive.toml)

## D1

### ARC-003

**Configuration space with metric, potential and energy** · assumption · assumed · novelty known · since 0.5

Timeless mechanics starts from a configuration space with a positive kinetic metric, a potential V and a fixed total energy E; only the order of configurations along a path is given.

Source · 0.5 section 2, Model A; 0.7 Iteration 2

[Record](../registry/archive.toml)

### ARC-023

**Duration reconstructed from a path** · theorem · derived · novelty known · since 0.5

Jacobi's principle contains no time variable, yet dt = dl / sqrt(2(E - V)) recovers the oscillator period 2 pi sqrt(m/k), and the result does not depend on how the path is labelled.

The oscillator period is an exact symbolic check; independence of the labelling is checked numerically.

Assumes [ARC-003](#arc-003)

Source · 0.5 section 2, Model A

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-023.md) · [test_oscillator_period_without_a_time_variable](../tests/test_jacobi.py) · [test_jacobi_time_ignores_how_the_path_is_labelled](../tests/test_jacobi.py) · [test_jacobi_quarter_period_of_oscillator](../tests/test_symbolic.py)

### ARC-024

**Coupled state and binding share one dynamics** · computation · reproduced · novelty reformulation · since 0.7

In the pair x, b with V = K/2 (b - b0)^2 + 2 kappa b x^2 + mu omega0^2 x^2, the state changes the binding and the binding changes the frequency of the state; the reported run (E = 0.1345, b in 0.77012-0.81708, max deviation 0.08223) is reproduced and Jacobi time is recovered from the path to about 2e-11.

Recovered initial data: x = 0.3, x' = 0.2, b = b0, b' = 0, horizon T = 40.

Assumes [ARC-003](#arc-003)

Source · 0.7 Iteration 3

[Record](../registry/archive.toml) · [test_reported_run](../tests/test_jacobi.py) · [test_time_is_recovered_from_the_path_alone](../tests/test_jacobi.py) · [test_binding_pair_equations_of_motion](../tests/test_symbolic.py)

### D1-001

**Rate of a subsystem clock** · theorem · derived · novelty reformulation · since 0.8.3

A subsystem that reads a duration from its own path by Jacobi's formula, with its own potential and a fixed nominal energy E0, runs at the rate (1 + (E0 - E)/T)^(-1/2) relative to the Jacobi time of the whole, where T is its kinetic energy and E its true energy. The rate is 1 + (E - E0)/(2T) up to less than 0.66 ((E - E0)/T)^2 when |E - E0| <= T/2. The reading does not exist where the subsystem's potential reaches E0.

An identity that follows directly from the definitions. It replaces the original conjecture of D1, which was its first-order form.

Assumes [ARC-003](#arc-003)

Source · Review session of 2026-12-01

[Record](../registry/d1.toml) · [Proof](../proofs/D1-001.md) · [test_rate_identity_on_the_coupled_pair](../tests/test_subclocks.py) · [test_subsystem_reading_fails_near_turning_points_of_the_pair](../tests/test_subclocks.py)

### D1-002

**An oscillator is a square-root clock** · theorem · derived · novelty new · since 0.8.3

A harmonic oscillator that reads its own Jacobi time with a nominal energy (1 + eps) times its true energy, eps >= 0, undercounts each period by the fraction (2/pi) arctan(sqrt(eps)), which is (2/pi) sqrt(eps) to leading order. A body in free motion undercounts by 1 - (1 + eps)^(-1/2), which is eps/2 to leading order. For eps < 0 the oscillator's reading does not exist near its turning points.

Concerns the reading of duration from the length of the path, not the counting of periods; the period of a harmonic oscillator does not depend on its energy. Literature search of 2026-12-01 (relational mechanics and ephemeris time: Barbour; Anderson, arXiv:1209.1266 and gr-qc/0511068): the question of which clocks are good is discussed there in words, and this formula was not found. It is an elementary integral and may exist elsewhere.

Assumes [ARC-003](#arc-003), [D1-001](#d1-001)

Source · Review session of 2026-12-01

[Record](../registry/d1.toml) · [Proof](../proofs/D1-002.md) · [test_oscillator_clock_loses_the_square_root_of_the_mismatch](../tests/test_subclocks.py) · [test_clock_in_free_motion_loses_half_the_mismatch](../tests/test_subclocks.py) · [test_square_root_clock_is_far_worse_for_small_mismatch](../tests/test_subclocks.py) · [test_reading_is_undefined_when_the_energy_is_underestimated](../tests/test_subclocks.py)

### D1-003

**Which subsystems are good clocks** · question · answered · novelty unknown · since 0.8.3

Find a condition on a subsystem and on its way of reading time (length of its path, or count of its periods) under which its duration agrees with the Jacobi time of the whole to first order in the energy it exchanges with the rest, with an explicit bound.

Answered in 0.9.4 by D1-004 and D1-005, with D1-006 as an example. Read from the length of its path, a subsystem is a good clock when its kinetic energy stays away from zero and its energy exchange is small compared with it. Read by counting periods, it is a good clock when its period is insensitive to its energy. The two readings rank clocks differently.

Assumes [D1-001](#d1-001)

Source · Review session of 2026-12-01

[Record](../registry/d1.toml)

### D1-004

**A clock read from the length of its path: when it is good** · theorem · derived · novelty new · since 0.9.4

If the kinetic energy of a subsystem stays above T_min and its energy stays within dE <= T_min / 2 of the nominal value, the duration it reads from the length of its path differs from the true one by at most [dE / (2 T_min) + 0.66 (dE / T_min)^2] t. The first term is attained by free motion and cannot be improved.

A direct corollary of D1-001. Not found in the literature search recorded at D1-002; elementary.

Assumes [D1-001](#d1-001), [D1-002](#d1-002)

Source · D1 task 2

[Record](../registry/d1.toml) · [Proof](../proofs/D1-004.md) · [test_path_length_bound_holds_for_free_motion](../tests/test_good_clocks.py) · [test_path_length_bound_is_sharp_to_first_order](../tests/test_good_clocks.py) · [test_path_length_bound_needs_kinetic_energy_away_from_zero](../tests/test_good_clocks.py) · [test_path_length_bound_on_the_coupled_pair](../tests/test_good_clocks.py)

### D1-005

**A clock that counts its periods: when it is good** · theorem · derived · novelty known · since 0.9.4

A periodic subsystem that counts its periods and credits each with the nominal period runs at the rate P(E0) / P(E), which is 1 - (d ln P / dE)(E - E0) to first order. A harmonic oscillator is exact at every energy; a body moving freely round a ring reads the same as from the length of its path; a pendulum has d ln P / dE = 1 / (8 omega0^2) at small energy.

Isochronism as the criterion for a good pendulum clock is classical horology. Recorded because it completes the answer to D1-003.

Assumes [ARC-003](#arc-003)

Source · D1 task 2

[Record](../registry/d1.toml) · [Proof](../proofs/D1-005.md) · [test_harmonic_oscillator_counts_periods_correctly_at_any_energy](../tests/test_good_clocks.py) · [test_rotor_reads_the_same_either_way](../tests/test_good_clocks.py) · [test_pendulum_is_not_isochronous](../tests/test_good_clocks.py)

### D1-006

**The coupled pair as a clock, read both ways** · computation · computed · novelty new · since 0.9.4

In the coupled pair of ARC-024 over a duration of 400, the state subsystem counting its periods and crediting each with the period at the nominal binding runs slow by 0.57 %. Read from the length of its path with its initial energy, it has no reading on about 1.3 % of the trajectory. The counting clock is slow although the oscillator is harmonic, because the binding weakens when the oscillator is far out and so lengthens the period; the mean binding alone accounts for about half of the effect.

A property of this model, of no interest outside it: it shows that isochronism protects a counting clock against changes of its energy, but not against changes of its potential caused by the rest.

Assumes [ARC-024](#arc-024), [D1-005](#d1-005)

Source · D1 task 3

[Record](../registry/d1.toml) · [test_coupled_pair_counted_periods_run_slow](../tests/test_good_clocks.py) · [test_subsystem_reading_fails_near_turning_points_of_the_pair](../tests/test_subclocks.py)

### D1-007

**Phase and survival experiment** · assumption · assumed · novelty reformulation · since 0.10.1

Prepare a direction spinor and one parent state s. Apply a translation-invariant unitary walk with internal generator G, either inside the gap rotation (A) or as a separate unitary per step (B). Project onto the parent once at readout and sum over direction. The star instance has one zero-energy parent coupled equally to product levels in a symmetric flat band.

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/phase-survival/README.md)

### D1-008

**When does the phase rate predict survival in motion?** · question · answered · novelty unknown · since 0.10.1

Do rest survival and stable propagation fix moving survival? Under which coupling and spectral conditions does the phase prediction extend through the first half-survival time?

D1-009 supplies a counterexample to identifiability. D1-010 bounds the full curve in A. D1-011 establishes the lifetime limit for a flat star bath and exhibits a failure when the bath is held fixed.

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml)

### D1-009

**Two unitary extensions agree at rest and separate after two steps** · theorem · derived · novelty unknown · since 0.10.1

Both models have identical uncoupled propagation and rest survival at every step. At step two A gives cos(k)^2 P0(2) + sin(k)^2, whereas B gives P0(2).

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-009.md) · [test_parent_detector_against_full_unitaries](../tests/test_survival.py)

### D1-010

**Finite-time bound for survival inferred from phase** · theorem · derived · novelty unknown · since 0.10.1

For the gap-coupled walk, the probability error of P0(nD) is bounded by the spectral average in the proof. At fixed nonzero momentum and spectral support within h of the central gap, it is O(h) uniformly on n <= C/h. The result extends by averaging to the stated position-inclusive packet detector.

Assumes [D1-007](#d1-007), [D1-009](#d1-009)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-010.md) · [test_finite_time_certificate_and_narrow_band](../tests/test_survival.py)

### D1-011

**Weak-coupling limit through the first half-survival time** · theorem · derived · novelty unknown · since 0.10.1

For the gap-coupled flat star, the moving-to-rest half-survival ratio tends to the reciprocal free-phase derivative at fixed momentum when level spacing divided by the resonance scale vanishes. The independent channel has ratio one. At fixed even level count sufficiently weak coupling precludes a rest half-crossing.

Assumes [D1-007](#d1-007), [D1-009](#d1-009), [D1-010](#d1-010)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-011.md) · [test_weak_coupling_on_lifetime_scale_and_fixed_bath_obstruction](../tests/test_survival.py)

### D1-012

**Finite-width phase and survival comparisons** · computation · computed · novelty unknown · since 0.10.1

For the 22 specified finite runs the maximum absolute walk-to-phase curve discrepancy stays below 0.00434. At k=0.28, 320 products and g=0.014 the walk, phase prediction and matched Dirac control give half-survival ratios of 1.39973, 1.39528 and 1.37211.

Assumes [D1-007](#d1-007), [D1-010](#d1-010)

[Record](../registry/d1.toml) · [test_reproduce_all_saved_rows](../tests/test_survival.py) · [Study](../directions/d1-duration/phase-survival/results.csv)

### D1-013

**An independent criterion for coupling the product channel to motion** · question · answered · novelty unknown · since 0.10.1

Can an independently measurable property of the product sector distinguish gap coupling from step-independent internal evolution before observing moving-parent survival?

D1-014 distinguishes the two D1-007 couplings by a resolved beat. D1-015 identifies sufficient rest data for parent prediction and an exact ambiguity when mode differences coincide. Dense spectra at finite resolution remain open in D1-017.

Assumes [D1-007](#d1-007), [D1-009](#d1-009)

[Record](../registry/d1.toml)

### D1-014

**Contraction of a resolved spectral spacing selects the coupling** · theorem · derived · novelty unknown · since 0.10.2

For two labelled internal modes with rest angles in (0,pi/2) on the same branch at 0<abs(k)<pi/2, the positive gap-coupled spacing is smaller than cos(k) times the rest spacing. Independent coupling preserves the rest spacing. Common phase offsets cancel.

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-014.md) · [test_beat_from_eigenvalue_ratios_with_common_phase](../tests/test_spectroscopy.py) · [test_finite_resolution_accepts_both_or_neither_when_appropriate](../tests/test_spectroscopy.py)

### D1-015

**Parent weights from rest survival and their ambiguity at repeated gaps** · theorem · derived · novelty unknown · since 0.10.2

For m>=3 known modes with positive weights and distinct pair-difference cosines different from one, 1+m(m-1)/2 exact consecutive rest samples starting at zero fix all parent weights. At three equally spaced shifts two parents can have the same lines and full rest curve, with gap-coupled moving survival differing by 1/18 at step three.

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-015.md) · [test_known_support_recovers_parent_then_predicts_unseen_steps](../tests/test_spectroscopy.py) · [test_reflected_parent_exact_counterexample](../tests/test_spectroscopy.py)

### D1-016

**Synthetic selection and held-out moving survival** · computation · computed · novelty unknown · since 0.10.2

Eight ideal four-mode runs select the generating coupling using resolved spacings. Rest-inferred weights predict 48 held-out steps per run to absolute probability error below 1e-12. Using the alternative coupling gives a maximum error above 0.08 in every run.

Assumes [D1-007](#d1-007), [D1-014](#d1-014), [D1-015](#d1-015)

[Record](../registry/d1.toml) · [test_reproduce_mode_selection_and_held_out_probabilities](../tests/test_spectroscopy.py) · [Study](../directions/d1-duration/mode-spectroscopy/results.csv)

### D1-017

**Survival inference with unresolved modes** · question · open · novelty unknown · since 0.10.2

For finite spectral resolution and a finite rest observation window, how large is the range of moving survival curves consistent with calibration in a dense product spectrum, through the first half-survival time?

D1-018 and D1-020 treat narrow support and tails. D1-022 to D1-024 bound benchmark ambiguity, certify an upper crossing and cost a finite-count calibration. D1-025 to D1-027 constrain the same seven-band diameter to 1 through 127 steps. D1-028 explains alternating saturation. D1-029 exhibits a 12-step separation for the distinct finite-count record. D1-030 evaluates one moving readout across all 63 count-compatible candidates. D1-031 compares the two fixed designs on independent calibration records. D1-032 tests joint counts at fixed cost. D1-033 finds a calibration that excludes the true off-grid crossing. D1-034 and D1-035 enclose the continuous deformation family for seed 11026. Transfer of the enclosure and readout systematics remain open.

Assumes [D1-010](#d1-010), [D1-011](#d1-011), [D1-014](#d1-014), [D1-015](#d1-015)

[Record](../registry/d1.toml)

### D1-018

**Moving survival envelope from unresolved rest samples** · theorem · derived · novelty unknown · since 0.10.3

For gap coupling and support within h of the central angle, consecutive rest readings with error epsilon yield a pointwise probability interval of radius epsilon + h^2 r(1-r) + 2h/abs(sin k) + n h^2/abs(tan k), within the calibrated window. Its crossings enclose the first half-survival time when both exist.

Assumes [D1-007](#d1-007), [D1-010](#d1-010)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-018.md) · [test_unresolved_spectra_and_bounded_readout_errors](../tests/test_survival_interval.py) · [test_rest_and_window_boundary](../tests/test_survival_interval.py)

### D1-019

**Half-survival interval in a single unresolved bin** · computation · computed · novelty unknown · since 0.10.3

For the specified 301-level uniform spectrum, alternating rest errors and momentum 0.45, the certified first crossing interval is 496 to 572 steps, and the directly computed crossing is 532.

Assumes [D1-018](#d1-018)

[Record](../registry/d1.toml) · [test_unresolved_spectra_and_bounded_readout_errors](../tests/test_survival_interval.py) · [Study](../directions/d1-duration/unresolved-survival.md)

### D1-020

**Survival certificates with bounded tail weight** · theorem · derived · novelty unknown · since 0.10.4

For gap coupling the unresolved finite-data survival interval extends to spectra with at most eta weight outside the calibrated bin. Tail propagation adds at most 4 eta and interpolation adds at most 2 eta (2-eta). For a dense weak flat star, h=a^beta with 1/2<beta<1 permits vanishing structural error through times O(1/a) with vanishing tail caps.

Assumes [D1-010](#d1-010), [D1-011](#d1-011), [D1-018](#d1-018)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-020.md) · [test_far_tail_and_real_rest_samples](../tests/test_survival_tail.py)

### D1-021

**Tail-calibrated flat-star crossing experiment** · computation · computed · novelty unknown · since 0.10.4

In the specified 1024-level star at g=0.003, tail cap 0.027 gives crossing bounds 3416 and 10476 around direct step 5644. At g=0.014 the upper envelope does not cross by step 623 although the direct curve crosses at 266.

Assumes [D1-020](#d1-020)

[Record](../registry/d1.toml) · [test_star_crossing_certificates](../tests/test_survival_tail.py) · [Study](../directions/d1-duration/spectral-tails.md)

### D1-022

**Translated preparations with the same rest calibration** · computation · computed · novelty unknown · since 0.10.5

Translations of the 1024-level moderate-coupling benchmark by +/-0.002 preserve all rest probabilities and obey the same 0.068 tail cap, with first crossings at 265 and 268. For a separate two-line pair one crosses at 521 and the other stays above half through 623.

Assumes [D1-007](#d1-007), [D1-021](#d1-021)

[Record](../registry/d1.toml) · [test_ambiguity_multiband_and_finite_counts](../tests/test_survival_bands.py) · [Study](../directions/d1-duration/finite-counts/README.md)

### D1-023

**Multiband enclosure with an optional centred phase remainder** · theorem · derived · novelty unknown · since 0.10.5

Cumulative tail caps bound the average fibre error by summation of its radial increments. Centring the convex phase remainder changes neither the reference return norm nor the required data. Squaring amplitude intervals gives simultaneous moving survival bounds when the calibration bounds hold simultaneously.

Assumes [D1-010](#d1-010), [D1-018](#d1-018), [D1-020](#d1-020)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-023.md) · [test_band_enclosures_hold_for_asymmetric_spectra](../tests/test_survival_bands.py)

### D1-024

**Finite-count design for the 266-step crossing** · computation · computed · novelty unknown · since 0.10.5

The original calibration yields crossing bounds 101 to 592. Seven radial bands at the same per-reading precision yield 194 to 381. A benchmark design with 10,810,000 independent preparations suffices for width at most 250 steps at 95 percent simultaneous confidence under the stated assumptions.

Assumes [D1-021](#d1-021), [D1-023](#d1-023)

[Record](../registry/d1.toml) · [test_ambiguity_multiband_and_finite_counts](../tests/test_survival_bands.py) · [Study](../directions/d1-duration/finite-counts/README.md)

### D1-025

**One-step ambiguity under the full seven-band observation** · computation · computed · novelty unknown · since 0.10.6

Opposite translations of 0.00005 preserve every rest probability and all six rounded tail observations of the benchmark. Their moving crossings are 267 and 266.

Assumes [D1-022](#d1-022), [D1-024](#d1-024)

[Record](../registry/d1.toml) · [test_pair_benchmark](../tests/test_survival_kernel.py) · [Study](../directions/d1-duration/pair-certificate/README.md)

### D1-026

**Continuous pair-kernel enclosure from rest and radial observations** · theorem · derived · novelty unknown · since 0.10.6

Signed moving survival is bounded by the expectation of a rest-cosine and tail majorant plus a shell-weighted continuous interpolation correction.

Assumes [D1-007](#d1-007), [D1-023](#d1-023)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-026.md) · [test_pair_bounds_at_edges_and_between_nodes](../tests/test_survival_kernel.py)

### D1-027

**Tighter bounds and count design under the seven-band calibration** · computation · computed · novelty unknown · since 0.10.6

The fixed-data interval is 220 to 347. At 5205000 independent preparations the benchmark design gives width at most 240 with probability at least 0.95.

Assumes [D1-024](#d1-024), [D1-026](#d1-026)

[Record](../registry/d1.toml) · [test_pair_benchmark](../tests/test_survival_kernel.py) · [Study](../directions/d1-duration/pair-certificate/README.md)

### D1-028

**Rest probabilities under alternating saturated errors** · theorem · derived · novelty unknown · since 0.10.7

For shifts in [-H,H] with H at most pi/2, an alternating saturated rest record bounds each compatible rest displacement at position j in a block of L+1 by 2(2 sin H)^L divided by binomial(L,j).

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-028.md) · [test_difference_multiplier](../tests/test_spectral_witnesses.py)

### D1-029

**Two count-compatible spectra separated by twelve moving steps** · computation · computed · novelty unknown · since 0.10.7

In the seeded D1-027 count record two positive spectra pass all rest and tail intervals with first crossings at 259 and 271. A step-265 readout with 26249 independent preparations suffices to discriminate these two simple hypotheses at error at most 5 percent each.

Assumes [D1-007](#d1-007), [D1-024](#d1-024), [D1-027](#d1-027)

[Record](../registry/d1.toml) · [test_spectral_witness_search](../tests/test_spectral_witnesses.py) · [Study](../directions/d1-duration/spectral-witnesses/README.md)

### D1-030

**Moving-readout resolution across the finite candidate family** · computation · computed · novelty unknown · since 0.10.9

For all 63 D1-029 candidates and 26249 independent moving trials, an equal-tail 95 percent acceptance rule yields a nonempty crossing interval of width at most six at step 265 with worst-case probability 0.0956 and median 0.3433. Among steps 0 through 623, step 538 maximises the worst case at 0.2878.

Assumes [D1-007](#d1-007), [D1-027](#d1-027), [D1-029](#d1-029)

[Record](../registry/d1.toml) · [test_count_partition_against_individual_outcomes](../tests/test_moving_readout.py) · [test_full_family_and_saved_results](../tests/test_moving_readout.py) · [Study](../directions/d1-duration/moving-readout/README.md)

### D1-031

**Transfer of the moving readout across calibration records** · computation · computed · novelty unknown · since 0.10.10

At fixed budget and nominal generator, step 538 improves worst-case six-step resolution over step 265 on 67 of 100 independent calibration seeds, with zero ties and median paired gain 2.56 percentage points.

Assumes [D1-027](#d1-027), [D1-029](#d1-029), [D1-030](#d1-030)

[Record](../registry/d1.toml) · [test_transfer_and_discovery_control](../tests/test_calibration_transfer.py) · [Study](../directions/d1-duration/calibration-transfer/README.md)

### D1-032

**Joint moving counts at two steps versus a calibration-selected single step** · computation · computed · novelty unknown · since 0.10.11

Splitting 26249 independent trials between steps 265 and 538 with a rectangular joint acceptance rule improves worst-case width-six success on 53 of 100 fresh calibration records, with no ties. The exact 95 percent interval on win frequency includes one half.

Assumes [D1-029](#d1-029), [D1-030](#d1-030), [D1-031](#d1-031)

[Record](../registry/d1.toml) · [test_joint_inversion_against_individual_counts](../tests/test_split_readout.py) · [test_split_against_calibration_selected_step](../tests/test_split_readout.py) · [Study](../directions/d1-duration/split-readout/README.md)

### D1-033

**End-to-end crossing coverage between inference grid points** · computation · computed · novelty unknown · since 0.10.12

At six specified off-grid sources with 30 calibrations each, mean crossing coverage is 90.50 percent versus 96.33 percent at matched grid controls. For seed 11026 the true spectrum passes calibration and crosses at 318, while all six accepted grid candidates cross between 320 and 328.

Assumes [D1-029](#d1-029), [D1-030](#d1-030), [D1-032](#d1-032)

[Record](../registry/d1.toml) · [test_calibration_excludes_crossing_despite_compatible_source](../tests/test_off_grid.py) · [test_saved_controlled_comparison](../tests/test_off_grid.py) · [Study](../directions/d1-duration/off-grid/README.md)

### D1-034

**Survival bounds throughout a continuous spectral deformation cell** · theorem · derived · novelty unknown · since 0.10.13

For shell-preserving warp affine within a cell and normalised affine tilt weights, rest and gap-walk survival are enclosed by corner extrema with a second-order warp interpolation error and a one-sided tilt mixing correction. Tail extrema occur at tilt endpoints.

Assumes [D1-007](#d1-007), [D1-029](#d1-029)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-034.md) · [test_continuous_cells_enclose_interiors](../tests/test_continuous_cells.py)

### D1-035

**Attained continuous-family crossing bounds for calibration 11026** · computation · computed · novelty unknown · since 0.10.13

Continuous cell enclosure yields crossings bounded by 316 and 328 with both endpoints witnessed. The true crossing 318 is covered with probability 98.93 percent after independent moving counts for this fixed record and source.

Assumes [D1-033](#d1-033), [D1-034](#d1-034)

[Record](../registry/d1.toml) · [test_continuous_extrema_and_moving_readout](../tests/test_continuous_cells.py) · [Study](../directions/d1-duration/continuous-cells/README.md)

### D1-036

**Two coupling predictions on the same unresolved calibration** · computation · computed · novelty unknown · since 0.10.14

For simulated calibration 11026, model A at step 265 gives probability within 0.472 to 0.675 using D1-026 over compatible spectral measures, while model B gives 0.335 to 0.374 from the rest reading. The seed source crosses at 318 in model A and 165 in B.

Assumes [D1-007](#d1-007), [D1-009](#d1-009), [D1-026](#d1-026), [D1-035](#d1-035)

[Record](../registry/d1.toml) · [test_independent_reconstruction_and_model_separation](../tests/test_coupling_review.py) · [Study](../directions/d1-duration/coupling-review/README.md)

### D1-037

**Moving coupling discrimination with finite clock resolution** · computation · computed · novelty unknown · since 0.10.15

For seven benchmark sources and eight fresh calibrations each, the two bias-expanded count prediction bands at 26249 moving trials are disjoint on all 56 records for a clock window of 265 plus or minus 12. They overlap on all 56 for a window of plus or minus 24.

Assumes [D1-009](#d1-009), [D1-024](#d1-024), [D1-026](#d1-026), [D1-036](#d1-036)

[Record](../registry/d1.toml) · [test_decision_with_overlap_and_inconclusive_counts](../tests/test_clock_window.py) · [test_saved_window_design](../tests/test_clock_window.py) · [Study](../directions/d1-duration/clock-window/README.md)

### D1-038

**Moving coupling discrimination with an independently calibrated trigger** · computation · computed · novelty unknown · since 0.10.16

For a simulated stationary oscillator trigger shared by rest and motion, the bias-expanded count bands at label 265 separate on 39 of 56 fresh calibrations at 26249 moving trials and on none at 1000. Both negative-warp benchmark sources at warp -0.29 have overlapping count bands on all eight calibrations each.

Assumes [D1-009](#d1-009), [D1-024](#d1-024), [D1-026](#d1-026), [D1-037](#d1-037)

[Record](../registry/d1.toml) · [test_trigger_validation_and_clamped_readout](../tests/test_oscillator_clock.py) · [test_saved_oscillator_comparison](../tests/test_oscillator_clock.py) · [Study](../directions/d1-duration/oscillator-clock/README.md)

### D1-039

**Moving model discrimination using the measured trigger distribution** · computation · computed · novelty unknown · since 0.10.17

At label 265 the delay-weighted count bands at 26249 moving trials are disjoint on all 56 D1-038 records, resolving the 17 previous overlaps, and on all 56 fresh calibrations with independent clock logs. At 1000 trials every pair overlaps in both cohorts.

Assumes [D1-038](#d1-038), [D1-040](#d1-040)

[Record](../registry/d1.toml) · [test_paired_and_heldout_weighted_predictions](../tests/test_weighted_trigger.py) · [Study](../directions/d1-duration/weighted-trigger/README.md)

### D1-040

**A return bound for uncertain trigger weights** · theorem · derived · novelty unknown · since 0.10.17

In the D1-007 walks a one-step change in the return probability is bounded by twice the parent mean absolute spectral shift. Simultaneous bounds on finite delay bins and overflow therefore control the difference between true and reference clock averages, and give a delay-weighted pair-kernel enclosure.

Assumes [D1-007](#d1-007), [D1-023](#d1-023), [D1-026](#d1-026)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-040.md) · [test_timing_allowance_for_asymmetric_delays_and_unbounded_overflow](../tests/test_weighted_trigger.py) · [test_common_trigger_convolves_both_kernels_and_clamps_at_preparation](../tests/test_survival_kernel.py) · [Study](../directions/d1-duration/weighted-trigger/README.md)

### D1-041

**Does a requirement fix how the internal generator enters the step?** · question · answered · novelty unknown · since 0.10.18

D1-007 assumes two couplings of the internal generator to motion, and D1-009 shows that rest data cannot tell them apart. Is there a requirement, stated before any moving measurement, that fixes the coupling?

Answered in 0.10.18 within the two-parameter family spanned by the two couplings. D1-044 shows that the relativity requirement D1-042 holds only for gap coupling, and that the independent coupling gives the carried process absolute time while its carrier has a finite limiting speed. D1-042 is an assumption: no principle of HYPOTHESIS.md implies it (ARC-046, ARC-041). Couplings outside the family are not covered.

Assumes [D1-007](#d1-007), [D1-009](#d1-009)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-042

**Relativity of one excitation and the processes it carries** · assumption · assumed · novelty known · since 0.10.18

The descriptions in which an excitation of the D1-007 walk has different velocities are related by the boosts of ARC-026 with a single constant K. The limiting speed of the excitation is the same in each of them. An internal process of the excitation is a clock at rest in the description that moves with its group velocity.

The relativity principle in Ignatowski's form, applied to one kind of excitation. The first two sentences make K the inverse square of the limiting speed, and by ARC-026 a clock moving at speed v then runs at sqrt(1 - K v^2). The principles of HYPOTHESIS.md do not imply this assumption. It is stated for one gap: by D1-043 different gaps have different limiting speeds, so it cannot hold for two of them with one constant (D1-047). D1-059 is a second assumption that selects the same coupling (D1-061).

Assumes [ARC-026](#arc-026), [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-043

**The gap-coupled rate is the Lorentz rate of the excitation's own limiting speed** · theorem · derived · novelty reformulation · since 0.10.18

For a gap theta in (0, pi/2) and abs(k) < pi/2 the free D1-007 step has the group velocity v = sin(k) cos(theta) / sin(omega), with supremum cos(theta), and its phase rate D = d omega / d theta of D1-010 equals sqrt(1 - v^2 / cos(theta)^2) = cos(k) sqrt(1 - v^2). In the variables E = sin(omega) / cos(k), P = tan(k), m = sin(theta) the dispersion relation is E^2 - P^2 = m^2, with D = m / E and v / cos(theta) = P / E. The same holds for every step made of one conditional shift and one special unitary coin C, with cos(theta) = abs(C11). By D1-011 the limiting moving-to-rest half-survival ratio of the gap-coupled star is the Lorentz factor for the limiting speed cos(theta), which exceeds the Lorentz factor for one site per step by 1 / cos(k).

The variables E and P, and the boosts that are linear in them, are those of Bibeau-Delisle, Bisio, D'Ariano, Perinotti and Tosini (arXiv:1310.6760), who set internal degrees of freedom aside. A maximal speed that depends on the mass is known for Dirac automata (D'Ariano, arXiv:1012.0756, arXiv:1211.2479). In the continuum the rate of proper time is the derivative of the energy with respect to the mass. Literature search of 2026-12-01: the reading of d omega / d theta as the rate of a carried process and its closed form in the group velocity were not found for a walk. Both follow from the published dispersion relation in two lines.

Assumes [D1-007](#d1-007), [D1-010](#d1-010), [D1-011](#d1-011)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-043.md) · [test_phase_rate_is_the_relativity_rate_for_the_limiting_speed](../tests/test_dilation.py) · [test_every_gap_lies_on_a_mass_shell_that_deformed_boosts_preserve](../tests/test_dilation.py) · [test_any_special_unitary_coin_has_the_same_dispersion](../tests/test_dilation.py) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-044

**In the family spanned by the two couplings, relativity selects gap coupling** · theorem · derived · novelty reformulation · since 0.10.18

Let an internal eigenvalue x enter the step as exp(-i b x) W(k, theta + a x) with real a and b; (a, b) = (1, 0) is gap coupling and (0, 1) the independent coupling. The rest return equals P0(n) for every parent, direction spinor and step exactly for (a, b) in {(1, 0), (-1, 0), (0, 1), (0, -1)}. The first-order phase rates of the two branches are b + a D and b - a D. Their moduli equal sqrt(1 - K v^2) for all k and one constant K >= 0 exactly in two cases: b = 0, abs(a) = 1 with K = 1 / cos(theta)^2, and a = 0, abs(b) = 1 with K = 0. Under D1-042 only the first remains. The quasi-energies of an eigenvalue x lie on a hyperbola E^2 - P^2 = const exactly when sin(b x) = 0.

Known content stated for a walk: dilation is universal when internal energy enters the mass (Zych and Brukner, arXiv:1502.00971; D5-012), and a covariant interaction enters the mass operator (Bakamjian and Thomas, Phys. Rev. 92, 1300, 1953). The statement concerns this family only. Couplings through the momentum origin or the coin axis, couplings that do not commute with G, and nonlinear dependence on G are not covered. The rates are first-order; D1-010 and D1-011 turn the gap-coupled rate into statements about survival. The parameters a and b label the family and are fixed by the requirement, not fitted. D1-061 extends the rest statement to couplings through any operator on the direction register placed after the coin, and D1-060 reads the rates as expectations of the coupling operator.

Assumes [ARC-026](#arc-026), [D1-007](#d1-007), [D1-009](#d1-009), [D1-042](#d1-042), [D1-043](#d1-043)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-044.md) · [test_family_step_against_full_matrices](../tests/test_dilation.py) · [test_rest_return_fixes_the_two_couplings_and_their_mirrors](../tests/test_dilation.py) · [test_only_gap_coupling_gives_the_carried_clock_the_relativity_rate](../tests/test_dilation.py) · [test_only_a_vanishing_step_phase_keeps_the_mass_shell](../tests/test_dilation.py) · [test_worldline_rate_does_not_depend_on_the_momentum_assignment](../tests/test_dilation.py) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-045

**Finite-star half-survival times follow the excitation's own Lorentz factor** · computation · computed · novelty new · since 0.10.18

For the 1024-level star with coupling 0.014, gap 0.3 and momenta 0.12, 0.28, 0.45, 0.80 and 1.20 the interpolated moving-to-rest half-survival ratio of gap coupling exceeds (1 - v^2 / cos(theta)^2)^(-1/2) by 0.08 to 0.51 percent, and exceeds (1 - v^2)^(-1/2) by 0.8, 4.4, 11.6, 44.3 and 177.4 percent. The independent coupling has ratio one. For eight members of the family at momentum 0.45 the ratios of both branches agree with the inverse moduli of the rates of D1-044 within 0.46 percent.

Numbers for one synthetic source of this repository, of no interest outside it. They illustrate D1-043 and D1-044 at finite coupling and do not test them beyond that source. The excess over the own factor belongs to the preparation at one momentum: at one quasi-energy it is 0.02 percent at momentum 0.45 (D1-056).

Assumes [D1-011](#d1-011), [D1-043](#d1-043), [D1-044](#d1-044)

[Record](../registry/d1.toml) · [test_saved_tables_and_headline_numbers](../tests/test_dilation.py) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-046

**What storage-ring muon lifetimes would allow for the gap of such a walk** · computation · computed · novelty reformulation · since 0.10.18

If the rest energy of a muon set the gap of a gap-coupled D1-007 walk, and its speed were measured against the one-site-per-step speed of gapless excitations, agreement of its lifetime with the Lorentz factor 29.33 to 2e-3 would require a gap below 2.154e-3, that is a step below 1.34e-26 s and a spacing below 4.0e-18 m. The independent coupling predicts no lengthening and misses the same measurement by a factor of 29.

A conditional illustration. A walk on a line is not a model of a muon, and the Lorentz factor is taken from the group velocity; taking it from the momentum changes the bound by a factor of order one. The measured values are quoted from the abstract of Bailey et al., Nature 268, 301 (1977), and not recomputed. Bounds on the spacing of quantum cellular automata from data on Lorentz violation are published and far stronger (Mlodinow and Brun, arXiv:2506.20136; framework of Coleman and Glashow, arXiv:hep-ph/9812418); they were not applied here.

Assumes [D1-043](#d1-043), [D1-044](#d1-044)

[Record](../registry/d1.toml) · [test_storage_ring_bound](../tests/test_dilation.py) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-047

**A limiting speed that does not depend on the gap** · question · open · novelty unknown · since 0.10.18

In the D1-007 walk, and in every walk made of one conditional shift and one special unitary coin, the limiting speed of an excitation is the cosine of its rest phase (D1-043). Is there a unitary walk with a finite direction register in which excitations of different rest phases share one limiting speed, so that D1-042 can hold for all of them with one constant?

The walk form of ARC-046; ARC-030 is the corresponding statement for lattice waves. First steps: the dispersion relations of split-step walks and of walks with a larger direction register. The uniqueness results for Dirac automata (Bisio, D'Ariano and Tosini, arXiv:1212.2839) may already answer it and have not been checked.

Assumes [D1-042](#d1-042), [D1-043](#d1-043)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-048

**Is time only a convention?** · question · answered · novelty unknown · since 0.10.19

Time may not exist as something of its own, and may be only a convention of description with no clock at its root. Which statements about time are fixed by a convention, and which are facts about the relations between processes?

Closed in 0.10.22. On 2026-12-01 the author set aside the position that time does not exist (D1-064). The walk does not refute that position: the description without succession has the same predictions. The question which statements are conventions is answered for one history of a closed quantum system by D1-049, D1-050, D1-054 and D1-055, as follows. D1-049: the labels, the origin, the unit and the direction of time are not functions of the unlabelled history, while the order up to reversal and the ratios of durations are, unless the history closes on itself. D1-050: dilation remains as a relation between two processes. D3-008 is the corresponding statement for gravity: which of matter and geometry carries the rate of clocks is a convention. D1-054 and D1-055 (0.10.20): for a moving excitation the succession of states can be left out altogether, with the order of sites in its place. It is not derived, and the two descriptions have the same predictions. Left as separate questions: the pairing of separated processes (D1-052), the direction (ARC-043), and what a resting excitation is compared with (D1-057). The position has precedents in Mach, Poincare, Barbour (arXiv:0903.3489) and Rovelli (arXiv:0903.3832).

Source · The author, session of 2026-12-01

[Record](../registry/d1.toml)

### D1-049

**What an unlabelled history fixes** · theorem · derived · novelty reformulation · since 0.10.19

Let psi_n = U^n psi_0 for n = 0..N and R(d) = abs(<psi_0|U^d psi_0>)^2. The transition probability between two states of the history is R of their separation. If the N + 1 rays are distinct and R(1), ..., R(N) are pairwise distinct, the only orderings of the set of states in which all consecutive pairs have one transition probability are the history order and its reverse; the set therefore fixes the order up to reversal and the number of steps between any two states. It does not fix the direction: the same set is the history of the inverse step from psi_N. If the rays close after T steps, the set has T elements whatever N is, and stepping by any j coprime to T lists it as a history of U^j. For psi(t) = exp(-i H t) psi_0 the Fubini-Study length of the path between two times is the energy spread times the elapsed time; rescaling H and the times inversely gives the same path, so ratios of durations are fixed and the unit is not.

The length statement is the result of Anandan and Aharonov (Phys. Rev. Lett. 65, 1697, 1990) and the quantum counterpart of ARC-023. A history regarded as a set of states without time is Barbour's position, and mechanics as relations between variables is Rovelli's. The ordering statement is elementary. The search of 2026-12-01 was limited to these sources. The step and the state space are inputs: the statement does not derive succession, and transition probabilities between states of one history are properties of the description, not measurements made inside it.

Assumes [ARC-001](#arc-001)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-049.md) · [test_transition_probabilities_depend_on_the_separation_alone](../tests/test_histories.py) · [test_a_shuffled_history_is_reordered_up_to_reversal](../tests/test_histories.py) · [test_the_next_state_need_not_be_the_nearest_one](../tests/test_histories.py) · [test_a_closed_history_has_no_single_order](../tests/test_histories.py) · [test_length_of_a_continuous_history_is_spread_times_duration](../tests/test_histories.py) · [Study](../directions/d1-duration/unlabelled-history/README.md)

### D1-050

**Dilation as a relation between two carried processes** · theorem · derived · novelty reformulation · since 0.10.19

Take one history of two non-interacting D1-007 excitations with the same parent measure, the first at rest and the second with quasi-momentum k, and let p_1 and p_2 be their parent return probabilities. The set of pairs (p_1, p_2) is a function of the unlabelled history. For the independent coupling p_2 = p_1. For gap coupling p_1 = P0(n) and abs(p_2 - P0(D n)) obeys the bound of D1-010, and in the limit of D1-011 p_2 = p_1^D uniformly on the scaled window, with D = sqrt(1 - v^2 / cos(theta)^2). For preparations on the positive branch the Fubini-Study step angles of the moving and the resting process have the ratio abs(b + a D) / abs(b + a) in the limit of a narrow spectrum.

Eliminating the time between two decay laws is elementary, and relations between quantum clocks in relative motion have been formulated without an external time (Page and Wootters, Phys. Rev. D 27, 2885, 1983; Smith and Ahmadi, arXiv:1904.12390). The statement for the walk follows from D1-010, D1-011 and D1-043. The two excitations are paired at equal step of the lattice description; that pairing is part of the joint history and is not derived (D1-052).

Assumes [D1-009](#d1-009), [D1-010](#d1-010), [D1-011](#d1-011), [D1-043](#d1-043), [D1-044](#d1-044), [D1-049](#d1-049)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-050.md) · [test_carried_history_reproduces_the_return_of_the_family](../tests/test_histories.py) · [test_relation_between_two_carried_processes_needs_no_labels](../tests/test_histories.py) · [test_step_angles_of_carried_processes_have_the_ratio_of_their_rates](../tests/test_histories.py) · [Study](../directions/d1-duration/unlabelled-history/README.md)

### D1-051

**A shuffled history of the benchmark, reordered without labels** · computation · computed · novelty new · since 0.10.19

For the joint history of a resting and a moving excitation of the 1024-level star over 401 states, with the labels hidden by a seeded permutation, the rule of D1-049 returns exactly one ordering, the hidden one up to reversal, both for a preparation on one branch and for a generic direction spinor. In the generic case the one-step transition probability 0.675 is below the value 0.806 at separation 11. At the state where the resting return is one half the moving return is 0.7075, against 0.6965 from the power law of D1-050 and 0.5 for the independent coupling. The largest distance from the power law is 0.0237 and falls to 0.020 along the weak-coupling sequence. The ratio of step angles is 0.5207, 0.5218, 0.5218 and 0.5219 for the spectrum scaled by 1, 0.3, 0.1 and 0.03, against D = 0.5219. A closed history of period 12 has two cyclic orderings, of steps one and five.

Numbers for one synthetic source of this repository, of no interest outside it. They illustrate D1-049 and D1-050 and do not test them beyond that source.

Assumes [D1-049](#d1-049), [D1-050](#d1-050)

[Record](../registry/d1.toml) · [test_saved_study_and_headline_numbers](../tests/test_histories.py) · [Study](../directions/d1-duration/unlabelled-history/README.md)

### D1-052

**Which comparisons between separated processes survive a change of description?** · question · open · novelty unknown · since 0.10.19

The relation of D1-050 pairs two separated excitations at equal step of the lattice description. Under the boosts admitted by D1-042, which pairings, and which relations between the returns of two carried processes, are the same in every description? In particular, is the comparison of two excitations that part and meet again a function of the unlabelled history alone?

In special relativity the simultaneity of separated events is the standard example of a convention, while comparisons at a meeting are not (Reichenbach; Stanford Encyclopedia of Philosophy, Conventionality of Simultaneity). For Dirac automata even the coincidence of events is reported to depend on the observer (Bibeau-Delisle et al., arXiv:1310.6760). First test: two excitations on a ring that part and meet again.

Assumes [D1-042](#d1-042), [D1-050](#d1-050)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/unlabelled-history/README.md)

### D1-053

**What if time does not exist?** · question · answered · novelty unknown · since 0.10.20

Suppose there is no succession of states at all, only one state. Can the decay of a D1-007 excitation and its lengthening in motion still be stated, and what is lost?

Answered in 0.10.20 for the walk. D1-054: one stationary state contains the decay of a moving excitation as a relation between its internal state and its site, with a decay length that for gap coupling is proportional to the momentum, while an excitation at rest shows no decay in any stationary state. D1-055: the order of the sites takes the place of the order of the steps, and in the rule the two differ only through the gap. The stationary state and the history are two descriptions with the same predictions, so the answer does not decide whether time exists. That question was D1-048; the author set the position aside in 0.10.22 (D1-064). What a resting excitation can be compared with is D1-057.

Assumes [D1-007](#d1-007), [D1-049](#d1-049)

Source · The author, session of 2026-12-01

[Record](../registry/d1.toml)

### D1-054

**Decay along a stationary state** · theorem · derived · novelty reformulation · since 0.10.20

On a line of sites, let the fibre of each internal eigenvalue x of the family of D1-044 carry the wave exp(i k(x) r) chi(x) with cos k(x) cos(theta + a x) = cos(Omega - b x), 0 < k(x) < pi, where chi(x) is the eigenvector of W(k(x), theta + a x) for exp(-i (Omega - b x)). For any amplitudes c(x) the sum over the fibres is a bounded solution of U Psi = exp(-i Omega) Psi: one state, defined without a succession of states. Given the site r, the detector of D1-007 finds the parent with probability Q(r) = norm(sum sqrt(w) c exp(i k(x) r) chi(x))^2 / sum abs(c)^2. At x = 0, dk/dx = -(b + a D) / v. For c = sqrt(w) and spinors of positive overlap with the central one, abs(Q(r) - P0(r / L)) <= min(1, 2 sum w min(2, abs(r) rho + sigma)) with L = v / (b + a D), where rho = abs(k(x) - k(0) + x / L) is of second order and sigma = norm(chi(x) - chi(0)) of first order in x. For gap coupling L = tan(k) / tan(theta) = cos(theta) P / m in the variables of D1-043, unbounded in k; for the independent coupling L = v < cos(theta); their ratio is (1 - v^2 / cos(theta)^2)^(-1/2). A stationary state that is uniform along the line holds at most one fibre on each branch and has a constant parent weight, and L tends to zero with k. For a pulse psi_0 = g(r) eta times the parent, the sum over n of exp(i Omega n) U^n psi_0 is such a state, with c(x) = sqrt(w) f(k(x)) <chi(x)|eta> / v(x) when the transform f of g is negligible at -k(x).

Known content stated for the D1-007 family. Stationary scattering states and transfer matrices of quantum walks are standard (Tarasinski, Asboth and Dahlhaus, arXiv:1401.2673), and the passage from a pulse to a stationary state is textbook scattering theory. A decay length proportional to momentum is the form in which the lengthening was observed for cosmic-ray muons (Rossi and Hall, Phys. Rev. 59, 223, 1941; Frisch and Smith, Am. J. Phys. 31, 342, 1963). A quantum state conditioned on position, with time as the measured quantity, is formulated by Dias and Parisio (arXiv:1605.03121). The site stands where the reference clock stands in ARC-016. Literature search of 2026-12-01, limited to these topics. The line of sites, its neighbour relation and the amplitudes of the fibres are inputs. The stationary state and the history have the same predictions. The stretched rest curve is a first-order statement: one momentum and one quasi-energy are different preparations and differ beyond it (D1-056).

Assumes [D1-007](#d1-007), [D1-009](#d1-009), [D1-043](#d1-043), [D1-044](#d1-044)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-054.md) · [test_position_step_is_the_walk_of_the_fibres](../tests/test_stationary.py) · [test_a_beam_is_stationary_under_the_local_rule](../tests/test_stationary.py) · [test_parent_weight_along_a_beam_is_the_rest_curve_stretched_by_the_decay_length](../tests/test_stationary.py) · [test_decay_length_is_proportional_to_momentum_for_gap_coupling_alone](../tests/test_stationary.py) · [test_the_sum_over_a_history_of_a_pulse_is_the_stationary_beam](../tests/test_stationary.py) · [test_a_stationary_state_at_rest_holds_one_internal_eigenstate](../tests/test_stationary.py) · [Study](../directions/d1-duration/stationary-state/README.md)

### D1-055

**The rule read along sites, and what tells steps from sites** · theorem · derived · novelty reformulation · since 0.10.20

Every history psi(n, r) of a fibre of the D1-007 walk with gap u, abs(u) < pi/2, satisfies psi(n+1, r) + psi(n-1, r) = cos(u) [psi(n, r+1) + psi(n, r-1)]. A pattern with U psi = exp(-i Omega) psi continues along sites by psi(r+1) = M psi(r), where M has determinant one and trace 2 cos(Omega) / cos(u). If abs(cos Omega) < cos(u) every such pattern is bounded. If abs(cos Omega) > cos(u) every nonzero one grows as exp(kappa abs(r)) in one direction, with cosh(kappa) = abs(cos Omega) / cos(u), while along steps the norm of every row is conserved. For u = 0, M(Omega, 0) = W(-Omega, 0) and exchanging steps and sites maps histories to histories; for 0 < abs(u) < pi/2 the exchanged plane wave of a history is a history only at k = pi/2 and k = -pi/2. In a beam of quasi-energy Omega (D1-054) the fibre x propagates exactly when abs(cos(Omega - b x)) <= cos(theta + a x).

In this walk on a line the gap is the only thing in the rule that tells the direction of succession from the direction of position. That is special to one space dimension: for the wave equation in more dimensions the motion across the chosen direction acts as a gap. The continuum form is known: exchanging t and x in the Dirac equation in one space dimension leaves the massless equation unchanged and turns a mass into an imaginary one. Circuits that are unitary along both lattice directions are a studied class (Bertini, Kos and Prosen, arXiv:1904.02140), and scattering states of walks are standard (Tarasinski, Asboth and Dahlhaus, arXiv:1401.2673). Literature search of 2026-12-01, limited to these topics. The threshold of a beam is conservation of the quasi-energy.

Assumes [D1-007](#d1-007), [D1-054](#d1-054)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-055.md) · [test_histories_obey_a_relation_that_the_gap_alone_makes_asymmetric](../tests/test_stationary.py) · [test_transfer_matrix_continues_patterns_and_grows_inside_the_gap](../tests/test_stationary.py) · [Study](../directions/d1-duration/stationary-state/README.md)

### D1-056

**Half-distances of stationary beams of the benchmark** · computation · computed · novelty new · since 0.10.20

For the 1024-level star with coupling 0.014 and gap 0.3, beams at the quasi-energies of the momenta 0.28, 0.45, 0.80 and 1.20 have gap-coupled half-distances of 128.47, 215.83, 461.60 and 1153.90 sites, within 0.43 percent of 446.7 tan(k), and their parent weight stays within 0.008 of the stretched rest curve up to 1.6 half-distances. The independent coupling gives 92.55, 112.71, 126.89 and 131.15 sites, all below 138.18 cos(theta) = 132.0. The ratio of the two half-distances is within 0.52 percent of (1 - v^2 / cos(theta)^2)^(-1/2). At the quasi-energy of momentum 0.45 the gap-coupled half-distance exceeds its first-order value by 0.02 percent, against 0.45 percent for the half-survival step at that momentum. At the momenta 0.12, 0.06 and 0.03 the parent weight outside its band is 0.030, 0.132 and 0.333, and the half-distance is 1.05, 1.20 and 1.77 times the first-order value. A pulse of a five-level parent, advanced for 1300 steps by the local rule and summed with the phases exp(i Omega n), agrees with the beam of D1-054 to better than 1e-9 in amplitude for both couplings.

Numbers for one synthetic source of this repository, of no interest outside it. They illustrate D1-054 and D1-055 and do not test them beyond that source.

Assumes [D1-045](#d1-045), [D1-054](#d1-054), [D1-055](#d1-055)

[Record](../registry/d1.toml) · [test_saved_study_and_headline_numbers](../tests/test_stationary.py) · [Study](../directions/d1-duration/stationary-state/README.md)

### D1-057

**What can a resting excitation be compared with, without succession?** · question · open · novelty unknown · since 0.10.20

In a stationary state the decay of a moving excitation is a relation between its internal state and its site, and a stationary state of an excitation at rest contains no decay (D1-054). Which second system, in one stationary state together with a resting excitation, makes the rest curve P0 appear as a relation between the two, and must it resolve durations much shorter than the lifetime, as a clock does?

In the mechanism of Page and Wootters the second system is a reference clock (ARC-016), and D1-050 relates two processes inside a history. First calculation: the stationary states of a resting excitation together with a second resting excitation, with a moving one, and with the reference clock of hrcm.clocks. If only a system whose spectrum is much wider than the line reproduces P0, the author's remark that time is not about a clock (D1-048) holds for moving excitations only.

Assumes [D1-050](#d1-050), [D1-054](#d1-054)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/stationary-state/README.md)

### D1-058

**Does time result from the binding with space?** · question · answered · novelty unknown · since 0.10.21

Time may result from the binding with space. In the D1-007 walk, is the rate at which a carried process advances fixed by the binding of the two directions in which the excitation can move, and does that reading select the coupling of the internal generator?

Answered in 0.10.21 for the walk, in the reading recorded as D1-059. D1-060: the rate of a gap-coupled process is the expectation of the generator of the coin, which exchanges the two directions of motion, and Lorentz's factor is the unit length of the direction vector. D1-061: with the rest data this reading selects gap coupling, as the relativity requirement D1-042 does. Not answered: the binding gives the rate of carried processes and not the succession of steps; the coin and its strength are inputs (ARC-041); and whether the coin is the binding of the hypothesis is a reading, since binding has no fixed mathematical form (ARC-005). The author noted that the hypothesis does not make sense at first sight. D1-064 continues it as the aim to prove that time is strictly tied to matter.

Assumes [D1-007](#d1-007), [D1-041](#d1-041)

Source · The author, session of 2026-12-01

[Record](../registry/d1.toml)

### D1-059

**A carried process advances only through the binding of the two directions** · assumption · assumed · novelty known · since 0.10.21

The generator of a process carried by an excitation of the D1-007 walk enters the step as a real multiple of the generator X of the coin, the operator that exchanges the two directions of motion along the line. No part of it acts on the step alone.

The walk form of the author's hypothesis that time results from the binding with space (D1-058). In the family of D1-044 it is b = 0. In the continuum the corresponding statements are that internal energy enters the mass (Zych and Brukner, arXiv:1502.00971; D5-012) and that the mass term couples the two chiral components of a particle (Penrose's zig-zag picture; Colin and Wiseman, arXiv:1107.4909). The principles of HYPOTHESIS.md do not imply this assumption, and making it one of them would change the formulation. By D1-061 it selects the same coupling as D1-042.

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/binding-rate/README.md)

### D1-060

**The rate of a carried process is the binding of the two directions** · theorem · derived · novelty reformulation · since 0.10.21

Let chi be the unit eigenvector of W(k, theta) = exp(-i k Z) exp(-i theta X) for exp(-i omega), with 0 < theta < pi/2 and abs(k) < pi/2. Then <chi|Z|chi> = v, <chi|X|chi> = D and <chi|Y|chi> = v tan(theta), with v and D of D1-043; on the other branch all three change sign. They form a unit vector, so D^2 + v^2 / cos(theta)^2 = 1; for the step with half of the coin on either side of the shift the vector is (D, 0, v / cos(theta)). If an internal eigenvalue x enters through exp(-i x (b + a . sigma)) after the coin, the eigenphase of its fibre has the derivative <chi|b + a . sigma|chi> = b + a_x D + a_y v tan(theta) + a_z v at x = 0, and for a = (a, 0, 0) the derivative is b + a <X> in the eigenvector of the fibre at every x. A path with R turns of direction receives from the gap the factor cos(theta)^(n - R) (-i sin(theta))^R and nothing else, and in chi the amplitude-weighted mean of R over n steps is exactly n (sin(theta)^2 - i D sin(theta) cos(theta)). At rest the vector is (1, 0, 0), and for theta tending to zero at fixed nonzero k the rate D tends to zero.

Known content stated for the D1-007 walk. The mechanism is the Hellmann-Feynman theorem. In the continuum the mass term of the Dirac equation couples the two chiral components and its expectation in a plane wave is the inverse Lorentz factor; an electron as two massless parts that turn into each other with the mass as the coupling is Penrose's zig-zag picture (Colin and Wiseman, arXiv:1107.4909); a propagator summed over paths whose reversals bring factors of the mass is Feynman's checkerboard (Jacobson and Schulman, J. Phys. A 17, 375, 1984); the Dirac automaton is the local coupling of two Weyl automata (D'Ariano and Perinotti, arXiv:1306.1934); the rest phase of a particle has been used as a clock (Lan et al., Science 339, 554, 2013). Literature search of 2026-12-01, limited to these topics: the statements with the limiting speed cos(theta) and the count of turns were not found for a walk. Calling the coin the binding is a reading (D1-059). The mean number of turns is a mean over amplitudes, complex, and not a probability.

Assumes [D1-007](#d1-007), [D1-043](#d1-043), [D1-044](#d1-044)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-060.md) · [test_velocity_and_rate_are_expectations_of_direction_and_binding](../tests/test_binding.py) · [test_rate_of_a_coupled_process_is_the_expectation_of_its_coupling_operator](../tests/test_binding.py) · [test_the_gap_enters_a_path_through_its_turns](../tests/test_binding.py) · [Study](../directions/d1-duration/binding-rate/README.md)

### D1-061

**Rest data, the binding assumption and relativity leave the same coupling** · theorem · derived · novelty reformulation · since 0.10.21

Let an internal eigenvalue x enter the D1-007 step through exp(-i x (b + a . sigma)) after the coin, with real b and a real vector a, and 0 < theta < pi/2. The rest return equals P0(n) for every parent, direction spinor and step exactly for (a, b) in {((1, 0, 0), 0), ((-1, 0, 0), 0), ((0, 0, 0), 1), ((0, 0, 0), -1)}; parents with two levels and the steps one and two exclude every other member. Of these four, D1-059 leaves b = 0, gap coupling and its mirror image with the rate sqrt(1 - v^2 / cos(theta)^2) up to sign, and D1-042 leaves the same two. For a preparation on the positive branch at rest the rest return is P0(n) for every parent exactly when abs(a + b) = 1 in the family of D1-044; on the line a + b = 1 the first-order rate is b + (1 - b) D, which tends to b at the limiting speed, and a lengthening measured as (1 +- tau) / D confines b to the interval from -tau / ((1 + tau)(1 / D - 1)) to tau / ((1 - tau)(1 / D - 1)).

Extends D1-044 from two parameters to four: a coupling through the direction of motion or the second axis of the direction register is excluded by rest data alone. D1-042 and D1-059 are both assumptions, and the statement compares what they select. Universality of dilation when internal energy enters the mass is known (Zych and Brukner, arXiv:1502.00971; D5-012), and deviations of the rate of moving clocks from the Lorentz factor are bounded within test theories of special relativity (Botermann et al., arXiv:1409.7951). The share b is one such deviation, written for this walk. Not covered: couplings placed before the shift, couplings that do not commute with the internal generator, and nonlinear dependence on it.

Assumes [D1-007](#d1-007), [D1-009](#d1-009), [D1-042](#d1-042), [D1-044](#d1-044), [D1-059](#d1-059), [D1-060](#d1-060)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-061.md) · [test_coupled_return_agrees_with_the_family_of_two_couplings](../tests/test_binding.py) · [test_rest_data_leave_the_binding_operator_and_the_identity](../tests/test_binding.py) · [test_on_the_positive_branch_rest_data_leave_a_line_of_couplings](../tests/test_binding.py) · [test_share_interval_from_a_measured_lengthening](../tests/test_binding.py) · [Study](../directions/d1-duration/binding-rate/README.md)

### D1-062

**The direction vector, the count of turns and the share on the step for the benchmark** · computation · computed · novelty new · since 0.10.21

At gap 0.3 and the momenta 0.12, 0.28, 0.45, 0.80 and 1.20 the expectations of X in the positive-branch eigenvector are 0.9259, 0.7167, 0.5219, 0.2759 and 0.1141, and the amplitude of 40 steps split by the number of turns gives the mean sin(theta)^2 - i D sin(theta) cos(theta) per step within 1e-11. For the 1024-level star the rest return over 300 steps stays within 1e-12 of P0 for the coupling operators X, -X and the identity, and departs from it by 0.723 for Y and for Z, by 0.032 for an axis tilted by 0.4 from X, and on the negative branch by 0.785 and 0.085 for 0.5 X + 0.5 and 0.9 X + 0.1, which agree with P0 on the positive branch. On the line a + b = 1 at momentum 0.45 the moving return at step 265 is 0.5013 at b = 0 with slope -0.322 in b, so an ideal count of 26,249 trials resolves b to 0.0096 and one of 1,000 trials to 0.049 at one standard deviation; at step 538 the figures are 0.0080 and 0.041. A lengthening equal to the Lorentz factor 29.33 within 2e-3 gives -7.05e-5 <= b <= 7.07e-5, and agreement of a clock rate with the Lorentz factor of speed 0.338 within 2.3e-9 gives abs(b) <= 3.7e-8.

Numbers for one synthetic source of this repository, of no interest outside it, and two conditional illustrations. The measured values are quoted from the abstracts of Bailey et al., Nature 268, 301 (1977), and Botermann et al., Phys. Rev. Lett. 113, 120405 (2014), and not recomputed; the agreement of the second is taken as the relative agreement of the clock rate. A walk on a line is not a model of a muon or of an ion, and the Lorentz factor is taken as the excitation's own factor of D1-043. The ideal counts take the spectrum and the step as known and ignore the calibration and clock errors of D1-037 to D1-040 (D1-063).

Assumes [D1-046](#d1-046), [D1-060](#d1-060), [D1-061](#d1-061)

[Record](../registry/d1.toml) · [test_saved_study_and_headline_numbers](../tests/test_binding.py) · [Study](../directions/d1-duration/binding-rate/README.md)

### D1-063

**How tightly do calibrated count records bound the share on the step?** · question · open · novelty unknown · since 0.10.21

On the line a + b = 1 of D1-061 the share b of a carried process that advances with the steps is one number, and D1-059 says it is zero. With the calibration, the finite counts and the clock errors of D1-039, how tightly do the 56 held-out records bound b at 26,249 and at 1,000 moving trials?

D1-062 gives the ideal figure 0.0096 at 26,249 trials, with the spectrum and the step known. First calculation: carry members of the line through the delay-weighted rule of D1-039 and find the interval of b whose count bands contain the observed moving count. If every record bounds abs(b) below 0.05 at the larger budget, the comparison of two couplings becomes an estimate of one number; if not, the separation of D1-039 is specific to the two end points.

Assumes [D1-039](#d1-039), [D1-061](#d1-061)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/binding-rate/README.md)

### D1-064

**Is time strictly tied to matter?** · question · answered · novelty unknown · since 0.10.22

The position that time does not exist is set aside. Time is strictly tied to matter. In which precise form can that be proved, and in which forms is it false?

Answered in 0.10.22 by separating four senses. Rate: the rate of a carried process is tied to the inertia of its internal energy by an identity (D1-065), and in a gravitational field the corresponding tie is D3-002. Existence: a moving carrier without a gap carries no process, to first order (D1-060). Strictness: that no part of a process runs without inertia is the assumption D1-059 or D1-042, in agreement with three kinds of measurement (D1-066) and not derived from the principles of HYPOTHESIS.md. Order: the causal order of events is not carried by matter (D3-003, D3-005). The position that time does not exist is set aside by the author's decision; the walk does not refute it (D1-054). What a model can prove is the first two; the third is decided by measurement.

Assumes [D1-048](#d1-048), [D1-058](#d1-058)

Source · The author, session of 2026-12-01

[Record](../registry/d1.toml)

### D1-065

**The rate of a carried process and the inertia of its internal energy** · theorem · derived · novelty reformulation · since 0.10.22

Let a step commute with translations and with an internal generator, and let eps(k, x) be the eigenphase of one branch for quasi-momentum k and internal eigenvalue x, twice continuously differentiable on a rectangle that contains k = 0. With the group velocity v = d eps / d k, the rate R = d eps / d x and the kinetic part T = eps(k, x) - eps(0, x): dR/dk = dv/dx; R(k, x) = R(0, x) + dT/dx; and R does not depend on k on the rectangle exactly when v does not depend on x there. On the line a + b = 1 of D1-061 the walk has eps = b x + omega(k, theta + (1 - b) x): the rest energy is theta + x for every b, eps - b x is the eigenphase of a free carrier with the gap theta + (1 - b) x, R = b + (1 - b) D, and dv/dx = -(1 - b) sin(k) sin(theta) / sin(omega)^3 at x = 0. For the Dirac control eps = b x + sqrt(k^2 + m^2) with m = theta + (1 - b) x: the rest energy exceeds the mass by b x, and v^2 + (m / sqrt(k^2 + m^2))^2 = 1 for every gap. For a preparation on the positive branch, abs(P(n, k) - P0(n R)) obeys the bound of D1-010 with (1 - b) x in place of x. In the walk, for a coupling through b + a . sigma, the identity reads d<b + a . sigma>/dk = d<Z>/dx in the eigenvector of the fibre.

The identity is the equality of two mixed derivatives and needs neither D1-042 nor D1-059. It ties the rate to the inertia; it does not say that all internal energy has inertia. Known content: the time dilation of internal dynamics follows from the contribution of internal energy to the mass, and the equality of the rest and the inertial internal energy is local Lorentz invariance in the quantum formulation of the equivalence principle (Zych and Brukner, arXiv:1502.00971). Galilean mechanics is the case b = 1. With a position in place of k the same identity ties the change of the rate with position to the weight of the internal energy, which in general relativity is D3-002. On the walk the inertia tan(u) of a carrier with gap u is not proportional to its rest phase, so the walk agrees with the proportionality of mass and rest energy to second order in the gap only (D1-047). Literature search of 2026-12-01, limited to these topics.

Assumes [D1-007](#d1-007), [D1-009](#d1-009), [D1-010](#d1-010), [D1-044](#d1-044), [D1-060](#d1-060), [D1-061](#d1-061)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-065.md) · [test_rate_changes_with_momentum_as_velocity_changes_with_internal_energy](../tests/test_inertia.py) · [test_reciprocity_holds_for_every_coupling_operator](../tests/test_inertia.py) · [test_no_dilation_without_inertia_and_the_share_without_inertia](../tests/test_inertia.py) · [test_a_branch_packet_moves_at_its_group_velocity](../tests/test_inertia.py) · [test_return_on_the_line_follows_the_rest_curve_at_its_rate](../tests/test_inertia.py) · [Study](../directions/d1-duration/rate-and-inertia/README.md)

### D1-066

**Weighing and timing on the walk, and three measurements of the share without inertia** · computation · computed · novelty new · since 0.10.22

At gap 0.3 and the momenta 0.12, 0.28, 0.45, 0.80 and 1.20 the common value of dR/dk and dv/dx for gap coupling is -1.1119, -1.3124, -0.9696, -0.5100 and -0.3336 on the walk and -1.0672, -1.2155, -0.8534, -0.3848 and -0.1902 for the Dirac control. At momentum 0.45, two packets on one branch whose internal energies differ by 0.04, advanced for 800 steps by the local rule, move at 0.8329 and 0.7941 sites per step for b = 0 and give dv/dx = -0.9703; a narrow three-level parent timed by its half-return step at the momenta 0.40, 0.45 and 0.50 gives R = 0.5216 and the slope -0.9709. For b = 0.3 the two figures are -0.6796 and -0.6797 with R = 0.6652, and for b = 1 both vanish with R = 1. A direct comparison of mass differences with the energy released gives 1 - (mass difference) c^2 / energy = (-1.4 +- 4.4)e-7, which in the Dirac control is the share b; the two bounds of D1-062 from timing are 3.7e-8 and 7.1e-5.

Numbers for this repository, of no interest outside it, and conditional comparisons. The weighing figure is quoted from the abstract of Rainville et al., Nature 438, 1096 (2005), for isotopes of silicon and sulphur, and not recomputed. A walk on a line is not a model of a nucleus, an ion or a muon. The finite differences in the internal energy and in the momentum limit the agreement of weighing and timing to about one part in a thousand.

Assumes [D1-062](#d1-062), [D1-065](#d1-065)

[Record](../registry/d1.toml) · [test_weighing_and_timing_give_the_same_number](../tests/test_inertia.py) · [test_saved_study_and_headline_numbers](../tests/test_inertia.py) · [Study](../directions/d1-duration/rate-and-inertia/README.md)

### D1-067

**Does the tie between rate and matter hold in a field, and does it stop at the light cones?** · question · open · novelty unknown · since 0.10.22

In a D1-007 walk whose gap rises slowly along the line, is the change of the rate of a carried process with position equal to the weight of its internal energy per unit of rest energy, do carriers of different internal energy fall alike, and is an excitation without a gap unaffected?

D1-065 holds for any parameter in place of the momentum, and D3-002 states the tie in general relativity: the redshift and the free fall are carried by one scale of matter, while the light cones are not (D3-003). First calculation: packets of two internal energies released from rest in a gap that rises linearly, a carried process timed at two places, and a packet without a gap. If the three answers are yes, the walk reproduces for one excitation that matter carries the rate of time and not the causal structure. If carriers of different internal energy fall differently, the walk form of the equivalence principle fails and ARC-041 gains a counterexample inside the model.

Assumes [D1-065](#d1-065), [D3-002](#d3-002), [D3-003](#d3-003)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/rate-and-inertia/README.md)

## D3

### ARC-006

**Static metric with zero shift** · assumption · assumed · novelty known · since 0.2

Static gravitational fields are described by ds^2 = -N^2 c^2 dt^2 + h_ab dx^a dx^b with lapse N and spatial metric h.

Source · 0.1-0.2 Iteration 3; 0.3 section 7

[Record](../registry/archive.toml)

### ARC-010

**Static clock rates and Tolman factors** · computation · reproduced · novelty known · since 0.2

The clock rates and Tolman factors tabulated in the archive (Earth, Sun, a 1.4 solar-mass neutron star of radius 12 km, static clocks at 1.01-10 r_s) agree with N = sqrt(1 - r_s/r) and T/T_inf = 1/N to the quoted precision.

Assumes [ARC-006](#arc-006)

Source · Beginning, macroscale; 0.1-0.2 Iteration 4; Temperature and time

[Record](../registry/archive.toml) · [test_earth_and_sun_clock_rates](../tests/test_reference.py) · [test_neutron_star_clock_rate](../tests/test_reference.py) · [test_black_hole_table](../tests/test_reference.py) · [test_tolman_table](../tests/test_reference.py)

### ARC-011

**Variable lapse on flat space gives half the light deflection** · computation · derived · novelty known · since 0.2

The ansatz ds^2 = -N^2 c^2 dt^2 + flat space has PPN gamma = 0 and deflects light at the solar limb by 0.876 arcsec instead of 1.751 arcsec.

The case gamma = 0 of D3-004. The Cassini bound gamma - 1 = (2.1 +- 2.3)e-5 (reported, not recomputed) excludes it.

Assumes [ARC-006](#arc-006)

Source · 0.1-0.2 Iteration 3; 0.3 section 7

[Record](../registry/archive.toml) · [Proof](../proofs/D3-004.md) · [test_light_deflection_at_solar_limb](../tests/test_reference.py)

### ARC-012

**Newtonian lapse on flat space is not a vacuum solution** · theorem · derived · novelty known · since 0.3

For h_ab = delta_ab and N = 1 - GM/(r c^2), the static vacuum equation Laplace(N) = 0 holds but Ric_ab[h] = D_a D_b N / N fails, because the Hessian of N does not vanish.

Also checked by exact symbolic computation.

Assumes [ARC-006](#arc-006)

Source · 0.3 section 7

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-012.md) · [test_newtonian_lapse_on_flat_space_is_not_a_vacuum_solution](../tests/test_symbolic.py) · [test_schwarzschild_solves_static_vacuum_equations](../tests/test_symbolic.py)

### ARC-013

**Conformal frame moves dilation into clock frequencies** · computation · derived · novelty known · since 0.4

Rescaling g -> Omega^2 g together with nu -> nu/Omega leaves every cycle count nu d(tau) unchanged; for Schwarzschild with Omega^2 = 1/F the static time coefficient becomes constant and the clock frequency becomes nu_0 sqrt(F).

The invariance of cycle counts is D3-001; the Schwarzschild case is D3-002 with Omega = 1/N.

Assumes [ARC-006](#arc-006)

Source · 0.4 section 4

[Record](../registry/archive.toml) · [Proof](../proofs/D3-002.md) · [test_conformal_frame_frequency](../tests/test_reference.py)

### ARC-014

**Cubic correction to Schwarzschild (withdrawn)** · model · withdrawn · novelty new · since 0.2

F = 1 - 2u + epsilon u^3 shifts the photon sphere to 2.9717 and 2.6418 GM/c^2 and the shadow diameter by -0.56 % and -6.74 % for epsilon = 0.1 and 1.

Withdrawn in 0.3: it does not follow from any HRCM postulate. The numbers are kept only as a regression check.

Source · 0.1-0.2, First phenomenological model

[Record](../registry/archive.toml) · [test_withdrawn_photon_sphere_ansatz](../tests/test_reference.py) · [test_photon_sphere_condition_of_withdrawn_ansatz](../tests/test_symbolic.py)

### D3-001

**A change of units leaves every cycle count unchanged** · theorem · derived · novelty known · since 0.9.0

Rescaling the metric by Omega^2 together with every mass and clock frequency by 1/Omega changes no count of clock cycles along any worldline, no light cone, no null geodesic and no worldline of free fall. Every observable built from coincidences and cycle counts has the same value in both descriptions.

Dicke's transformation of units (Phys. Rev. 125, 2163, 1962). Holds only if all matter is rescaled by the same factor.

Assumes [ARC-006](#arc-006)

Source · D3 task 1

[Record](../registry/d3.toml) · [Proof](../proofs/D3-001.md) · [test_cycle_counts_do_not_depend_on_the_units](../tests/test_conformal.py)

### D3-002

**Weak form: dilation and free fall can be carried by matter** · theorem · derived · novelty known · since 0.9.0

In a static field with lapse N, the change of units with Omega = 1/N gives a description in which coordinate time runs uniformly, the whole gravitational redshift is carried by the scale of matter (masses and frequencies multiplied by N), and a body released from rest accelerates along the gradient of its mass, a = -c^2 N^2 h^ab d_b ln N. The only geometry left is the spatial optical metric h/N^2, whose geodesics are the light rays.

The weak form of the founding idea 'time is a property of matter'. An equivalence of descriptions: it predicts nothing new. D1-065 gives the corresponding identity for one excitation in motion, where the rate of a carried process is tied to the inertia of its internal energy; D1-067 asks for the form of this claim in a walk whose gap depends on position.

Assumes [ARC-006](#arc-006), [D3-001](#d3-001)

Source · D3 task 2

[Record](../registry/d3.toml) · [Proof](../proofs/D3-002.md) · [test_free_fall_is_the_gradient_of_the_mass_scale](../tests/test_conformal.py) · [test_uniform_time_leaves_the_optical_geometry](../tests/test_conformal.py) · [test_full_deflection_in_the_uniform_time_description](../tests/test_conformal.py)

### D3-003

**Strong form: all of gravity can be carried by matter** · conjecture · refuted · novelty known · since 0.9.0

The gravitational field of an isolated mass has a description in which the geometry is flat and every gravitational effect is carried by a position-dependent scale of matter.

Refuted twice: such a description bends no light, against observation; and the Weyl tensor of the Schwarzschild exterior is non-zero and unchanged by any rescaling. The light cones, and with them light bending, the Sagnac effect and gravitational waves, stay in the geometry.

Assumes [D3-001](#d3-001)

Source · D3 task 3; the strong form of the original question of the archive

[Record](../registry/d3.toml) · [Proof](../proofs/D3-003.md) · [test_weyl_tensor_is_unchanged_by_the_rescaling](../tests/test_conformal.py) · [test_flat_geometry_with_a_matter_scale_bends_no_light](../tests/test_conformal.py)

### D3-004

**Single-scalar descriptions classified by light deflection** · theorem · derived · novelty known · since 0.9.0

In a static weak field with N^2 = 1 - 2U and h = (1 + 2 gamma U) delta, light is deflected by (1 + gamma) 2GM/(c^2 b). A variable lapse on flat space has gamma = 0 and half the deflection of general relativity; a flat geometry with a scale of matter has gamma = -1 and none; general relativity has gamma = 1. The Cassini value of gamma excludes both single-scalar descriptions.

The two cases are Einstein's calculation of 1911 and Nordstrom's scalar theory. The Cassini bound is quoted, not recomputed.

Assumes [ARC-006](#arc-006), [D3-002](#d3-002)

Source · D3 task 4

[Record](../registry/d3.toml) · [Proof](../proofs/D3-004.md) · [test_deflection_of_single_scalar_descriptions](../tests/test_conformal.py) · [test_light_deflection_at_solar_limb](../tests/test_reference.py)

### D3-005

**The Sagnac effect belongs to the light cones** · theorem · derived · novelty known · since 0.9.0

In a stationary metric, light sent both ways round a closed loop returns with the time difference 2 |loop integral of (g_0i / g_00) dx^i|. The one-form g_0i / g_00 is unchanged by every rescaling of the metric, so no choice of the scale of matter produces or removes a Sagnac effect, and a scalar rate of clocks on a static background has none.

Assumes [D3-001](#d3-001)

Source · D3 task 5; archive 0.4 section 5

[Record](../registry/d3.toml) · [Proof](../proofs/D3-005.md) · [test_sagnac_one_form](../tests/test_conformal.py)

### D3-006

**For a homogeneous universe the strong form holds** · theorem · derived · novelty known · since 0.9.0

The metric of a homogeneous and isotropic universe has vanishing Weyl tensor for every scale factor and every curvature k = 0, +1, -1. For k = 0 the change of units with Omega = 1/a gives Minkowski space with every mass and clock frequency multiplied by a, and the cosmological redshift 1 + z = a(observed)/a(emitted) is produced entirely by the growth of the scale of matter.

Known reinterpretation (Wetterich, arXiv:1303.6878). An equivalence of descriptions; it stops at inhomogeneities, which have a Weyl tensor.

Assumes [D3-001](#d3-001)

Source · Archive 0.5 section 9, first question

[Record](../registry/d3.toml) · [Proof](../proofs/D3-006.md) · [test_homogeneous_universe_has_no_weyl_tensor](../tests/test_conformal.py) · [test_cosmological_redshift_as_growth_of_the_matter_scale](../tests/test_conformal.py)

### D3-007

**Is there an observable version of the founding idea** · question · answered · novelty unknown · since 0.9.0

By D3-001 the assignment of time dilation to matter or to geometry is a convention as long as all matter shares one scale. The idea has observable content only if different kinds of matter define different scales, that is, if a dimensionless ratio of masses or of clock frequencies depends on position or time. Does the programme predict any such dependence, and how does it compare with the bounds from comparisons of different clocks?

Answered in 0.9.6 by D3-008, with the bounds of D3-009: no. Nothing in the programme distinguishes kinds of matter, so it predicts no difference of scale between them, which is also the prediction of general relativity and agrees with the bounds. An observable version would need a mechanism that makes the scale depend on the composition of matter; none is proposed. ARC-044, the demand for a prediction not put in by hand, stays open.

Assumes [D3-001](#d3-001)

Source · Consequence of D3-001

[Record](../registry/d3.toml)

### D3-008

**Only differences between kinds of matter are observable** · theorem · derived · novelty known · since 0.9.6

If clocks made of a kind of matter A tick nu_A N^(1 + beta_A) cycles per unit of coordinate time in a static field with lapse N, two kinds compared at the same place differ by the factor N^(beta_A - beta_B), which no change of units alters. A common exponent beta is undetectable on the spot and acts between two places exactly as the lapse N^(1 + beta). The assignment of time dilation to matter therefore has observable content only if two kinds of matter have different exponents.

The exponents are the standard parametrisation of violations of local position invariance. The programme predicts all differences to vanish.

Assumes [ARC-006](#arc-006), [D3-001](#d3-001)

Source · D3 task 1

[Record](../registry/d3.toml) · [Proof](../proofs/D3-008.md) · [test_only_differences_between_kinds_of_matter_are_observable](../tests/test_conformal.py)

### D3-009

**Measured bounds on a difference of scale between kinds of matter** · computation · reported · novelty known · since 0.9.6

Comparisons of clocks of different kinds over the annual variation of the Sun's potential at the Earth, 3.3e-10 in U/c^2, find no difference of exponents: for hydrogen masers against caesium fountains the difference is (2.2 +- 2.5 to 2.8)e-7, depending on the version of the analysis; for the coupling of the fine-structure constant to the potential, comparisons of ytterbium-ion clocks give (c^2/alpha) d(alpha)/d(Phi) = (14 +- 11)e-9.

Quoted from abstracts and summaries, not from the full texts, and not recomputed. Only the size of the annual modulation is computed here (tests/test_conformal.py::test_size_of_the_effect_that_clock_comparisons_look_for).

Assumes [D3-008](#d3-008)

Source · Ashby, Parker, Patla, Nature Physics 2018 (arXiv:1706.10244); Lange et al., Phys. Rev. Lett. 126, 011102 (2021) (arXiv:2010.06620)

[Record](../registry/d3.toml)

## D4

### ARC-004

**Imposed lattice geometry** · assumption · assumed · novelty known · since 0.3

Control computations on regular lattices and spherical shells put the dimension and the geometry in by hand.

Source · 0.3 section 6; 0.5 section 3

[Record](../registry/archive.toml)

### ARC-005

**A graph as one realisation of binding** · assumption · assumed · novelty known · since 0.6

In graph models, binding is realised as an undirected graph whose vertices are the elements and whose edges are the direct relations. This is one candidate only; binding itself is an open name.

A second reading of binding, inside the D1-007 walk: the coin that exchanges the two directions of motion of an excitation (D1-059, D1-060). It is likewise one candidate and not a definition.

Source · 0.6 sections 1 and 6

[Record](../registry/archive.toml)

### ARC-021

**Closed graphs reject a net source** · theorem · derived · novelty known · since 0.3

On a finite connected graph, 1^T L = 0, so the static equation L u = q has a solution only if the sources sum to zero; a positive total mass is inconsistent without boundary, compensation or another equation.

Assumes [ARC-005](#arc-005)

Source · 0.3 section 6, Closed graph

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-021.md) · [test_closed_graph_rejects_net_source](../tests/test_graphs.py)

### ARC-022

**Uniform ball control converges at second order** · computation · reproduced · novelty known · since 0.3

The finite-volume graph Laplacian on equal radial shells reproduces the potential of a uniform ball with maximum errors 2.91e-3, 1.82e-4 and 1.14e-5 for 100, 400 and 1600 cells.

Recovered scheme: shells out to 10 ball radii, exact exterior value imposed at the outer face.

Assumes [ARC-004](#arc-004)

Source · 0.3 section 6, Uniform ball

[Record](../registry/archive.toml) · [test_uniform_ball_convergence](../tests/test_lattice.py) · [test_uniform_ball_is_second_order](../tests/test_lattice.py)

### ARC-025

**Flux law on regular lattices** · computation · reproduced · novelty known · since 0.5

For a compensated point source on periodic lattices of side 192, the field decays with fitted exponents 0.101, 1.041 and 2.098 in 1D, 2D and 3D, approaching d - 1.

Assumes [ARC-004](#arc-004)

Source · 0.5 section 3, Numerical lattice simulation

[Record](../registry/archive.toml) · [test_field_decay_table](../tests/test_lattice.py) · [test_one_dimensional_field_is_exactly_linear](../tests/test_lattice.py) · [test_green_function_solves_the_compensated_equation](../tests/test_lattice.py)

### ARC-027

**Degree does not fix dimension** · computation · reproduced · novelty known · since 0.7

Graphs with exactly six neighbours per vertex (ring, triangular torus, cubic torus, degree-preserving random rewiring) have mean distances that scale in different ways with N; the 6-regular tree grows exponentially.

The rewired graphs agree only statistically, because the original seed is unknown.

Assumes [ARC-005](#arc-005)

Source · 0.7 Iteration 5

[Record](../registry/archive.toml) · [test_mean_distance_of_regular_families](../tests/test_graphs.py) · [test_mean_distance_of_rewired_graph](../tests/test_graphs.py) · [test_degree_does_not_fix_dimension](../tests/test_graphs.py)

### ARC-028

**Rewarding short loops favours small clusters** · theorem · derived · novelty known · since 0.7

A graph of maximum degree 6 has at most 5N triangles (attained exactly by disjoint K7) and at most 18.75N four-cycles (attained by disjoint K6,6); objective functions counting short loops therefore favour small dense clusters.

Assumes [ARC-005](#arc-005)

Source · 0.7 Iteration 5, Does rewarding short loops select space?

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-028.md) · [test_triangle_bound_is_attained_by_cliques](../tests/test_graphs.py) · [test_four_cycle_bound_is_attained_by_bipartite_blocks](../tests/test_graphs.py)

### ARC-029

**Shortest path does not fix the response** · theorem · derived · novelty known · since 0.7

Two arrangements with the same shortest path 2 have effective resistances 2 and 1, so the shortest-path length alone cannot serve as a universal physical distance.

Assumes [ARC-005](#arc-005)

Source · 0.7 Iteration 4

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-029.md) · [test_shortest_path_does_not_fix_the_response](../tests/test_graphs.py)

### ARC-030

**A common substrate does not give a common limiting speed** · theorem · derived · novelty known · since 0.7

The wave equation on one cubic lattice has the relativistic form omega^2 = omega0^2 + c0^2 k^2 at long wavelengths, but two sectors with kappa = 1 and 1.44 have speeds in ratio 1.2, and the phase velocity is anisotropic (0.0278 % at |k|a = 0.1, 2.849 % at 1).

Assumes [ARC-004](#arc-004)

Source · 0.7 Iteration 6

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-030.md) · [test_long_wavelength_dispersion_is_relativistic_in_form](../tests/test_lattice.py) · [test_two_sectors_on_one_lattice_have_different_speeds](../tests/test_lattice.py) · [test_lattice_anisotropy](../tests/test_lattice.py)

### ARC-031

**Like sources attract through an eliminated field** · theorem · derived · novelty known · since 0.7

Eliminating a field u with energy kappa/2 u^T L u + q^T u gives V_eff = -(1/2 kappa) q^T L^+ q. On a vertex-transitive graph two sources interact with the energy (q_a q_b / 2 kappa) R_ab, R being the effective resistance between them, so sources of equal sign attract.

Assumes [ARC-005](#arc-005)

Source · 0.7 Iteration 7, Where does attraction come from?

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-031.md) · [test_like_sources_attract_through_the_eliminated_field](../tests/test_graphs.py) · [test_interaction_energy_is_the_resistance_distance](../tests/test_graphs.py)

### ARC-032

**Short-loop optimisation runs stayed connected** · computation · reported · novelty known · since 0.7

Nine optimisations of 60 000 proposed changes each increased the number of rewarded cycles; none broke into components and none reached the known global maximum.

Not reproducible: the objective function and the proposal rule were not recorded.

Source · 0.7 Iteration 5

[Record](../registry/archive.toml)

### ARC-033

**Force law from volume and walk dimensions** · conjecture · reported · novelty known · since 0.7

If the number of elements grows as r^d_V and a probe diffuses with walk dimension d_w < d_V, the static response decays as r^(d_w - d_V) and its gradient as r^-(d_V - d_w + 1); only d_V = 3, d_w = 2 give 1/r^2.

Stated under homogeneity and convergence assumptions that are not made precise.

Source · 0.7 Iteration 7

[Record](../registry/archive.toml)

### ARC-045

**What selects three dimensions** · question · open · novelty unknown · since 0.5

Find a rule for the organisation of relations that yields stable three-dimensional scaling with ordinary transport, without writing the dimension into the model.

Source · 0.5 section 3; 0.7 Iterations 5 and 7

[Record](../registry/archive.toml)

## D5

### ARC-001

**Quantum formalism for clocks** · assumption · assumed · novelty known · since 0.1

Clocks are finite-dimensional quantum systems: states in a Hilbert space split as a tensor product, one factor per clock, with unitary evolution generated by a Hamiltonian.

Source · 0.1-0.2 Iteration 5; 0.3 section 1

[Record](../registry/archive.toml)

### ARC-002

**Weak-field energy-energy coupling** · assumption · assumed · novelty known · since 0.2

Clock couplings follow from the Newtonian potential between masses M_i = m_i + H_i/c^2 at fixed distances, giving H_int = -G H_A H_B / (r c^4).

Assumes [ARC-001](#arc-001)

Source · 0.1-0.2 Iteration 5; 0.3 section 1

[Record](../registry/archive.toml)

### ARC-015

**Gravitational coupling of real clocks is negligible** · computation · reproduced · novelty known · since 0.2

Two 429 THz optical transitions 1 micrometre apart acquire a relative phase at 6.33e-42 rad/s; one radian takes about 5e33 years.

Assumes [ARC-002](#arc-002)

Source · 0.1-0.2 Iteration 5; 0.3 section 5

[Record](../registry/archive.toml) · [test_gravitational_clock_coupling_is_negligible](../tests/test_reference.py)

### ARC-016

**Conditional evolution from a stationary history state** · computation · reproduced · novelty known · since 0.3

For the three-clock network H = n0 + 1.3 n1 + 1.7 n2 - 0.12 n0 n1 - 0.08 n1 n2 and a 256-level reference clock, the state solving (H_R + H - E) Psi = 0 yields, conditioned on each reading t_k, exactly exp(-i H t_k)|+++> up to a global phase, while the network alone is maximally mixed.

D1-054 gives a stationary state of the D1-007 walk in which the site of a moving excitation stands where the reference clock stands here, and no clock is added. What plays that part for an excitation at rest is D1-057.

Assumes [ARC-001](#arc-001)

Source · 0.3 section 2

[Record](../registry/archive.toml) · [test_energies_are_multiples_of_omega](../tests/test_clocks.py) · [test_history_state_satisfies_constraint](../tests/test_clocks.py) · [test_conditional_states_reproduce_schroedinger_evolution](../tests/test_clocks.py)

### ARC-017

**Contrast of a clock in a diagonal network** · theorem · derived · novelty known · since 0.3

For an initial product of |+> states and couplings -J_ij n_i n_j, the interference contrast of clock i is V_i(t) = prod_j |cos(J_ij t / 2)| and its entropy is h_2((1 + V_i)/2); the rate of clock 0 has mean 0.94 and spread 0.06.

Known: this is the decoherence factor of a central spin with Ising couplings (Cucchietti, Paz, Zurek, Phys. Rev. A 72, 052113, 2005). The proof covers the contrast formula and the entropy; the mean and spread of the rate of clock 0 are checked by test.

Assumes [ARC-001](#arc-001)

Source · 0.3 section 3

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-017.md) · [test_contrast_table](../tests/test_clocks.py) · [test_conditional_rate_of_clock_zero](../tests/test_clocks.py)

### ARC-018

**Many independent sources sharpen the rate** · theorem · derived · novelty known · since 0.3

A clock coupled with strength j0/n to n independent sources in |+> has mean rate 1 - j0/2, spread j0/(2 sqrt n) and contrast |cos(j0 t/(2n))|^n, which tends to 1 at fixed t. The limit is not uniform in t.

Known: Gaussian suppression of coherence by many independent spins follows from the central limit theorem (Zurek, Cucchietti, Paz, arXiv:quant-ph/0312207; Cucchietti, Paz, Zurek, 2005).

Assumes [ARC-001](#arc-001)

Source · 0.3 section 4

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-018.md) · [test_many_independent_sources](../tests/test_clocks.py) · [test_independent_sources_brute_force](../tests/test_clocks.py)

### ARC-019

**GHZ-correlated sources do not average out** · theorem · derived · novelty known · since 0.3

With the same total coupling, n sources in a GHZ state give spread 0.06 and contrast |cos(0.06 t)| for every n.

Same mechanism as ARC-018 with fully correlated sources; no claim of novelty.

Assumes [ARC-001](#arc-001)

Source · 0.3 section 4, GHZ counterexample

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-019.md) · [test_ghz_sources_do_not_average_out](../tests/test_clocks.py)

### ARC-020

**Dephasing does not prove entanglement** · theorem · derived · novelty known · since 0.3

Under a diagonal coupling the local contrast of A is the same whether B starts in |+> (A and B become entangled) or in I/2 (they never do): it depends only on the distribution of B's energy.

Assumes [ARC-001](#arc-001)

Source · 0.3 section 5

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-020.md) · [test_dephasing_does_not_prove_entanglement](../tests/test_clocks.py)

### ARC-047

**Subsystems without a privileged split** · question · open · novelty unknown · since 0.8

Does the dynamics itself fix the division of the world into subsystems, or is the division a choice of description?

Answered in part, for networks of two-level clocks with a diagonal pairwise Hamiltonian: such a network has exactly n + 1 divisions into n clocks (D5-004, D5-007), and a tunnelling term on every clock leaves one (D5-009). Whether a Hamiltonian fixes the division into subsystems in general is disputed in the literature (Cotler, Penington, Ranard; Stoica; Soulas, Franzmann, Di Biagio) and stays open.

Source · 0.8 sections 2, 6 and 8

[Record](../registry/archive.toml)

### ARC-048

**Universality of ideal clocks** · question · answered · novelty unknown · since 0.2

Different ideal clocks on the same trajectory must show the same proper time; find the condition on the couplings that guarantees it.

Answered in 0.9.7 by D5-012: the coupling must be proportional to the energies of both clocks. Known from the literature: universal dilation of composite quantum systems requires the mass-energy operator M = m + H/c^2 (Zych, Brukner, Nature Physics 2018, arXiv:1502.00971). Why nature satisfies the condition is ARC-041.

Source · 0.2 postulate 8; 0.3 postulate 7

[Record](../registry/archive.toml)

### D5-001

**Relative readings keep the pairwise form** · theorem · derived · novelty reformulation · since 0.8.2

Relabel the configurations of n >= 2 two-level clocks by n_i -> n_i XOR n_k for every i != k, so that each clock is described as agreeing or disagreeing with clock k. Every energy with only constant, single-clock and pairwise terms is mapped to an energy of the same form, with gaps and couplings given in closed form. With the symmetries of the cube these maps generate a group of order 2^n (n+1)!, and a network with distinct energy levels has at least n + 1 inequivalent readings as n pairwise-coupled clocks. In particular, free clocks read relative to one of them are all coupled to it.

The map is the Ising transformation that trades a field for a coupling to an extra spin, and the group is that of permutations and switchings of the cuts of a complete graph; on basis states it is the Z2 change of quantum reference frame (de la Hamette, Galley 2020, Example 2). The reading as an ambiguity of the division into clocks is the reformulation.

Assumes [ARC-001](#arc-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml) · [Proof](../proofs/D5-001.md) · [test_relative_reading_keeps_pairwise_form](../tests/test_readings.py) · [test_closed_form_of_the_relative_parameters](../tests/test_readings.py) · [test_order_of_the_reading_group](../tests/test_readings.py) · [test_relative_readings_are_not_cube_symmetries](../tests/test_readings.py) · [test_free_clocks_look_coupled_in_a_relative_reading](../tests/test_readings.py)

### D5-002

**Four clocks have exactly five readings** · theorem · derived · novelty reformulation · since 0.8.2

For n = 4 the relabellings that map every pairwise energy to a pairwise energy are exactly the 1920 elements of the group of D5-001. A network of four pairwise-coupled clocks with generic gaps and couplings therefore has exactly five readings: the original one and the four relative ones.

Computer-assisted: one step enumerates the 65536 sign functions on 16 configurations. Superseded by D5-004, which proves the statement for every n >= 4 without computation; the group is the automorphism group of the folded cube, which is known.

Assumes [ARC-001](#arc-001), [D5-001](#d5-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml) · [Proof](../proofs/D5-002.md) · [test_four_clocks_have_exactly_five_readings](../tests/test_readings.py) · [test_order_of_the_reading_group](../tests/test_readings.py) · [test_an_arbitrary_relabelling_breaks_pairwise_form](../tests/test_readings.py)

### D5-003

**Three clocks are exceptional** · computation · computed · novelty known · since 0.8.2

For n = 3 exactly 1152 relabellings keep every pairwise energy pairwise, against 192 in the group of D5-001. A network of three clocks with generic couplings has 24 readings, and the chain of archive 0.3, which has no 0-2 coupling, has 48. For three clocks the pairwise condition is a single linear equation, so it constrains much less than for larger networks.

Exhaustive over all 40320 relabellings. Explained by D5-004: for three clocks the folded cube is the complete bipartite graph K_{4,4}, which has 1152 automorphisms. The order also matches the exceptional isometry group Sym(3) x Sym(4) of the cut cone on four nodes (Deza, Goldengorin, Pasechnik 2006): 1152 / 8 = 144.

Assumes [ARC-001](#arc-001), [D5-001](#d5-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml) · [test_three_clocks_are_exceptional](../tests/test_readings.py) · [test_archive_chain_has_48_readings](../tests/test_readings.py)

### D5-004

**Exactly n + 1 readings for every n >= 4** · theorem · derived · novelty reformulation · since 0.8.2

For every n >= 4 the group of D5-001 contains all relabellings that map every pairwise energy to a pairwise energy, so that a generic network of n pairwise-coupled clocks has exactly n + 1 readings.

Stated as a conjecture in 0.8.2, proved in 0.9.2. The relabellings that keep the pairwise form are the automorphisms of the folded cube, the graph that joins configurations related by an elementary flip, because the projector onto pairwise energies depends only on d (n + 1 - d). The automorphism group of the folded cube is known (Mirafzal, arXiv:1103.4351); the reduction of the question about clock networks to that graph is the contribution here.

Assumes [D5-001](#d5-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml) · [Proof](../proofs/D5-004.md) · [test_projector_depends_only_on_the_folded_distance](../tests/test_readings_folded_cube.py) · [test_reading_group_consists_of_automorphisms_of_the_folded_cube](../tests/test_readings_folded_cube.py) · [test_folded_cube_has_exactly_the_automorphisms_of_the_reading_group](../tests/test_readings_folded_cube.py) · [test_two_steps_apart_means_two_common_neighbours](../tests/test_readings_folded_cube.py) · [test_three_clocks_all_pairwise_relabellings_are_automorphisms_of_k44](../tests/test_readings_folded_cube.py)

### D5-005

**What is the same in every reading** · question · answered · novelty unknown · since 0.8.2

How do the rate, the contrast and the entanglement of a clock change between the readings of one network, and which statements about clock networks (ARC-017 to ARC-020) hold in every reading?

Answered in 0.9.1 by D5-007 and D5-008. The same in every reading: the energy levels and their probabilities, the return amplitude, and the frequencies of each elementary flip. Dependent on the reading: which flips count as clocks, the gaps and couplings, the contrast of a clock and the entanglement between clocks. ARC-017 holds in every reading with that reading's couplings; ARC-018 (many sources sharpen the rate) does not carry over, because the couplings to the reference clock are not small.

Assumes [D5-001](#d5-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml)

### D5-006

**Which terms select a single reading** · question · answered · novelty unknown · since 0.8.2

Which non-commuting terms added to a pairwise-coupled network, for example tunnelling between the two levels of each clock, leave only one reading in which the Hamiltonian is a sum of single-clock and pairwise terms?

Answered in 0.9.1 by D5-009 for the n + 1 readings of D5-001: tunnelling of every clock leaves exactly one. The general question, over all divisions into subsystems, is the subject of the theorem of Cotler, Penington and Ranard and of the opposing result of Stoica (review: arXiv:2512.07468) and is not settled here.

Assumes [D5-001](#d5-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml)

### D5-007

**A reading is a choice of n of the n + 1 elementary flips** · theorem · derived · novelty reformulation · since 0.9.1

A network of n clocks has n + 1 elementary flips: the flip of each clock and the flip of all clocks at once; their product is the identity. Every labelling of D5-001 uses n of them as its clocks and is determined by the one it leaves out: the original reading leaves out the flip of everything, the reading relative to clock k leaves out the flip of clock k. The transition frequencies of each flip do not depend on the reading.

The n + 1 elementary flips are the generators of the folded cube as a Cayley graph, a standard object (Mirafzal, arXiv:1103.4351). Reading them as n + 1 candidate clocks, of which a description uses n, is the reformulation.

Assumes [D5-001](#d5-001)

Source · D5 task 3

[Record](../registry/d5.toml) · [Proof](../proofs/D5-007.md) · [test_every_reading_uses_n_of_the_elementary_flips](../tests/test_readings_invariants.py) · [test_a_relabelling_outside_the_group_uses_other_flips](../tests/test_readings_invariants.py) · [test_frequencies_of_a_flip_do_not_depend_on_the_reading](../tests/test_readings_invariants.py) · [test_frequencies_of_the_flip_of_everything](../tests/test_readings_invariants.py)

### D5-008

**Contrast and entanglement of a clock depend on the reading** · theorem · derived · novelty reformulation · since 0.9.1

The state with every clock in |+> is the same in every reading, but its later contrast is not: in the reading relative to clock k the contrast of clock i is the product of |cos(J'_ij t / 2)| with the couplings of that reading. Free clocks never entangle in the original reading and are periodically maximally entangled in a relative one, with contrast |cos(gap_i t)|. Every reading agrees on the energy levels, their probabilities and the return amplitude.

That entanglement depends on the reference frame is known for quantum reference frames (Giacomini, Castro-Ruiz, Brukner 2019). Consequence for archive 0.3: the time at which a clock becomes unreadable belongs to one reading; for the archive network clock 0 has contrast 0.995 in the original reading and 0.07 relative to clock 2 at t = 1.6.

Assumes [D5-001](#d5-001), [ARC-017](#arc-017)

Source · D5 task 3

[Record](../registry/d5.toml) · [Proof](../proofs/D5-008.md) · [test_uniform_state_is_the_same_in_every_reading](../tests/test_readings_invariants.py) · [test_contrast_in_a_relative_reading](../tests/test_readings_invariants.py) · [test_archive_clock_loses_contrast_much_sooner_in_a_relative_reading](../tests/test_readings_invariants.py) · [test_free_clocks_entangle_only_in_the_relative_reading](../tests/test_readings_invariants.py) · [test_a_product_state_can_be_entangled_in_another_reading_at_once](../tests/test_readings_invariants.py) · [test_what_every_reading_agrees_on](../tests/test_readings_invariants.py)

### D5-009

**Tunnelling selects the reading** · theorem · derived · novelty new · since 0.9.1

Add to a pairwise-coupled network of n >= 3 clocks the terms g_a F_a over the n + 1 elementary flips. Among the n + 1 readings of D5-001, the one that leaves out the flip F_b has only single-clock and pairwise terms if and only if g_b = 0. The number of such readings equals the number of vanishing amplitudes: all n + 1 without tunnelling, exactly one when every clock of one reading tunnels.

Meets the refutation criterion of D5 within the readings compared: the ambiguity of the division into clocks exists only for diagonal, hence degenerate, dynamics. In the spirit of the uniqueness theorem of Cotler, Penington and Ranard, but much weaker: it compares n + 1 readings, not all divisions into subsystems. Literature search of 2026-12-01 (tensor product structures from the Hamiltonian: Cotler-Penington-Ranard; Stoica, arXiv:2102.08620; Soulas-Franzmann-Di Biagio, arXiv:2512.07468): this statement was not found; it is elementary and may be folklore. Outside the n + 1 readings other local descriptions can exist, for example the Kramers-Wannier dual of a chain in a transverse field.

Assumes [D5-001](#d5-001), [D5-007](#d5-007)

Source · D5 task 4

[Record](../registry/d5.toml) · [Proof](../proofs/D5-009.md) · [test_pauli_weights_of_simple_operators](../tests/test_readings_invariants.py) · [test_tunnelling_of_every_clock_selects_the_original_reading](../tests/test_readings_invariants.py) · [test_number_of_local_readings_is_the_number_of_absent_flips](../tests/test_readings_invariants.py) · [test_flip_of_everything_is_one_clock_in_a_relative_reading](../tests/test_readings_invariants.py)

### D5-010

**A wrong reading is good for as long as its reference clock does not tunnel** · theorem · derived · novelty reformulation · since 0.9.2

For a pairwise-coupled network with tunnelling amplitudes g_a on the n + 1 elementary flips, the reading that leaves out the flip F_b describes the network by a Hamiltonian with only single-clock and pairwise terms, up to an error of at most |g_b| t in every amplitude. The reading relative to clock k is therefore a valid local description for times short compared with 1/|g_k|.

The bound itself is the standard estimate for a perturbed unitary evolution; its reading as the lifetime of a description relative to a clock is what is recorded here.

Assumes [D5-009](#d5-009)

Source · D5 task 6

[Record](../registry/d5.toml) · [Proof](../proofs/D5-010.md) · [test_a_wrong_reading_is_good_for_as_long_as_its_reference_does_not_tunnel](../tests/test_readings_folded_cube.py)

### D5-011

**Off-resonant tunnelling keeps a wrong reading good for much longer** · computation · computed · novelty known · since 0.9.2

When the tunnelling amplitude g of the reference clock is small compared with the smallest transition frequency omega of its flip, the error of the reading relative to it stays near 2 g / omega for times up to the order of omega / g^2, far beyond the time 1/g of D5-010. In the computed example g = 0.01 and omega > 0.5: the error at t = 100 is below 3 g / omega while g t = 1.

The behaviour is that of first-order perturbation theory with a second-order level shift g^2 / omega. One example, four clocks; no bound is proved.

Assumes [D5-010](#d5-010)

Source · D5 task 6

[Record](../registry/d5.toml) · [test_off_resonant_tunnelling_keeps_the_wrong_reading_good_for_much_longer](../tests/test_readings_folded_cube.py)

### D5-012

**Dilation is universal exactly for energy-energy coupling** · theorem · derived · novelty known · since 0.9.7

In a network with gaps a_i and couplings J_ij, co-located clocks of different gaps are shifted by the same fraction for every configuration of the sources if and only if J_ij = a_i g_j, with g_j independent of the clock. Applied to every clock as a source as well, this gives J_ij = kappa_ij a_i a_j: a coupling between the energies of the clocks.

The quantum formulation of the equivalence principle (Zych, Brukner 2018). Answers ARC-048 for the model; why nature satisfies the condition is ARC-041. The form of the couplings is not preserved by relative readings, so universality is a statement about one reading.

Assumes [ARC-001](#arc-001)

Source · D5 task 5; archive 0.2 postulate 8

[Record](../registry/d5.toml) · [Proof](../proofs/D5-012.md) · [test_dilation_is_universal_exactly_for_energy_energy_coupling](../tests/test_clocks.py)
