# Does an equal split improve lifetime resolution?

**D1-032, addressing D1-017.** After a new rest and spectral calibration,
should the full budget go to the better of steps 265 and 538, or should
both steps be measured? The comparison uses the D1-031 generator, candidate
grid and 100 fresh calibration seeds, 101–200. The allocation, comparator,
eligibility and decision threshold were fixed in the [protocol](protocol.md).

## Preparation and observable

Each calibration retains the positive spectra consistent with its rest
and tail counts. Each accepted spectrum in turn supplies the true parent
return probabilities at both times and its first half-survival step. The
single-step design selects the time with the larger minimum success
probability from that calibration alone, then uses all 26,249 moving trials
there. The split design uses 13,124 fresh trials at 265 and 13,125 at 538.
Success requires a nonempty interval of possible crossings with width at
most six steps. The score for either design is the minimum probability of
success over the same calibrated family.

## Joint count calculation

For each candidate and each time, retain the inclusive interval between
binomial quantiles at $a$ and $1-a$, with $a=(1-\sqrt{0.95})/2$. Marginal
acceptance has probability at least $1-2a$. For independent trial batches
the probability of retaining the generating candidate at both times is
therefore at least 0.95. This bound is conditional on its presence in the
calibrated family and on unbiased binomial readout.

Partition each count axis at all candidates' acceptance boundaries. Within
each resulting rectangle the intersection of accepted candidates is
constant. Take its earliest and latest crossings and sum the probability
of each successful rectangle (product of its two binomial masses) under
each possible source. The [tests](../../../tests/test_split_readout.py)
also sum individual count pairs in a small independent control.

## Paired results

All 100 records were eligible, with 39–82 accepted spectra and initial
widths of 8–17 steps. The single-step comparator chose 265 on 33 records
and 538 on 67.

| Statistic across records | Best single step from calibration | Fixed split |
|---|---:|---:|
| Records with the higher score | 47 | 53 |
| Median score | 13.01% | 13.58% |
| Lowest score | 0.47% | 8.03% |
| Highest score | 62.53% | 35.52% |

The median **paired** gain was +0.81 percentage points. The exact two-sided
95% interval on split win frequency was **42.76%–63.06%**. The pre-specified
criterion for preferring the split was a lower endpoint above 50%. The
lowest candidate-level joint coverage across these records was 95.05%.
Seed 147 gained 10.09 points (0.85% to 10.94%); seed 171 lost 27.01
points (62.53% to 35.52%). These figures concern a fixed grid, nominal
generator, allocation and rectangular count rule. [Per-record results](results.json).

~~~sh
uv run --locked python directions/d1-duration/split-readout/reproduce.py
uv run --locked pytest tests/test_split_readout.py
~~~

## Decision and next branches

Keep the calibration-selected single step as the reference design. The
split improved the lowest observed score, but its overall win frequency
failed the decision criterion. All reported coverage guarantees so far
assume a true spectrum on the search grid.

| Direction | First test and decision |
|---|---|
| **Prioritise sources between grid points.** | Freeze the inference grid. Generate calibration and moving counts at intermediate warp and tilt values and at matched on-grid controls. Compare end-to-end inclusion of the directly propagated crossing, counting empty sets as failures and recording calibration failures separately. A loss relative to controls would motivate broadening the family before refining allocation. |
| Change the joint count rule | At the same two steps and allocation, invert a joint likelihood-ordered acceptance region calibrated to at least 95% for each candidate. Compare worst-case width-six success on fresh records. |
| Change the physical benchmark | Vary the nominal coupling or product-level density and repeat the two designs. Determine where their ordering survives. |
