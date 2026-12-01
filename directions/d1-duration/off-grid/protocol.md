# D1-033 fixed protocol

Freeze the 775 D1-029 inference spectra and the D1-032 reference design.
Use six cell centres (warp, tilt): (−0.29,−0.575), (−0.29,+0.575),
(−0.01,−0.025), (+0.01,+0.025), (+0.29,−0.575), (+0.29,+0.575).
For each centre use its lower/lower and upper/upper grid corners as
equally weighted controls (offsets ±0.01 and ±0.025 respectively).
Round parameters to three decimals. The six cases probe central and
near-boundary cells; they do not represent a random sample of all cells.

Generate 30 new rest and tail calibration records per position using seed
10000 + 1000 times the zero-based cell index + 100 times the zero-based
position index + replicate (0–29). Position order is centre, lower, upper.
Include all records irrespective of initial width. Select the single moving
step (265 or 538) from the calibrated grid by worst-case width-six success,
breaking ties in favour of 265. Use all 26,249 independent moving shots there.

Compute the true first crossing and return probability from the generating
spectrum. Average over fresh moving counts by exact binomial integration.
The primary outcome is inclusion of the true crossing in the final closed
interval. Count an empty calibration or moving interval as a failure.
Separate calibration exclusions (empty family or true crossing outside
its hull) from later losses. Compare each centre with the mean of its
two controls, then average the six contrasts equally. Report absolute
coverage and the probability of a covered interval of width at most six.
Numerical coverage is a benchmark estimate over simulated calibrations.
