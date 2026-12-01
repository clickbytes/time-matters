"""D1-030. Exact binomial inversion on the D1-029 finite candidate family."""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import binom

prior = runpy.run_path(str(Path(__file__).resolve().parents[1] / "spectral-witnesses/reproduce.py"))
SHOTS = 26249


def partition(p, crossings, shots, tail=.025):
    """Partition all counts at the inclusive equal-tail acceptance boundaries."""
    low = binom.ppf(tail, shots, p).astype(int)
    high = binom.ppf(1-tail, shots, p).astype(int)
    edges = np.unique(np.r_[0, low, high+1, shots+1])
    start, stop = edges[:-1], edges[1:]-1
    valid = (low <= start[:, None]) & (start[:, None] <= high)
    occupied = valid.any(axis=1)
    first = np.min(np.where(valid, crossings, max(crossings)+1), axis=1)
    last = np.max(np.where(valid, crossings, -1), axis=1)
    return start, stop, valid, occupied, first, last


def binomial_mass(start, stop, shots, p):
    # Evaluate upper-tail masses via survival functions to avoid subtracting two ones.
    left = start[:, None]-1
    right = stop[:, None]
    return np.where(left >= shots*p, binom.sf(left, shots, p)-binom.sf(right, shots, p),
                    binom.cdf(right, shots, p)-binom.cdf(left, shots, p))


def evaluate(p, crossings, shots=SHOTS):
    start, stop, valid, occupied, first, last = partition(p, crossings, shots)
    mass = binomial_mass(start, stop, shots, p)
    np.testing.assert_allclose(mass.sum(axis=0), 1., atol=2e-12, rtol=0)
    success = mass[occupied & (last-first <= 6)].sum(axis=0)
    return success, mass[~occupied].sum(axis=0), (mass*valid).sum(axis=0), [
        [int(a), int(b), int(lo) if ok else None, int(hi) if ok else None]
        for a,b,lo,hi,ok in zip(start, stop, first, last, occupied)]


def compare_steps(curves, crossings):
    scores = []
    for step, p in enumerate(curves.T):
        start, stop, _, occupied, first, last = partition(p, crossings, SHOTS)
        narrow = occupied & (last-first <= 6)
        # Combine adjacent successful count ranges before evaluating their masses.
        begins = start[narrow & ~np.r_[False, narrow[:-1]]]
        ends = stop[narrow & ~np.r_[narrow[1:], False]]
        success = binomial_mass(begins, ends, SHOTS, p).sum(axis=0)
        scores.append((step, float(min(success)), float(np.median(success))))
    return scores


def experiment():
    spectrum = prior["star_spectrum"](1024, .12, .014)
    _, family = prior["screen"](spectrum, prior["observations"](spectrum))
    crossings = np.array([t for t, _ in family])
    curves = np.array([prior["direct_curve"](prior["deform"](spectrum, *params)) for _, params in family])
    curves[:, 0] = 1.  # The initial state lies entirely in the parent channel.
    curves = np.clip(curves, 0., 1.)
    np.testing.assert_array_equal(np.argmax(curves <= .5, axis=1), crossings)
    p = curves[:, 265]
    success, empty, coverage, counts = evaluate(p, crossings)
    candidates = [dict(warp=w, tilt=t, crossing=n, p265=float(prob), success=float(s),
                       empty=float(e), coverage=float(c))
                  for (n,(w,t)), prob,s,e,c in zip(family,p,success,empty,coverage)]
    scores = compare_steps(curves, crossings)
    np.testing.assert_allclose(scores[265][1], min(success), atol=1e-12)
    best = max(scores, key=lambda score: score[1])
    return dict(shots=SHOTS, step=265, candidates=candidates, count_ranges=counts,
                best_step=best[0], best_minimum=best[1], best_median=best[2])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write candidate results and count ranges as JSON")
    args = parser.parse_args()
    result = experiment()
    rows = result["candidates"]
    for key in ("success", "coverage", "empty"):
        vals = [row[key] for row in rows]
        print(key, "minimum / median / maximum", np.quantile(vals, [0,.5,1]))
    print("worst", min(rows, key=lambda row: row["success"]))
    print("best step / minimum / median", result["best_step"], result["best_minimum"], result["best_median"])
    if args.output:
        args.output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8", newline="\n")
