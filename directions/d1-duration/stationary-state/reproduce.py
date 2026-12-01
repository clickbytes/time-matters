"""D1-056. Decay and its lengthening read from one stationary state of the benchmark."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from hrcm import dilation, stationary
from hrcm.survival import ParentSpectrum, star_spectrum, survival

ROOT = Path(__file__).parent
THETA, WIDTH, COUPLING, LEVELS = 0.3, 0.12, 0.014, 1024
MOMENTA = (0.12, 0.28, 0.45, 0.80, 1.20)
SLOW_MOMENTA = (0.12, 0.06, 0.03)
SITES = np.arange(2001)
STEPS = np.arange(1501)
COUPLINGS = (("gap", 1., 0.), ("independent", 0., 1.))
# A pulse on a ring, advanced by the local rule alone and summed with the phases exp(i omega n).
PULSE_SOURCE = ParentSpectrum([-0.07, -0.02, 0.01, 0.05, 0.09], [0.15, 0.2, 0.3, 0.25, 0.1])
PULSE = dict(ring=2048, centre=200, width=8.0, momentum=0.8, steps=1300, window=(80, 480))

BEAM_HEADER = ("k", "quasi_energy", "group_velocity", "weight_outside_band",
               "gap_length", "gap_half_distance", "gap_excess", "gap_largest_distance",
               "independent_length", "independent_half_distance", "independent_excess",
               "independent_largest_distance", "half_distance_ratio", "own_factor", "fixed_momentum_excess")


def first_half(curve):
    """Linear interpolation between the integer observations bracketing the first half."""
    i = np.flatnonzero(curve <= 0.5)[0]
    return i - 1 + (curve[i - 1] - 0.5) / (curve[i - 1] - curve[i])


def beam_rows(star=None):
    """Half-distances of beams at the quasi-energies of the benchmark momenta, for both couplings."""
    star = star_spectrum(LEVELS, WIDTH, COUPLING) if star is None else star
    rest_half = first_half(star.rest(STEPS))
    for k in MOMENTA:
        omega = dilation.eigenphase(k, THETA)
        rate = dilation.gap_rate(k, THETA)
        row = [k, omega, dilation.group_velocity(k, THETA), stationary.weight_outside_band(star, omega, THETA)]
        for _, a, b in COUPLINGS:
            length = stationary.decay_length(k, THETA, a, b)
            weight = stationary.beam_weight(star, omega, THETA, SITES, a, b)
            half = first_half(weight)
            near = SITES <= 1.6 * half
            distance = np.max(np.abs(weight[near] - star.rest(SITES[near] / length)))
            row += [length, half, half / (length * rest_half) - 1, distance]
        fixed_momentum = first_half(survival(star, k, THETA, STEPS)) * rate / rest_half - 1
        yield (*row, row[5] / row[9], 1 / rate, fixed_momentum)


def slow_rows(star=None):
    """Towards rest: the weight that cannot propagate and what is left of the stretched rest curve."""
    star = star_spectrum(LEVELS, WIDTH, COUPLING) if star is None else star
    rest_half = first_half(star.rest(STEPS))
    rows = []
    for k in SLOW_MOMENTA:
        omega = dilation.eigenphase(k, THETA)
        length = stationary.decay_length(k, THETA)
        weight = stationary.beam_weight(star, omega, THETA, SITES)
        near = SITES <= 1.6 * length * rest_half
        rows.append(dict(k=k, weight_outside_band=stationary.weight_outside_band(star, omega, THETA),
                         weight_at_origin=float(weight[0]),
                         half_distance_over_first_order=float(first_half(weight) / (length * rest_half)),
                         largest_distance=float(np.max(np.abs(weight[near] - star.rest(SITES[near] / length))))))
    return rows


def long_exposure(source, a, b, ring, centre, width, momentum, steps):
    """Sum over the simulated history of a pulse, each state weighted by exp(i omega n)."""
    omega = dilation.eigenphase(momentum, THETA)
    r = np.arange(ring)
    envelope = np.exp(-((r - centre) ** 2) / (4 * width**2) + 1j * momentum * (r - centre))
    envelope /= np.linalg.norm(envelope)
    spinor = dilation.branch_spinors(momentum, THETA)[0]
    gaps, phases = THETA + a * source.shifts, b * source.shifts
    field = np.sqrt(source.weights)[:, None, None] * envelope[None, :, None] * spinor
    total = np.zeros_like(field)
    for n in range(steps + 1):
        total += np.exp(1j * omega * n) * field
        field = stationary.position_step(field, gaps, phases)
    return omega, envelope, spinor, total


def exposure_check(source=PULSE_SOURCE, pulse=PULSE):
    """Compare the summed history with the stationary beam that D1-054 predicts, on a window of sites."""
    out = {}
    r = np.arange(pulse["ring"])
    window = pulse["centre"] + np.arange(*pulse["window"])
    for name, a, b in COUPLINGS:
        omega, envelope, spinor, total = long_exposure(source, a, b, pulse["ring"], pulse["centre"], pulse["width"],
                                                       pulse["momentum"], pulse["steps"])
        amplitudes = stationary.exposure_amplitudes(
            source, omega, THETA, lambda k: np.exp(-1j * np.multiply.outer(k, r)) @ envelope, spinor, a, b)
        predicted = stationary.beam_field(source, omega, THETA, window, a, b, amplitudes)
        summed = total[:, window]
        weights = stationary.parent_weight(summed, source)
        out[name] = dict(
            largest_amplitude=float(np.abs(predicted).max()),
            amplitude_error=float(np.abs(predicted - summed).max()),
            weight_error=float(np.abs(stationary.parent_weight(predicted, source) - weights).max()),
            weight_range=[float(weights.min()), float(weights.max())],
        )
    return out


def experiment():
    star = star_spectrum(LEVELS, WIDTH, COUPLING)
    rest_half = first_half(star.rest(STEPS))
    rows = np.array(list(beam_rows(star)))
    summary = dict(
        rest_half=float(rest_half),
        gap_half_distance_per_momentum=float(rest_half / np.tan(THETA)),
        independent_half_distance_limit=float(rest_half * np.cos(THETA)),
        towards_rest=slow_rows(star),
        exposure=exposure_check(),
    )
    return rows, summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT, help="directory for beams.csv and results.json")
    args = parser.parse_args()
    table, result = experiment()
    with (args.output / "beams.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(BEAM_HEADER)
        writer.writerows([f"{value:.9g}" for value in row] for row in table)
    (args.output / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, indent=2))
    for row in table:
        print(" ".join(f"{value:.6g}" for value in row))
