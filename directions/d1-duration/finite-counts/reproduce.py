"""Reproduce the ambiguity witnesses, crossing bounds and finite-count design."""

import argparse
import csv
from pathlib import Path

import numpy as np

from hrcm.survival import ParentSpectrum, phase_rate, star_spectrum, survival
from hrcm.survival_bands import band_envelope, count_radii


K, THETA, H = .45, .3, .134
N = np.arange(624)
TIMES = np.arange(int(np.ceil(N[-1]*phase_rate(K, THETA)))+1)
CORE = (np.pi*.014**2/.24)**.65
EDGES = np.r_[CORE*np.array([.125, .25, .5, 1., 2., 4.]), H]


def first(curve):
    hits = np.flatnonzero(curve <= .5)
    return int(hits[0]) if hits.size else None


def crossing_interval(samples, caps, radius, *, coarse=False):
    lo, hi = band_envelope(samples, N, K, THETA, [CORE, H], [caps[3]],
                           radius, centre_edge=0)
    if not coarse:
        lower, upper = band_envelope(samples, N, K, THETA, EDGES, caps, radius)
        lo, hi = np.maximum(lower, lo), np.minimum(upper, hi)
    return first(lo), first(hi)


def translated_pair(spectrum, offset):
    results = []
    for sign in (-1, 1):
        trial = ParentSpectrum(spectrum.shifts + sign*offset, spectrum.weights)
        assert np.max(np.abs(trial.shifts)) <= H
        cap = trial.weights[np.abs(trial.shifts) > CORE].sum()
        assert cap <= .068
        np.testing.assert_allclose(trial.rest(TIMES), spectrum.rest(TIMES), atol=1e-13)
        results.append((float(cap), first(survival(trial, K, THETA, N))))
    return results


def analyse_counts(rest_hits, r, bin_hits):
    s = np.sum(bin_hits)
    er, es = count_radii(len(rest_hits), len(bin_hits)-1, r, s)
    tails = 1 - np.cumsum(bin_hits)[:-1]/s
    return crossing_interval(rest_hits/r, np.clip(tails+es, 0, 1), er)


def experiment(output=None):
    spectrum = star_spectrum(1024, .12, .014)
    rest = spectrum.rest(TIMES)
    tails = np.array([spectrum.weights[np.abs(spectrum.shifts) > edge].sum() for edge in EDGES[:-1]])
    rounded = np.ceil(tails*1000)/1000
    noisy = rest + .002*(-1.)**TIMES
    fixed = [crossing_interval(noisy, rounded, .002, coarse=c) for c in (True, False)]
    witnesses = [translated_pair(spectrum, .002),
                 translated_pair(ParentSpectrum([-.006, .006], [.85355, .14645]), .0146)]
    # Design guarantee conditional on the specified benchmark populations.
    # Allow for error in both the generated readings and their confidence bounds.
    candidates = []
    for r in (1000, 3000, 10000, 30000, 100000):
        for s in (10000, 30000, 100000, 300000, 1000000):
            er, es = count_radii(len(rest), len(tails), r, s)
            lower, upper = crossing_interval(rest, np.minimum(1, tails+2*es), 2*er)
            if upper is not None and lower is not None and upper-lower <= 250:
                candidates.append((r*len(rest)+s, r, s, lower, upper))
    design = min(candidates)
    _, r, s, _, _ = design
    rng = np.random.default_rng(20261201)
    hits = rng.binomial(r, np.clip(rest, 0, 1))
    bins = rng.multinomial(s, -np.diff(np.r_[1., tails, 0.]))
    counted = analyse_counts(hits, r, bins)
    if output is not None:
        with output.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(("measurement", "step_or_bin", "hits", "trials"))
            writer.writerows(("rest", i, v, r) for i, v in enumerate(hits))
            writer.writerows(("spectrum", i, v, s) for i, v in enumerate(bins))
    return witnesses, fixed, design, counted


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save-counts", type=Path)
    output = parser.parse_args().save_counts
    for label, result in zip(("witnesses", "coarse and multiband", "design", "counted"), experiment(output)):
        print(label, result)
