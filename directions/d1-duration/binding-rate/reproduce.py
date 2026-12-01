"""D1-062. The rate of a carried process as the binding of the two directions, on the benchmark."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from hrcm import binding, dilation
from hrcm.survival import star_spectrum

ROOT = Path(__file__).parent
THETA, WIDTH, COUPLING, LEVELS = 0.3, 0.12, 0.014, 1024
MOMENTA = (0.12, 0.28, 0.45, 0.80, 1.20)
TURN_STEPS = 40
REST_STEPS = np.arange(301)
X_PLUS, X_MINUS, GENERIC = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2), np.array([0.6, 0.8j])
# Couplings exp(-i x (b + a . sigma)) after the coin: name, vector a, b.
COUPLINGS = (
    ("binding operator", (1., 0., 0.), 0.),
    ("binding operator, mirrored", (-1., 0., 0.), 0.),
    ("identity", (0., 0., 0.), 1.),
    ("second axis", (0., 1., 0.), 0.),
    ("direction of motion", (0., 0., 1.), 0.),
    ("tilted by 0.4 from the binding", (np.cos(0.4), np.sin(0.4), 0.), 0.),
    ("half binding, half identity", (0.5, 0., 0.), 0.5),
    ("nine tenths binding, one tenth identity", (0.9, 0., 0.), 0.1),
)
SHARE_MOMENTUM, SHARE_STEPS, TRIALS = 0.45, (265, 538), (1000, 26249)
# Quoted from the abstracts and not recomputed: Bailey et al., Nature 268, 301 (1977), Lorentz factor
# and relative agreement; Botermann et al., Phys. Rev. Lett. 113, 120405 (2014), speed and agreement.
STORAGE_RING = (29.33, 2e-3)
ION_SPEED, ION_AGREEMENT = 0.338, 2.3e-9

VECTOR_HEADER = ("k", "group_velocity", "rate", "second_component", "expectation_error",
                 "turns_per_step_real", "turns_per_step_imaginary", "turn_count_error")


def vector_rows():
    """Expectations in the positive-branch eigenvector, and the mean number of turns counted path by path."""
    for k in MOMENTA:
        plus = dilation.branch_spinors(k, THETA)[0]
        expected = binding.branch_vector(k, THETA)
        error = np.max(np.abs(binding.expectations(plus) - expected))
        amplitudes = binding.turn_amplitudes(k, THETA, TURN_STEPS, plus)
        counted = (np.arange(TURN_STEPS + 1) @ amplitudes) / amplitudes.sum() / TURN_STEPS
        fraction = binding.turn_fraction(k, THETA)
        yield (k, expected[2], expected[0], expected[1], error, fraction.real, fraction.imag, abs(counted - fraction))


def rest_rows(star):
    """Largest distance of the rest return from P0 over 300 steps, for three direction spinors."""
    rest = star.rest(REST_STEPS)
    rows = []
    for name, vector, b in COUPLINGS:
        distance = [float(np.max(np.abs(binding.coupled_return(star, 0., THETA, REST_STEPS, vector, b, spinor) - rest)))
                    for spinor in (X_PLUS, X_MINUS, GENERIC)]
        rows.append(dict(coupling=name, vector=list(vector), b=b, positive_branch=distance[0],
                         negative_branch=distance[1], generic_spinor=distance[2]))
    return rows


def share_rows(star):
    """How well an ideal count of moving returns resolves the share b on the line a + b = 1."""
    plus = dilation.branch_spinors(SHARE_MOMENTUM, THETA)[0]
    rows, h = [], 1e-5
    for step in SHARE_STEPS:
        def moving(b):
            return dilation.family_return(star, SHARE_MOMENTUM, THETA, np.array([step]), 1 - b, b, plus)[0]
        value, slope = moving(0.), (moving(h) - moving(-h)) / (2 * h)
        rows.append(dict(step=step, moving_return=float(value), slope=float(slope),
                         standard_deviation={str(n): float(np.sqrt(value * (1 - value) / n) / abs(slope)) for n in TRIALS}))
    return rows


def experiment():
    star = star_spectrum(LEVELS, WIDTH, COUPLING)
    rows = np.array(list(vector_rows()))
    ion_factor = 1 / np.sqrt(1 - ION_SPEED**2)
    summary = dict(
        rest_distance=rest_rows(star),
        share=share_rows(star),
        storage_ring_share=list(binding.share_interval(*STORAGE_RING)),
        ion_lorentz_factor=float(ion_factor),
        ion_share=list(binding.share_interval(ion_factor, ION_AGREEMENT)),
    )
    return rows, summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT, help="directory for vectors.csv and results.json")
    args = parser.parse_args()
    table, result = experiment()
    with (args.output / "vectors.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(VECTOR_HEADER)
        writer.writerows([f"{value:.9g}" for value in row] for row in table)
    (args.output / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, indent=2))
    for row in table:
        print(" ".join(f"{value:.6g}" for value in row))
