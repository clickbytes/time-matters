# Pre-freeze protocol review for the two split-step product (#16)

**Disposition: PASS to freeze.** Reviewed the revised draft and the prior conventions, without deriving a result for the new family.

- **Operator and ordering.** The factor order matches the earlier `split_branch_obstruction(first, second)` in [local_common_time.py](../../../src/hrcm/local_common_time.py) when the first pair is `(a,b)` and the second is `(c,d)`. The earlier implementation lists factors for the second pair first, and within each pair uses positive shift on the second component, then the second coin, then negative shift on the first component and the first coin. The draft fixes both products explicitly and normalizes the positive rest phase by requiring the sum of coefficients to equal one.
- **Branch and identity.** The draft requires a regular continuation from positive rest phase and continuously differentiable F. It distinguishes D1-074 necessity from local sufficiency at nonzero momentum curvature. It requires the real-analytic identity on the connected plane, the holomorphic continuation in momentum, and a locally simple implicit branch before invoking affine complex root motion. Repeated, absent or otherwise unsuitable simple roots do not by themselves imply an exclusion.
- **Coverage and verdict.** All nonnegative simplex faces and vertices remain in scope. An example must give an exact open-patch identity, and an exclusion must cover every permitted tuple. Formal expansions or sampling alone do not suffice. An unresolved proof gap is an allowed, explicit result. The outcome cannot settle finite-range locality in general.

No calculations or study implementation were run. This review concerns protocol readiness only.
