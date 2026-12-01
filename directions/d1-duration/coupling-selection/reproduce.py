"""D1-045 and D1-046. Which Lorentz factor does a moving half-survival time follow?"""

import argparse
import csv
from pathlib import Path

import numpy as np
from scipy import constants

from hrcm import dilation
from hrcm.survival import star_spectrum, survival

ROOT = Path(__file__).parent
THETA, WIDTH, COUPLING, LEVELS = 0.3, 0.12, 0.014, 1024
MOMENTA = (0.12, 0.28, 0.45, 0.80, 1.20)
FAMILY_MOMENTUM = 0.45
FAMILY = ((1., 0.), (0., 1.), (-1., 0.), (0., -1.), (0.5, 0.5), (0.25, 0.75), (1., 0.2), (2., 0.))
STEPS = np.arange(1501)
# Quoted from the abstract of Bailey et al., Nature 268, 301 (1977); not recomputed.
STORAGE_RING_FACTOR, STORAGE_RING_TOLERANCE = 29.33, 2e-3

MOMENTUM_HEADER = ("k", "group_velocity", "lattice_factor", "own_factor", "gap_coupled_half_ratio",
                   "independent_half_ratio", "excess_over_own_factor", "excess_over_lattice_factor")
FAMILY_HEADER = ("a", "b", "rest_distance_plus", "rest_distance_minus", "largest_rate_mismatch",
                 "plus_rate", "minus_rate", "plus_half_ratio", "minus_half_ratio")


def first_half(curve):
    """Linear interpolation between the integer observations bracketing the first half."""
    i = np.flatnonzero(curve <= 0.5)[0]
    return i - 1 + (curve[i - 1] - 0.5) / (curve[i - 1] - curve[i])


def momentum_rows(star=None):
    star = star_spectrum(LEVELS, WIDTH, COUPLING) if star is None else star
    rest = star.rest(STEPS)
    t0 = first_half(rest)
    for k in MOMENTA:
        v = dilation.group_velocity(k, THETA)
        lattice = 1 / dilation.relativity_rate(v)
        own = 1 / dilation.relativity_rate(v, dilation.limiting_speed(THETA))
        ratio = first_half(survival(star, k, THETA, STEPS)) / t0
        yield (k, v, lattice, own, ratio, first_half(rest) / t0, ratio / own - 1, ratio / lattice - 1)


def family_rows(star=None):
    star = star_spectrum(LEVELS, WIDTH, COUPLING) if star is None else star
    rest = star.rest(STEPS)
    t0 = first_half(rest)
    x_plus, x_minus = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2)
    plus, minus = dilation.branch_spinors(FAMILY_MOMENTUM, THETA)
    grid = np.linspace(-1.5, 1.5, 301)
    target = dilation.relativity_rate(dilation.group_velocity(grid, THETA), dilation.limiting_speed(THETA))
    for a, b in FAMILY:
        at_rest = [np.max(np.abs(dilation.family_return(star, 0., THETA, STEPS, a, b, s) - rest))
                   for s in (x_plus, x_minus)]
        mismatch = max(np.max(np.abs(np.abs(r) - target)) for r in dilation.branch_rates(grid, THETA, a, b))
        rates = dilation.branch_rates(FAMILY_MOMENTUM, THETA, a, b)
        ratios = [first_half(dilation.family_return(star, FAMILY_MOMENTUM, THETA, STEPS, a, b, s)) / t0
                  for s in (plus, minus)]
        yield (a, b, *at_rest, mismatch, *rates, *ratios)


def storage_ring():
    """Gap, step and spacing allowed for a gap-coupled excitation with the muon rest energy."""
    gap = dilation.gap_bound(STORAGE_RING_FACTOR, STORAGE_RING_TOLERANCE)
    rest_energy = constants.physical_constants["muon mass energy equivalent"][0]
    step = dilation.step_duration(gap, rest_energy)
    return gap, step, constants.c * step


def write(path, header, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(header)
        for row in rows:
            writer.writerow([f"{value:.9g}" for value in row])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT, help="directory for the two tables")
    args = parser.parse_args()
    source = star_spectrum(LEVELS, WIDTH, COUPLING)
    write(args.output / "momenta.csv", MOMENTUM_HEADER, momentum_rows(source))
    write(args.output / "family.csv", FAMILY_HEADER, family_rows(source))
    print("gap, step in seconds, spacing in metres:", *storage_ring())
