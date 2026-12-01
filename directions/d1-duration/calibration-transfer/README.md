# Does the choice of moving step transfer to new calibrations?

**D1-031, addressing D1-017.** Step 538 maximised worst-case resolution
among the 624 steps scanned on the discovery calibration. To test that
choice, we fixed the two steps, shot budget, seed list and decision rule
before computing the comparison. [Frozen protocol](protocol.md).

## Preparation, observable and inference

Each seed generates a fresh set of 327 rest frequencies (15,000 independent
preparations per setting) and one 300,000-shot radial histogram from the
same nominal star. We rebuild the family from all 775 spectral candidates.
For each retained spectrum we use its first moving half-survival step
and predicted return probabilities at 265 and 538. For each of the two
designs, D1-030 sums the binomial probabilities of all outcomes of 26,249
fresh trials that leave a **nonempty crossing interval of width at most six**.
The lower of the success probabilities across the retained spectra is the
design score (minimum taken over the entire family). The width target is
fixed even when the initial width differs from twelve.

## Paired results

All 100 records were eligible, with 38–82 compatible spectra and starting
widths of 8–16 steps. There were no empty or already narrow families.

| Statistic across calibration records | Step 265 | Step 538 |
|---|---:|---:|
| Records with the higher worst-case success probability | 33 | 67 |
| Median worst-case success probability | 9.56% | 12.06% |
| Records with worst-case success above 50% | 0 | 1 |

The frequency of wins for 538 was 67%, with an exact two-sided 95% binomial
interval of **56.88%–76.08%**, above the protocol threshold of one half.
The median *paired difference* was **+2.56 percentage points**, with a
range of −7.28 to +30.82 points. The original seed had a gain of +19.22
points. Seed 9 favoured 265 (38.64% versus 31.36%); seed 31 favoured 538
(29.68% versus 60.51%). The win-frequency interval describes repeated
calibration records under the nominal model. The success probabilities
describe fresh moving counts conditional on each record. These conclusions
depend on the generator, deformation grid, readout model and shot budgets.
[All paired results](results.json).

~~~sh
uv run --locked python directions/d1-duration/calibration-transfer/reproduce.py
uv run --locked pytest tests/test_calibration_transfer.py
~~~

## Decision and next branches

Step 538 is the better fixed default more often under this model. Its limited
absolute success in the hardest cases motivates testing a second time point.

| Direction | First test and decision |
|---|---|
| **Prioritise two moving steps.** | Freeze an approximately equal split of 26,249 shots between 265 and 538. Invert joint counts with at least 95% coverage. Compare worst-case success on fresh records against the better single step selected from the calibration before moving counts arrive. |
| Vary the generator | Change the nominal star coupling or density of product levels. Rebuild the families and compare the same two fixed times. A reversal would restrict the recommendation to this benchmark. |
| Enlarge the spectral family | Add independently variable shell weights and verify each candidate against the original observations. Check whether wider intervals erase the measured advantage. |
