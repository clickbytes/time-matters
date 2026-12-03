"""Tests of P04 (under 60 s)."""

import csv
from pathlib import Path

import numpy as np
import pytest

from paradoxes.P04 import model

RESULTS = Path(__file__).resolve().parent / "results"


def test_exact_reversal():
    for theta in (0.1, 0.5):
        for n, err, _ in model.reversal_errors(theta, (1, 50, 300)):
            assert err < 1e-12


def test_reversal_with_disorder():
    th = model.angles(0.3, 0.1, "disorder")
    psi = model.initial()
    back = model.evolve_back(model.evolve(psi, th, 200), th, 200)
    assert np.abs(back - psi).max() < 1e-12


def test_entropy_returns():
    for _, _, s_err in model.reversal_errors(0.5, (100, 400)):
        assert s_err < 1e-12
    assert model.entropy(model.initial()) == 0.0
    assert model.entropy(model.evolve(model.initial(), model.angles(0.5), 200)) > 1.0


def test_echo_formula_matches_brute_force():
    for kind in ("uniform", "disorder"):
        series = model.echo_series(0.5, 0.01, kind, 30)
        assert series[30] == pytest.approx(model.echo_brute(0.5, 0.01, kind, 30), abs=1e-12)


def test_small_echo_is_gaussian():
    m = model.echo_series(0.5, 1e-3, "uniform", 100)
    f = model.fit_regimes(m)
    assert f["resid_gauss"] < f["resid_exp"]
    assert f["a_gauss"] > 0


def test_disorder_is_exponential_with_delta_squared():
    rates = [model.fit_regimes(model.echo_series(0.5, d, "disorder", 300))["rate_exp"] for d in (1e-2, 1e-1)]
    p = model.exponent((1e-2, 1e-1), rates)
    assert 1.5 < p < 2.5


def test_csv_cells_reproduce():
    path = RESULTS / "fits.csv"
    if not path.exists():
        pytest.skip("results not computed")
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    row = next(r for r in rows if (r["kind"], r["theta"], r["delta"]) == ("uniform", "0.5", "0.001"))
    m = model.echo_series(0.5, 1e-3, "uniform", 1000)
    assert m[1000] == pytest.approx(float(row["M_final"]), abs=1e-9)
    assert model.fit_regimes(m)["a_gauss"] == pytest.approx(float(row["a_gauss"]), rel=1e-8)
    s = model.entropy_series(0.5, 1000)
    dec = {r["decision"]: float(r["value"]) for r in csv.DictReader(open(RESULTS / "decisions.csv", encoding="utf-8"))}
    assert model.slope_against_log_n(s) == pytest.approx(dec["E2_slope_theta0.5"], abs=1e-9)
