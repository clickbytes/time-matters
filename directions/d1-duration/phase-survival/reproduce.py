"""Reproduce the deterministic D1-012 data. Run from the repository root."""

import argparse
import csv
from pathlib import Path

import numpy as np

from hrcm.survival import ParentSpectrum, error_bound, phase_rate, star_spectrum, survival


ROOT = Path(__file__).parent
THETA = 0.3
WIDTH = 0.12


def first_half(curve):
    """Linear interpolation between integer observations bracketing the first half."""
    i = np.flatnonzero(curve <= 0.5)[0]
    return i - 1 + (curve[i-1] - 0.5) / (curve[i-1] - curve[i])


def measure(spectrum, spectrum_name, levels, scale, k, spread, horizon):
    steps = np.arange(horizon + 1)
    if spread:
        momenta = [k-spread, k, k+spread]
        weights = [0.25, 0.5, 0.25]
    else:
        momenta, weights = [k], [1.]

    def average(observable):
        return sum(w * observable(p) for w, p in zip(weights, momenta))

    moving = average(lambda p: survival(spectrum, p, THETA, steps))
    predicted = average(lambda p: spectrum.rest(steps * phase_rate(p, THETA)))
    certificate = average(lambda p: error_bound(spectrum, p, steps))
    dirac = average(lambda p: survival(spectrum, p, THETA, steps, dispersion="dirac"))
    rest = spectrum.rest(steps)
    residual = np.abs(moving - predicted)
    if np.any(residual > certificate + 2e-12):
        raise ArithmeticError("D1-010 violated")
    t0 = first_half(rest)
    return (spectrum_name, levels, scale, k, spread, horizon, t0, first_half(moving)/t0,
            first_half(predicted)/t0, first_half(dirac)/t0, residual.max(), certificate[-1])


def rows():
    # The window is fixed by the rest width and the slowest tested phase rate.
    for levels in (160, 320):
        for g in (0.022, 0.014):
            spectrum = star_spectrum(levels, WIDTH, g)
            half_width = np.pi * g**2 / (2 * WIDTH)
            horizon = int(np.ceil(1.6 / half_width))
            for k, spread in ((0.12, 0.), (0.28, 0.), (0.45, 0.), (0.28, 0.04)):
                yield measure(spectrum, "star", levels, g, k, spread, horizon)
    # Spectral-shape control without a star Hamiltonian.
    levels = 201
    y = (2*np.arange(levels) + 1)/levels - 1
    for shape, density in (("uniform", np.ones(levels)), ("triangular", 1-np.abs(y))):
        for width in (0.04, 0.02, 0.01):
            spectrum = ParentSpectrum(width*y, density/density.sum())
            yield measure(spectrum, shape, levels, width, 0.28, 0., int(np.ceil(4/width)))


HEADER = ("spectrum", "levels", "g_or_half_width", "central_k", "packet_offset", "last_step",
          "rest_half", "walk_half_ratio", "phase_half_ratio", "dirac_half_ratio",
          "max_curve_error", "max_error_bound")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "results.csv")
    args = parser.parse_args()
    with args.output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(HEADER)
        for row in rows():
            writer.writerow([f"{v:.9g}" if isinstance(v, (float, np.floating)) else v for v in row])
