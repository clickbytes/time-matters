"""Full run of P14: ``uv run python -m paradoxes.P14.run`` writes paradoxes/P14/results/*.csv."""

import csv
import math
from pathlib import Path

import numpy as np

from hrcm import quantum_units as qu
from hrcm.constants import C, HBAR
from paradoxes.P14 import model

RESULTS = Path(__file__).resolve().parent / "results"
ETAS = (1e-3, 1e-2)
BETAS = (1e-3, 1e-2)
SPEEDS = (0.1, 0.3)
D1_LIMIT = 1e-3
D2_LIMIT = 0.01
C1_LIMIT = 1e-12
C2_LIMIT = 1e-10
MAX_ROWS = 400
STRONTIUM_HZ = 429.228e12  # D3-015
G = 9.80665
TARGET_SECONDS = 10.676


def grid_cases():
    return [model.Case("S", e, b) for e in ETAS for b in BETAS] + [model.Case("V", e, v) for e in ETAS for v in SPEEDS]


def downsample(ns):
    """Deterministic rows: every step-th tick, step = ceil((n_max + 1) / 400)."""
    step = math.ceil(len(ns) / MAX_ROWS)
    return list(range(0, len(ns), step))


def evaluate(case, extended=True):
    """One row of cases.csv and the sweep arrays of one case."""
    ns, v, vz, vzc = model.sweep(case)
    dev = np.abs(v - vz)
    row = dict(
        case=case.name, kind=case.kind, eta=case.eta, par=case.par, theta=case.theta, k0=case.k0, n_max=int(ns[-1]),
        max_dev=dev.max(), n_at_max_dev=int(ns[dev.argmax()]), max_dev_central=np.abs(v - vzc).max(),
        max_dev_per_level=np.abs(model.sweep(case, "per_level")[1] - vz).max(), max_one_minus_vz=(1 - vz).max(),
        d1_pass=int(dev.max() <= D1_LIMIT),
    )
    if extended:
        n_walk, v_walk, n_pred, v_pred, n_central = model.first_zeros(case)
        err = abs(n_walk - n_pred) / n_pred if n_pred == n_pred and n_walk == n_walk else float("nan")
        row.update(n0_walk=n_walk, n0_pred=n_pred, n0_central=n_central, vmin_walk=v_walk, vmin_pred=v_pred,
                   d2_rel_err=err, d2_pass=int(err <= D2_LIMIT))
    return row, (ns, v, vz)


def controls():
    rows = []
    for e in ETAS:
        for b in BETAS:
            rows.append(("C1", model.Case("S", 0.0, b)))
        for v in SPEEDS:
            rows.append(("C1", model.Case("V", 0.0, v)))
    for e in ETAS:
        rows.append(("C2", model.Case("S", e, 0.0)))
        rows.append(("C2", model.Case("V", e, 0.0)))
    out, seen = [], set()
    for tag, case in rows:
        if (tag, case.name) in seen:
            continue
        seen.add((tag, case.name))
        v = model.sweep(case)[1]
        limit = C1_LIMIT if tag == "C1" else C2_LIMIT
        out.append(dict(control=tag, case=case.name, max_dev_from_one=np.abs(v - 1).max(), limit=limit,
                        passed=int(np.abs(v - 1).max() <= limit)))
    return out


def strontium_first_zero():
    """D3: first dark time for strontium at 1 m, from hrcm.quantum_units (D3-015)."""
    delta_e = 2 * math.pi * HBAR * STRONTIUM_HZ
    return float(qu.first_dark_time(delta_e, G * 1.0 / C**2, 0.0, HBAR))


def decisions(rows):
    def worst(kind, key):
        vals = [r[key] for r in rows if r["kind"] == kind]
        return max(vals) if not any(v != v for v in vals) else float("nan")

    d3 = strontium_first_zero()
    out = []
    for kind in ("S", "V"):
        d1, d2 = worst(kind, "max_dev"), worst(kind, "d2_rel_err")
        out.append(dict(decision=f"D1_{kind}", value=d1, limit=D1_LIMIT, passed=int(d1 <= D1_LIMIT)))
        out.append(dict(decision=f"D2_{kind}", value=d2, limit=D2_LIMIT, passed=int(d2 <= D2_LIMIT)))
    out.append(dict(decision="D3", value=d3, limit=TARGET_SECONDS, passed=int(round(d3, 3) == TARGET_SECONDS)))
    return out


def diagnostic_theta():
    """Not in the protocol: the case-V deviation against the rest phase, relative to the size of the effect."""
    rows = []
    for theta in (0.3, 0.15, 0.075):
        case = model.Case("V", 1e-2, 0.3, theta)
        ns, v, vz, _ = model.sweep(case)
        dev = np.abs(v - vz).max()
        rows.append(dict(theta=theta, k0=case.k0, max_dev=dev, max_one_minus_vz=(1 - vz).max(),
                         relative=dev / (1 - vz).max()))
    return rows


def write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(rows[0].keys())
        for row in rows:
            writer.writerow([format(v, ".12g") if isinstance(v, (float, np.floating)) else v for v in row.values()])


def main(out=RESULTS):
    cases, visibility = [], []
    for case in grid_cases():
        row, (ns, v, vz) = evaluate(case)
        cases.append(row)
        visibility += [dict(case=case.name, n=int(ns[i]), V=v[i], V_Z=vz[i]) for i in downsample(ns)]
    write(out / "cases.csv", cases)
    write(out / "visibility.csv", visibility)
    write(out / "controls.csv", controls())
    write(out / "decisions.csv", decisions(cases))
    write(out / "diagnostic_theta.csv", diagnostic_theta())


if __name__ == "__main__":
    main()
