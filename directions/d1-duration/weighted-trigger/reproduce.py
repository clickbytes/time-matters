"""D1-039. Compare the delay-weighted certificate on paired and held-out records."""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import beta

from hrcm.survival_bands import count_radii
from hrcm.survival_kernel import PairCertificate

folder = Path(__file__).resolve().parent
osc = runpy.run_path(str(folder.parent / "oscillator-clock/reproduce.py"))
prior = osc["prior"]
LABEL = osc["LABEL"]
BINS = np.concatenate([centre + np.arange(-4, 5) for centre in (-32, 0, 32)])


def bin_counts(delays):
    values, counts = np.unique(delays, return_counts=True)
    observed = dict(zip(values, counts, strict=True))
    named = np.array([observed.get(d, 0) for d in BINS])
    return np.r_[named, len(delays) - named.sum()]


def bin_limits(counts):
    """Simultaneous 99% Clopper–Pearson intervals, including overflow."""
    n = counts.sum()
    alpha_tail = .01 / (2 * len(counts))
    low, high = np.zeros(len(counts)), np.ones(len(counts))
    positive = counts > 0
    interior = counts < n
    low[positive] = beta.ppf(alpha_tail, counts[positive], n - counts[positive] + 1)
    high[interior] = beta.isf(alpha_tail, counts[interior] + 1, n - counts[interior])
    return low, high


def reference_response(counts, mean_abs_shift):
    """Pool overflow at zero and bound its effect together with all bin-weight errors."""
    low, high = bin_limits(counts)
    measured = counts / counts.sum()
    radius = np.maximum(high - measured, measured - low)
    cost = np.minimum(1., 2 * mean_abs_shift * np.abs(BINS))
    timing_error = float(radius[:-1] @ cost + high[-1])

    weights = measured[:-1].copy()
    weights[BINS == 0] += measured[-1]
    return weights, timing_error


def prediction(freq, histogram, counts):
    edges = prior["edges"]
    er, es = count_radii(len(freq), len(edges) - 1, osc["REST_SHOTS"], osc["SPECTRAL_SHOTS"], alpha=.015)
    caps = np.minimum(1, 1 - np.cumsum(histogram)[:-1] / osc["SPECTRAL_SHOTS"] + es + .002)
    mean_abs_shift = edges[0] + np.diff(edges) @ caps
    weights, timing_error = reference_response(counts, mean_abs_shift)
    cert = PairCertificate(edges, caps, .45, .3)
    a = cert.interval(freq, er + .005 + timing_error, LABEL, delay_law=(BINS, weights))
    a = np.array(a) + [-timing_error, timing_error]
    b = freq[LABEL] + np.array([-1, 1]) * (er + .005)
    return np.clip(np.array([a, b]) + [-.01, .01], 0, 1), timing_error


def experiment(replicates=8, source_indices=range(7)):
    sources = osc["window"]["off_grid"]["CENTRES"] + [(0., 0.)]
    if not 1 <= replicates <= 8:
        raise ValueError("the paired archive contains eight records per source")
    base = prior["star_spectrum"](1024, .12, .014)
    offsets, pmf = osc["response"]()
    named = np.isin(offsets, BINS)
    true_bins = np.r_[pmf[named], pmf[~named].sum()]
    archive = json.loads((folder.parent / "oscillator-clock/results.json").read_text())
    old_records = {row["seed"]: row for row in archive["records"]}
    rows = []
    for j in source_indices:
        warp, tilt = sources[j]
        source = prior["deform"](base, warp, tilt)
        timed_rest, tails, truth = osc["source_observables"](source, offsets, pmf)
        for cohort, start in (("replay", 40000), ("holdout", 50000)):
            for rep in range(replicates):
                seed = start + 100*j + rep
                clock_seed = 41001 if cohort == "replay" else seed + 10000
                delays, _ = osc["triggers"](clock_seed, 20000)
                counts = bin_counts(delays)
                freq, histogram = osc["sample_counts"](seed, timed_rest, tails)
                intervals, timing_error = prediction(freq, histogram, counts)
                low_bin, high_bin = bin_limits(counts)
                lo, hi = intervals.T
                row = dict(cohort=cohort, seed=seed, clock_seed=clock_seed,
                           warp=warp, tilt=tilt, delay_counts=counts.tolist(), timing_error=timing_error,
                           intervals=intervals.tolist(), truth=truth.tolist(), gap=float(lo[0] - hi[1]),
                           clock_covered=bool(np.all((low_bin <= true_bins) & (true_bins <= high_bin))),
                           covered=bool(np.all((lo <= truth) & (truth <= hi))))
                for shots in (1000, 26249):
                    row[str(shots)] = osc["window"]["decisions"](intervals, truth, shots)
                if cohort == "replay":
                    old = old_records[seed]
                    np.testing.assert_allclose(intervals[1], old["intervals"][1], atol=1e-12, rtol=0)
                    np.testing.assert_allclose(truth, old["truth"], atol=1e-12, rtol=0)
                    row["old_separated"] = old["26249"]["separated"]
                rows.append(row)
    return rows


def summarize(rows):
    for cohort in ("replay", "holdout"):
        group = [r for r in rows if r["cohort"] == cohort]
        worst = min(group, key=lambda r: r["gap"])
        print(cohort, "records", len(group), "clock / both returns covered",
              sum(r["clock_covered"] for r in group), sum(r["covered"] for r in group),
              "smallest probability gap", worst["gap"], "seed", worst["seed"])
        for shots in ("1000", "26249"):
            print(shots, "disjoint", sum(r[shots]["separated"] for r in group),
                  "maximum nominal wrong selection", max(max(r[shots]["wrong"]) for r in group))
        if cohort == "replay":
            print("recovered overlaps", sum(not r["old_separated"] and r["26249"]["separated"] for r in group),
                  "lost separations", sum(r["old_separated"] and not r["26249"]["separated"] for r in group))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write one JSON record per line")
    args = parser.parse_args()
    result = experiment()
    summarize(result)
    if args.output:
        args.output.write_text("".join(json.dumps(r) + "\n" for r in result), encoding="utf-8", newline="\n")
