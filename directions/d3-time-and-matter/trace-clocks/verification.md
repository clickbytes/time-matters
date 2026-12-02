# Independent endpoint calculation

The [identifiability proof](../../../proofs/D3-011.md) gives the endpoint laws for the two marker banks, including identical records across an arbitrary silent interval.

The independent program enumerates both survivor counts from 0 to $M$ and weights the estimator outcomes by the product of their exact binomial probabilities. It also integrates the conservative confidence interval coverage, including saturation, and computes the probability that a midpoint-to-end pair ties. For each marker, a change requires survival to the midpoint and firing in the second half. If the halves have hazards $x,y$, the tie probability for a whole channel is $[1-e^{-x}(1-e^{-y})]^M$.

Across the 40 production cells the largest absolute difference from exact coverage is 0.000749. The largest discrepancy in conditional mean error, absolute error or squared error is 3.025 Monte Carlo standard errors. At $M=64,T=48,a=2$, exact saturation probability is 0.0380663, finite-estimate MAE is 23.3105, and unconditional coverage is 0.999480. At $M=256$ the corresponding values are 0.00000210, 11.6294 and 0.998948. The intervals cover generously despite substantial error for an individual history.

Run `uv run --locked python directions/d3-time-and-matter/trace-clocks/verify.py` from the repository root.
