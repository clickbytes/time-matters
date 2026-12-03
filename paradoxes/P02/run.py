"""Full run of P02: uv run python -m paradoxes.P02.run  (set OPENBLAS_NUM_THREADS=1)."""

import csv
import time
from pathlib import Path

import numpy as np

from paradoxes.P02 import model as m

RESULTS = Path(__file__).resolve().parent / "results"
STORE_FLOOR = 1e-14          # distributions.csv keeps no value at or below this
STORE_DENSE = 1e-4           # ticks with |value| above this are all kept; below it every STORE_STRIDE-th tick
STORE_STRIDE = 50
C1_TOL, C2_TOL, C3_TOL, C4_TOL = 1e-10, 1e-12, 1e-15, 0.02


def fmt(x):
    return f"{x:.12g}"


def write(name, header, rows):
    RESULTS.mkdir(exist_ok=True)
    with open(RESULTS / name, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        for row in rows:
            writer.writerow([fmt(x) if isinstance(x, (float, np.floating)) else x for x in row])


def earliest(f):
    """First tick (1-based) with F above LIGHT_FLOOR, or nan."""
    hit = np.nonzero(f > m.LIGHT_FLOOR)[0]
    return float(hit[0] + 1) if len(hit) else float("nan")


def results_for(a):
    """Summary row (dict), control rows and distribution rows of one analysed state."""
    st, series, runs, cand, hat = a["state"], a["series"], a["runs"], a["cand"], a["hat"]
    row = {"state": st.name, "kind": st.kind, "theta": st.theta, "v0": st.speeds[0],
           "v0_fast": st.speeds[-1], "sigma_x": st.sigma_x, "ticks": a["ticks"], "x_right": a["x_right"],
           "light_tick": a["light_tick"], "transmitted": a["ref"]["transmitted"],
           "j_pos_mass": a["jpos"], "j_neg_mass": a["jneg"]}
    for g in m.GAMMAS:
        t = m.tag(g)
        f = series[f"F_g{t}"]
        row[f"pdet_{t}"] = runs[g]["detected"]
        row[f"rest_{t}"] = runs[g]["remaining"]
        row[f"ticks_{t}"] = runs[g]["ticks"]
        row[f"mean_{t}"] = m.mean_tick(hat[g]) if g in hat else float("nan")
        row[f"first_{t}"] = earliest(f)
    for name in ("rho", "J", "PiK", "kin"):
        row[f"mean_{name}"] = m.mean_tick(cand[name])
    row["zeno_ratio"] = row["pdet_1"] / row["pdet_0p1"]
    row["tv_d1"] = m.tv(hat[0.03], hat[1.0])
    for name in ("rho", "J", "PiK"):
        row[f"d2_tv_{name}"] = m.tv(hat[0.01], cand[name])
    for name in ("rho", "J", "PiK", "kin"):
        row[f"d3_tv_{name}"] = m.tv(hat[1.0], cand[name])
    row["d2_follow"] = follow_code(m.follows({k: row[f"d2_tv_{k}"] for k in ("rho", "J", "PiK")}))
    row["d3_follow"] = follow_code(m.follows({k: row[f"d3_tv_{k}"] for k in ("rho", "J", "PiK", "kin")}))
    if st.kind == "single":
        want = m.expected_arrival(st)
        row["expected"] = want
        row["c4_dev_J"] = abs(row["mean_J"] / want - 1)
        row["c4_dev_PiK"] = abs(row["mean_PiK"] / want - 1)
    else:
        row["expected"] = row["c4_dev_J"] = row["c4_dev_PiK"] = float("nan")
    # controls
    early = max(a["light_tick"] - 1, 0)       # ticks 1..early lie before the light cone
    cut = max(series[k][:early].max(initial=0.0) for k in series if k.startswith("F_"))
    controls = [
        ("C1", st.name, abs(a["ref"]["J"].sum() + a["start_right"] - a["ref"]["transmitted"]), C1_TOL),
        ("C2", st.name, max(r["error"] for r in runs.values()), C2_TOL),
        ("C3", st.name, cut, C3_TOL),
    ]
    if st.kind == "single" and st.sigma_x == 30:
        controls += [("C4_J", st.name, row["c4_dev_J"], C4_TOL), ("C4_PiK", st.name, row["c4_dev_PiK"], C4_TOL)]
    dist = []
    for key, y in series.items():
        big = np.abs(y) > STORE_DENSE
        thin = (np.abs(y) > STORE_FLOOR) & ((np.arange(1, len(y) + 1) % STORE_STRIDE) == 0)
        for n in np.nonzero(big | thin)[0]:
            dist.append((st.name, key, int(n) + 1, float(y[n])))
    return row, controls, dist


def follow_code(name):
    return {None: 0, "rho": 1, "J": 2, "PiK": 3, "kin": 4}[name]


def decisions(rows):
    out = []
    dependent = 0
    for r in rows:
        s = r["state"]
        out += [("D1", s, "tv_003_vs_1", r["tv_d1"]), ("D1", s, "zeno_ratio", r["zeno_ratio"]),
                ("D1", s, "pdet_001", r["pdet_0p01"]), ("D1", s, "pdet_1", r["pdet_1"])]
        for name in ("rho", "J", "PiK"):
            out.append(("D2", s, f"tv_{name}", r[f"d2_tv_{name}"]))
        out += [("D2", s, "follow", r["d2_follow"]), ("D2", s, "j_neg_mass", r["j_neg_mass"])]
        for name in ("rho", "J", "PiK", "kin"):
            out.append(("D3", s, f"tv_{name}", r[f"d3_tv_{name}"]))
        out.append(("D3", s, "follow", r["d3_follow"]))
        margin = min(r[f"first_{m.tag(g)}"] for g in m.GAMMAS if not np.isnan(r[f"first_{m.tag(g)}"])) - r["light_tick"]
        out += [("D4", s, "light_tick", r["light_tick"]), ("D4", s, "margin_ticks", margin)]
    d1 = [r["tv_d1"] for r in rows]
    dependent = int(max(d1) > m.TV_DEPENDENCE)
    out += [("D1", "all", "max_tv", max(d1)), ("D1", "all", "n_states_above", sum(x > m.TV_DEPENDENCE for x in d1)),
            ("D1", "all", "dependence", dependent),
            ("D1", "all", "min_zeno_ratio", min(r["zeno_ratio"] for r in rows)),
            ("D1", "all", "max_zeno_ratio", max(r["zeno_ratio"] for r in rows))]
    for d, key, codes in (("D2", "d2_follow", (0, 1, 2, 3)), ("D3", "d3_follow", (0, 1, 2, 3, 4))):
        for c, label in zip(codes, ("none", "rho", "J", "PiK", "kin")):
            out.append((d, "all", f"n_follow_{label}", sum(r[key] == c for r in rows)))
    out += [("D4", "all", "min_margin_ticks", min(x[3] for x in out if x[0] == "D4" and x[2] == "margin_ticks")),
            ("verdict", "all", "known", dependent), ("verdict", "all", "new", 1 - dependent)]
    return out


def main():
    start = time.time()
    rows, controls, dist = [], [], []
    for state in m.grid_states():
        a = m.analyse(state)
        row, ctl, d = results_for(a)
        rows.append(row)
        controls += ctl
        dist += d
        print(f"{state.name}: {a['ticks']} ticks, {time.time() - start:.0f} s", flush=True)
    write("distributions.csv", ("state", "series", "n", "value"), dist)
    write("summary.csv", list(rows[0]), [list(r.values()) for r in rows])
    rows_c = [(c, s, v, t, int(v <= t)) for c, s, v, t in controls]
    for c in ("C1", "C2", "C3", "C4_J", "C4_PiK"):
        sub = [r for r in rows_c if r[0] == c]
        rows_c.append((c, "all", max(r[2] for r in sub), sub[0][3], int(all(r[4] for r in sub))))
    write("controls.csv", ("control", "state", "value", "threshold", "pass"), rows_c)
    write("decisions.csv", ("decision", "state", "quantity", "value"), decisions(rows))
    print(f"done in {time.time() - start:.0f} s")


if __name__ == "__main__":
    main()
