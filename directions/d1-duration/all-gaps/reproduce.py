"""D1-075. The split-step walk with one fixed coin: one limiting speed for all rest phases, and its rates."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np
import sympy as sp

from hrcm import dispersion as ds

ROOT = Path(__file__).parent
PHI = 0.6
MASSES = (0.001, 0.2, 0.5, 0.6, 0.9, 1.1)
SPEEDS = (0.2, 0.4, 0.6, 0.8)
HEADER = ("rest_phase", "coin", "limiting_speed", *(f"rate_at_{v}" for v in SPEEDS), "rate_at_limiting_speed")


def experiment():
    table, rows = [], []
    for mass in MASSES:
        theta = mass - PHI
        rates = [ds.split_rate(ds.split_momentum_at_speed(v, theta, PHI), theta, PHI) for v in SPEEDS]
        top = ds.split_rate(ds.split_fastest_momentum(theta, PHI), theta, PHI)
        table.append((mass, theta, ds.split_limiting_speed(theta, PHI), *rates, top))
        rows.append({"rest_phase": mass, "limiting_speed": float(ds.split_limiting_speed(theta, PHI)), "rate_at_0.6": float(rates[2])})
    squares = np.array([row[3:7] for row in table]) ** 2
    values = np.linalg.svd(squares, compute_uv=False)
    k, m = sp.symbols("k m", positive=True)
    point = {k: 0.45, m: 0.5}
    split = sp.acos(sp.cos(k) * sp.cos(m - PHI) * np.cos(PHI) - sp.sin(m - PHI) * np.sin(PHI))
    result = {
        "phi": PHI,
        "common_limiting_speed": float(np.cos(PHI)),
        "lorentz_rates_with_common_speed": [float(np.sqrt(1 - (v / np.cos(PHI)) ** 2)) for v in SPEEDS],
        "special_relativistic_rates": [float(np.sqrt(1 - v**2)) for v in SPEEDS],
        "split_step": rows,
        "squared_singular_values": (values / values[0]).tolist(),
        "determinant_dirac": float(sp.simplify(ds.hessian_determinant(sp.sqrt(k**2 + m**2), k, m))),
        "determinant_walk": float(ds.hessian_determinant(sp.acos(sp.cos(k) * sp.cos(m)), k, m).subs(point)),
        "determinant_split_step": float(ds.hessian_determinant(split, k, m).subs(point)),
    }
    return table, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT, help="directory for split_step.csv and results.json")
    args = parser.parse_args()
    table, result = experiment()
    with (args.output / "split_step.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows([f"{value:.9g}" for value in row] for row in table)
    (args.output / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    for row in table:
        print(" ".join(f"{value:.6g}" for value in row))
    print({key: value for key, value in result.items() if key != "split_step"})
