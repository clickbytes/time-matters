"""Choose replication from exact binomial moments before drawing histories."""
import math

import numpy as np
from scipy.stats import binom

DURATION = 32
ACTIVITIES = (1., 1.5, 2.)


def moments(markers, activity):
    mean = variance = 0.
    log_finite = 0.
    counts = np.arange(1, markers + 1)
    for power, coefficient in [(1, 96), (2, -32)]:
        q = math.exp(-DURATION * activity**power / 64)
        weights = binom.pmf(counts, markers, q)
        weights /= weights.sum()
        reading = -coefficient * np.log(counts / markers)
        center = weights @ reading
        mean += center
        variance += weights @ (reading - center)**2
        log_finite += math.log1p(-math.exp(markers * math.log1p(-q)))
    limit = DURATION * (3 * activity - activity**2) / 2
    return mean - limit, variance, -math.expm1(log_finite)


def design():
    for markers in (64, 256):
        arms = [moments(markers, a) for a in ACTIVITIES]
        for power in range(6, 17):
            histories = 2**power
            radius = max(abs(bias) + math.sqrt(var / (.05 * histories)) for bias, var, _ in arms)
            if radius <= 1 and histories * max(sat for _, _, sat in arms) <= .001:
                return markers, histories, radius
    raise ValueError("No bank size meets both frozen criteria")


if __name__ == "__main__":
    print(design())
