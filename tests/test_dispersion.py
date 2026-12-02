"""A common time for all gaps as a condition on the dispersion (D1-074 to D1-076)."""

import json
from pathlib import Path

import numpy as np
import pytest
import sympy as sp

from hrcm import dilation
from hrcm import dispersion as ds

STUDY = Path(__file__).resolve().parents[1] / "directions" / "d1-duration" / "all-gaps"
PHI = 0.6
MASSES = np.array([0.2, 0.5, 0.6, 0.9, 1.1])
k, m = sp.symbols("k m", positive=True)


# --- D1-074: the criterion ----------------------------------------------------------------


def test_the_dirac_cone_is_developable_and_the_walk_is_not():
    assert sp.simplify(ds.hessian_determinant(sp.sqrt(k**2 + m**2), k, m)) == 0
    walk = ds.hessian_determinant(sp.acos(sp.cos(k) * sp.cos(m)), k, m)
    assert float(walk.subs({k: 0.45, m: 0.3})) == pytest.approx(-0.2444121, abs=1e-6)


def test_a_rate_that_depends_on_speed_alone_makes_the_determinant_vanish():
    # omega = m F(a) + a k with a fixed by the envelope condition; here the cone about a shifted apex
    apex = sp.Rational(1, 5)
    omega = apex + sp.sqrt((m - apex) ** 2 + k**2 / 4)
    assert sp.simplify(ds.hessian_determinant(omega, k, m)) == 0
    speed, rate = sp.diff(omega, k), sp.diff(omega, m)
    assert sp.simplify(rate**2 + 4 * speed**2 - 1) == 0  # the Lorentz law with limiting speed 1/2
    # the inertial mass 1 / omega_kk at rest is affine in the rest phase, with slope 1 / c^2 = 4
    inertia = sp.simplify(1 / sp.diff(omega, k, 2).subs(k, 0))
    for mass in (0.5, 0.7, 1.2):
        assert float(inertia.subs(m, mass)) == pytest.approx(4 * (mass - 0.2))


def test_the_walk_misses_the_consequences_of_a_common_time():
    # its limiting speed depends on the rest phase, and its inertial mass is tan(m), not affine
    omega = sp.acos(sp.cos(k) * sp.cos(m))
    inertia = sp.simplify(1 / sp.limit(sp.diff(omega, k, 2), k, 0))
    for mass in (0.3, 0.6, 0.9):
        assert float(inertia.subs(m, mass)) == pytest.approx(np.tan(mass))
    assert dilation.limiting_speed(0.3) != pytest.approx(dilation.limiting_speed(0.6))


# --- D1-075: the split-step walk ----------------------------------------------------------


def test_split_step_dispersion_and_its_reduction_to_the_walk():
    for momentum in (0.2, 0.9, 2.1):
        for first, second in ((0.3, 0.6), (-0.4, 0.6), (0.5, 0.0)):
            phases = np.angle(np.linalg.eigvals(ds.split_step(momentum, first, second)))
            assert np.abs(phases).max() == pytest.approx(ds.split_eigenphase(momentum, first, second), abs=1e-12)
            assert np.sum(phases) == pytest.approx(0, abs=1e-12)
        assert ds.split_step(momentum, 0.5, 0.0) == pytest.approx(dilation.free_step(momentum, 0.5), abs=1e-12)
    assert ds.split_eigenphase(0.0, 0.3, 0.6) == pytest.approx(0.9)


def test_split_step_derivatives_are_those_of_the_eigenphase():
    step = 1e-6
    for momentum, first, second in ((0.4, 0.3, 0.6), (1.3, -0.2, 0.6), (2.5, 0.5, 0.2)):
        speed = (ds.split_eigenphase(momentum + step, first, second) - ds.split_eigenphase(momentum - step, first, second)) / (2 * step)
        rate = (ds.split_eigenphase(momentum, first + step, second) - ds.split_eigenphase(momentum, first - step, second)) / (2 * step)
        assert ds.split_velocity(momentum, first, second) == pytest.approx(speed, abs=1e-8)
        assert ds.split_rate(momentum, first, second) == pytest.approx(rate, abs=1e-8)


def test_one_fixed_coin_gives_every_rest_phase_the_same_limiting_speed():
    momenta = np.linspace(1e-4, np.pi - 1e-4, 200001)
    for mass in MASSES:
        speeds = ds.split_velocity(momenta, mass - PHI, PHI)
        assert speeds.max() == pytest.approx(np.cos(PHI), abs=1e-9)
        assert ds.split_limiting_speed(mass - PHI, PHI) == pytest.approx(np.cos(PHI))
        top = ds.split_fastest_momentum(mass - PHI, PHI)
        assert ds.split_velocity(top, mass - PHI, PHI) == pytest.approx(np.cos(PHI), abs=1e-12)
        assert ds.split_eigenphase(0.0, mass - PHI, PHI) == pytest.approx(mass)
    # beyond 2 phi the mass-carrying coin has the smaller cosine and sets the speed
    assert ds.split_limiting_speed(1.5 - PHI, PHI) == pytest.approx(np.cos(1.5 - PHI))


def test_the_split_step_rate_follows_the_coin_that_carries_the_energy():
    momenta = np.linspace(0.05, 3.0, 60)
    for mass in MASSES:
        theta = mass - PHI
        speed, rate = ds.split_velocity(momenta, theta, PHI), ds.split_rate(momenta, theta, PHI)
        assert rate**2 + speed**2 / np.cos(theta) ** 2 == pytest.approx(1, abs=1e-12)
    # at the rest phase phi the law is the special-relativistic one with speed 1
    top = ds.split_fastest_momentum(0.0 + 1e-9, PHI)
    assert ds.split_rate(top, 1e-9, PHI) == pytest.approx(np.sin(PHI), abs=1e-6)


def test_a_common_limiting_speed_is_not_a_common_time():
    speeds = np.array([0.2, 0.4, 0.6, 0.8])
    rates = np.array(
        [[ds.split_rate(ds.split_momentum_at_speed(v, mass - PHI, PHI), mass - PHI, PHI) for v in speeds] for mass in MASSES]
    )
    assert rates**2 == pytest.approx(1 - np.outer(1 / np.cos(MASSES - PHI) ** 2, speeds**2), abs=1e-8)
    values = np.linalg.svd(rates**2, compute_uv=False)
    assert values[1] / values[0] > 1e-3 and values[2] / values[0] < 1e-8
    # near the gapless end the law is Lorentz's with the common speed, and the deviation is linear in the rest phase
    lorentz = np.sqrt(1 - 0.6**2 / np.cos(PHI) ** 2)
    deviations = []
    for mass in (1e-3, 2e-3):
        momentum = ds.split_momentum_at_speed(0.6, mass - PHI, PHI)
        deviations.append(ds.split_rate(momentum, mass - PHI, PHI) / lorentz - 1)
    boost = (0.6 / np.cos(PHI)) ** 2 / (1 - (0.6 / np.cos(PHI)) ** 2)
    assert deviations[0] == pytest.approx(1e-3 * np.tan(PHI) * boost, rel=5e-3)
    assert deviations[1] / deviations[0] == pytest.approx(2, rel=5e-3)


# --- D1-076: no two-band family of this form has a common time ----------------------------


def test_the_two_band_condition_factorises_as_stated():
    (c, a, b, a1, b1, a2, b2), numerator, cubic = ds.two_band_condition()
    product = 4 * a * (a1 * c - b1) * (1 - (a * c - b) ** 2) * cubic
    assert sp.expand(numerator - product) == 0 or sp.expand(numerator + product) == 0


def test_the_two_band_condition_has_only_trivial_solutions():
    (c, a, b, a1, b1, a2, b2), _, cubic = ds.two_band_condition()
    coefficients = sp.Poly(cubic, c).all_coeffs()
    assert len(coefficients) == 4
    # B = 0: the remaining conditions force A' = 0
    single = [sp.factor(term.subs({b: 0, b1: 0, b2: 0})) for term in coefficients]
    assert single[0] == 0 and single[2] == 0 and single[3] == a1**2
    # A A'' = A'^2 and B B'' = B'^2: exponentials A = alpha exp(beta m), B = gamma exp(delta m)
    alpha, beta, gamma, delta, mass = sp.symbols("alpha beta gamma delta m", real=True)
    grow_a, grow_b = alpha * sp.exp(beta * mass), gamma * sp.exp(delta * mass)
    values = {a: grow_a, a1: beta * grow_a, a2: beta**2 * grow_a, b: grow_b, b1: delta * grow_b, b2: delta**2 * grow_b}
    leading, square, linear, constant = (sp.simplify(term.subs(values)) for term in coefficients)
    assert leading == 0 and square == 0
    assert sp.simplify(constant - grow_a**2 * (beta**2 - grow_b**2 * (beta - delta) ** 2)) == 0
    # with delta = 0 the linear coefficient is alpha^3 beta^2 gamma exp(3 beta m): beta = 0 or gamma = 0
    assert sp.simplify(linear.subs(delta, 0) - grow_a**3 * beta**2 * gamma) == 0
    # the families in use do not satisfy the condition
    sample = {c: 0.3}
    for first, second in ((sp.cos(mass), sp.Integer(0)), (sp.cos(mass - PHI) * np.cos(PHI), sp.sin(mass - PHI) * np.sin(PHI))):
        family = {a: first, a1: sp.diff(first, mass), a2: sp.diff(first, mass, 2), b: second, b1: sp.diff(second, mass), b2: sp.diff(second, mass, 2)}
        assert abs(float(cubic.subs(family).subs(sample).subs(mass, 0.5))) > 1e-3


# --- D1-079: two bands of degree one have no common time but an absolute one ---------------


def test_the_two_band_determinant_is_the_cubic():
    (c, a, b, a1, b1, a2, b2), _, cubic = ds.two_band_condition()
    determinant, curvature = ds.two_band_hessian()
    assert sp.expand(determinant + (1 - (a * c - b) ** 2) * cubic) == 0
    assert sp.expand(curvature - a * (c * (1 - a**2 - b**2) + a * b * (1 + c**2))) == 0


def test_absolute_time_is_the_only_common_time_of_two_bands():
    shape = sp.acos(sp.Rational(4, 5) * sp.cos(k - m / 3) - sp.Rational(1, 10))
    absolute = 2 * m + k / 2 + shape
    assert sp.simplify(ds.hessian_determinant(absolute, k, m)) == 0
    speed, rate = sp.diff(shape, k), sp.diff(absolute, m)
    assert sp.simplify(rate - (2 - speed / 3)) == 0  # linear in the speed: no slowing that is even in it
    point = {k: 0.7, m: 0.4}
    curved_phase = m**2 + shape
    curved_shift = sp.acos(sp.Rational(4, 5) * sp.cos(k - m**2) - sp.Rational(1, 10))
    for family in (curved_phase, curved_shift):
        assert abs(float(ds.hessian_determinant(family, k, m).subs(point))) > 1e-2


# --- D1-080: the two laws of deviation read through the same measurements ------------------


def test_two_walks_two_laws_of_deviation():
    from scipy import constants

    from hrcm import common_time as ct

    mev = constants.mega * constants.electron_volt
    ion = (7.0160034 * constants.atomic_mass - constants.electron_mass) * constants.c**2
    muon = 105.6583755 * mev
    ion_speed, muon_speed, tolerance = 0.338, np.sqrt(1 - 1 / 29.33**2), 2.3e-9
    # single step: clocks run slow against special relativity, by the square of the rest phase
    tangent = ct.tangent_bound(ion_speed, tolerance)
    single = ct.rate_deficit(muon_speed, np.tan(np.arctan(np.sqrt(tangent)) * muon / ion) ** 2)
    assert single == pytest.approx(4.0e-9, rel=0.01)
    # split step: clocks run fast against Lorentz's law with the common speed, in proportion to the rest phase
    for phi, step in ((0.3, 5.81e-33), (0.6, 2.63e-33), (1.0, 1.15e-33)):
        bound = ds.split_mass_bound(ion_speed, tolerance, phi)
        assert ds.split_excess(ion_speed, bound, phi) == pytest.approx(tolerance, rel=1e-6)
        assert bound * np.tan(phi) == pytest.approx(1.783e-8, rel=2e-3)
        assert bound * constants.hbar / ion == pytest.approx(step, rel=5e-3)
        split = ds.split_excess(muon_speed, bound * muon / ion, phi)
        assert split == pytest.approx(2.477e-7, rel=5e-3)
    assert split / single == pytest.approx(ion / muon, rel=0.01)


# --- D1-081: the single-step rate is the special-relativistic one times cos(k) --------------


def test_the_walk_has_an_exact_mass_shell_and_its_rate_is_lorentz_times_cos_k():
    momenta = np.linspace(-1.5, 1.5, 41)
    for theta in (0.1, 0.3, 0.6, 0.9):
        energy, momentum, mass = ds.relativistic_vector(momenta, theta)
        assert energy**2 == pytest.approx(momentum**2 + mass**2, abs=1e-14)
        speed = dilation.group_velocity(momenta, theta)
        assert speed == pytest.approx(momentum / energy, abs=1e-14)
        rate = dilation.gap_rate(momenta, theta)
        assert rate == pytest.approx(np.sqrt(1 - speed**2) * np.cos(momenta), abs=1e-14)
        assert 1 - rate / np.sqrt(1 - speed**2) == pytest.approx(ds.momentum_deficit(momenta), abs=1e-11)


# --- D1-082: a developable dispersion has branch points that move in straight lines --------


def test_determinant_of_a_function_of_u_and_the_dirac_check():
    u = sp.Function("u")(k, m)
    omega = sp.acos(u)
    left = sp.simplify(ds.hessian_determinant(omega, k, m) * (1 - u**2) ** 2)
    right = (1 - u**2) * ds.hessian_determinant(u, k, m) + u * ds.level_curvature(u, k, m)
    assert sp.simplify(left - right) == 0
    square = k**2 + m**2
    assert sp.simplify(ds.hessian_determinant(square, k, m) / (4 * square) - ds.level_curvature(square, k, m) / (8 * square**2)) == 0


def test_branch_points_of_the_walk_do_not_move_in_straight_lines():
    # cos(omega) = cos(k) cos(m) = 1 at k = i arccosh(1 / cos(m)); the Dirac cone has k = i m
    walk = sp.cos(k) * sp.cos(m)
    height = sp.acosh(1 / sp.cos(m))
    on_branch = {k: sp.I * height}
    assert sp.simplify(walk.subs(on_branch) - 1) == 0
    assert abs(float(sp.diff(height, m, 2).subs(m, 0.3))) > 0.1
    curvature = ds.level_curvature(walk, k, m).subs(on_branch)
    assert abs(complex(curvature.subs(m, 0.3))) > 1e-3
    cone = k**2 + m**2
    assert sp.simplify(ds.level_curvature(cone, k, m).subs(k, sp.I * m)) == 0


# --- D1-083: published tests of time dilation, one kind of clock each ----------------------


def test_published_tests_of_time_dilation_read_through_both_laws():
    from scipy import constants

    mev = constants.mega * constants.electron_volt
    ion = (7.0160034 * constants.atomic_mass - constants.electron_mass) * constants.c**2
    muon = 105.6583755 * mev
    # (rest energy, speed, relative agreement of the rate with special relativity)
    tests = {
        "lithium ions, 0.338": (ion, 0.338, 2.3e-9),
        "lithium ions, 0.064": (ion, 0.064, 8.4e-8 * 0.064**2),
        "muons, Lorentz factor 29.33": (muon, np.sqrt(1 - 1 / 29.33**2), 2e-3),
    }
    spacings, products = {}, {}
    for name, (energy, speed, tolerance) in tests.items():
        boost = speed**2 / (1 - speed**2)
        momentum = np.sqrt(boost) * energy / constants.c
        spacings[name] = ds.spacing_bound(momentum, tolerance)
        products[name] = tolerance / boost * constants.hbar / energy  # step times tan(phi), first order
    assert spacings["lithium ions, 0.338"] == pytest.approx(5.70e-21, rel=2e-3)
    assert spacings["lithium ions, 0.064"] == pytest.approx(1.23e-20, rel=5e-3)
    assert spacings["muons, Lorentz factor 29.33"] == pytest.approx(4.03e-18, rel=5e-3)
    assert products["lithium ions, 0.338"] == pytest.approx(1.796e-33, rel=1e-3)
    assert products["lithium ions, 0.064"] == pytest.approx(8.43e-33, rel=5e-3)
    assert products["muons, Lorentz factor 29.33"] == pytest.approx(1.45e-29, rel=5e-3)
    assert min(spacings, key=spacings.get) == min(products, key=products.get) == "lithium ions, 0.338"


# --- D1-084: an exactly common time on a lattice needs hops of unlimited range ---------------


def test_dirac_form_steps_have_a_common_time_only_for_a_linear_momentum_function():
    momentum = sp.Function("P")(k)
    omega = sp.sqrt(m**2 + momentum**2)
    determinant = sp.simplify(ds.hessian_determinant(omega, k, m) - momentum**3 * sp.diff(momentum, k, 2) / omega**4)
    assert determinant == 0
    speed, rate = sp.diff(omega, k), sp.diff(omega, m)
    assert sp.simplify(rate**2 + speed**2 / sp.diff(momentum, k) ** 2 - 1) == 0
    for value, mass in ((0.7, 0.4), (-1.9, 1.1), (3.0, 0.2)):
        step = ds.dirac_form_step(value, mass)
        assert step @ step.conj().T == pytest.approx(np.eye(2), abs=1e-12)
        phases = np.angle(np.linalg.eigvals(step))
        folded = np.hypot(value, mass)
        assert np.abs(phases).max() == pytest.approx(min(folded % (2 * np.pi), 2 * np.pi - folded % (2 * np.pi)), abs=1e-12)


def test_the_linear_momentum_function_hops_to_every_distance():
    grid = (np.arange(4096) + 0.5) / 4096 * 2 * np.pi - np.pi
    for distance in (1, 2, 5, 40):
        numeric = np.mean(0.5 * grid * np.exp(-1j * distance * grid))
        assert numeric == pytest.approx(ds.sawtooth_hopping(distance, 0.5), abs=1e-4)
        assert abs(ds.sawtooth_hopping(distance, 0.5)) == pytest.approx(0.5 / distance)
    assert ds.sawtooth_hopping(0) == 0


def test_saved_tables_are_reproduced():
    saved = json.loads((STUDY / "results.json").read_text(encoding="utf-8"))
    for row in saved["split_step"]:
        theta = row["rest_phase"] - saved["phi"]
        assert row["limiting_speed"] == pytest.approx(ds.split_limiting_speed(theta, saved["phi"]), abs=1e-12)
        momentum = ds.split_momentum_at_speed(0.6, theta, saved["phi"])
        # near the gapless end the rate is steep in the momentum, so the root finder limits the agreement
        assert row["rate_at_0.6"] == pytest.approx(ds.split_rate(momentum, theta, saved["phi"]), abs=1e-7)
