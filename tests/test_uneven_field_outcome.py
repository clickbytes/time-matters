"""The stored outcome of Part L of the uneven-field study (issue #4): what passed, what failed, the replication.

The requirements are those of the frozen protocol. The comparison with second-order theory at small
exponents was added after the run (addendum 2) and is no requirement.
"""

import csv
import math
from pathlib import Path

import numpy as np

from hrcm import uneven_field as uf

STUDY = Path(__file__).resolve().parents[1] / "directions" / "d1-duration" / "uneven-field"


def table(name):
    with open(STUDY / name, newline="") as handle:
        return list(csv.DictReader(handle))


def key(row):
    return float(row["theta0"]), float(row["k0"]), row["pattern"], float(row["sigma"]), row["rho"]


def test_the_stored_lattice_table_passes_32_of_36_eligible_cases_and_fails_four():
    rows = table("lattice.csv")
    assert len(rows) == 43
    eligible = [r for r in rows if r["eligible"] == "True"]
    assert len(eligible) == 36

    def count(prefix):
        sel = [r for r in eligible if r["set"].startswith(prefix)]
        return len(sel), sum(r["passed"] == "True" for r in sel)

    assert [count(s) for s in ("L1", "L2", "L3", "L4", "L5")] == [(18, 17), (7, 5), (2, 1), (8, 8), (1, 1)]
    failed = [(r["set"], float(r["theta0"]), float(r["k0"]), float(r["sigma"])) for r in eligible if r["passed"] != "True"]
    assert failed == [("L1 smooth", 0.1, 0.05, 0.1), ("L2", 0.1, 0.05, 0.2), ("L2", 0.2, 0.1, 0.1), ("L3", 0.1, 0.2, 0.2)]
    # three of the four have the slowest carriers of the grid, within 0.024 of the bottom of the band
    for _, theta0, k0, _ in failed[:3]:
        assert float(uf.omega(k0, theta0)) - theta0 < 0.024
    # the exact control and the gapless carrier hold in every case
    l5 = next(r for r in rows if r["set"] == "L5")
    assert float(l5["c_dev"]) < 1e-12


def test_the_side_by_side_rate_is_within_ten_percent_or_three_standard_errors_in_17_of_18_cases():
    rows = [r for r in table("lattice.csv") if r["set"].startswith("L1") and r["eligible"] == "True"]
    rel = [float(r["gamma_fit"]) / float(r["gamma_pred"]) - 1 for r in rows]
    inside = [abs(float(r["gamma_fit"]) - float(r["gamma_pred"]))
              <= max(0.10 * float(r["gamma_pred"]), 3 * float(r["gamma_se"])) for r in rows]
    assert sum(inside) == 17
    assert min(rel) > -0.18 and max(rel) < 0.19
    white = [x for r, x in zip(rows, rel, strict=True) if r["pattern"] == "white"]
    assert max(abs(x) for x in white) < 0.09


def test_in_line_packets_keep_the_interference_that_side_by_side_tracks_lose():
    rows = [r for r in table("lattice.csv") if r["set"] == "L3"]
    assert len(rows) == 2
    vis = table("visibility.csv")
    for row in rows:
        last = next(float(v["V"]) for v in vis if v["case"] == row["case"] and v["tick"] == "2000")
        side = math.exp(-(float(row["gamma_f"]) + float(row["gamma_b"])) * 2000)
        assert last > 0.48 and side < 0.04
        assert float(row["ratio"]) > 16
    passed = {float(r["sigma"]): r["passed"] for r in rows}
    assert passed == {0.2: "False", 0.1: "True"}      # the plateau itself holds only without reflection


def test_the_replication_agrees_with_the_main_run_including_the_reflection_case_that_fails():
    main = {key(r): r for r in table("lattice.csv")}
    rep = {int(r["case"]): r for r in table("replication.csv")}
    pairs = {1: (0.1, 0.05, "smooth", 0.05, "0.0"), 2: (0.2, 0.4, "smooth", 0.1, "0.5"),
             3: (0.2, 0.1, "white", 0.1, "0.0"), 6: (0.2, 0.0, "uniform", 0.125, "0.5")}
    for case, k in pairs.items():
        a, b = rep[case], main[k]
        assert abs(float(a["predicted"]) / float(b["gamma_pred"]) - 1) < 1e-5      # two codes, one prediction
        diff = abs(float(a["fitted"]) - float(b["gamma_fit"]))
        assert diff <= 3 * math.hypot(float(a["se"]), float(b["gamma_se"])), case
    # the reflection case fails in both, at the same value
    a, b = rep[4], main[(0.1, 0.05, "white", 0.2, "")]
    assert a["passed"] == "False" and b["passed"] == "False"
    assert abs(float(a["fitted"]) / float(a["predicted"]) - 0.587) < 0.001
    assert abs(float(b["gamma_fit"]) / float(b["gamma_pred"]) - 0.593) < 0.001
    assert abs(float(a["fitted"]) - float(b["gamma_fit"])) <= 3 * math.hypot(float(a["se"]), float(b["gamma_se"]))
    # the in-line plateau: both runs within their requirement on the case without reflection
    assert rep[5]["passed"] == "True" and main[(0.2, 0.4, "smooth", 0.1, "")]["passed"] == "True"
    assert rep[7]["passed"] == "True"


def test_at_small_exponents_the_lattice_follows_second_order_theory_also_where_the_fit_fails():
    """Up to an exponent of one half, -ln V equals (1 - rho) Lambda(n) within 10 percent, case 2 included."""
    rows = {int(r["case"]): r for r in table("lattice.csv")}
    vis = table("visibility.csv")
    cases = {c.case: c for c in uf.grid()}
    for number in (2, 0, 21, 9):
        case = cases[number]
        series = [(int(v["tick"]), float(v["V"])) for v in vis if int(v["case"]) == number and v["V"]]
        ticks = np.array([t for t, _ in series])
        measured = -np.log([v for _, v in series])
        lam = (1 - case.rho) * uf.second_order(case.theta0, case.k0, case.pattern, case.sigma, ticks)
        small = lam <= 0.5
        assert small.sum() >= 1
        assert np.all(np.abs(measured[small] / lam[small] - 1) < 0.10), number
    # in the case that failed the fit, the measured exponent at the last tick is a fifth below second order
    case = cases[2]
    series = [(int(v["tick"]), float(v["V"])) for v in vis if int(v["case"]) == 2 and v["V"]]
    tick, value = series[-1]
    lam = float(uf.second_order(case.theta0, case.k0, case.pattern, case.sigma, [tick])[0])
    assert tick == 350 and 0.78 < -math.log(value) / lam < 0.83
    assert rows[2]["passed"] == "False"
