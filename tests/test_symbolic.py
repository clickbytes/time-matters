"""Exact statements used in HRCM 0.2-0.7."""

import sympy as sp

from hrcm import symbolic


def test_schwarzschild_solves_static_vacuum_equations():
    r, theta, phi, rs = sp.symbols("r theta phi r_s", positive=True)
    f = 1 - rs / r
    metric = sp.diag(1 / f, r**2, r**2 * sp.sin(theta) ** 2)
    lap, tensor = symbolic.static_vacuum_residuals(sp.sqrt(f), metric, (r, theta, phi))
    assert lap == 0
    assert tensor == sp.zeros(3, 3)


def test_newtonian_lapse_on_flat_space_is_not_a_vacuum_solution():
    """HRCM 0.3, section 7: Laplace's equation holds, the tensor equation does not."""
    x, y, z = coords = sp.symbols("x y z", real=True)
    m = sp.symbols("m", positive=True)
    radius = sp.sqrt(x**2 + y**2 + z**2)
    lapse = 1 - m / radius
    lap, tensor = symbolic.static_vacuum_residuals(lapse, sp.eye(3), coords)
    assert lap == 0
    expected_hessian = sp.Matrix(
        3, 3, lambda a, b: m * (sp.KroneckerDelta(a, b) / radius**3 - 3 * coords[a] * coords[b] / radius**5)
    )
    assert (tensor * lapse + expected_hessian).applyfunc(sp.simplify) == sp.zeros(3, 3)
    assert tensor != sp.zeros(3, 3)


def test_photon_sphere_condition_of_withdrawn_ansatz():
    r, m, eps = sp.symbols("r m epsilon", positive=True)
    u = m / r
    condition = symbolic.photon_sphere_condition(1 - 2 * u + eps * u**3, r)
    assert sp.simplify(condition + (2 - 6 * u + 5 * eps * u**3)) == 0


def test_ignatowski_family():
    v, k = sp.symbols("v K", positive=True)
    assert symbolic.ignatowski_boost(v, 0) == sp.Matrix([[1, -v], [0, 1]])  # Galilei
    boost = symbolic.ignatowski_boost(v, k)
    form = sp.diag(1, -1 / k)  # x^2 - t^2 / K is invariant for K > 0
    assert (boost.T * form * boost - form).applyfunc(sp.simplify) == sp.zeros(2, 2)
    # group law: velocities compose as (u + v) / (1 + K u v)
    kk, u1, u2 = sp.Rational(1, 4), sp.Rational(1, 3), sp.Rational(1, 2)
    w = (u1 + u2) / (1 + kk * u1 * u2)
    difference = symbolic.ignatowski_boost(u1, kk) * symbolic.ignatowski_boost(u2, kk) - symbolic.ignatowski_boost(w, kk)
    assert all(abs(sp.N(entry, 30)) < 1e-25 for entry in difference)


def test_jacobi_quarter_period_of_oscillator():
    x, m, k, amplitude = sp.symbols("x m k A", positive=True)
    quarter = symbolic.jacobi_duration(k * x**2 / 2, k * amplitude**2 / 2, m, x, 0, amplitude)
    assert sp.simplify(quarter - sp.pi / 2 * sp.sqrt(m / k)) == 0


def test_binding_pair_equations_of_motion():
    xdd, bdd, (x, b, mu, inertia, stiff, b0, kappa, omega0) = symbolic.binding_pair_accelerations()
    assert sp.simplify(xdd + (2 * kappa * b / mu + omega0**2) * x) == 0
    assert sp.simplify(bdd - (-stiff * (b - b0) - 2 * kappa * x**2) / inertia) == 0
