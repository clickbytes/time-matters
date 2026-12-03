"""Tests of the independent replication of Part L (issue #4)."""

import csv
import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "directions" / "d1-duration" / "uneven-field"
spec = importlib.util.spec_from_file_location("uneven_field_replication", DIR / "replication.py")
rep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rep)

PAIRS = [(0.1, 0.05), (0.1, 0.2), (0.2, 0.1), (0.2, 0.4)]


def test_fft_step_equals_dense_matrix():
    n = 16
    rng = np.random.default_rng(3)
    theta = 0.3 * (1 + 0.5 * rng.standard_normal(n))
    psi = rng.standard_normal((2, n)) + 1j * rng.standard_normal((2, n))
    fast = rep.step(psi, np.cos(theta), np.sin(theta), rep.phases(n))
    dense = (rep.dense_step(theta) @ psi.reshape(-1)).reshape(2, n)
    assert np.max(np.abs(fast - dense)) < 1e-13


def test_smooth_pattern_correlation():
    corr, chat = rep.smooth_correlation()
    x = np.arange(0, 40)
    assert np.max(np.abs(corr[x] - np.exp(-x ** 2 / (2 * rep.LC ** 2)))) < 1e-12
    assert abs(corr[0] - 1) < 1e-12
    assert abs(chat[0] - np.sqrt(2 * np.pi) * rep.LC) < 1e-6
    # sampled patterns: variance sigma^2 and the correlation within statistical error
    eps = rep.draw_pattern(np.random.default_rng([977, 99, 0]), 600, "smooth")
    assert abs(np.mean(eps ** 2) - 1) < 0.01
    f = np.fft.fft(eps, axis=-1)
    est = np.fft.ifft(np.abs(f) ** 2, axis=-1).real.mean(axis=0) / rep.N
    lags = np.arange(0, 25)
    assert np.max(np.abs(est[lags] - np.exp(-lags ** 2 / (2 * rep.LC ** 2)))) < 0.02


def test_matrix_elements():
    for th, k in PAIRS:
        same, flip = rep.matrix_elements(th, k)
        assert abs(same - rep.rate_d(k, th) ** 2) < 1e-12
        assert abs(flip - 1) < 1e-12


def test_packet_normalised_and_positive_branch():
    psi = rep.packet(0.2, 0.4)
    assert abs(np.sum(np.abs(psi) ** 2) - 1) < 1e-12
    centre = np.sum(np.arange(rep.N) * np.sum(np.abs(psi) ** 2, axis=0))
    assert abs(centre - rep.X0) < 1.0


def test_stored_outcomes():
    with open(DIR / "replication.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert [int(r["case"]) for r in rows] == list(range(1, 8))
    got = {int(r["case"]): (r["passed"], float(r["predicted"]), float(r["fitted"]), r["se"]) for r in rows}
    for case, (passed, pred, fit) in EXPECTED.items():
        assert got[case][0] == passed, case
        assert abs(got[case][1] - pred) <= 1e-5 * max(abs(pred), 1e-12) + 1e-12, case
        assert abs(got[case][2] - fit) <= 1e-5 * max(abs(fit), 1e-12) + 1e-12, case


EXPECTED = {
    1: ('True', 0.00171506, 0.00159617),
    2: ('True', 0.000817781, 0.000733524),
    3: ('True', 0.00162671, 0.00147171),
    4: ('False', 0.000897122, 0.000526493),
    5: ('True', 0.623732, 0.599114),
    6: ('True', 0.0003125, 0.000292516),
    7: ('True', 0, 2.21378e-13),
}
