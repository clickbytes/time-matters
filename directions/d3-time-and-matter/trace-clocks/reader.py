"""Blind inference from permanent marker IDs and the known bank size."""
from functools import lru_cache

import numpy as np
from scipy.stats import beta

from hrcm.trace_clocks import read_order


@lru_cache(maxsize=2)
def hazard_bounds(markers):
    count = np.arange(markers + 1)
    tail = .025 / 2
    low = np.zeros(markers + 1)
    high = np.ones(markers + 1)
    low[1:] = beta.ppf(tail, count[1:], markers-count[1:]+1)
    high[:-1] = beta.ppf(1-tail, count[:-1]+1, markers-count[:-1])
    with np.errstate(divide="ignore"):
        return -np.log(high), -np.log(low)


def read(first, second, markers, *, silent_intervals=False):
    """Infer order and elapsed time with access only to shuffled observations."""
    both_order = read_order(first, second)
    one_order = read_order(first[:, :1], second[:, :1])
    # Persistence makes the union the later endpoint even in an exact tie.
    occupied = np.bitwise_count(first | second).sum(axis=-1, dtype=int)
    survivors = markers - occupied
    finite = np.all(survivors > 0, axis=1)
    estimates = np.full(len(first), np.nan)
    hazards = -np.log(survivors[finite] / markers)
    estimates[finite] = 32 * (3*hazards[:,0] - hazards[:,1])
    hlow, hhigh = hazard_bounds(markers)
    s1, s2 = survivors.T
    lower = np.maximum(0., 32*(3*hlow[s1] - hhigh[s2]))
    upper = 32*(3*hhigh[s1] - hlow[s2])
    if silent_intervals:
        # Estimated active time only lower-bounds the external duration.
        upper = np.full(len(first), np.inf)
        estimates[:] = np.nan
    return dict(order_one=one_order, order_both=both_order, estimates=estimates,
                saturated=survivors==0, lower=lower, upper=upper)
