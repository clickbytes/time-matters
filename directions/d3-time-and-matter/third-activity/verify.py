"""Audit rounded or full-precision tables using independent joint endpoint laws."""
import argparse
import csv
import math
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import binom


def verify(directory):
    with (directory/"results.csv").open() as f:
        rows = list(csv.DictReader(f))
    with (directory/"counts.csv").open() as f:
        frequencies = defaultdict(dict)
        for r in csv.DictReader(f):
            a = float(r["activity"])
            pair = int(r["survivors_first"]), int(r["survivors_second"])
            frequency = int(r["frequency"])
            assert pair not in frequencies[a] and frequency > 0
            assert all(0 <= k <= 256 for k in pair)
            frequencies[a][pair] = frequency
    levels = (1., 1.5, 2.)
    assert sorted(frequencies) == list(levels) == [float(r["activity"]) for r in rows]
    n, h = 256, 4096
    support = np.arange(1, n+1)
    readings = 32 * (np.log(support[None, :]/n) - 3*np.log(support[:, None]/n))
    radius = 0.
    for a in levels:
        joint = np.outer(binom.pmf(support, n, math.exp(-a/2)),
                         binom.pmf(support, n, math.exp(-a*a/2)))
        assert h * (1-joint.sum()) < .001
        joint /= joint.sum()
        expected = np.sum(joint*readings)
        var = np.sum(joint*(readings-expected)**2)
        radius = max(radius, abs(expected-16*(3*a-a*a)) + math.sqrt(20*var/h))
    largest = 0.
    for a,r in zip(levels,rows):
        hist = frequencies[a]
        assert int(r["markers"]) == n and int(r["histories"]) == sum(hist.values()) == h
        sat = sum(v for (i,j),v in hist.items() if not (i and j))
        assert sat == int(r["saturated"])
        if sat:
            assert r["decision"] == "inconclusive" and not r["lower"] and not r["upper"]
            continue
        mean = math.fsum(v * 32*(math.log(j/n)-3*math.log(i/n)) for (i,j),v in hist.items()) / h
        lo, hi = mean-radius, mean+radius
        largest = max(largest, abs(mean-float(r["mean"])), abs(lo-float(r["lower"])), abs(hi-float(r["upper"])))
        includes32, includes36 = lo <= 32 <= hi, lo <= 36 <= hi
        verdict = "inconclusive"
        if a == 1.5 and includes32 != includes36:
            verdict = "predicted_shift" if includes36 else "challenges_prediction"
        elif a != 1.5 and includes32:
            verdict = "control_pass"
        assert r["decision"] == verdict
    assert largest < 1e-9, largest
    return largest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).parent)
    print(f"Maximum mean or interval endpoint discrepancy: {verify(parser.parse_args().data):.3g}")
