# D1-038 fixed comparison

Use the six D1-033 cell centres and the undeformed star, eight fresh
calibration records per source (seed 40000 + 100 times source index +
replicate, both zero-based). Keep step 265, both couplings, 26,249 and
1,000 moving shots, and D1-037's shot allocations and bias tolerances.

Reset a synthetic reference oscillator at preparation, with period 32
walk steps. Its phase comparator triggers with a centred von Mises phase
offset of concentration 20. The coarse cycle counter slips by one period
on 1% of triggers, equally often early or late, independently of phase.
Round the phase offset to the nearest step and add the counter offset.
Clamp triggers before preparation to step zero. Use fresh independent
triggers drawn from the same stationary response for rest and moving shots.

Fit the core radius as the empirical 98th percentile of absolute trigger
delay on 8,000 independent logged triggers (seed 41000). Validate on
20,000 further triggers (41001). Bound the outside-core probability
with a one-sided 99.5% exact binomial limit and the unconditional mean of
absolute delay inside the core with a one-sided 99.5% Hoeffding limit.
Give rest and radial count calibration 98.5% simultaneous coverage and
moving-count prediction 97.5% coverage. Score disjoint count bands for
each budget and report worst-case separation over all 56 records.

The analytic oscillator law supplies synthetic data and a simulation
control. The inference rule receives only the validated timing limits and
the rest and tail counts. Compare both models using the same clock, with
an inconclusive outcome if both or neither accept the moving count.
