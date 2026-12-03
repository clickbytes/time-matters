# P14: the quantum twin paradox on the walk

State: protocol frozen, study run (`uv run python -m paradoxes.P14.run`, about 50 s), tests pass
(`paradoxes/P14/test_p14.py`, about 8 s). The chapter is not yet updated with these results.

## Question

Does a carrier whose internal state is a superposition of two rest phases reproduce the
Zych et al. loss of visibility V = |cos(Δφ/2)|, with Δφ taken from the time the carrier
carries and no added rule? (D3-015, D1-095; protocol in `protocol.md`.)

## Method

- Walk step U = S·C(θ), dispersion cos ω = cos k cos θ, field θ_j = q_j b(x). Level 1 has
  θ = 0.3 on path A (the protocol fixes only ratios, so this value is a choice of the study),
  level 2 has θ(1 + η). Case S: path B has θ(1 + β), both packets at rest (k0 = 0). Case V: the
  same θ on both paths, B with group velocity v (k0 from `dispersion.split_momentum_at_speed`
  with θ_2 = 0).
- Packets: amplitude a(k) = exp(−σ_x² (k − k0)²), σ_x = 20, times the positive-band eigenvector
  of the step (upper component real and positive).
- Realisation of the uniform regions: each path and each level is evolved separately and
  exactly in momentum space (phase e^{−iωn} per momentum), on a momentum grid |k| ≤ 0.25 with
  spacing 1e-4 (finer for the long searches, 1/(n·bound)). This is the limit of an arbitrarily
  large ring per path: no packet ever meets a boundary or a neighbouring region. A real-space
  walk on a ring (`test_momentum_space_evolution_equals_real_space_walk_steps`) reproduces the
  overlaps to 1e-9.
- V(n) is computed as written: numerator |Σ_j ½ ⟨φ_jA|T φ_jB⟩|, denominator the same with θ_1 for
  both levels (the level-1 overlap). T is one operator: boost by −k0, then translation of B onto
  A's centre by n times the difference of mean group velocities of the carrier without splitting.
- Prediction: V_Z = |cos(Δφ/2)|, Δφ = n[Δω_A − Δω_B], Δω_P = ω(k_P, θ_2P) − ω(k_P, θ_1P). In case S
  k = 0 (exact). In case V V_Z is averaged over |a(k)|² with k the momentum of A and k + k0 that of B.
- D1 uses every tick up to n_max = min(4000, second zero of V_Z) (always 4000). D2 searches the first
  minimum of V and of V_Z beyond the 4000 ticks (scan, then golden section, tolerance 1e-5 n0), on a
  grid fine enough for the phase slope, using the same exact V(n).

## Results

Controls (all pass): C1 (η = 0) and C2 (β = 0, v = 0) give V − 1 = 0 to machine precision in
all 8 cases.

| Decision | Threshold | Case S | Case V |
|---|---|---|---|
| D1 max abs(V − V_Z), n ≤ 4000 | 1e-3 | 3.46e-6 (pass) | 0.0223 (fail) |
| D2 relative difference of n0 | 1 % | 5.7e-4 (pass) | 0.50 (fail) |
| D3 strontium first zero | 10.676 s | 10.6759 s, rounds to 10.676 (pass) | |

- Case S: all four cases agree. The sensitivity is real only for η = β = 1e-2 (largest 1 − V_Z is
  1.8e-3); for smaller η, β the 4000 ticks barely leave V = 1 and D1 is nearly empty. D2 is the
  sharp test: n0 = 104660 (walk) against 104720 (prediction) at η = β = 1e-2, 10471903 against
  10471976 at η = β = 1e-3.
- Case V, D1 (max deviation): v = 0.1 passes at both η (3.1e-5 for η = 1e-3, 7.7e-4 for η = 1e-2, the
  latter with an effect size of only 1.8e-3); v = 0.3 fails at both (2.2e-3 for η = 1e-3, 0.0223 for
  η = 1e-2 with effect size 0.052). D2 fails in all four cases (relative differences 0.10, 0.10, 0.17,
  0.50 for (η, v) = (1e-3, 0.1), (1e-3, 0.3), (1e-2, 0.3), (1e-2, 0.1)). `cases.csv` also gives the
  deviation against the non-averaged V_Z (`max_dev_central`) and with a translation set level by level
  (`max_dev_per_level`); for η = 1e-2, v = 0.3 these are 0.0149 and 0.0125, still above 1e-3.
- Not in the protocol (`diagnostic_theta.csv`): for η = 1e-2, v = 0.3, reducing θ to 0.15 and 0.075
  makes the deviation relative to the effect larger (0.43, 4.3, 17), because k0 (0.097, 0.048, 0.024)
  becomes smaller than the momentum spread of the packet (σ_a = 0.035). The paths then overlap in
  momentum and "momentum average of V_Z" is a poor description. The fixed σ_x = 20 is the limit.

## Decisions against the frozen thresholds

- D1: case S 3.46e-6 ≤ 1e-3, agrees. Case V 0.0223 > 1e-3, does not agree.
- D2: case S 5.7e-4 ≤ 1 %, agrees. Case V up to 0.50 > 1 %, does not agree.
- D3: the module reproduces 10.676 s (10.6759 s unrounded).

## Implied verdict

Case S (clock rate set by gravitational potential): known, the walk reproduces Zych et al. with the
carried clock (novelty: reformulation). Case V (speed): a disagreement beyond the thresholds in cases
passing C1 and C2, by the verdict rule "new". The cause the diagnostics point to is that the momentum
spread of the packets (and the dependence of the packet velocity on the internal level) is not
negligible against k0 and Δφ(k) varies across the packet, so V is not |cos| of one phase. Whether this
counts as the walk contradicting Zych et al., or as the finite packet width of the setup, is for review;
the protocol does not decide it.

## Protocol issues

- θ is not fixed by the protocol; θ = 0.3 was chosen (not tuned). Other values are in the diagnostic only.
- In the grid η, β ≤ 1e-2, so Δφ never reaches π within 4000 ticks (n0 between 1e5 and 1e7). Thus
  n_max = 4000 in every case, and D1 is weak in case S. D2 can only be evaluated beyond 4000 ticks;
  closest literal reading: the same V(n) evaluated exactly at those ticks (the momentum-space evolution
  has no cost in n).
- "First zero" of the averaged V_Z in case V is not a zero (its minimum is 0.46 to 0.63). D2 compares the
  tick of the first local minimum of V and of the averaged V_Z.
- The formula has one T; its level dependence is not stated. Primary reading: T fixed by the carrier
  without splitting (denominator). The per-level reading is in `max_dev_per_level`. The order boost then
  translation was used; the other order only adds a phase common to both levels with a common T.
- T's translation uses n times the mean group velocity difference, not the exact centroid (a constant
  Berry-phase offset of the spinor gauge is not removed).
- D3 is computed with `quantum_units.first_dark_time`; the zero is 10.676 s (D3-015 states 10.68 s; the registry is corrected separately).
