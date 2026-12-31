# MG III / R02 · Swapped-readout design review for issue #50

31 December 2026 UTC. Prospective design and synthetic controls only. Base [4ba4355](https://github.com/clickbytes/time-matters/tree/4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1), [issue 50](https://github.com/clickbytes/time-matters/issues/50), [local intake](../../docs/material-time.md). D1-085 and D1-092 are known before this plan. No empirical contrast will be manufactured from missing observations. No claim status, paper or release change.

## Question

Can a two-speed, two-carrier experiment cancel both quadratic temporal drift of the carrier ratio and a different quadratic readout drift by changing speeds and swapping readouts? Which biases are observationally identical to a change in the physics? The question concerns the design for acquiring missing data. No facility feasibility is assumed.

## Frozen model and search

A block at index t = 0,...,N−1 measures both A and B simultaneously with separately fitted positive rates. s = −1 or +1 means low or high boost. d = +1 for A on readout 1 and B on 2, −1 for the reverse. y is log(A/B), always in carrier order. Model its mean as

    y_t = P₂(t) + s_t θ / 2 + d_t Q₂(t) + d_t s_t b

where θ = log K, K = (A_high / B_high) / (A_low / B_low). P₂ and Q₂ are arbitrary independent polynomials through degree two, and b is a constant readout contrast depending on setting. Use the fixed estimator 2 sum(s y)/N. Simultaneous common multiplicative nuisances cancel within a block.

Search N = 4, 8, 12, 16, 20, 24 in ascending order, stopping at the first feasible length. Require equal occupancy of the four (s,d) cells and exact unbiasedness for every coefficient above. Use exact integer moment tests. Count labelled designs at each examined N before sign or time symmetries. Within the first feasible N, minimize absolute cyclic one-block speed correlation |sum(s_t s_{t−1})|, then total changes of speed plus changes of wiring including wrap, then lexicographic (s,d) with −1 first. Report if a lag term survives. This search does not optimize other weights, irregular cadence, finite preparation overhead or arbitrary lag kernels.

## Controls and decision

- Recompute the winning contrast by direct rational substitution of individual nuisance columns and of their sum with θ = 1/100. Check the four cell counts and independent design-matrix rank on the chosen schedule.
- Remove each block in turn. Check exact estimability of θ with new linear weights allowing all frozen nuisance columns. For estimable deletions compare minimum variance under independent equal log-ratio variance to the intact baseline.
- Probe unmodelled drift with t scaled to [−1,1], testing cubic P and cubic Q separately. Inject a setting-specific carrier offset proportional to s and exhibit two distinct physical θ with indistinguishable records. Compare a simultaneous common change of rates with a differential change.
- Check real source eligibility against #50. Keep K missing unless matched states, speeds, independently reconstructed rates and uncertainties are available. No discovery, equivalence or power claim. Pre-existing methodological precedents will be credited. Independent replication and physical validation remain separate gates.
