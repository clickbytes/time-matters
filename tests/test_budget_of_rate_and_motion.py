"""WP18 of issue #24 (question D1-118): in the walk the rate of a carried clock and the forward
motion of its carrier share one budget, D^2 + v^2 / cos(theta)^2 = 1 (theorem D1-060).

These checks repeat the identity on the functions of the uneven-field study, which compute D and v
from the eigenphase, and state the two ends of the budget: rest and the limiting speed.
"""
import numpy as np

from hrcm.uneven_field import omega, rate_d, velocity

THETAS = [0.05, 0.1, 0.3, 0.7, 1.2]
KS = np.linspace(-np.pi / 2 + 1e-3, np.pi / 2 - 1e-3, 401)


def test_rate_and_forward_motion_share_one_budget():
    for theta in THETAS:
        d = rate_d(KS, theta)
        v = velocity(KS, theta)
        assert np.allclose(d**2 + (v / np.cos(theta)) ** 2, 1.0, atol=1e-12), theta


def test_at_rest_the_clock_runs_at_rate_one_with_no_forward_motion():
    for theta in THETAS:
        assert abs(rate_d(0.0, theta) - 1.0) < 1e-12
        assert abs(velocity(0.0, theta)) < 1e-12


def test_forward_motion_never_exceeds_cos_theta_and_uses_up_the_rate():
    for theta in THETAS:
        v = velocity(KS, theta)
        assert np.all(np.abs(v) <= np.cos(theta) + 1e-12)
        k_edge = np.pi / 2 - 1e-9
        assert abs(velocity(k_edge, theta) - np.cos(theta)) < 1e-8
        assert abs(rate_d(k_edge, theta)) < 1e-8


def test_the_eigenphase_is_the_one_of_the_dispersion_relation():
    theta = 0.3
    assert np.allclose(np.cos(omega(KS, theta)), np.cos(KS) * np.cos(theta), atol=1e-12)
