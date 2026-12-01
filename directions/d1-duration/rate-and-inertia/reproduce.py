"""D1-066. Weigh the internal energy by the motion of a packet and time the carried process by its return."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from hrcm import dilation, inertia, stationary
from hrcm.survival import ParentSpectrum

ROOT = Path(__file__).parent
THETA = 0.3
MOMENTA = (0.12, 0.28, 0.45, 0.80, 1.20)
SHARES = (0.0, 0.3, 1.0)
MOMENTUM = 0.45
# Weighing: two packets whose internal energies differ by 2 * SPLIT, advanced by the local rule.
PACKET = dict(ring=2048, centre=400, width=16.0, steps=800)
SPLIT = 0.02
# Timing: the half-return step of a narrow three-level parent at the momenta MOMENTUM -+ OFFSET.
SOURCE = ParentSpectrum(0.02 * np.array([-0.07, 0.01, 0.05]), [0.2, 0.5, 0.3])
STEPS = np.arange(60001)
OFFSET = 0.05
# Quoted from the abstracts and not recomputed. Rainville et al., Nature 438, 1096 (2005): 1 - (mass
# difference) c^2 / (energy released) and its standard uncertainty. The other two are those of D1-062.
WEIGHING = (-1.4e-7, 4.4e-7)
CLOCK_SHARE, DECAY_SHARE = 3.7e-8, 7.1e-5

RESPONSE_HEADER = ("k", "walk_rate_slope", "walk_velocity_slope", "walk_closed_form",
                   "dirac_rate_slope", "dirac_velocity_slope", "dirac_closed_form")


def first_half(curve):
    """Linear interpolation between the integer observations bracketing the first half."""
    i = np.flatnonzero(curve <= 0.5)[0]
    return i - 1 + (curve[i - 1] - 0.5) / (curve[i - 1] - curve[i])


def response_rows(h=1e-5):
    """d rate / d k and d velocity / d x for full inertia, by finite differences, against the closed form."""
    for k in MOMENTA:
        row = [k]
        for dispersion in ("walk", "dirac"):
            rate = (inertia.line_rate(k + h, THETA, 0., 0., dispersion) - inertia.line_rate(k - h, THETA, 0., 0., dispersion)) / (2 * h)
            speed = (inertia.line_velocity(k, THETA, h, 0., dispersion) - inertia.line_velocity(k, THETA, -h, 0., dispersion)) / (2 * h)
            row += [rate, speed, inertia.velocity_response(k, THETA, 0., dispersion)]
        yield tuple(row)


def weigh(share):
    """Change of the packet velocity per unit internal energy, from centroids alone."""
    speeds = []
    for x in (-SPLIT, SPLIT):
        gap = THETA + (1 - share) * x
        field = inertia.branch_packet(PACKET["ring"], PACKET["centre"], PACKET["width"], MOMENTUM, gap)[None]
        start = inertia.centroid(field[0])
        for _ in range(PACKET["steps"]):
            field = stationary.position_step(field, [gap], [share * x])
        speeds.append((inertia.centroid(field[0]) - start) / PACKET["steps"])
    return speeds, (speeds[1] - speeds[0]) / (2 * SPLIT)


def time_process(share):
    """Rest-to-moving ratio of half-return steps at three momenta, and its slope in the momentum."""
    rest_half = first_half(SOURCE.rest(STEPS))
    rates = []
    for k in (MOMENTUM - OFFSET, MOMENTUM, MOMENTUM + OFFSET):
        plus = dilation.branch_spinors(k, THETA)[0]
        rates.append(rest_half / first_half(dilation.family_return(SOURCE, k, THETA, STEPS, 1 - share, share, plus)))
    return rates[1], (rates[2] - rates[0]) / (2 * OFFSET)


def share_rows():
    rows = []
    for share in SHARES:
        speeds, weighed = weigh(share)
        rate, timed = time_process(share)
        exact_difference = (inertia.line_rate(MOMENTUM + OFFSET, THETA, 0., share)
                            - inertia.line_rate(MOMENTUM - OFFSET, THETA, 0., share)) / (2 * OFFSET)
        rows.append(dict(share=share, packet_speeds=[float(s) for s in speeds], weighed_slope=float(weighed),
                         expected_slope=float(inertia.velocity_response(MOMENTUM, THETA, share)),
                         timed_rate=float(rate), expected_rate=float(inertia.line_rate(MOMENTUM, THETA, 0., share)),
                         timed_slope=float(timed), expected_difference_quotient=float(exact_difference)))
    return rows


def experiment():
    rows = np.array(list(response_rows()))
    summary = dict(
        shares=share_rows(),
        weighing_interval=[WEIGHING[0] - WEIGHING[1], WEIGHING[0] + WEIGHING[1]],
        clock_share=CLOCK_SHARE,
        decay_share=DECAY_SHARE,
        walk_inertia_per_rest_energy=float(1 / np.cos(THETA) ** 2),
    )
    return rows, summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT, help="directory for response.csv and results.json")
    args = parser.parse_args()
    table, result = experiment()
    with (args.output / "response.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(RESPONSE_HEADER)
        writer.writerows([f"{value:.9g}" for value in row] for row in table)
    (args.output / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, indent=2))
    for row in table:
        print(" ".join(f"{value:.6g}" for value in row))
