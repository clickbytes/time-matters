"""Run the frozen challenge using the original blinded D3-010 reader."""
import argparse
import csv
from collections import Counter
from pathlib import Path
import runpy

import numpy as np

from design import ACTIVITIES, DURATION, design
from hrcm.trace_clocks import simulate_pairs

ROOT = Path(__file__).resolve().parent
read = runpy.run_path(str(ROOT.parent / "trace-clocks/reader.py"))["read"]


def run_arm(markers, histories, radius, index, activity):
    rng = np.random.default_rng(np.random.SeedSequence([20261202, 43, index]))
    counts = Counter()
    estimates = []
    for start in range(0, histories, 256):
        first, second, _ = simulate_pairs(rng, markers, min(256, histories-start), [(DURATION, activity)])
        estimates.extend(read(first, second, markers)["estimates"])
        survivors = markers - np.bitwise_count(first | second).sum(axis=-1, dtype=int)
        counts.update(map(tuple, survivors))
    finite = np.isfinite(estimates)
    saturated = int(histories - finite.sum())
    mean = float(np.mean(np.asarray(estimates)[finite])) if finite.any() else None
    low = high = None
    decision = "inconclusive"
    if not saturated:
        low, high = mean - radius, mean + radius
        if activity == 1.5:
            if low <= 36 <= high and not low <= 32 <= high:
                decision = "predicted_shift"
            elif low <= 32 <= high and not low <= 36 <= high:
                decision = "challenges_prediction"
        elif low <= 32 <= high:
            decision = "control_pass"
    return (activity, markers, histories, saturated, mean, low, high, decision), counts


def main(out):
    markers, histories, radius = design()
    out.mkdir(parents=True, exist_ok=True)
    with (out/"results.csv").open("w", newline="") as a, (out/"counts.csv").open("w", newline="") as b:
        summary, histogram = (csv.writer(f, lineterminator="\n") for f in (a, b))
        summary.writerow(["activity","markers","histories","saturated","mean","lower","upper","decision"])
        histogram.writerow(["activity","survivors_first","survivors_second","frequency"])
        for index, activity in enumerate(ACTIVITIES):
            row, counts = run_arm(markers, histories, radius, index, activity)
            summary.writerow(row)
            histogram.writerows((activity, i, j, count) for (i,j), count in sorted(counts.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    main(parser.parse_args().out)
