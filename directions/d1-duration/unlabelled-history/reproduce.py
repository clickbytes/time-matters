"""D1-051. Shuffle a history of the benchmark and recover what its set of states fixes."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from hrcm import dilation, histories
from hrcm.survival import ParentSpectrum, star_spectrum, survival

ROOT = Path(__file__).parent
THETA, WIDTH, COUPLING, LEVELS, MOMENTUM = 0.3, 0.12, 0.014, 1024, 0.45
STEPS = np.arange(401)
SHUFFLE_SEED = 20261201
X_PLUS = np.array([1, 1]) / np.sqrt(2)
GENERIC = np.array([0.6, 0.8j])
QUANTILES = (0.9, 0.75, 0.5, 0.25)
SCALES = (1.0, 0.3, 0.1, 0.03)
PERIOD = 12
RELATION_HEADER = ("rest_return", "gap_coupled_return", "rest_curve_at_dilated_step", "power_law",
                   "independent_return")


def joint_overlaps(star, rest_spinor, moving_spinor):
    """Transition probabilities of the joint history of a resting and a moving excitation."""
    rest = histories.carried_history(star, 0., THETA, STEPS, rest_spinor)
    moving = histories.carried_history(star, MOMENTUM, THETA, STEPS, moving_spinor)
    return histories.transition_probabilities(rest) * histories.transition_probabilities(moving)


def recovery(star):
    """Hide the labels behind a seeded permutation and ask the overlaps for the order."""
    rows = {}
    for name, rest_spinor, moving_spinor in (("one_branch", X_PLUS, dilation.branch_spinors(MOMENTUM, THETA)[0]),
                                             ("generic_spinor", GENERIC, GENERIC)):
        overlaps = joint_overlaps(star, rest_spinor, moving_spinor)
        hidden = np.random.default_rng(SHUFFLE_SEED).permutation(len(STEPS))
        paths, cycles = histories.step_orderings(overlaps[np.ix_(hidden, hidden)])
        found = [[int(hidden[i]) for i in path] for path in paths]
        later = overlaps[0, 2:]
        rows[name] = dict(one_step=float(overlaps[0, 1]), largest_later=float(later.max()),
                          largest_later_separation=int(np.argmax(later)) + 2,
                          smallest_gap=float(np.diff(np.sort(overlaps[0, 1:])).min()),
                          linear_orderings=len(paths), cyclic_orderings=len(cycles),
                          recovered=found in ([list(range(len(STEPS)))], [list(range(len(STEPS) - 1, -1, -1))]))
    return rows


def relation(star):
    """Pairs of return probabilities, ordered by the resting return alone."""
    rate = dilation.gap_rate(MOMENTUM, THETA)
    rest, moving = star.rest(STEPS), survival(star, MOMENTUM, THETA, STEPS)
    rows = np.column_stack((rest, moving, star.rest(rate * STEPS), rest**rate, rest))
    return rows[np.argsort(-rest, kind="stable")]


def at_resting_return(rows, value):
    """Moving returns at the state where the resting return equals value, by linear interpolation."""
    i = np.flatnonzero(rows[:, 0] <= value)[0]
    weight = (rows[i - 1, 0] - value) / (rows[i - 1, 0] - rows[i, 0])
    return (rows[i - 1] + weight * (rows[i] - rows[i - 1]))[1:]


def weak_coupling_sequence():
    """Largest distance from the power law along the joint limit of D1-011."""
    rate = dilation.gap_rate(MOMENTUM, THETA)
    out = []
    for j in range(4):
        coupling, levels = 0.036 / np.sqrt(2**j), 16 * 4**j
        steps = np.arange(int(np.ceil(2 * WIDTH / (np.pi * coupling**2))) + 1)
        star = star_spectrum(levels, WIDTH, coupling)
        out.append(float(np.max(np.abs(survival(star, MOMENTUM, THETA, steps) - star.rest(steps) ** rate))))
    return out


def step_angle_ratios(star):
    """Moving-to-rest ratio of Fubini-Study step angles for narrower copies of the spectrum."""
    rows = []
    for scale in SCALES:
        narrow = ParentSpectrum(scale * star.shifts, star.weights)
        rows.append([histories.branch_step_angle(narrow, MOMENTUM, THETA, a, b)
                     / histories.branch_step_angle(narrow, 0., THETA, a, b) for a, b in ((1, 0), (0, 1))])
    return rows


def closed_history(length=PERIOD):
    """A resting excitation whose phases are multiples of 2 pi / PERIOD, so its rays close."""
    spectrum = ParentSpectrum(2 * np.pi * np.array([0, 1, 3]) / PERIOD, [0.5, 0.3, 0.2])
    return histories.carried_history(spectrum, 0., 2 * np.pi * 2 / PERIOD, np.arange(length), X_PLUS)


def experiment():
    star = star_spectrum(LEVELS, WIDTH, COUPLING)
    rows = relation(star)
    paths, cycles = histories.step_orderings(histories.transition_probabilities(closed_history()))
    long_history = histories.transition_probabilities(closed_history(2 * PERIOD + 4))
    summary = dict(
        rate=float(dilation.gap_rate(MOMENTUM, THETA)),
        recovery=recovery(star),
        largest_distance_from_power_law=float(np.max(np.abs(rows[:, 1] - rows[:, 3]))),
        largest_distance_from_dilated_rest_curve=float(np.max(np.abs(rows[:, 1] - rows[:, 2]))),
        at_resting_return={str(q): [float(x) for x in at_resting_return(rows, q)] for q in QUANTILES},
        weak_coupling_sequence=weak_coupling_sequence(),
        step_angle_ratios=step_angle_ratios(star),
        closed_history=dict(linear_orderings=len(paths), cyclic_orderings=[list(c) for c in cycles],
                            distinct_rays_of_longer_history=int(np.sum(~np.any(np.triu(long_history > 1 - 1e-9, 1), axis=0)))),
    )
    return rows, summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT, help="directory for relation.csv and results.json")
    args = parser.parse_args()
    table, result = experiment()
    with (args.output / "relation.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(RELATION_HEADER)
        writer.writerows([f"{value:.9g}" for value in row] for row in table)
    (args.output / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, indent=2))
