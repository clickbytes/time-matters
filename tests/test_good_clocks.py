"""Which subsystems are good clocks (D1-004 to D1-006)."""

import numpy as np
import pytest
from scipy.integrate import solve_ivp

from hrcm import subclocks
from hrcm.jacobi import BindingPair

STATE0 = (0.3, 0.2, 0.8, 0.0)


# --- D1-004: clocks read from the length of their path -----------------------------------


@pytest.mark.parametrize("eps", [0.3, 0.05, 1e-3, -1e-3, -0.2])
def test_path_length_bound_holds_for_free_motion(eps):
    # true energy 1/2, nominal energy (1 + eps)/2: mismatch |eps|/2, kinetic energy 1/2
    rate = float(subclocks.rate_ratio(0.5, 0.5, 0.5 * (1 + eps)))
    assert abs(rate - 1) <= subclocks.path_length_rate_bound(abs(eps) / 2, 0.5)
    assert rate == pytest.approx((1 + eps) ** -0.5)


def test_path_length_bound_is_sharp_to_first_order():
    eps = 1e-4
    rate = float(subclocks.rate_ratio(0.5, 0.5, 0.5 * (1 + eps)))
    bound = subclocks.path_length_rate_bound(eps / 2, 0.5)
    assert abs(rate - 1) == pytest.approx(bound, rel=1e-3)


def test_path_length_bound_needs_kinetic_energy_away_from_zero():
    with pytest.raises(ValueError):
        subclocks.path_length_rate_bound(0.3, 0.5)


def test_path_length_bound_on_the_coupled_pair():
    pair = BindingPair()
    t = np.linspace(0, 40, 40001)
    states = pair.integrate(STATE0, t)
    x, v = states[:, 0], states[:, 1]
    stiffness = 2 * pair.kappa * pair.b0 + pair.mu * pair.omega0**2
    potential = lambda q: stiffness * q[..., 0] ** 2
    kinetic = pair.mu * v**2
    energy = kinetic + stiffness * x**2
    first_turn = np.where(np.diff(np.sign(v)) != 0)[0][0]
    end = np.where(kinetic[: first_turn + 1] >= 0.2 * kinetic[0])[0][-1]
    seg = slice(0, end + 1)
    reading = subclocks.local_time(x[seg], 2 * pair.mu, potential, energy[0])
    bound = subclocks.path_length_rate_bound(np.abs(energy[seg] - energy[0]).max(), kinetic[seg].min())
    assert bound < 0.01
    assert np.all(np.abs(reading - t[seg]) <= bound * t[seg] + 1e-12)


# --- D1-005: clocks that count their periods ----------------------------------------------


def test_harmonic_oscillator_counts_periods_correctly_at_any_energy():
    period = subclocks.oscillator_period(stiffness=4.0, mass=1.0)
    for energy in (0.1, 1.0, 7.0):
        assert subclocks.period_count_rate(period, energy, 1.0) == pytest.approx(1.0)
        assert subclocks.log_period_slope(period, energy) == pytest.approx(0.0, abs=1e-9)
    # and the count of an actual oscillation does not depend on its amplitude
    t = np.linspace(0, 50, 200001)
    for amplitude in (0.1, 3.0):
        assert subclocks.mean_period(t, amplitude * np.sin(2.0 * t - 0.3)) == pytest.approx(np.pi, rel=1e-8)


@pytest.mark.parametrize("eps", [0.2, 1e-2, 1e-4])
def test_rotor_reads_the_same_either_way(eps):
    period = subclocks.rotor_period()
    energy = 0.5
    rate = subclocks.period_count_rate(period, energy, energy * (1 + eps))
    assert rate == pytest.approx((1 + eps) ** -0.5)
    assert rate == pytest.approx(float(subclocks.rate_ratio(energy, energy, energy * (1 + eps))))
    assert subclocks.log_period_slope(period, energy) == pytest.approx(-1 / (2 * energy), rel=1e-6)


def test_pendulum_is_not_isochronous():
    period = subclocks.pendulum_period()
    assert period(1e-9) == pytest.approx(2 * np.pi, rel=1e-8)
    assert subclocks.log_period_slope(period, 1e-3, step=1e-5) == pytest.approx(1 / 8, rel=2e-3)
    # check the period function against an integrated pendulum
    energy = 0.6
    sol = solve_ivp(
        lambda _t, s: (s[1], -np.sin(s[0])), (0, 80), (0.0, np.sqrt(2 * energy)),
        method="DOP853", t_eval=np.linspace(0, 80, 80001), rtol=1e-11, atol=1e-13,
    )
    assert subclocks.mean_period(sol.t, sol.y[0]) == pytest.approx(period(energy), rel=1e-6)
    # a pendulum credited with 1 % too little energy runs fast by (d ln P / dE) * dE
    rate = subclocks.period_count_rate(period, energy, 0.99 * energy)
    assert rate - 1 == pytest.approx(-subclocks.log_period_slope(period, energy) * 0.01 * energy, rel=2e-2)


# --- D1-006: the two readings on the coupled pair -----------------------------------------


def test_coupled_pair_counted_periods_run_slow():
    pair = BindingPair()
    t = np.linspace(0, 400, 400001)
    states = pair.integrate(STATE0, t)
    x = states[:, 0]
    nominal = 2 * np.pi / np.sqrt(2 * pair.kappa * pair.b0 / pair.mu + pair.omega0**2)
    measured = subclocks.mean_period(t, x)
    excess = measured / nominal - 1
    assert excess == pytest.approx(0.0057, abs=3e-4)  # the counting clock runs slow by about 0.6 %
    # the cause is the binding, which is weaker when the oscillator is far out and so softens it;
    # the mean binding alone explains the sign and about half of the size
    mean_binding = states[:, 2].mean()
    assert mean_binding < pair.b0
    from_mean_binding = np.sqrt(
        (2 * pair.kappa * pair.b0 + pair.omega0**2) / (2 * pair.kappa * mean_binding + pair.omega0**2)
    ) - 1
    assert 0.4 * excess < from_mean_binding < 0.7 * excess
