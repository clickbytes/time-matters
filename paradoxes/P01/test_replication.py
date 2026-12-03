"""Independent replication check of P01: finite open system, not a transfer matrix."""

import sys
from pathlib import Path

import mpmath as mp


from paradoxes.P01 import replication as rep


def test_open_system_case_and_sum_rules():
    theta0, thetab, L, f = 0.1, 0.5, 4, 0.5
    c = rep.clocks(theta0, thetab, L, f)
    # reference values of this method (40 digits), cross-checked against grid.csv to 1e-9
    assert abs(c["T"] - mp.mpf("0.117411620751")) < 1e-11
    assert abs(c["tau_y"] - mp.mpf("2.71128981391")) < 1e-8
    assert abs(c["tau_th"] - mp.mpf("1.36942699556")) < 1e-8
    assert abs(c["T"] + c["R"] - 1) < 1e-30
    sy, st = rep.sum_rules(c)
    assert sy < 1e-8 and st < 1e-8


def test_uniform_walk_is_free_flight():
    t, r, _ = rep.scatter(0.3, 0.2, 0.2, 5)
    k = mp.acos(mp.cos(mp.mpf(0.3)) / mp.cos(mp.mpf(0.2)))
    assert abs(t - mp.e ** (1j * k * 5)) < 1e-30 and abs(r) < 1e-30


def test_evanescent_weight_is_tan_ratio():
    ratio, residual, tan_ratio = rep.evanescent_weight(0.3, 0.5)
    assert residual < 1e-30
    assert abs(ratio - tan_ratio) < 1e-30
    # long opaque barrier: tau_theta / tau_y approaches tan(omega) / tan(theta_b)
    c = rep.clocks(0.1, 0.5, 32, 0.5)
    assert abs(c["tau_th"] / c["tau_y"] - mp.tan(c["omega"]) / mp.tan(mp.mpf(0.5))) < 1e-7
