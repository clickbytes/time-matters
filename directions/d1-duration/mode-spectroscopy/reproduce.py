"""Generate the D1-016 synthetic spectroscopy and held-out survival comparison."""

import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.linalg import expm

from hrcm.spectroscopy import compatible_couplings, recover_parent
from hrcm.survival import survival


THETA = 0.6
ANGLES = np.array([0.20, 0.43, 0.75, 1.16])
SHIFTS = ANGLES - THETA
WEIGHTS = np.array([0.13, 0.29, 0.21, 0.37])
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
HEADER = ("coupling", "k", "rest_spacing", "resolved_spacing", "contraction",
          "selected", "max_parent_error", "max_alternative_error")


def direct_block(k, shift, coupling):
    translation = expm(-1j*k*Z)
    if coupling == "gap":
        return translation @ expm(-1j*(THETA + shift)*X)
    return np.exp(-1j*shift) * translation @ expm(-1j*THETA*X)


def measured_spacing(blocks):
    # For these parameters one eigenphase of each block is strictly positive,
    # the other strictly negative at all momenta, with no phase wrapping.
    phases = [-np.angle(np.linalg.eigvals(block)) for block in blocks[1:3]]
    return max(phases[1]) - max(phases[0])


def direct_parent(blocks, steps):
    spin = np.array([1., 2j]) / np.sqrt(5)
    projected = sum(w * np.linalg.matrix_power(block, steps) @ spin
                    for w, block in zip(WEIGHTS, blocks))
    return np.linalg.norm(projected)**2


def rows():
    times = np.arange(64)
    held_out = np.arange(1, 49)
    for coupling in ("gap", "independent"):
        rest_blocks = [direct_block(0., shift, coupling) for shift in SHIFTS]
        rest_gap = measured_spacing(rest_blocks)
        spectrum = recover_parent(SHIFTS, [direct_parent(rest_blocks, t) for t in times])
        for k in (.08, .28, .45, .75):
            blocks = [direct_block(k, shift, coupling) for shift in SHIFTS]
            observed = measured_spacing(blocks)
            selected, = compatible_couplings(k, *ANGLES[1:3], rest_gap - observed, 1e-12)
            curves = {"gap": survival(spectrum, k, THETA, held_out),
                      "independent": spectrum.rest(held_out)}
            # Only now read the held-out moving-parent observations.
            observed_curve = [direct_parent(blocks, t) for t in held_out]
            errors = {name: np.max(np.abs(curve - observed_curve)) for name, curve in curves.items()}
            other = next(name for name in curves if name != selected)
            yield (coupling, k, rest_gap, observed, rest_gap - observed, selected,
                   errors[selected], errors[other])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("results.csv"))
    args = parser.parse_args()
    with args.output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(HEADER)
        for row in rows():
            # Errors below 1e-12 are below the declared numerical reporting floor.
            writer.writerow([f"{(0. if abs(v) < 1e-12 else v):.10g}"
                             if isinstance(v, (float, np.floating)) else v for v in row])
