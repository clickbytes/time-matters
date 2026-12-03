"""Tests of P02 on a reduced grid (ring 4096, at most 1500 ticks); one cell check against results/summary.csv."""

import csv
from pathlib import Path

import numpy as np
import pytest

from paradoxes.P02 import model as m

RESULTS = Path(__file__).resolve().parent / "results"
SMALL = m.State(0.3, 30, (0.6,))
N_SMALL = 4096


@pytest.fixture(scope="module")
def small():
    return m.analyse(SMALL, n_ring=N_SMALL, cap=1500, gammas=(0.1, 1.0))


def test_band_vector_is_the_positive_eigenvector():
    k = np.array([0.1, 0.5, -0.3, 1.2])
    for theta in (0.1, 0.3):
        u, d = m.band_vector(k, theta)
        for i, ki in enumerate(k):
            step = np.diag([np.exp(-1j * ki), np.exp(1j * ki)]) @ np.array(
                [[np.cos(theta), -1j * np.sin(theta)], [-1j * np.sin(theta), np.cos(theta)]])
            chi = np.array([u[i], d[i]])
            assert np.allclose(step @ chi, np.exp(-1j * m.omega(ki, theta)) * chi, atol=1e-13)
            assert abs(np.vdot(chi, chi) - 1) < 1e-13


def test_packet_moves_at_group_velocity():
    u, d = m.initial_state(SMALL, N_SMALL)
    ref = m.run_walk(u, d, SMALL.theta, 0.0, 200, N_SMALL, stop=False)
    x = np.arange(N_SMALL) - N_SMALL // 2
    uu, dd = u.copy(), d.copy()
    c, s = np.cos(SMALL.theta), np.sin(SMALL.theta)
    for _ in range(200):
        a, b = c * uu - 1j * s * dd, c * dd - 1j * s * uu
        uu, dd = np.roll(a, 1), np.roll(b, -1)
    centre = (x * (abs(uu) ** 2 + abs(dd) ** 2)).sum()
    assert abs((centre - m.X0) / 200 - 0.6) < 5e-3
    assert ref["detected"] == 0.0


def test_norm_conserved(small):
    assert all(r["error"] < 1e-12 for r in small["runs"].values())


def test_flux_sum_rule(small):
    ref = small["ref"]
    assert abs(ref["J"].sum() + small["start_right"] - ref["transmitted"]) < 1e-10


def test_light_cone(small):
    assert small["light_tick"] > 1
    cut = small["light_tick"] - 1
    for key, y in small["series"].items():
        if key.startswith("F_"):
            assert y[:cut].max() <= 1e-15
    assert small["series"]["J"][:cut].max() <= 1e-15


def test_no_detection_without_coupling():
    u, d = m.initial_state(SMALL, N_SMALL)
    result = m.run_walk(u, d, SMALL.theta, 0.0, 300, N_SMALL)
    assert result["detected"] == 0.0 and not result["F"].any()


def test_narrow_packet_means(small):
    want = m.expected_arrival(SMALL)
    assert abs(m.mean_tick(small["cand"]["J"]) / want - 1) < 0.02
    assert abs(m.mean_tick(small["cand"]["PiK"]) / want - 1) < 0.02


def test_strong_detection_is_a_probability(small):
    assert 0 < small["runs"][1.0]["detected"] < 1
    assert small["runs"][0.1]["detected"] < small["runs"][1.0]["detected"]


def test_summary_cells_reproduce():
    path = RESULTS / "summary.csv"
    if not path.exists():
        pytest.skip("run paradoxes.P02.run first")
    state = m.State(0.3, 30, (0.6,))
    row = next(r for r in csv.DictReader(open(path, encoding="utf-8")) if r["state"] == state.name)
    a = m.analyse(state, gammas=(1.0,))
    assert abs(a["runs"][1.0]["detected"] - float(row["pdet_1"])) < 1e-9
    assert abs(m.mean_tick(a["cand"]["J"]) - float(row["mean_J"])) < 1e-9
    assert abs(m.mean_tick(a["cand"]["PiK"]) - float(row["mean_PiK"])) < 1e-9
    assert abs(m.mean_tick(a["cand"]["rho"]) - float(row["mean_rho"])) < 1e-9
    assert abs(m.tv(a["hat"][1.0], a["cand"]["rho"]) - float(row["d3_tv_rho"])) < 1e-9
