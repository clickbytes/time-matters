"""Audit matched runs by direct time stepping and an independent star spectrum."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.optimize import brentq


def star(levels, coupling, width=0.12):
    """Solve the arrowhead secular equation and normalize each parent's overlap."""
    bath = width * ((2 * np.arange(levels) + 1) / levels - 1)
    strength = coupling**2 / levels

    def secular(x):
        return x - strength * np.sum(1 / (x - bath))

    edges = np.r_[bath[0] - 1, bath, bath[-1] + 1]
    roots = np.array([brentq(secular, np.nextafter(a, b), np.nextafter(b, a),
                              xtol=2e-16, rtol=1e-15) for a, b in zip(edges, edges[1:])])
    weights = 1 / (1 + strength * np.sum((roots[:, None] - bath)**-2, axis=1))
    return roots, weights


def itinerary(plateaus, ramp, dwell):
    schedule = []
    left = 0.
    for right in (*plateaus, 0.):
        schedule.extend(left + (right-left)*np.arange(1, ramp+1)/ramp)
        if right:
            schedule.extend([right]*dwell)
        left = right
    return schedule


def evolve(schedule, angles, clock=False):
    """Apply the coin then opposite momentum phases at every physical time step."""
    up = np.full(len(angles), 1 / np.sqrt(2), dtype=complex)
    down = up.copy()
    c, s = np.cos(angles), -1j*np.sin(angles)
    coherences = [1 + 0j]
    for k in schedule:
        z = np.exp(-1j*k)
        up, down = z*(c*up+s*down), z.conjugate()*(s*up+c*down)
        if clock:
            coherences.append(up[1].conjugate()*up[0] + down[1].conjugate()*down[0])
    if clock:
        return np.unwrap(np.angle(coherences))[-1]/.01, np.abs(coherences[-1]), min(np.abs(coherences))
    return np.array([up, down])


def inspect(schedule, levels, g):
    x, w = star(levels, g)
    age, contrast, minimum = evolve(schedule, np.array([.295, .305]), clock=True)
    amplitude = evolve(schedule, .3 + x) @ w

    def rest(t):
        return abs(np.exp(-1j*t*x) @ w)**2

    return age, contrast, minimum, np.vdot(amplitude, amplitude).real, rest(age), rest(len(schedule))


def verify(directory):
    routes = {"single": (.28,), "forward": (.12, .45), "reverse": (.45, .12)}
    with (directory / "results.csv").open(newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))
    largest = np.zeros(6)
    count = 0
    computed = {}
    for row in rows:
        if not row["survival"]:
            continue
        schedule = itinerary(routes[row["route"]], int(row["ramp"]), int(row["dwell"]))
        assert len(schedule) == int(row["steps"])
        actual = inspect(schedule, int(row["levels"]), float(row["g"]))
        expected = [float(row[key]) for key in ("age", "contrast", "min_contrast", "survival",
                                                 "rest_at_age", "lattice_survival")]
        largest = np.maximum(largest, np.abs(np.asarray(actual) - expected))
        computed[float(row["g"]), int(row["ramp"]), int(row["target"]),
                 row["route"], int(row["levels"])] = actual
        count += 1
    assert count and largest.max() < 1e-8, (count, largest)
    with (directory / "pairs.csv").open(newline="", encoding="utf-8-sig") as file:
        pairs = list(csv.DictReader(file))
    for pair in pairs:
        key = (float(pair["g"]), int(pair["ramp"]), int(pair["target"]))
        fine = [computed[*key, pair[r], 320] for r in ("route_a", "route_b")]
        coarse = [computed[*key, pair[r], 160] for r in ("route_a", "route_b")]
        delta = fine[0][3] - fine[1][3]
        lower = abs(delta) - abs(fine[0][4] - fine[1][4]) - abs(delta - coarse[0][3] + coarse[1][3])
        assert abs(lower - float(pair["lower_difference"])) < 1e-9
    # This accepted reading must distinguish a step-counting sample from a rest-age sample.
    revealing = computed[.014, 1, 64, "single", 160]
    assert abs(revealing[4] - revealing[5]) > .1
    # At zero width a single parent eigenmode remains fully occupied for any itinerary.
    spinor = evolve(itinerary((.12, .45), 8, 50), np.array([.3]))
    assert abs(np.linalg.norm(spinor)**2 - 1) < 1e-12
    rest = inspect([0.] * 704, 160, .014)
    assert abs(rest[0] - 704) < 1e-9 and abs(rest[3] - rest[4]) < 1e-12
    return count, largest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    count, errors = verify(args.data)
    print(f"{count} recorded selections; maximum absolute errors "
          f"(age, contrast, minimum, survival, rest-age survival, step survival): {errors}")
