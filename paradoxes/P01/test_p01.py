"""Tests of the P01 tunnelling-time study (reduced grid, well under a minute)."""
import csv
from pathlib import Path

import numpy as np
import pytest

from paradoxes.P01 import model, run

RESULTS = Path(__file__).resolve().parent / "results"


def test_free_stretch_has_unit_transmission_and_free_clocks():
    for length in (1, 4, 16):
        s = model.scatter(0.5, 0.1, 0.1, length)
        assert abs(s["t"] - np.exp(1j * model.outside_k(0.5, 0.1) * length)) < 1e-12
        assert abs(s["r"]) < 1e-12
    c = model.clocks(0.5, 0.2, 0.2, 8)
    v = model.group_velocity(0.5, 0.2)
    assert c["tau_phi"] == pytest.approx(8 / v, rel=1e-8)
    assert c["tau_D"] == pytest.approx(8 / v, rel=1e-8)
    assert c["tau_theta"] == pytest.approx(model.free_carried_time(8, 0.5, 0.2), rel=1e-8)


@pytest.mark.parametrize("case", [(0.1, 0.3, 4, 0.5), (0.2, 0.8, 16, 0.25), (0.1, 0.5, 32, 0.75)])
def test_unitarity_and_sum_rules(case):
    theta0, thetab, length, f = case
    c = model.clocks(model.case_omega(theta0, thetab, f), theta0, thetab, length)
    assert abs(c["T"] + c["R"] - 1) < 1e-12
    assert c["derivative_ok"]
    sy, sth = model.sum_rules(c)
    assert sy < 1e-8 and sth < 1e-8


def test_light_cone_on_a_small_ring():
    assert model.light_cone_leak(0.1, 0.5, 4, ticks=40, ring=256) == 0.0
    assert model.light_cone_leak(0.2, 0.8, 1, ticks=40, ring=256) == 0.0


def test_dirac_reference_reproduces_the_numbers_of_the_literature_note():
    dE, dm = model.dirac_derivatives(0.5, 0.3, 0.9, 2, 1e-6)
    assert dE == pytest.approx(3.161, abs=1e-3) and dm == pytest.approx(-0.836, abs=1e-3)


def test_continuum_error_falls_with_epsilon():
    a, b = model.continuum_case(0.08), model.continuum_case(0.04)
    for key in ("err_abs_t", "err_delay", "err_mass"):
        assert a[key] / b[key] >= 1.8


def test_packet_delay_follows_the_phase_time_for_a_narrow_packet():
    c = model.clocks(0.2, 0.1, 0.3, 2)
    predicted = c["tau_phi"] - 2 / model.group_velocity(0.2, 0.1)
    delay = model.packet_centroid(0.1, 0.3, 2, 0.2)[0] - model.packet_centroid(0.1, 0.1, 2, 0.2)[0]
    assert delay == pytest.approx(predicted, rel=0.10)


def test_saved_grid_is_reproduced():
    with open(RESULTS / "grid.csv", encoding="utf-8", newline="") as handle:
        rows = {(r["theta0"], r["thetab"], r["L"], r["f"]): r for r in csv.DictReader(handle)}
    assert len(rows) == 108
    for key in [(0.1, 0.3, 4, 0.25), (0.2, 0.5, 16, 0.5), (0.1, 0.8, 32, 0.75)]:
        fresh = run.grid_row(*key)
        saved = rows[tuple(run.cell(x) for x in key)]
        for column in run.GRID_COLUMNS:
            assert float(saved[column]) == pytest.approx(float(run.cell(fresh[column])), rel=1e-9, abs=1e-9), column


def test_review_summaries_are_reproduced(tmp_path):
    from paradoxes.P01 import summaries
    fresh = tmp_path / "review.csv"
    summaries.write(fresh)
    assert fresh.read_text(encoding="utf-8") == (RESULTS / "review.csv").read_text(encoding="utf-8")
