"""P01 run: `uv run python -m paradoxes.P01.run` writes paradoxes/P01/results/*.csv.

Frozen protocol: paradoxes/P01/protocol.md. Nothing here changes a threshold or the grid.
"""

import csv
import itertools
import time
from pathlib import Path

import numpy as np

from paradoxes.P01 import model

RESULTS = Path(__file__).resolve().parent / "results"
THETA0 = (0.1, 0.2)
THETAB = (0.3, 0.5, 0.8)
LENGTHS = (1, 2, 4, 8, 16, 32)
FRACTIONS = (0.25, 0.5, 0.75)
EPSILONS = (0.08, 0.04, 0.02, 0.01)
OPAQUE = 1e-2

GRID_COLUMNS = ["theta0", "thetab", "L", "f", "omega", "k", "v", "T", "R", "opaque", "tau_phi", "tau_D",
                "tau_y", "tau_z", "tau_theta", "tau_thetaz", "tau_S", "tau_phiR", "tau_yR", "tau_zR",
                "tau_thetaR", "tau_thetazR", "derivative_ok", "sumrule_y", "sumrule_theta",
                "ratio_theta_y", "evanescent_weight", "fast_phi", "fast_D", "fast_y"]


def cell(value):
    """Deterministic text of one CSV cell."""
    if isinstance(value, (bool, np.bool_)):
        return str(int(value))
    if isinstance(value, (float, np.floating)):
        return "%.12g" % value
    return str(value)


def write_csv(name, columns, rows):
    RESULTS.mkdir(exist_ok=True)
    with open(RESULTS / name, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(columns)
        for row in rows:
            writer.writerow([cell(row.get(c, "")) for c in columns])


def grid_row(theta0, thetab, length, f):
    """One main-grid case with all clocks."""
    omega = model.case_omega(theta0, thetab, f)
    c = model.clocks(omega, theta0, thetab, length)
    sy, sth = model.sum_rules(c)
    return {
        "theta0": theta0, "thetab": thetab, "L": length, "f": f, "omega": omega,
        "k": model.outside_k(omega, theta0), "v": model.group_velocity(omega, theta0),
        "T": c["T"], "R": c["R"], "opaque": c["T"] < OPAQUE,
        **{key: c[key] for key in ("tau_phi", "tau_D", "tau_y", "tau_z", "tau_theta", "tau_thetaz", "tau_S",
                                   "tau_phiR", "tau_yR", "tau_zR", "tau_thetaR", "tau_thetazR")},
        "derivative_ok": c["derivative_ok"], "sumrule_y": sy, "sumrule_theta": sth,
        "ratio_theta_y": c["tau_theta"] / c["tau_y"], "evanescent_weight": omega / thetab,
        "fast_phi": c["tau_phi"] < length, "fast_D": c["tau_D"] < length, "fast_y": c["tau_y"] < length,
    }


def main_grid():
    return [grid_row(t0, tb, length, f)
            for t0, tb, length, f in itertools.product(THETA0, THETAB, LENGTHS, FRACTIONS)]


def free_control():
    """C2: thetab = theta0 gives t = e^{ikL}, r = 0, tau_phi = tau_D = L/v, tau_theta = L (d omega/d theta)/v."""
    worst = {"t": 0.0, "r": 0.0, "phi": 0.0, "D": 0.0, "theta": 0.0}
    for theta0, length, omega in itertools.product(THETA0, LENGTHS, (0.25, 0.5, 1.0)):
        c = model.clocks(omega, theta0, theta0, length)
        k, v = model.outside_k(omega, theta0), model.group_velocity(omega, theta0)
        worst["t"] = max(worst["t"], abs(c["t"] - np.exp(1j * k * length)))
        worst["r"] = max(worst["r"], abs(c["r"]))
        worst["phi"] = max(worst["phi"], abs(c["tau_phi"] - length / v) / (length / v))
        worst["D"] = max(worst["D"], abs(c["tau_D"] - length / v) / (length / v))
        ref = model.free_carried_time(length, omega, theta0)
        worst["theta"] = max(worst["theta"], abs(c["tau_theta"] - ref) / ref)
    return worst


def continuum_rows():
    return [model.continuum_case(eps) for eps in EPSILONS]


def packet_rows(grid):
    lookup = {(r["theta0"], r["thetab"], r["L"], r["f"]): r for r in grid}
    rows = []
    for t0, tb in itertools.product(THETA0, THETAB):
        for length in (2, 4, 8):
            g = lookup[(t0, tb, length, 0.5)]
            if g["T"] <= 1e-3:
                continue
            omega = g["omega"]
            barrier, prob = model.packet_centroid(t0, tb, length, omega)
            free, _ = model.packet_centroid(t0, t0, length, omega)
            predicted = g["tau_phi"] - length / g["v"]
            delay = barrier - free
            error = abs(delay - predicted) / abs(predicted)
            # diagnostic outside the frozen rule: the same test with a four times narrower packet
            nb, _ = model.packet_centroid(t0, tb, length, omega, sigma_k=0.005)
            nf, _ = model.packet_centroid(t0, t0, length, omega, sigma_k=0.005)
            error_narrow = abs((nb - nf) - predicted) / abs(predicted)
            rows.append({"theta0": t0, "thetab": tb, "L": length, "omega": omega, "T": g["T"],
                         "transmitted": prob, "delay_packet": delay, "delay_phase": predicted,
                         "relative_error": error, "agree": error <= 0.10, "relative_error_narrow": error_narrow,
                         "agree_narrow": error_narrow <= 0.10, "derivative_ok": g["derivative_ok"]})
    return rows


def light_cone_worst():
    return max(model.light_cone_leak(t0, tb, length)
               for t0, tb, length in itertools.product(THETA0, THETAB, (1, 4, 16)))


def control_rows(grid, free, continuum, leak):
    good = [r for r in grid if r["derivative_ok"]]
    halvings = [[continuum[i]["err_" + q] / continuum[i + 1]["err_" + q] for i in range(len(continuum) - 1)]
                for q in ("abs_t", "delay", "mass")]
    rows = [
        {"name": "C1_unitarity", "value": max(abs(r["R"] + r["T"] - 1) for r in grid), "threshold": 1e-12, "kind": "max"},
        {"name": "C2_t", "value": free["t"], "threshold": 1e-12, "kind": "max"},
        {"name": "C2_r", "value": free["r"], "threshold": 1e-12, "kind": "max"},
        {"name": "C2_tau_phi", "value": free["phi"], "threshold": 1e-8, "kind": "max"},
        {"name": "C2_tau_D", "value": free["D"], "threshold": 1e-8, "kind": "max"},
        {"name": "C2_tau_theta", "value": free["theta"], "threshold": 1e-8, "kind": "max"},
        {"name": "C3_sum_rule_y", "value": max(r["sumrule_y"] for r in good), "threshold": 1e-8, "kind": "max"},
        {"name": "C3_sum_rule_theta", "value": max(r["sumrule_theta"] for r in good), "threshold": 1e-8, "kind": "max"},
        {"name": "C4_abs_t", "value": min(halvings[0]), "threshold": 1.8, "kind": "min"},
        {"name": "C4_delay", "value": min(halvings[1]), "threshold": 1.8, "kind": "min"},
        {"name": "C4_mass", "value": min(halvings[2]), "threshold": 1.8, "kind": "min"},
        {"name": "C5_light_cone", "value": leak, "threshold": 1e-15, "kind": "max"},
    ]
    for row in rows:
        row["pass"] = row["value"] <= row["threshold"] if row["kind"] == "max" else row["value"] >= row["threshold"]
    return rows


def hartman_rows(grid):
    lookup = {(r["theta0"], r["thetab"], r["L"], r["f"]): r for r in grid}
    rows = []
    for t0, tb in itertools.product(THETA0, THETAB):
        a, b = lookup[(t0, tb, 16, 0.5)], lookup[(t0, tb, 32, 0.5)]
        if a["T"] >= OPAQUE:
            continue
        rows.append({"theta0": t0, "thetab": tb, "T16": a["T"], "ratio_phi": b["tau_phi"] / a["tau_phi"],
                     "ratio_theta": b["tau_theta"] / a["tau_theta"], "ratio_y": b["tau_y"] / a["tau_y"],
                     "ratio_D": b["tau_D"] / a["tau_D"], "saturates": b["tau_phi"] / a["tau_phi"] < 1.05,
                     "derivative_ok": a["derivative_ok"] and b["derivative_ok"]})
    return rows


DECISION_COLUMNS = [
    "decision", "outcome", "n_used", "n_excluded", "n_opaque_used",
    "count_all", "count_opaque", "min_tau_theta", "min_tau_theta_opaque",
    "max_ratio_theta_y", "min_ratio_theta_y", "max_ratio_theta_y_opaque", "min_ratio_theta_y_opaque",
    "min_ratio_over_weight_opaque", "max_ratio_over_weight_opaque", "max_gap_over_tau_y",
    "n_fast_phi", "n_fast_D", "n_fast_y", "n_fast_phi_opaque", "n_packets", "n_packet_agree",
    "max_packet_error", "n_packet_agree_narrow", "max_packet_error_narrow", "c5_leak",
    "n_pairs", "n_saturating", "max_ratio_phi", "min_ratio_phi", "max_ratio_theta", "max_ratio_y",
    "max_rel_y", "max_rel_D", "max_rel_phi", "frac_y", "frac_D", "frac_phi",
]


def decision_rows(grid, packets, hartman, controls):
    used = [r for r in grid if r["derivative_ok"]]
    opaque = [r for r in used if r["opaque"]]
    tol = 1e-9
    d1 = [r for r in used if r["tau_theta"] < 0]
    d1o = [r for r in opaque if r["tau_theta"] < 0]
    d2 = [r for r in used if r["tau_theta"] - r["tau_y"] > tol * max(1.0, abs(r["tau_y"]))]
    d2o = [r for r in opaque if r["tau_theta"] - r["tau_y"] > tol * max(1.0, abs(r["tau_y"]))]
    ratio_w = [r["ratio_theta_y"] / r["evanescent_weight"] for r in opaque]
    leak = next(c["value"] for c in controls if c["name"] == "C5_light_cone")
    c5 = next(c["pass"] for c in controls if c["name"] == "C5_light_cone")
    pk = [p for p in packets if p["derivative_ok"]]
    hm = [h for h in hartman if h["derivative_ok"]]
    rel = lambda key, ref: [abs(r["tau_theta"] - r[ref]) / abs(r[ref]) for r in opaque]
    ry, rd, rp = rel("tau_theta", "tau_y"), rel("tau_theta", "tau_D"), rel("tau_theta", "tau_phi")
    frac = lambda xs: sum(x > 0.01 for x in xs) / len(xs)
    rows = [
        {"decision": "D1", "outcome": "Q1 holds" if not d1 else "Q1 fails", "n_used": len(used),
         "n_excluded": len(grid) - len(used), "n_opaque_used": len(opaque), "count_all": len(d1),
         "count_opaque": len(d1o), "min_tau_theta": min(r["tau_theta"] for r in used),
         "min_tau_theta_opaque": min(r["tau_theta"] for r in opaque)},
        {"decision": "D2", "outcome": "Q2 holds" if not d2 else "Q2 fails", "n_used": len(used),
         "n_excluded": len(grid) - len(used), "n_opaque_used": len(opaque), "count_all": len(d2),
         "count_opaque": len(d2o), "max_ratio_theta_y": max(r["ratio_theta_y"] for r in used),
         "min_ratio_theta_y": min(r["ratio_theta_y"] for r in used),
         "max_ratio_theta_y_opaque": max(r["ratio_theta_y"] for r in opaque),
         "min_ratio_theta_y_opaque": min(r["ratio_theta_y"] for r in opaque),
         "min_ratio_over_weight_opaque": min(ratio_w), "max_ratio_over_weight_opaque": max(ratio_w),
         "max_gap_over_tau_y": max((r["tau_theta"] - r["tau_y"]) / r["tau_y"] for r in used)},
        {"decision": "D3", "outcome": "Q3 holds" if c5 else "Q3 fails",
         "n_used": len(used), "n_excluded": len(grid) - len(used),
         "n_fast_phi": sum(r["fast_phi"] for r in used), "n_fast_D": sum(r["fast_D"] for r in used),
         "n_fast_y": sum(r["fast_y"] for r in used),
         "n_fast_phi_opaque": sum(r["fast_phi"] for r in opaque),
         "n_packets": len(pk), "n_packet_agree": sum(p["agree"] for p in pk),
         "max_packet_error": max(p["relative_error"] for p in pk),
         "n_packet_agree_narrow": sum(p["agree_narrow"] for p in pk),
         "max_packet_error_narrow": max(p["relative_error_narrow"] for p in pk), "c5_leak": leak},
        {"decision": "D4", "outcome": ("saturation in %d of %d pairs" % (sum(h["saturates"] for h in hm), len(hm))),
         "n_pairs": len(hm), "n_saturating": sum(h["saturates"] for h in hm),
         "max_ratio_phi": max(h["ratio_phi"] for h in hm), "min_ratio_phi": min(h["ratio_phi"] for h in hm),
         "max_ratio_theta": max(h["ratio_theta"] for h in hm), "max_ratio_y": max(h["ratio_y"] for h in hm)},
        {"decision": "D5", "outcome": "distinct" if min(frac(ry), frac(rd), frac(rp)) >= 0.5 else "not distinct",
         "n_opaque_used": len(opaque), "max_rel_y": max(ry), "max_rel_D": max(rd), "max_rel_phi": max(rp),
         "frac_y": frac(ry), "frac_D": frac(rd), "frac_phi": frac(rp)},
    ]
    controls_ok = all(c["pass"] for c in controls)
    if not controls_ok:
        verdict = "stop: a control failed"
    elif d1 or d2:
        verdict = "new"
    elif c5:
        verdict = "known"
    else:
        verdict = "stop: Q3 not established"
    rows.append({"decision": "verdict", "outcome": verdict, "n_used": len(used),
                 "n_excluded": len(grid) - len(used)})
    return rows


def run():
    start = time.time()
    grid = main_grid()
    t_grid = time.time() - start
    free = free_control()
    continuum = continuum_rows()
    leak = light_cone_worst()
    controls = control_rows(grid, free, continuum, leak)
    start = time.time()
    packets = packet_rows(grid)
    t_packets = time.time() - start
    hartman = hartman_rows(grid)
    decisions = decision_rows(grid, packets, hartman, controls)
    write_csv("grid.csv", GRID_COLUMNS, grid)
    write_csv("controls.csv", ["name", "value", "threshold", "kind", "pass"], controls)
    write_csv("continuum.csv", list(continuum[0]), continuum)
    write_csv("packets.csv", list(packets[0]), packets)
    write_csv("hartman.csv", list(hartman[0]), hartman)
    write_csv("decisions.csv", DECISION_COLUMNS, decisions)
    return {"grid_seconds": t_grid, "packet_seconds": t_packets, "decisions": decisions, "controls": controls}


if __name__ == "__main__":
    out = run()
    print("grid %.1f s, packets %.1f s" % (out["grid_seconds"], out["packet_seconds"]))
    for row in out["controls"]:
        print(row["name"], cell(row["value"]), cell(row["threshold"]), "PASS" if row["pass"] else "FAIL")
    for row in out["decisions"]:
        print({k: cell(v) for k, v in row.items() if v != ""})
