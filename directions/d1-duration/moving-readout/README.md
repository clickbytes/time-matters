# How much does one moving readout resolve?

**D1-030, addressing D1-017.** D1-029 selected step 265 to distinguish a
pair of spectra. We apply that design to all 63 positive spectra accepted
by the same fixed rest and spectral count record. Their first half-survival
steps range from 259 to 271. The measurement is a parent-return count in
26,249 independent, identically prepared moving trials with unbiased readout.
Each candidate in turn supplies the true return probability under the assumed
gap coupling. The calculation integrates over fresh counts before any such
measurement is made.

## What counts as a useful result?

The target fixed before the calculation is a **nonempty interval of width
at most six steps**. Width is the largest surviving crossing minus the
smallest. For candidate probability $p$ and $N=26249$, let $Q_p(a)$ be
the smallest count whose binomial cumulative probability reaches $a$.
Retain the candidate for every integer count from $Q_p(0.025)$ through
$Q_p(0.975)$ inclusive. Each excluded tail has probability at most 0.025.
Consequently, if the generating candidate belongs to the family, the
retained set includes it with probability at least 95%. This coverage is
conditional on the fixed calibration and candidate family. The six-step
width is a separate outcome. An empty set counts as a failure.

For each possible count, take the earliest and latest crossing among the
survivors. Sum the binomial mass of the successful counts separately for
each generating spectrum. Grouping adjacent counts with the same acceptance
set gives the exact discrete probability up to floating-point evaluation.
The [results](results.json) give every candidate's parameters, first crossing,
predicted probability, success, empty-set probability and coverage, plus the
full count-to-interval map at 265.

| Design at the same shot budget | Lowest success probability | Median across the 63 candidates |
|---|---:|---:|
| Step 265, fixed in D1-029 | 9.56% | 34.33% |
| Step 538, selected by maximising worst-case success over integer steps 0–623 | 28.78% | 62.13% |

At 265 the highest success probability was 78.43%. The hardest candidate
(warp +0.02, tilt −0.10) crosses at 265 and predicts return probability
0.499192. For example, 13,125 returns would retain crossings from 261 to
270, a width of nine. Across the 63 possible sources, step-265 coverage
ranges from 95.03% to 95.11%, and the largest empty-set probability is 2.48%.
The median describes this enumerated grid; no physical prior over spectra
was used. Step 538 is selected on the same family. Its advantage on new
calibrations and on spectra outside this grid remains open.

~~~sh
uv run --locked python directions/d1-duration/moving-readout/reproduce.py
uv run --locked pytest tests/test_moving_readout.py
~~~

## Decision and next branches

The moving readout can narrow the range, but neither single-step design
frequently halves it for the hardest admissible source. The inference is a
prediction inside the specified walk and finite family.

| Direction | First test and decision |
|---|---|
| **Prioritise independent calibration records.** | Freeze steps 265 and 538 and the shot budget. Regenerate candidate families from independent rest and tail count seeds. On families with initial width above six, compare worst-case success at the two fixed steps. Repeated gains would support using 538 beyond the discovery record. |
| Combine moving steps | Split the same 26,249 shots between two steps, account for joint coverage, and compare the worst case with 28.78% on the original family. |
| Enlarge the spectral family | Add independently varied shell weights or positions and rerun acceptance. Determine whether additional compatible spectra leave wider crossing intervals. |
