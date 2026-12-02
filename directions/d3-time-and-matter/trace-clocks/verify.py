"""Integrate the endpoint count distribution exactly, independently of simulation."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.stats import beta, binom


def activities(schedule):
    first, second = {"low": (1, 1), "high": (2, 2),
                     "rising": (1, 2), "falling": (2, 1)}[schedule]
    return first, second


def exposures(duration, schedule):
    first, second = activities(schedule)
    return np.array([first + second, first**2 + second**2]) * duration / 128


def conditional_moments(values, probabilities):
    weights = probabilities / probabilities.sum()
    mean = np.sum(weights * values)
    return mean, np.sqrt(np.sum(weights * (values - mean)**2))


def exact(markers, duration, schedule):
    h = exposures(duration, schedule)
    counts = np.arange(markers + 1)
    masses = [binom.pmf(counts, markers, np.exp(-x)) for x in h]
    p = np.outer(*masses)
    logs = np.log(counts[1:]/markers)
    delta = 32 * (logs[None, :] - 3 * logs[:, None]) - duration
    finite_p = p[1:, 1:]
    conditional = {key: conditional_moments(value, finite_p) for key, value in
                   (("bias", delta), ("mae", abs(delta)), ("mse", delta**2))}
    lo = np.r_[0., beta.ppf(.0125, counts[1:], markers-counts[1:]+1)]
    hi = np.r_[beta.ppf(.9875, counts[:-1]+1, markers-counts[:-1]), 1.]
    with np.errstate(divide="ignore"):
        lower = 32 * (np.log(lo[None, :]) - 3*np.log(hi[:, None]))
        upper = 32 * (np.log(hi[None, :]) - 3*np.log(lo[:, None]))
    probabilities = {
        "coverage": p[(lower <= duration) & (duration <= upper)].sum(),
        "saturated_one": masses[0][0],
        "saturated_two": masses[1][0],
        "saturated_any": masses[0][0] + masses[1][0] - masses[0][0]*masses[1][0],
    }
    first, second = activities(schedule)
    # A single marker changes between the midpoint and the end iff it
    # survives the first half, then absorbs on the second half.
    tie = [(1-np.exp(-first**d*duration/128)*(-np.expm1(-second**d*duration/128)))**markers
           for d in (1,2)]
    probabilities["one_ties"] = tie[0]
    probabilities["both_ties"] = tie[0]*tie[1]
    return conditional, probabilities


def verify(directory):
    worst_z = 0.
    worst_coverage = 0.
    with (directory / "results.csv").open(newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 40
    for row in rows:
        n, t, histories, finite = [int(row[k]) for k in ("markers", "duration", "histories", "finite")]
        moments, probabilities = exact(n, t, row["schedule"])
        for key, (mean, sd) in moments.items():
            value = float(row["rmse"])**2 if key == "mse" else float(row[key])
            z = abs(value - mean) / (sd / np.sqrt(finite))
            worst_z = max(z, worst_z)
            assert z <= 6, (row, key, z)
        for key, mean in probabilities.items():
            observed = float(row[key])
            if key.endswith("_ties"):
                name = key.split("_")[0]
                assert int(row[name+"_wrong"]) == 0
                assert int(row[name+"_correct"]) + int(observed) == histories
                observed /= histories
            tolerance = 6*np.sqrt(mean*(1-mean)/histories) + 2/histories
            assert abs(observed-mean) <= tolerance, (row, key, mean)
            if key == "coverage":
                worst_coverage = max(worst_coverage, abs(observed-mean))
    return worst_z, worst_coverage


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    worst_z, coverage = verify(args.data)
    print(f"Maximum point-moment discrepancy {worst_z:.4f} Monte Carlo standard errors; "
          f"maximum absolute coverage discrepancy {coverage:.6f}")
