"""Reproduce the sensitivity of the GSI electron-capture pair (D1-085)."""

from math import atan, hypot, sqrt, tan

import pytest

from hrcm import common_time, dispersion


def test_moving_electron_capture_ratio_and_uncertainty():
    # Published rest-frame columns are both lab rates multiplied by 1.43.
    gamma = 1.43
    pr, pr_error = 0.00219, 0.00006
    pm, pm_error = 0.0051, 0.0001
    ratio = (pm / gamma) / (pr / gamma)
    fractional_error = hypot(pm_error / pm, pr_error / pr)
    assert ratio == pytest.approx(2.329, abs=0.0005)
    assert ratio * fractional_error == pytest.approx(0.0785, abs=0.0001)
    assert fractional_error == pytest.approx(0.03369, abs=1e-5)
    # The smallest linearised uncertainty over all possible correlations.
    assert abs(pr_error / pr - pm_error / pm) == pytest.approx(0.00779, abs=1e-5)


def test_lithium_normalised_pair_shifts_against_exact_walks():
    beta_li, tolerance, gamma = 0.338, 2.3e-9, 1.43
    beta_pair = sqrt(1 - gamma**-2)
    boost_li = beta_li**2 / (1 - beta_li**2)
    scale = tolerance * (gamma**2 - 1) / boost_li
    # Approximate energy ratios by mass numbers for this sensitivity estimate.
    pr, pm = 140 / 7, 142 / 7
    single_shift = -scale * (pm**2 - pr**2)
    split_shift = scale * (pm - pr)
    assert single_shift == pytest.approx(-2.145e-7, rel=0.001)
    assert split_shift == pytest.approx(5.324e-9, rel=0.001)

    phase_li = atan(sqrt(common_time.tangent_bound(beta_li, tolerance)))

    def single_rate(energy_ratio):
        return 1 - common_time.rate_deficit(beta_pair, tan(phase_li * energy_ratio)**2)

    assert single_rate(pm) / single_rate(pr) - 1 == pytest.approx(single_shift, rel=0.001, abs=0)
    for phi in (0.3, 0.6, 1.0):
        phase = dispersion.split_mass_bound(beta_li, tolerance, phi)
        pm_rate = 1 + dispersion.split_excess(beta_pair, phase * pm, phi)
        pr_rate = 1 + dispersion.split_excess(beta_pair, phase * pr, phi)
        assert pm_rate / pr_rate - 1 == pytest.approx(split_shift, rel=0.001, abs=0)
