# MG III / R02b · Cubic drift and calibration transfer

31 December 2026 UTC, prospective extension for [#50](https://github.com/clickbytes/time-matters/issues/50) after reading the quadratic result. [First plan](https://github.com/clickbytes/time-matters/blob/e2375be832753c4de6cd97a6e7cdc430ece61199/reviews/mg3-clock/PLAN.md). The first search returned 104 labelled schedules at N=16 and the selected one leaks both cubic terms. The exact setting-by-carrier ambiguity survives readout swaps. Preserve this preceding result.

## Design extension

Repeat the first search with both polynomials through degree three on the grid 4, 8, 12, 16, 20, 24, 28, 32, stopping at first feasible length. Retain all other constraints, tie breaks and the same mean model. Use meet-in-the-middle exact power sums. If no such design exists, report that scoped result. At the first feasible N report the counts, cyclic lag response and minimum switch count under the first tie break. Check all single-block omissions by a rational matrix calculation. For both designs also compute responses to unit offsets at the first speed transition under no preceding block, using lag zero in block zero and the previous speed sign thereafter. Document if the cyclic control requires warm-up.

Independently of the search algorithm above, cross-check the original quadratic enumeration using this power-sum implementation. Recompute the rank and exact variance factors in the original quadratic deletions by matrix inversion. These checks are by the same reviewer. They do not meet the separate-agent replication gate.

## Calibration extension

On the originally selected quadratic schedule, model a carrier-specific setting bias as sη/2 added to the physical blocks. Independently prepared calibration records have known true log ratio subtracted, unknown own polynomial and swapped-readout drift through degree two plus d s b with own b, shared η, and no θ. At most one calibration record may be added at each of the same block indices (same s, d). Enumerate all calibration subsets by increasing cardinality through the first estimable size. Use exact linear estimability for θ, allowing unidentified nuisance coefficients. Count successful subsets at the minimum. Minimize variance for unit independent log-ratio errors within that size, then choose lexicographically earliest time indices. Compare to paired calibration in every block. Repeat the rank argument with unknown calibration transfer error sδ/2. For |δ|≤D establish the identified set in the noiseless mean model. Explicitly distinguish this bound from confidence limits. Report the physical assumptions needed for a calibration process to test the readout chain.

No empirical update or registry promotion. Freeze the extension separately from the original protocol.
