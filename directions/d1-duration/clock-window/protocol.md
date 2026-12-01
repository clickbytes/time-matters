# Fixed protocol for D1-037

Compare the two D1-007 couplings using the moving readout labelled 265.
Use the six D1-033 cell centres in their original order and the undeformed
star, with 8 fresh rest and tail records per source. Use seeds
30000 + 100 times the zero-based source index + replicate (0–7).
Keep all 56 records. Use the existing calibration shot counts; give the
simultaneous rest and tail event 97.5% coverage. In inference allow an
additional 0.005 absolute rest probability bias, 0.002 upward error
allowance on cumulative tails, and 0.01 absolute moving readout bias.
Generate nominal unbiased rest and tail counts. Bias allowances are design
tolerances, not instrument measurements.

A reading labelled 265 means that the true step lies in 265 ± h, for
h = 0, 4, 12, 24. Allow any distribution in this window. Assume clock
errors are independent of the return outcome conditional on the true
step, and fresh moving trials are independent and identically prepared.
Calibration still uses the original time-labelled rest settings.

At every included step use D1-026 for A over all calibrated measures and
the simultaneous rest interval for B. Take the hull over steps within each
model and expand for moving bias. Using 26,249 trials, retain each model
between the lower and upper equal-tail binomial prediction bounds with
97.5% coverage. Select a model only when exactly one accepts the count;
otherwise report an inconclusive outcome. Repeat at 1,000 trials as a
specified budget sensitivity check. Report separated count bands and
the minimum probability gap A minus B across records. Use exact binomial
probabilities to assess decisions for each source at true step 265 with
zero bias. Do not select times, tolerances or budgets from these results.
