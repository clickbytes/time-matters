"""Subsystem clocks (D1-001, D1-002)."""

import numpy as np
import pytest
from scipy.integrate import cumulative_simpson

from hrcm import subclocks
from hrcm.jacobi import BindingPair

STATE0 = (0.3, 0.2, 0.8, 0.0)


def oscillator_potential(q):
    return 0.5 * q[..., 0] ** 2


@pytest.mark.parametrize("eps", [1e-2, 1e-4, 1e-6])
def test_oscillator_clock_loses_the_square_root_of_the_mismatch(eps):
    # m = k = A = 1, true energy 1/2; a quarter period runs into the turning point
    path = np.sin(np.linspace(0, np.pi / 2, 200001))
    reading = subclocks.local_time(path, 1.0, oscillator_potential, 0.5 * (1 + eps))[-1]
    loss = 1 - reading / (np.pi / 2)
    assert loss == pytest.approx(float(subclocks.oscillator_loss(eps)), rel=1e-7)
    assert loss == pytest.approx(2 / np.pi * np.sqrt(eps), rel=eps)  # leading order


@pytest.mark.parametrize("eps", [1e-2, 1e-4, 1e-6])
def test_clock_in_free_motion_loses_half_the_mismatch(eps):
    path = np.linspace(0, 1, 1001)
    energy = 0.5  # unit mass, unit speed: the true duration of the path is 1
    reading = subclocks.local_time(path, 1.0, lambda q: np.zeros(q.shape[:-1]), energy * (1 + eps))[-1]
    assert 1 - reading == pytest.approx(float(subclocks.free_motion_loss(eps)), rel=1e-9)
    assert 1 - reading == pytest.approx(eps / 2, rel=2 * eps)


def test_square_root_clock_is_far_worse_for_small_mismatch():
    eps = 1e-6
    assert subclocks.oscillator_loss(eps) / subclocks.free_motion_loss(eps) > 1000


def test_reading_is_undefined_when_the_energy_is_underestimated():
    path = np.sin(np.linspace(0, np.pi / 2, 2001))
    nominal = 0.5 * (1 - 1e-2)
    mask = subclocks.defined(path, oscillator_potential, nominal)
    assert mask[0] and not mask[-1]
    with pytest.raises(ValueError):
        subclocks.local_time(path, 1.0, oscillator_potential, nominal)


@pytest.fixture(scope="module")
def pair_run():
    """The state subsystem x of the coupled pair, reading time with the binding frozen at b0."""
    pair = BindingPair()
    t = np.linspace(0, 40, 40001)
    states = pair.integrate(STATE0, t)
    x, v = states[:, 0], states[:, 1]
    stiffness = 2 * pair.kappa * pair.b0 + pair.mu * pair.omega0**2
    potential = lambda q: stiffness * q[..., 0] ** 2
    kinetic = pair.mu * v**2
    energy = kinetic + stiffness * x**2
    return pair, t, x, v, potential, kinetic, energy


def test_rate_identity_on_the_coupled_pair(pair_run):
    pair, t, x, v, potential, kinetic, energy = pair_run
    nominal = energy[0]
    first_turn = np.where(np.diff(np.sign(v)) != 0)[0][0]
    good = np.where(kinetic[: first_turn + 1] >= 0.2 * kinetic[0])[0]
    assert np.all(np.diff(good) == 1)
    seg = slice(0, good[-1] + 1)
    reading = subclocks.local_time(x[seg], 2 * pair.mu, potential, nominal)
    rate = subclocks.rate_ratio(kinetic[seg], energy[seg], nominal)
    integral = np.concatenate([[0.0], cumulative_simpson(rate, x=t[seg])])
    assert np.abs(reading - integral).max() < 1e-10
    # the energy exchange is real, and the first-order formula holds to second order
    mismatch = np.abs((energy[seg] - nominal) / kinetic[seg]).max()
    assert mismatch > 1e-3
    first_order = subclocks.first_order_rate(kinetic[seg], energy[seg], nominal)
    assert np.abs(rate - first_order).max() < mismatch**2


def test_subsystem_reading_fails_near_turning_points_of_the_pair(pair_run):
    pair, t, x, v, potential, kinetic, energy = pair_run
    mask = subclocks.defined(x, potential, energy[0])
    undefined_fraction = 1 - mask.mean()
    assert 0.005 < undefined_fraction < 0.03
    # the undefined samples sit where the subsystem is slow
    assert kinetic[~mask].max() < 0.02 * kinetic.max()
    with pytest.raises(ValueError):
        subclocks.local_time(x, 2 * pair.mu, potential, energy[0])
