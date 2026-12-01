# Fixed protocol for D1-032

Use fresh calibration seeds 101 through 200 inclusive with the D1-031
generator, observations, acceptance rule and 775 candidate spectra.
Report all records. Score records with initial crossing width above six.

Allocate 13,124 independent parent-return trials to step 265 and 13,125 to
step 538. For each candidate invert an equal-tail binomial count interval
with marginal coverage at least the square root of 0.95 at each step.
Retain the candidate if it passes both intervals. Independence of the two
new samples gives at least 95% joint coverage conditional on the generating
candidate belonging to the calibrated family.

Success means a nonempty retained interval of crossing steps with width at
most six. Compare the minimum success probability over all candidates with
the larger of the two D1-030 single-step minima obtained with all 26,249
trials at one step. Select this single step from the calibration before
either moving count is observed (choose 265 for equal scores).

Use exact binomial outcome probabilities. Report paired gains, wins,
losses and ties (absolute tolerance 1e-12), the median paired gain, and
the exact two-sided 95% binomial interval on win frequency. Prefer the
split design if the lower endpoint exceeds one half.
