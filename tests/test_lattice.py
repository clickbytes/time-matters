"""Lattice controls of HRCM 0.3 (uniform ball), 0.5 (flux law) and 0.7 (dispersion)."""

import numpy as np
import pytest

from hrcm import lattice

SIZE = 192


@pytest.fixture(scope="module")
def ratios():
    out = {}
    for dim in (1, 2, 3):
        u = lattice.periodic_green_axis(SIZE, dim)
        g = {r: lattice.central_gradient(u, r) for r in (4, 8, 16)}
        out[dim] = (g[8] / g[4], g[16] / g[4])
    return out


@pytest.mark.parametrize(
    "dim, at8, at16, exponent",
    [(1, 0.95652, 0.86957, 0.101), (2, 0.48352, 0.23629, 1.041), (3, 0.22364, 0.05457, 2.098)],
)
def test_field_decay_table(ratios, dim, at8, at16, exponent):
    r8, r16 = ratios[dim]
    assert r8 == pytest.approx(at8, abs=6e-6)
    assert r16 == pytest.approx(at16, abs=6e-6)
    assert lattice.decay_exponent(1.0, r16, 4, 16) == pytest.approx(exponent, abs=6e-4)


def test_one_dimensional_field_is_exactly_linear(ratios):
    exact = lambda r: 0.5 - r / SIZE
    assert ratios[1][0] == pytest.approx(exact(8) / exact(4), abs=1e-10)
    assert ratios[1][1] == pytest.approx(exact(16) / exact(4), abs=1e-10)


def test_green_function_solves_the_compensated_equation():
    size = 16
    u = lattice.periodic_green_axis(size, 1)
    residual = 2 * u - np.roll(u, 1) - np.roll(u, -1)
    source = -np.full(size, 1 / size)
    source[0] += 1
    assert np.allclose(residual, source)
    assert abs(u.sum()) < 1e-12


@pytest.mark.parametrize("q, percent", [(0.1, 0.0278), (1.0, 2.849)])
def test_lattice_anisotropy(q, percent):
    assert lattice.phase_velocity_anisotropy(q) * 100 == pytest.approx(percent, abs=6e-4)


def test_long_wavelength_dispersion_is_relativistic_in_form():
    kappa, mu, omega0 = 1.44, 1.0, 0.5
    c0 = lattice.propagation_speed(kappa, mu)
    k = np.array([1e-3, 2e-3, -1.5e-3])
    omega = lattice.dispersion(k, kappa, mu, omega0)
    assert omega**2 == pytest.approx(omega0**2 + c0**2 * (k @ k), rel=1e-6)


def test_two_sectors_on_one_lattice_have_different_speeds():
    assert lattice.propagation_speed(1.44, 1.0) / lattice.propagation_speed(1.0, 1.0) == pytest.approx(1.2)


@pytest.mark.parametrize("cells, reported", [(100, 2.91e-3), (400, 1.82e-4), (1600, 1.14e-5)])
def test_uniform_ball_convergence(cells, reported):
    x, psi = lattice.uniform_ball_shells(cells)
    error = np.abs(psi - lattice.uniform_ball_exact(x)).max()
    assert error == pytest.approx(reported, rel=5e-3)


def test_uniform_ball_is_second_order():
    errors = []
    for cells in (200, 400, 800):
        x, psi = lattice.uniform_ball_shells(cells)
        errors.append(np.abs(psi - lattice.uniform_ball_exact(x)).max())
    assert errors[0] / errors[1] == pytest.approx(4, rel=0.05)
    assert errors[1] / errors[2] == pytest.approx(4, rel=0.05)
