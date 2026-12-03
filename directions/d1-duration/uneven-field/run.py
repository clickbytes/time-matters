"""Runs of the uneven-field study (issue #4): `run.py lattice` and `run.py bounds`.

lattice  writes lattice.csv and visibility.csv (Part L of protocol.md).
bounds   reads experiments.toml and writes bounds.csv (Part B).
Run with OPENBLAS_NUM_THREADS=1.
"""
import csv
import sys
import time
from pathlib import Path

from hrcm import uneven_field as uf

HERE = Path(__file__).parent
LATTICE_FIELDS = ["case", "set", "theta0", "k0", "pattern", "sigma", "rho", "d", "v", "D", "chat0", "chat2k",
                  "gamma_f", "gamma_b", "gamma_pred", "gamma_fit", "gamma_se", "n_fit", "eligible", "passed",
                  "plateau", "max_dev", "margin", "ratio", "c_dev", "last_tick"]
VISIBILITY_FIELDS = ["case", "tick", "V", "se_V", "R", "se_R"]
BOUNDS_FIELDS = ["l_m", "sigma_max", "experiment", "size_m", "m_1s_kg", "m_1s_u", "point_ok", "point_like",
                 "counts", "lambda_eq"]


def write_csv(path, fields, rows):
    with open(path, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fields, restval="", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: ("" if v is None else repr(float(v)) if isinstance(v, float) else v)
                             for k, v in row.items() if k in fields})


def lattice():
    start = time.time()
    rows, vis = [], []
    for case in uf.grid():
        t = time.time()
        row, v = uf.run_case(case)
        rows.append(row)
        vis += v
        print(f"case {case.case:2d} {case.group:9s} {time.time() - t:6.1f} s", flush=True)
    write_csv(HERE / "lattice.csv", LATTICE_FIELDS, rows)
    write_csv(HERE / "visibility.csv", VISIBILITY_FIELDS, vis)
    print(summary(rows))
    print(f"wall time {time.time() - start:.0f} s")


def fmt(x, spec=".4g"):
    return "" if x is None else format(x, spec)


def summary(rows):
    head = f"{'case':>4} {'set':9} {'th0':>4} {'k0':>5} {'sig':>5} {'rho':>4} {'pred':>10} {'fit':>10} {'se':>9} {'nfit':>4} {'elig':>5} {'pass':>5}  extra"
    lines = [head]
    for r in rows:
        extra = ""
        if r["set"] == "L3":
            extra = f"plateau {fmt(r['plateau'])} max_dev {fmt(r['max_dev'])} margin {fmt(r['margin'])} ratio {fmt(r['ratio'])}"
        if r["set"] == "L5":
            extra = f"max|c-1| {fmt(r['c_dev'])}"
        lines.append(f"{r['case']:4d} {r['set']:9} {r['theta0']:4g} {r['k0']:5g} {r['sigma']:5g} {fmt(r['rho'], 'g'):>4} "
                     f"{fmt(r['gamma_pred']):>10} {fmt(r['gamma_fit']):>10} {fmt(r['gamma_se']):>9} {fmt(r['n_fit'], 'd'):>4} "
                     f"{fmt(r['eligible'], ''):>5} {fmt(r['passed'], ''):>5}  {extra}")
    lines.append("")
    for group in ("L1 smooth", "L1 white", "L2", "L3", "L4", "L5"):
        sel = [r for r in rows if r["set"] == group]
        ran = [r for r in sel if r["eligible"]]
        bad = [r["case"] for r in ran if not r["passed"]]
        lines.append(f"{group:9}: {len(sel)} cases, {len(ran)} eligible, failed {bad}")
    return "\n".join(lines)


def bounds():
    path = HERE / "experiments.toml"
    if not path.exists():
        sys.exit(f"{path} does not exist: the inputs of Part B must be entered, with their sources, first.")
    data = uf.load_experiments(path)
    rows = uf.bounds_table(data)
    write_csv(HERE / "bounds.csv", BOUNDS_FIELDS, rows)
    for r in rows:
        print({k: (f"{v:.4g}" if isinstance(v, float) else v) for k, v in r.items()})
    print("rule for events:", uf.event_rule(rows))


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("lattice", "bounds"):
        sys.exit(__doc__)
    {"lattice": lattice, "bounds": bounds}[sys.argv[1]]()
