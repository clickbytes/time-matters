# D1-039 comparison protocol

Freeze this design before evaluating the weighted prediction. Use the same
seven spectra, label 265, binomial count rule, rest and radial sample sizes,
two moving budgets, bias allowances and 1% / 1.5% / 2.5% error allocations
as D1-038. The paired replay uses its exact count seeds and validation log.
The old overlap count is already known.

Use the 20,000 validation triggers. Fix one bin per integer offset within
four steps of −32, zero and +32, and an overflow bin for everything else.
Compute simultaneous exact binomial limits by splitting the 1% clock
budget equally across bins and tails. Move empirical overflow to zero in
the reference distribution. Bound the unknown response using bin-weight
errors times a step-dependent bound on the change in either return
probability, plus the upper bound on overflow mass.

Average the moving and rest pair kernels under that reference distribution
before applying D1-026. Use one parent spectrum across delays and clamp
the true step at zero. Retain the direct timed rest prediction for B. Use
only the weighted rule for model selection. Score each budget separately.
Report how many of the 17 previous overlaps close and whether any of the
39 previously disjoint records lose separation.

Validate on eight new records per source using seed 50000 + 100 times
source index + replicate, both zero-based. Give each fresh record its own
20,000-trigger log with seed equal to the count seed plus 10000. Use the
exact stationary oscillator law only for simulation and scoring. Report
count-band separation, inclusion of both nominal model probabilities in
their prediction intervals, and the probability of a wrong selection
integrated over moving counts. Give the narrowest probability gap and
identify the record limiting transfer. A successful replay alone does
not validate the procedure.
