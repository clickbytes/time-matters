"""D1-043 to D1-046: the kinematic identity, the family of couplings and the saved tables."""

import csv
import runpy
from pathlib import Path

import numpy as np
import pytest
import sympy as sp
from scipy.linalg import expm

from hrcm import dilation, symbolic
from hrcm.survival import ParentSpectrum, phase_rate, survival

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/coupling-selection"
study = runpy.run_path(str(folder / "reproduce.py"))

X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
THETA = 0.3
GAPS = (0.05, 0.3, 0.9, 1.4)
MOMENTA = np.linspace(-1.5, 1.5, 61)
X_PLUS, X_MINUS = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2)
SOURCE = ParentSpectrum([-0.07, 0.01, 0.05], [0.2, 0.5, 0.3])
REST_EQUIVALENT = {(1., 0.), (-1., 0.), (0., 1.), (0., -1.)}


def test_phase_rate_is_the_relativity_rate_for_the_limiting_speed():
    h = 1e-6
    for theta in GAPS:
        v = dilation.group_velocity(MOMENTA, theta)
        rate = dilation.gap_rate(MOMENTA, theta)
        limit = dilation.limiting_speed(theta)
        np.testing.assert_allclose(rate, dilation.relativity_rate(v, limit), atol=1e-12, rtol=0)
        np.testing.assert_allclose(rate, np.cos(MOMENTA) * dilation.relativity_rate(v), atol=1e-12, rtol=0)
        # Both functions are the derivatives of the eigenphase they claim to be.
        slope_k = (dilation.eigenphase(MOMENTA + h, theta) - dilation.eigenphase(MOMENTA - h, theta)) / (2 * h)
        slope_gap = (dilation.eigenphase(MOMENTA, theta + h) - dilation.eigenphase(MOMENTA, theta - h)) / (2 * h)
        np.testing.assert_allclose(v, slope_k, atol=1e-8, rtol=0)
        np.testing.assert_allclose(rate, slope_gap, atol=1e-8, rtol=0)
        assert rate[30] == pytest.approx(1) and phase_rate(0.45, theta) == pytest.approx(dilation.gap_rate(0.45, theta))
        # The group velocity grows towards the zone edge and stays below the cosine of the gap.
        forward = dilation.group_velocity(np.linspace(0, np.pi / 2, 400, endpoint=False), theta)
        assert np.all(np.diff(forward) > 0) and np.all(forward < limit)
        assert dilation.group_velocity(np.pi / 2 - 1e-7, theta) == pytest.approx(limit, abs=1e-6)

    k, t = sp.symbols("k theta", positive=True)
    sine_squared = 1 - sp.cos(k) ** 2 * sp.cos(t) ** 2
    rate_squared = sp.cos(k) ** 2 * sp.sin(t) ** 2 / sine_squared
    speed_squared = sp.sin(k) ** 2 * sp.cos(t) ** 2 / sine_squared
    assert sp.simplify(rate_squared - (1 - speed_squared / sp.cos(t) ** 2)) == 0
    assert sp.simplify(rate_squared - sp.cos(k) ** 2 * (1 - speed_squared)) == 0


def test_every_gap_lies_on_a_mass_shell_that_deformed_boosts_preserve():
    for theta in GAPS:
        omega = dilation.eigenphase(MOMENTA, theta)
        energy, momentum = dilation.energy_momentum(omega, MOMENTA)
        np.testing.assert_allclose(energy**2 - momentum**2, np.sin(theta) ** 2, atol=1e-10, rtol=1e-10)
        np.testing.assert_allclose(np.sin(theta) / energy, dilation.gap_rate(MOMENTA, theta), atol=1e-12, rtol=0)
        np.testing.assert_allclose(momentum / energy, dilation.group_velocity(MOMENTA, theta) / np.cos(theta),
                                   atol=1e-12, rtol=0)
        # One map, written without the gap, sends the dispersion relation of every gap to itself.
        for beta in (-0.9, -0.3, 0.2, 0.75):
            new_omega, new_k = dilation.deformed_boost(omega, MOMENTA, beta)
            np.testing.assert_allclose(new_omega, dilation.eigenphase(new_k, theta), atol=1e-10, rtol=0)
            new_speed = dilation.group_velocity(new_k, theta) / np.cos(theta)
            old_speed = momentum / energy
            np.testing.assert_allclose(new_speed, (old_speed - beta) / (1 - beta * old_speed), atol=1e-10, rtol=0)
    twice = dilation.deformed_boost(*dilation.deformed_boost(omega, MOMENTA, 0.4), -0.7)
    once = dilation.deformed_boost(omega, MOMENTA, (0.4 - 0.7) / (1 - 0.4 * 0.7))
    np.testing.assert_allclose(twice, once, atol=1e-10, rtol=0)
    with pytest.raises(ValueError):
        dilation.deformed_boost(0.4, 0.2, 1.0)


def test_any_special_unitary_coin_has_the_same_dispersion():
    rng = np.random.default_rng(5)
    for _ in range(6):
        alpha, beta = rng.normal(size=2) + 1j * rng.normal(size=2)
        norm = np.hypot(abs(alpha), abs(beta))
        coin = np.array([[alpha, beta], [-beta.conjugate(), alpha.conjugate()]]) / norm
        size, origin = abs(alpha) / norm, np.angle(alpha)
        for k in (-1.1, 0.2, 0.9):
            values = np.linalg.eigvals(np.diag([np.exp(-1j * k), np.exp(1j * k)]) @ coin)
            assert np.sort(values.real) == pytest.approx([size * np.cos(k - origin)] * 2, abs=1e-12)
        # Its eigenphase is that of the D1-007 step with gap arccos(size) and shifted momentum.
        ks = np.linspace(-1.4, 1.4, 15)
        phases = [np.arccos(np.linalg.eigvals(np.diag([np.exp(-1j * (k + origin)), np.exp(1j * (k + origin))]) @ coin).real[0])
                  for k in ks]
        np.testing.assert_allclose(phases, dilation.eigenphase(ks, np.arccos(size)), atol=1e-10, rtol=0)


def test_family_step_against_full_matrices():
    rng = np.random.default_rng(3)
    size = 5
    raw = rng.normal(size=(size, size))
    generator = 0.05 * (raw + raw.T) / 2
    parent = rng.normal(size=size) + 1j * rng.normal(size=size)
    parent /= np.linalg.norm(parent)
    values, basis = np.linalg.eigh(generator)
    spectrum = ParentSpectrum(values, np.abs(basis.conj().T @ parent) ** 2)
    spinor = np.array([0.6, 0.8j])
    steps = np.array([0, 1, 2, 7, 40])
    for k in (0., 0.45, -0.9):
        np.testing.assert_allclose(dilation.free_step(k, THETA), expm(-1j * k * Z) @ expm(-1j * THETA * X), atol=1e-14)
        low, high = dilation.branch_spinors(k, THETA) if k else (X_PLUS, X_MINUS)
        phase = np.exp(-1j * dilation.eigenphase(k, THETA))
        np.testing.assert_allclose(dilation.free_step(k, THETA) @ low, phase * low, atol=1e-13)
        np.testing.assert_allclose(dilation.free_step(k, THETA) @ high, phase.conjugate() * high, atol=1e-13)
        for a, b in ((1, 0), (0, 1), (0.4, 0.6), (-1, 0), (1.3, -0.2)):
            step = (np.kron(expm(-1j * k * Z), np.eye(size)) @ expm(-1j * np.kron(X, THETA * np.eye(size) + a * generator))
                    @ np.kron(np.eye(2), expm(-1j * b * generator)))
            direct = [np.linalg.norm((np.linalg.matrix_power(step, n) @ np.kron(spinor, parent)).reshape(2, size)
                                     @ parent.conj()) ** 2 for n in steps]
            np.testing.assert_allclose(dilation.family_return(spectrum, k, THETA, steps, a, b, spinor), direct, atol=1e-12)
        np.testing.assert_allclose(dilation.family_return(spectrum, k, THETA, steps, 1, 0, spinor),
                                   survival(spectrum, k, THETA, steps), atol=1e-13)
        np.testing.assert_allclose(dilation.family_return(spectrum, k, THETA, steps, 0, 1, spinor),
                                   spectrum.rest(steps), atol=1e-13)
    with pytest.raises(ValueError):
        dilation.family_return(spectrum, 0.1, THETA, steps, 1, 0, [1, 1])


def test_rest_return_fixes_the_two_couplings_and_their_mirrors():
    steps = np.arange(41)
    spinor = np.array([0.6, 0.8j])
    weights = abs(X_PLUS @ spinor) ** 2, abs(X_MINUS @ spinor) ** 2
    for a, b in ((0.4, 0.6), (1.3, -0.2), (-0.5, 0.25)):
        law = weights[0] * SOURCE.rest((b + a) * steps) + weights[1] * SOURCE.rest((b - a) * steps)
        np.testing.assert_allclose(dilation.family_return(SOURCE, 0., THETA, steps, a, b, spinor), law, atol=1e-13)

    grid = np.arange(-1.5, 1.51, 0.25)
    equivalent = set()
    for a in grid:
        for b in grid:
            distance = max(np.max(np.abs(dilation.family_return(SOURCE, 0., THETA, steps, a, b, s) - SOURCE.rest(steps)))
                           for s in (X_PLUS, X_MINUS))
            if distance < 1e-9:
                equivalent.add((float(a), float(b)))
            else:
                assert distance > 1e-3
    assert equivalent == REST_EQUIVALENT
    # On the line a + b = 1 the X = +1 preparation alone cannot tell the members apart.
    one_branch = dilation.family_return(SOURCE, 0., THETA, steps, 0.25, 0.75, X_PLUS)
    np.testing.assert_allclose(one_branch, SOURCE.rest(steps), atol=1e-13)


def test_only_gap_coupling_gives_the_carried_clock_the_relativity_rate():
    # ARC-026: a clock at rest in the boosted description, x = v t, reads t sqrt(1 - K v^2).
    v, k_const, t = sp.symbols("v K t", positive=True)
    moved = symbolic.ignatowski_boost(v, k_const) * sp.Matrix([v * t, t])
    assert sp.simplify(moved[0]) == 0
    assert sp.simplify(moved[1] ** 2 - t**2 * (1 - k_const * v**2)) == 0

    speed = dilation.group_velocity(MOMENTA, THETA)
    moving = np.abs(speed) > 1e-9
    own = dilation.relativity_rate(speed, dilation.limiting_speed(THETA))
    grid = np.arange(-1.5, 1.51, 0.25)
    for a in grid:
        for b in grid:
            rates = np.abs(dilation.branch_rates(MOMENTA, THETA, a, b))
            if (float(a), float(b)) not in REST_EQUIVALENT:
                # The modulus of a rate must be one where the excitation stands still.
                assert max(abs(rates[0][30] - 1), abs(rates[1][30] - 1)) > 0.2
                continue
            constants = (1 - rates[:, moving] ** 2) / speed[moving] ** 2
            np.testing.assert_allclose(constants, constants[0, 0], atol=1e-9, rtol=0)
            if a == 0:
                assert constants[0, 0] == pytest.approx(0, abs=1e-12)
                assert np.max(np.abs(rates - own)) > 0.9
            else:
                assert constants[0, 0] == pytest.approx(1 / np.cos(THETA) ** 2)
                np.testing.assert_allclose(rates, [own, own], atol=1e-12, rtol=0)
    assert dilation.relativity_rate(speed, np.inf) == pytest.approx(1)


def test_only_a_vanishing_step_phase_keeps_the_mass_shell():
    def invariant(a, b, x, momenta=MOMENTA):
        energy, momentum = dilation.energy_momentum(b * x + dilation.eigenphase(momenta, THETA + a * x), momenta)
        return energy**2 - momentum**2

    for a in (1., 0., 0.5, -2.):
        for x in (-0.07, 0.05):
            np.testing.assert_allclose(invariant(a, 0., x), np.sin(THETA + a * x) ** 2, atol=1e-9, rtol=1e-9)
    for a, b in ((0., 1.), (0.5, 0.5), (1., 0.2), (0., -1.)):
        for x in (-0.07, 0.05):
            assert np.ptp(invariant(a, b, x)) > 0.1
    # The exception sin(b x) = 0 is a relabelling of the quasi-energy by a multiple of pi.
    np.testing.assert_allclose(invariant(0., 2., np.pi / 2), np.sin(THETA) ** 2, atol=1e-9, rtol=1e-9)
    # A fibre of the independent coupling leaves the timelike region towards the zone edge ...
    assert invariant(0., 1., -0.07)[-1] < 0 and invariant(0., 1., 0.05, np.pi / 2 - 0.01) < 0
    # ... and a deformed boost does not send it to itself.
    k = np.linspace(-0.6, 0.6, 13)
    new_omega, new_k = dilation.deformed_boost(dilation.eigenphase(k, THETA) + 0.05, k, 0.3)
    assert np.min(np.abs(new_omega - dilation.eigenphase(new_k, THETA) - 0.05)) > 1e-4


def test_worldline_rate_does_not_depend_on_the_momentum_assignment():
    k, h = 0.45, 1e-5
    speed = dilation.group_velocity(k, THETA)
    for a, b in ((1., 0.), (0., 1.), (0.4, 0.6)):
        expected = dilation.branch_rates(k, THETA, a, b)[0]
        for slope in (0., 0.7, -2.):
            def phase(x, follow=True):
                momentum = k + slope * x
                return b * x + dilation.eigenphase(momentum, THETA + a * x) - follow * speed * momentum

            assert (phase(h) - phase(-h)) / (2 * h) == pytest.approx(expected, abs=1e-8)
            at_fixed_place = (phase(h, False) - phase(-h, False)) / (2 * h)
            assert at_fixed_place == pytest.approx(expected + speed * slope, abs=1e-8)


def test_saved_tables_and_headline_numbers():
    def saved(name, header):
        with (folder / name).open(encoding="utf-8", newline="") as file:
            reader = csv.reader(file)
            assert tuple(next(reader)) == header
            return np.array(list(reader), dtype=float)

    momenta = np.array(list(study["momentum_rows"]()))
    family = np.array(list(study["family_rows"]()))
    np.testing.assert_allclose(momenta, saved("momenta.csv", study["MOMENTUM_HEADER"]), rtol=2e-6, atol=1e-9)
    np.testing.assert_allclose(family, saved("family.csv", study["FAMILY_HEADER"]), rtol=2e-6, atol=1e-9)

    k, speed, lattice, own, ratio, independent, over_own, over_lattice = momenta.T
    assert tuple(k) == study["MOMENTA"] and np.all(independent == 1)
    np.testing.assert_allclose(own, lattice / np.cos(k), rtol=1e-12)
    assert np.all((0 < over_own) & (over_own < 0.0052))
    np.testing.assert_allclose(over_lattice, [0.0080, 0.0438, 0.1156, 0.4427, 1.7739], atol=5e-5)

    a, b, rest_plus, rest_minus, mismatch, plus_rate, minus_rate, plus_ratio, minus_ratio = family.T
    same_at_rest = (rest_plus < 1e-9) & (rest_minus < 1e-9)
    assert {(x, y) for x, y in zip(a[same_at_rest], b[same_at_rest])} == REST_EQUIVALENT
    assert np.all(np.minimum(rest_plus, rest_minus)[~same_at_rest & (a + b != 1)] > 0.05)
    assert np.all(rest_plus[a + b == 1] < 1e-9)
    relativistic = mismatch < 1e-9
    assert {(x, y) for x, y in zip(a[relativistic], b[relativistic])} == {(1., 0.), (-1., 0.)}
    assert np.all(mismatch[~relativistic] > 0.19)
    # Both branches of every member lengthen by the inverse of their first-order rate.
    agreement = np.r_[plus_ratio * np.abs(plus_rate), minus_ratio * np.abs(minus_rate)]
    np.testing.assert_allclose(agreement, 1, atol=0.0046)


def test_storage_ring_bound():
    factor, tolerance = study["STORAGE_RING_FACTOR"], study["STORAGE_RING_TOLERANCE"]
    gap, step, spacing = study["storage_ring"]()
    assert (factor, tolerance) == (29.33, 2e-3)
    assert gap == pytest.approx(2.1544e-3, rel=1e-4)
    assert step == pytest.approx(1.342e-26, rel=1e-3) and spacing == pytest.approx(4.02e-18, rel=2e-3)
    assert (factor**2 - 1) * gap**2 / 2 == pytest.approx(tolerance, rel=0.01)
    # At that gap an excitation with the quoted lattice Lorentz factor lengthens by exactly the tolerance more.
    k = np.arccos(np.sqrt(1 - factor**2 * np.sin(gap) ** 2) / np.cos(gap))
    assert 1 / dilation.relativity_rate(dilation.group_velocity(k, gap)) == pytest.approx(factor, rel=1e-9)
    assert 1 / (dilation.gap_rate(k, gap) * factor) - 1 == pytest.approx(tolerance, rel=1e-6)
    assert dilation.branch_rates(k, gap, 0, 1)[0] == 1
    with pytest.raises(ValueError):
        dilation.gap_bound(1.0, tolerance)
