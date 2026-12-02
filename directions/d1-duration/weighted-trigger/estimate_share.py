"""D1-063. Invert the frozen D1-039 count rule for an interval of step shares."""

import argparse
from collections import Counter
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.special import logsumexp
from scipy.stats import binom

from hrcm.survival_bands import count_radii
from hrcm.survival_kernel import PairCertificate

ROOT = Path(__file__).resolve().parent
weighted = runpy.run_path(str(ROOT / "reproduce.py"))
osc = weighted["osc"]
prior = weighted["prior"]
BINS, LABEL = weighted["BINS"], weighted["LABEL"]
GRID = np.arange(41)/40


def invert(intervals, truth, shots, grid=GRID):
    """Conservative inversion without assuming monotonicity of the walk response."""
    lo, hi = intervals.T
    left = binom.ppf(.0125, shots, lo).astype(int)
    right = binom.ppf(.9875, shots, hi).astype(int)
    counts = np.arange(shots + 1)
    upper = np.full(shots + 1, -1.)
    for i, (a, b) in enumerate(zip(left, right, strict=True)):
        upper[a:b+1] = np.maximum(upper[a:b+1], grid[i+1])
    mass = binom.pmf(counts, shots, truth)
    # Store every distinct projected upper bound and its unconditional mass.
    values, inverse = np.unique(upper, return_inverse=True)
    probabilities = np.bincount(inverse, weights=mass)
    cdf = np.cumsum(probabilities)
    median = float(values[min(np.searchsorted(cdf, .5), len(values)-1)])
    return dict(bands=np.column_stack((left, right)).tolist(),
                distributions=[[None if b < 0 else float(b), float(p)]
                               for b, p in zip(values, probabilities, strict=True)],
                median_upper=median,
                below_point_05=float(mass[(upper >= 0) & (upper < .05)].sum()),
                empty_probability=float(mass[upper < 0].sum()))


def study(row, source):
    counts = np.array(row["delay_counts"])
    offsets, pmf = osc["response"]()
    timed, tails, truth = osc["source_observables"](source, offsets, pmf)
    freq, hist = osc["sample_counts"](row["seed"], timed, tails)
    ends, timing_error = weighted["prediction"](freq, hist, counts)
    np.testing.assert_allclose(ends, row["intervals"], atol=2e-10, rtol=0)
    np.testing.assert_allclose(truth, row["truth"], atol=2e-12, rtol=0)
    edges = prior["edges"]
    er, es = count_radii(len(freq), len(edges)-1, osc["REST_SHOTS"], osc["SPECTRAL_SHOTS"], alpha=.015)
    caps = np.minimum(1, 1 - np.cumsum(hist)[:-1] / osc["SPECTRAL_SHOTS"] + es + .002)
    weights, _ = weighted["reference_response"](counts, edges[0] + np.diff(edges) @ caps)
    points = [ends[0]]
    for share in GRID[1:-1]:
        cert = PairCertificate(edges, caps, .45, .3, verification_cells=12, share=share)
        interval = cert.interval(freq, er + .005 + timing_error, LABEL, delay_law=(BINS, weights))
        points.append(np.clip(np.array(interval) + np.array([-1, 1])*(timing_error+.01), 0, 1))
    # Use the same weighted kernel at b=1 for continuity. The direct b=1
    # bound also applies to the actual law and sharpens the shared endpoint.
    cert = PairCertificate(edges, caps, .45, .3, share=1.)
    interval = cert.interval(freq, er + .005 + timing_error, LABEL, delay_law=(BINS, weights))
    endpoint = np.clip(np.array(interval) + np.array([-1, 1])*(timing_error+.01), 0, 1)
    points.append([max(endpoint[0], ends[1, 0]), min(endpoint[1], ends[1, 1])])
    points = np.array(points)
    # Per true step n the pair-kernel curvature in b is at most
    # 4 n^2 (|x|+|y|)^2.
    moment2 = edges[0]**2 + np.diff(edges**2) @ caps
    # Unbounded trigger support: calibrated named bins carry their upper
    # confidence weights, and the unknown overflow is bounded by its mass.
    _, high = weighted["bin_limits"](counts)
    curvature = 16 * (high[:-1] @ np.maximum(0, BINS+LABEL)**2) * moment2
    padding = curvature * np.diff(GRID)**2 / 8 + high[-1]
    # The point bounds include every additive readout offset up to .01.
    # For any b, fix its offset at both knots before interpolating. If a
    # shifted knot exceeds [0,1], undo endpoint clipping at that end first.
    lower = np.where(points[:, 0] == 0, -.01, points[:, 0])
    upper = np.where(points[:, 1] == 1, 1.01, points[:, 1])
    cells = np.stack((np.minimum(lower[:-1], lower[1:])-padding,
                      np.maximum(upper[:-1], upper[1:])+padding), axis=1).clip(0, 1)
    return dict(seed=row["seed"], grid=GRID.tolist(), endpoints=ends.tolist(),
                point_intervals=points.tolist(), cell_intervals=cells.tolist(),
                results={shots: invert(cells, truth[0], shots) for shots in (1000, 26249)})


def main(output, limit=None):
    rows = [r for line in (ROOT / "results.jsonl").read_text().splitlines()
            if (r := json.loads(line))["cohort"] == "holdout"]
    base = prior["star_spectrum"](1024, .12, .014)
    with output.open("w", encoding="utf-8", newline="\n") as f:
        for row in rows[:limit]:
            result = study(row, prior["deform"](base, row["warp"], row["tilt"]))
            f.write(json.dumps(result) + "\n")
            f.flush()


def summarize(output):
    rows = [json.loads(line) for line in output.read_text().splitlines()]
    archived = {r["seed"]: r["truth"][0] for line in (ROOT / "results.jsonl").read_text().splitlines()
                if (r := json.loads(line))["cohort"] == "holdout"}
    if {r["seed"] for r in rows} != archived.keys():
        raise ValueError("the summary requires all 56 held-out records")
    report = {}
    for shots in (1000, 26249):
        medians, means, log_power, empties = [], [], [], []
        for row in rows:
            result = row["results"][str(shots)]
            band = np.array(result["bands"])
            counts = np.arange(shots+1)
            # Only the first cell ends strictly below .05. Reject every
            # later cell on the same count, including the cell ending at .05.
            accepts = (band[:, :1] <= counts) & (counts <= band[:, 1:])
            qualifies = accepts[0] & ~accepts[1:].any(axis=0)
            log_power.append(logsumexp(binom.logpmf(counts[qualifies], shots, archived[row["seed"]])))
            totals = [(b,p) for b,p in result["distributions"] if b is not None]
            means.append(sum(b*p for b,p in totals) / sum(p for _,p in totals))
            medians.append(result["median_upper"])
            empties.append(result["empty_probability"])
        weakest = int(np.argmax(means))
        mean_log10 = (logsumexp(log_power)-np.log(len(rows)))/np.log(10)
        report[shots] = dict(median_histogram=sorted(Counter(medians).items()),
                             weakest_seed=rows[weakest]["seed"], weakest_expected_upper=means[weakest],
                             weakest_median=medians[weakest], average_below_point_05=float(np.exp(mean_log10*np.log(10))),
                             log10_average_below_point_05=float(mean_log10) if np.isfinite(mean_log10) else None,
                             max_empty_probability=max(empties))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "share-results.jsonl")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--summarize", action="store_true")
    args = parser.parse_args()
    if args.summarize:
        print(json.dumps(summarize(args.output), indent=2))
    else:
        main(args.output, args.limit)
