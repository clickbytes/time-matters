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


def test_saved_tables_are_reproduced():
    saved = json.loads((STUDY / "results.json").read_text(encoding="utf-8"))
    for row in saved["split_step"]:
        theta = row["rest_phase"] - saved["phi"]
        assert row["limiting_speed"] == pytest.approx(ds.split_limiting_speed(theta, saved["phi"]), abs=1e-12)
        momentum = ds.split_momentum_at_speed(0.6, theta, saved["phi"])
        # near the gapless end the rate is steep in the momentum, so the root finder limits the agreement
        assert row["rate_at_0.6"] == pytest.approx(ds.split_rate(momentum, theta, saved["phi"]), abs=1e-7)
