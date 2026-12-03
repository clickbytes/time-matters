"""Second-order theory of the uneven field at a finite number of ticks (issue #4, addendum 2 of the protocol).

Written after the lattice run, to read the one requirement that failed. No rule of the protocol uses it.
"""

import csv
from pathlib import Path

import numpy as np
import pytest

from hrcm import uneven_field as uf

STUDY = Path(__file__).resolve().parents[1] / "directions" / "d1-duration" / "uneven-field"
REFLECT_TICKS = np.arange(uf.REFLECT_EVERY, 2001, uf.REFLECT_EVERY)


def l2_cases():
    return [c for c in uf.grid() if c.group == "L2"]


def window(case):
    """The ticks of the L2 fit: Gamma_b n at most 0.1."""
    gamma_b = uf.predictions(case.theta0, case.k0, "white", case.sigma)["gamma_b"]
    return REFLECT_TICKS[gamma_b * REFLECT_TICKS <= 0.1], gamma_b


def test_far_from_the_band_edge_second_order_gives_the_long_time_rates():
    theta0, k0, sigma = 0.2, 0.4, 0.1
    ticks = np.arange(100, 1001, 100)
    assert uf.band_edge_time(k0, theta0) < 30
    for kind in ("white", "smooth"):
        p = uf.predictions(theta0, k0, kind, sigma)
        lam = uf.second_order(theta0, k0, kind, sigma, ticks)
        assert uf.fit_through_origin(ticks, lam) == pytest.approx(p["gamma_f"] + p["gamma_b"], rel=0.01)
    p = uf.predictions(theta0, k0, "white", sigma)
    reflected = uf.second_order(theta0, k0, "white", sigma, ticks, which="reflected")
    assert uf.fit_through_origin(ticks, reflected) == pytest.approx(p["gamma_b"], rel=0.02)


def test_near_the_band_edge_the_reflected_weight_stays_below_the_long_time_rate():
    """theta0 = 0.1, k0 = 0.05, sigma = 0.2: the fit window ends at tick 110, the band edge needs 534 ticks."""
    case = next(c for c in l2_cases() if (c.theta0, c.k0, c.sigma) == (0.1, 0.05, 0.2))
    ticks, gamma_b = window(case)
    assert ticks[-1] == 110
    assert uf.band_edge_time(case.k0, case.theta0) == pytest.approx(534, abs=1)
    reflected = uf.second_order(case.theta0, case.k0, "white", case.sigma, ticks, which="reflected")
    assert uf.fit_through_origin(ticks, reflected) / gamma_b == pytest.approx(0.62, abs=0.01)


def test_the_two_l2_cases_that_failed_are_those_where_second_order_is_itself_below_the_long_time_rate():
    """In the five cases that passed, second order at finite time is within 3 percent of the long-time rate;
    in the two that failed it is 38 and 14 percent below it."""
    ratios = {}
    for case in l2_cases():
        ticks, gamma_b = window(case)
        if len(ticks) < 3:
            continue
        reflected = uf.second_order(case.theta0, case.k0, "white", case.sigma, ticks, which="reflected")
        ratios[case.case] = float(uf.fit_through_origin(ticks, reflected)) / gamma_b
    with open(STUDY / "lattice.csv", newline="") as handle:
        stored = {int(r["case"]): r for r in csv.DictReader(handle) if r["set"] == "L2" and r["eligible"] == "True"}
    assert set(stored) == set(ratios)
    failed = sorted(case for case, row in stored.items() if row["passed"] == "False")
    assert [(float(stored[c]["theta0"]), float(stored[c]["k0"]), float(stored[c]["sigma"])) for c in failed] == [
        (0.1, 0.05, 0.2), (0.2, 0.1, 0.1)]
    assert [round(ratios[c], 2) for c in failed] == [0.62, 0.86]
    for case in stored:
        if case not in failed:
            assert abs(ratios[case] - 1) < 0.03, case


def test_the_stored_reflected_weights_follow_second_order_theory_at_finite_time():
    with open(STUDY / "lattice.csv", newline="") as handle:
        table = {int(r["case"]): r for r in csv.DictReader(handle) if r["set"] == "L2" and r["eligible"] == "True"}
    for case in l2_cases():
        if case.case not in table:
            continue
        ticks, gamma_b = window(case)
        theory = float(uf.fit_through_origin(
            ticks, uf.second_order(case.theta0, case.k0, "white", case.sigma, ticks, which="reflected")))
        assert float(table[case.case]["gamma_fit"]) == pytest.approx(theory, rel=0.10), case.case
