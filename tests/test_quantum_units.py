"""D3-015: the change of units for one quantum particle. D1-099: the time carried by matter as a fifth coordinate."""
import math

import numpy as np
import pytest
import sympy as sp
from scipy import constants as sc

from hrcm import quantum_units as qu
from hrcm.constants import C, HBAR

# --- D3-015 -----------------------------------------------------------------------------------


def test_hamiltonian_is_one_function_of_position_momentum_and_internal_energy_in_both_descriptions():
    h_geometry, h_matter = qu.hamiltonians()
    assert sp.simplify(h_geometry - h_matter) == 0
    # The mass rescaling is what makes the two agree: with the mass left at M the functions differ.
    x = sp.symbols("x1:4", real=True)
    p = sp.symbols("p1:4", real=True)
    m, e = sp.symbols("m E_int", positive=True)
    lapse = sp.Function("N", positive=True)(*x)
    quad = sum(sp.Function(f"hinv{i + 1}{i + 1}")(*x) * p[i] ** 2 for i in range(3))
    unscaled = sp.sqrt((m + e) ** 2 + lapse**2 * quad)
    original = lapse * sp.sqrt((m + e) ** 2 + quad)
    assert sp.simplify(original**2 - unscaled**2) != 0


def test_scalar_wave_operator_is_covariant_in_two_dimensions_for_every_coupling():
    t, x = sp.symbols("t x", real=True)
    sigma = sp.Function("sigma", real=True)(t, x)
    omega = sp.Function("Omega", positive=True)(t, x)
    phi = sp.Function("phi")(t, x)
    m, xi = sp.symbols("m xi", positive=True)
    metric = sp.exp(2 * sigma) * sp.diag(1, -1)
    full, covariant_part, r, r_tilde = qu.scalar_residual(metric, (t, x), omega, phi, m, xi)
    assert qu.conformal_coupling(2) == 0
    assert full == 0  # the identity with the (xi - xi_c) term holds for any xi
    # xi_c = 0: the term (xi - xi_c)(R~ - R / Omega^2) is the whole residual, so xi = 0 is exactly covariant
    assert sp.simplify(covariant_part.subs(xi, 0)) == 0
    assert sp.simplify(covariant_part) != 0  # and a non-zero coupling is not


def test_scalar_wave_operator_in_four_dimensions_is_covariant_only_at_one_sixth():
    t, x, y, z = sp.symbols("t x y z", real=True)
    lapse = sp.Function("N", positive=True)(x, y)
    phi = sp.Function("phi")(t, x, y, z)
    m, xi = sp.symbols("m xi", positive=True)
    coords = (t, x, y, z)
    metric = sp.diag(lapse**2, -1, -1, -1)
    full, residual, r, r_tilde = qu.scalar_residual(metric, coords, 1 / lapse, phi, m, xi)
    assert full == 0  # K[g~, m~] phi~ = N^(3) K[g, m] phi + (xi - 1/6)(R~ - N^2 R) phi~, with Omega = 1/N
    assert qu.conformal_coupling(4) == sp.Rational(1, 6)
    assert sp.simplify(residual.subs(xi, sp.Rational(1, 6))) == 0
    laplacian = sp.diff(lapse, x, 2) + sp.diff(lapse, y, 2)
    gradient_squared = sp.diff(lapse, x) ** 2 + sp.diff(lapse, y) ** 2
    assert sp.simplify(r + 2 * laplacian / lapse) == 0
    assert sp.simplify(r_tilde - (4 * lapse * laplacian - 6 * gradient_squared)) == 0
    # Minimal coupling: the residual is (|grad N|^2 - N Lap N) phi~ = -N^2 Lap(ln N) phi~, phi~ = N phi.
    minimal = sp.simplify(residual.subs(xi, 0))
    phi_tilde = lapse * phi
    expected = (gradient_squared - lapse * laplacian) * phi_tilde
    assert sp.simplify(minimal - expected) == 0
    log_form = -lapse**2 * (sp.diff(sp.log(lapse), x, 2) + sp.diff(sp.log(lapse), y, 2)) * phi_tilde
    assert sp.simplify(minimal - log_form) == 0
    # The same with a single spatial variable, as a cross-check of the two-variable computation.
    n1 = sp.Function("N1", positive=True)(x)
    phi1 = sp.Function("phi1")(t, x)
    _, residual_1d, _, _ = qu.scalar_residual(sp.diag(n1**2, -1, -1, -1), coords, 1 / n1, phi1, m, xi)
    expected_1d = (sp.diff(n1, x) ** 2 - n1 * sp.diff(n1, x, 2)) * n1 * phi1
    assert sp.simplify(residual_1d.subs(xi, 0) - expected_1d) == 0


def test_minimal_coupling_residual_for_a_caesium_atom_in_the_earth_field_is_tiny():
    # Order of magnitude only. N = 1 + g x / c^2 gives |grad N|^2 = (g / c^2)^2 and Lap N = 0, and the
    # residual of the previous test shifts m^2 by (g / c^2)^2 in units hbar = c = 1.
    g = 9.80665
    kappa = g / C**2  # 1 / m
    mass = 132.905451933 * sc.atomic_mass  # caesium-133
    shift = HBAR**2 * kappa**2 / (2 * mass)  # J: delta(m c^2) = hbar^2 kappa^2 / (2 m)
    assert shift == pytest.approx(3.0e-76, rel=0.1)
    assert shift / (mass * C**2) == pytest.approx(1.5e-68, rel=0.1)
    red_shift = mass * g * 1.0  # J, m g (1 m)
    assert red_shift == pytest.approx(2.1e-24, rel=0.05)
    assert shift / red_shift == pytest.approx(1.4e-52, rel=0.1)
    # In vacuum Lap N ~ 0 (the Laplacian of the Newtonian potential), but |grad N|^2 does not vanish.
    x = sp.symbols("x", real=True)
    gc = sp.symbols("kappa", positive=True)
    lapse = 1 + gc * x
    assert sp.diff(lapse, x, 2) == 0 and sp.diff(lapse, x) ** 2 == gc**2


def test_dirac_equation_in_two_dimensions_is_conformally_covariant_with_weights_minus_half_and_three_halves():
    t, x = sp.symbols("t x", real=True)
    sigma = sp.Function("sigma", real=True)(t, x)
    # The spinor connection built from the zweibein keeps the gamma matrices covariantly constant ...
    for value in qu.spin_connection_defect(sigma, (t, x)):
        assert value == sp.zeros(2, 2)
    # ... and the opposite sign does not (so the check is able to fail).
    assert any(value != sp.zeros(2, 2) for value in qu.spin_connection_defect(sigma, (t, x), sign=1))
    # (i D~ - m~) psi~ = exp(-3 lam / 2) (i D - m) psi for general sigma(t, x), lam(t, x), psi(t, x).
    assert qu.dirac_residual() == sp.zeros(2, 1)


def test_clock_in_two_paths_has_the_same_visibility_in_the_geometry_and_the_matter_description():
    g, height = 9.80665, 1.0
    nu = 429.228e12  # strontium optical clock transition, Hz
    delta_e = 2 * math.pi * HBAR * nu
    n1, n2 = g * height / C**2, 0.0  # potentials: N = 1 + g h / c^2
    dark = qu.first_dark_time(delta_e, n1, n2, HBAR)  # first zero of |cos(dE (N1 - N2) T / 2 hbar)|
    assert dark == pytest.approx(C**2 / (2 * nu * g * height), rel=1e-12)  # pi hbar / (dE dN), dN = g h / c^2
    assert dark == pytest.approx(10.68, abs=0.01)
    for time in (0.0, 1.0, 3.3, 7.0, dark, 12.0):
        expected = abs(math.cos(delta_e * (n1 - n2) * time / (2 * HBAR)))
        geometry = qu.clock_overlap(delta_e, n1, n2, time, HBAR, "geometry", rest_energy=1e5 * delta_e)
        matter = qu.clock_overlap(delta_e, n1, n2, time, HBAR, "matter", rest_energy=1e5 * delta_e)
        assert geometry == pytest.approx(expected, abs=1e-6)
        assert matter == pytest.approx(geometry, abs=1e-9)
    assert qu.clock_overlap(delta_e, n1, n2, dark, HBAR) < 1e-6
    # It first vanishes at `dark`: the visibility is positive before.
    assert min(qu.clock_overlap(delta_e, n1, n2, s, HBAR) for s in np.linspace(0, 0.999 * dark, 50)) > 0.0
    # The same in exact arithmetic: the two state vectors are the same expressions.
    e0, de, n_a, n_b, tt, hb = sp.symbols("E0 dE N_a N_b T hbar", positive=True)
    geometry_state = [sp.exp(-sp.I * (e0 + a * de) * (n_a * tt) / hb) for a in (0, 1)]  # E_a * (N T)
    matter_state = [sp.exp(-sp.I * ((e0 + a * de) * n_a) * tt / hb) for a in (0, 1)]  # (E_a N) * T
    assert all(sp.simplify(u - v) == 0 for u, v in zip(geometry_state, matter_state))


# --- D1-099 ------------------------------------------------------------------------------------


def _grid(center, sigma_matrix, k_points=48, half_width=8.0):
    widths = np.sqrt(np.diag(sigma_matrix))
    kgrid = np.linspace(center[0] - half_width * widths[0], center[0] + half_width * widths[0], k_points)
    mgrid = np.linspace(center[1] - half_width * widths[1], center[1] + half_width * widths[1], k_points)
    return kgrid, mgrid


def test_packet_in_position_and_carried_time_has_centre_at_the_gradient_and_covariance_sigma_inverse_over_four_plus_t2_hessian_sigma_hessian():
    # Quadratic dispersion with an indefinite Hessian: the formula is then exact, not only second order.
    hessian = np.array([[1.0, 0.5], [0.5, -0.3]])
    gradient0 = np.array([0.7, 0.4])
    centre = np.array([0.5, 0.3])

    def omega(k, m):
        dk, dm = k - centre[0], m - centre[1]
        return 0.2 + gradient0[0] * dk + gradient0[1] * dm + 0.5 * (hessian[0, 0] * dk**2 + 2 * hessian[0, 1] * dk * dm + hessian[1, 1] * dm**2)

    sigma = np.array([[0.05**2, 0.3 * 0.05 * 0.07], [0.3 * 0.05 * 0.07, 0.07**2]])
    t = 40.0
    kgrid, mgrid = _grid(centre, sigma)
    predicted_centre = t * gradient0
    xgrid = np.linspace(predicted_centre[0] - 90, predicted_centre[0] + 90, 181)
    sgrid = np.linspace(predicted_centre[1] - 90, predicted_centre[1] + 90, 181)
    density = qu.packet_density(omega, centre, sigma, t, kgrid, mgrid, xgrid, sgrid)
    mean, cov = qu.density_moments(density, xgrid, sgrid)
    assert mean == pytest.approx(predicted_centre, abs=1e-3)  # x = omega_k t, s = omega_m t (sign: +i m s in the phase)
    assert mean[1] / t == pytest.approx(gradient0[1], abs=1e-4)  # |s| / t is the rate R = omega_m
    predicted = np.linalg.inv(sigma) / 4 + t**2 * hessian @ sigma @ hessian
    assert cov == pytest.approx(predicted, rel=1e-4, abs=1e-3)
    # The quadrature formula for the growth matrix is the same statement.
    assert qu.growth_matrix(lambda k, m: gradient0 + hessian @ np.array([k - centre[0], m - centre[1]]), centre, sigma) == pytest.approx(
        hessian @ sigma @ hessian, rel=1e-10
    )
    # At t = 0 the covariance is Sigma^-1 / 4 (minimum uncertainty when Sigma is diagonal).
    d0 = qu.packet_density(omega, centre, sigma, 0.0, kgrid, mgrid, xgrid - predicted_centre[0], sgrid - predicted_centre[1])
    _, cov0 = qu.density_moments(d0, xgrid, sgrid)
    assert cov0 == pytest.approx(np.linalg.inv(sigma) / 4, rel=1e-4)


def test_dirac_dispersion_spreads_in_one_direction_of_position_and_carried_time_only():
    centre = np.array([0.45, 0.3])

    def omega(k, m):
        return np.sqrt(k * k + m * m)

    def gradient(k, m):
        return np.array([k, m]) / np.sqrt(k * k + m * m)

    k, m = sp.symbols("k m", positive=True)
    h = sp.hessian(sp.sqrt(k**2 + m**2), (k, m))
    assert sp.simplify(h.det()) == 0
    ratios, smaller = [], []
    for width in (0.04, 0.02, 0.01):
        growth = qu.growth_matrix(gradient, centre, np.eye(2) * width**2)
        small, large = np.linalg.eigvalsh(growth)
        smaller.append(small)
        ratios.append(small / large)
        # The growing direction is the range of H, proportional to (m0, -k0).
        direction = np.linalg.eigh(growth)[1][:, 1]
        assert abs(direction @ np.array([centre[1], -centre[0]])) / np.linalg.norm(centre) > 0.999
    # Halving the widths cuts the large eigenvalue by 4 (width^2) and the small one by 16 (width^4).
    assert ratios[0] / ratios[1] == pytest.approx(4.0, rel=0.1)
    assert ratios[1] / ratios[2] == pytest.approx(4.0, rel=0.05)
    assert ratios[2] < 2e-4
    assert smaller[1] / smaller[2] == pytest.approx(16.0, rel=0.05)
    # The covariance of the full packet, not only the formula: the growth matrix gives it.
    width = 0.06
    sigma = np.diag([width**2, 1.5 * width**2])
    t = 60.0
    kgrid, mgrid = _grid(centre, sigma)
    centre_xs = t * gradient(*centre)
    xgrid = np.linspace(centre_xs[0] - 60, centre_xs[0] + 60, 241)
    sgrid = np.linspace(centre_xs[1] - 60, centre_xs[1] + 60, 241)
    density = qu.packet_density(omega, centre, sigma, t, kgrid, mgrid, xgrid, sgrid)
    mean, cov = qu.density_moments(density, xgrid, sgrid)
    predicted = np.linalg.inv(sigma) / 4 + t**2 * qu.growth_matrix(gradient, centre, sigma)
    assert cov == pytest.approx(predicted, rel=1e-4)
    assert mean == pytest.approx(centre_xs, rel=0.02)  # the centre is t times the mean gradient, 1 % from t times the gradient at the centre


def test_walk_dispersion_spreads_in_both_directions_of_position_and_carried_time():
    det, k, m = qu.hessian_determinant_walk()
    sin_omega_squared = 1 - sp.cos(k) ** 2 * sp.cos(m) ** 2
    assert sp.simplify(det + sp.sin(k) ** 2 * sp.sin(m) ** 2 / sin_omega_squared**2) == 0
    assert float(det.subs({k: 0.45, m: 0.3})) == pytest.approx(-0.2444121, abs=1e-6)  # D1-074
    # Leading behaviour for small k and m: -k^2 m^2 / (k^2 + m^2)^2, a function of the direction only.
    eps = sp.symbols("epsilon", positive=True)
    a, b = sp.symbols("a b", positive=True)
    leading = sp.limit(sp.simplify(det.subs({k: eps * a, m: eps * b})), eps, 0)
    assert sp.simplify(leading + a**2 * b**2 / (a**2 + b**2) ** 2) == 0
    assert float(det.subs({k: 1e-3, m: 2e-3})) == pytest.approx(-(1e-3 * 2e-3) ** 2 / (1e-6 + 4e-6) ** 2, rel=1e-4)

    def gradient(kk, mm):
        omega = np.arccos(np.cos(kk) * np.cos(mm))
        return np.array([np.sin(kk) * np.cos(mm), np.cos(kk) * np.sin(mm)]) / np.sin(omega)

    def omega(kk, mm):
        return np.arccos(np.cos(kk) * np.cos(mm))

    centre = np.array([0.45, 0.3])
    hess = np.array(sp.hessian(sp.acos(sp.cos(k) * sp.cos(m)), (k, m)).subs({k: centre[0], m: centre[1]}).evalf(), dtype=float)
    smaller_of_h2 = np.linalg.eigvalsh(hess @ hess)[0]
    assert smaller_of_h2 == pytest.approx(0.0161804, abs=1e-6)
    for width in (0.02, 0.01):
        growth = qu.growth_matrix(gradient, centre, np.eye(2) * width**2)
        small = np.linalg.eigvalsh(growth)[0] / width**2
        assert small == pytest.approx(smaller_of_h2, rel=0.1)  # tends to the smaller eigenvalue of H Sigma H
        assert small > 1e-2
    # The full packet agrees with the formula.
    width = 0.06
    sigma = np.diag([width**2, 1.5 * width**2])
    t = 60.0
    kgrid, mgrid = _grid(centre, sigma)
    centre_xs = t * gradient(*centre)
    xgrid = np.linspace(centre_xs[0] - 60, centre_xs[0] + 60, 241)
    sgrid = np.linspace(centre_xs[1] - 60, centre_xs[1] + 60, 241)
    density = qu.packet_density(omega, centre, sigma, t, kgrid, mgrid, xgrid, sgrid)
    mean, cov = qu.density_moments(density, xgrid, sgrid)
    predicted = np.linalg.inv(sigma) / 4 + t**2 * qu.growth_matrix(gradient, centre, sigma)
    assert cov == pytest.approx(predicted, rel=1e-4)
    # Rate of the carried process: s / t is the rate R = omega_m.
    assert mean[1] / t == pytest.approx(gradient(*centre)[1], rel=0.02)


def test_carried_time_resolution_of_a_gaussian_packet_and_a_two_level_clock():
    # Minimum uncertainty: sigma_s sigma_m = 1/2 for uncorrelated widths; correlations only raise the product.
    for sigma_k, sigma_m, rho in ((0.05, 0.07, 0.0), (0.1, 0.02, 0.0), (0.05, 0.07, 0.6)):
        sigma = np.array([[sigma_k**2, rho * sigma_k * sigma_m], [rho * sigma_k * sigma_m, sigma_m**2]])
        covariance = np.linalg.inv(sigma) / 4
        product = math.sqrt(covariance[1, 1]) * sigma_m
        if rho == 0:
            assert product == pytest.approx(0.5, rel=1e-12)
        else:
            assert product > 0.5
    # Two rest phases m0 +- Delta/2: overlap |cos(Delta ds / 2)|, orthogonal first at ds = pi / Delta.
    for delta in (0.05, 0.3, 1.0):
        for ds_value in (0.0, 1.0, 5.0, 30.0):
            assert qu.two_level_overlap(delta, ds_value) == pytest.approx(abs(math.cos(delta * ds_value / 2)), abs=1e-12)
        first = math.pi / delta
        assert qu.two_level_overlap(delta, first) < 1e-12
        assert min(qu.two_level_overlap(delta, s) for s in np.linspace(0, 0.99 * first, 40)) > 0.0
