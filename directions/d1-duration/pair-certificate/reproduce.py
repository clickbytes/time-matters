"""Reproduce D1-025 and D1-027 using the D1-024 calibration protocol."""

import runpy
from pathlib import Path

import numpy as np

from hrcm.survival import ParentSpectrum, star_spectrum, survival
from hrcm.survival_bands import count_radii
from hrcm.survival_kernel import PairCertificate

prior = runpy.run_path(str(Path(__file__).resolve().parents[1] / "finite-counts/reproduce.py"))
edges, times, steps = (prior[name] for name in ("EDGES", "TIMES", "N"))
k, theta = prior["K"], prior["THETA"]


def tails(spectrum):
    return np.array([spectrum.weights[abs(spectrum.shifts) > edge].sum() for edge in edges[:-1]])


def witnesses(spectrum):
    caps = np.ceil(1000*tails(spectrum))/1000
    result = []
    for offset in (-.00005, .00005):
        trial = ParentSpectrum(spectrum.shifts + offset, spectrum.weights)
        assert max(abs(trial.shifts)) <= edges[-1]
        np.testing.assert_array_equal(np.ceil(1000*tails(trial))/1000, caps)
        np.testing.assert_allclose(trial.rest(times), spectrum.rest(times), atol=1e-13, rtol=0)
        result.append(prior["first"](survival(trial, k, theta, steps)))
    return tuple(result)


def enclosure(y, caps, radius, design=None):
    lower, upper = prior["crossing_interval"](y, caps, radius)
    certificate = PairCertificate(edges, caps, k, theta)
    # A lower endpoint requires excluding every earlier step. One upper hit suffices.
    search_end = len(steps) if upper is None else upper
    early = lower
    for n in range(lower, search_end):
        lo, hi = certificate.interval(y, radius, n, design=design)
        if n == early and lo > .5:
            early += 1
        if hi <= .5:
            return early, n
    return early, upper


def experiment():
    spectrum = star_spectrum(1024, .12, .014)
    rest, tail = spectrum.rest(times), tails(spectrum)
    caps = np.ceil(1000*tail)/1000
    fixed = enclosure(rest+.002*(-1.)**times, caps, .002)

    r, s = 15000, 300000
    er, es = count_radii(len(times), len(tail), r, s)
    design = rest, 2*er, np.minimum(1, tail+2*es)
    planned = enclosure(rest, design[2], 2*er, design)
    rng = np.random.default_rng(20261201)
    hits = rng.binomial(r, np.clip(rest, 0, 1))
    bins = rng.multinomial(s, -np.diff(np.r_[1., tail, 0.]))
    observed_caps = np.clip(1-np.cumsum(bins)[:-1]/s+es, 0, 1)
    observed = enclosure(hits/r, observed_caps, er, design)
    return witnesses(spectrum), fixed, r*len(times)+s, planned, observed


if __name__ == "__main__":
    for label, value in zip(("witnesses", "fixed", "preparations", "design", "counted"), experiment()):
        print(label, value)
