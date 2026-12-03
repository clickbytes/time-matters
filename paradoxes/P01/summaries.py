"""Pure aggregation of results/grid.csv into results/review.csv (no new physics)."""
import csv
import math
from pathlib import Path

RESULTS = Path(__file__).resolve().parent / "results"


def summarise(grid_path=RESULTS / "grid.csv"):
    with open(grid_path, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    opaque = [r for r in rows if r["opaque"] == "1"]
    f = lambda r, k: float(r[k])
    ratio_zz = [f(r, "tau_thetaz") / f(r, "tau_z") for r in opaque]
    modulus = lambda r: math.hypot(f(r, "tau_y"), f(r, "tau_z"))
    to_modulus = [f(r, "tau_theta") / modulus(r) for r in opaque]
    weight = [f(r, "ratio_theta_y") / (f(r, "omega") / f(r, "thetab")) for r in opaque]
    return [
        ("n_opaque", len(opaque)),
        ("min_thetaz_over_z_opaque", min(ratio_zz)),
        ("max_thetaz_over_z_opaque", max(ratio_zz)),
        ("max_tau_theta_over_modulus_opaque", max(to_modulus)),
        ("max_tau_S_over_tau_D", max(f(r, "tau_S") / f(r, "tau_D") for r in rows)),
        ("min_evanescent_weight_opaque", min(f(r, "evanescent_weight") for r in opaque)),
        ("max_evanescent_weight_opaque", max(f(r, "evanescent_weight") for r in opaque)),
        ("max_percent_off_small_angle_opaque", 100 * (1 - min(weight))),
        ("min_percent_off_small_angle_opaque", 100 * (1 - max(weight))),
        ("n_fast_modulus", sum(modulus(r) < f(r, "L") for r in rows)),
    ]


def write(path=RESULTS / "review.csv", grid_path=RESULTS / "grid.csv"):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        w = csv.writer(handle, lineterminator="\n")
        w.writerow(["name", "value"])
        for name, value in summarise(grid_path):
            w.writerow([name, repr(float(value))])


if __name__ == "__main__":
    write()
