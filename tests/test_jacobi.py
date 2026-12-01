"""Jacobi time (HRCM 0.5) and the coupled state/binding pair (HRCM 0.7, iteration 3)."""

import numpy as np
import pytest

from hrcm.jacobi import BindingPair, jacobi_time

# Initial data recovered from the reported energy, binding range and deviation;
# the archive does not record them.
STATE0 = (0.3, 0.2, 0.8, 0.0)
T_END = 40.0


def test_oscillator_period_without_a_time_variable():
    m, k, amplitude = 2.0, 5.0, 0.7
    energy = 0.5 * k * amplitude**2
    path = amplitude * np.sin(np.linspace(0, np.pi / 2, 20001))
    t = jacobi_time(path, m, lambda q: 0.5 * k * q[..., 0] ** 2, energy)
    assert 4 * t[-1] == pytest.approx(2 * np.pi * np.sqrt(m / k), rel=1e-10)


def test_jacobi_time_ignores_how_the_path_is_labelled():
    m, k, amplitude = 1.0, 1.0, 1.0
    potential = lambda q: 0.5 * k * q[..., 0] ** 2
    s = np.linspace(0, 1, 20001)
    total = [
        jacobi_time(amplitude * np.sin(0.4 * np.pi * label), m, potential, 0.5)[-1]
        for label in (s, s**2, np.sin(0.5 * np.pi * s))
    ]
    assert total == pytest.approx([0.4 * np.pi] * 3, rel=1e-12)


@pytest.fixture(scope="module")
def trajectory():
    pair = BindingPair()
    t = np.linspace(0, T_END, 40001)
    return pair, t, pair.integrate(STATE0, t)


def test_reported_run(trajectory):
    pair, t, states = trajectory
    energy = pair.energy(states)
    assert energy[0] == pytest.approx(0.1345, abs=1e-12)
    assert np.abs(energy - energy[0]).max() < 1e-11
    assert states[:, 2].min() == pytest.approx(0.77012, abs=1e-5)
    assert states[:, 2].max() == pytest.approx(0.81708, abs=1e-5)
    deviation = np.abs(states[:, 0] - pair.fixed_binding_x(STATE0[0], STATE0[1], t))
    assert deviation.max() == pytest.approx(0.08223, abs=1e-5)


def test_time_is_recovered_from_the_path_alone():
    pair = BindingPair()
    s = np.linspace(0, 1, 40001)
    t_true = T_END * (s + 0.3 * np.sin(2 * np.pi * s) / (2 * np.pi))  # arbitrary monotone relabelling
    states = pair.integrate(STATE0, t_true)
    path = states[:, [0, 2]]
    t_jacobi = jacobi_time(path, pair.masses, pair.potential, pair.energy(np.array(STATE0)))
    # the archive reports about 6e-12; the floor here is the integrator tolerance
    assert np.abs(t_jacobi - t_true).max() < 1e-9
