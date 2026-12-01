"""Independent operator checks and the limiting experiments for D1-009 to D1-012."""

import csv
import runpy
from pathlib import Path

import numpy as np
import pytest
from scipy.linalg import expm

from hrcm.survival import ParentSpectrum, error_bound, phase_rate, star_spectrum, survival


X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])


def test_parent_detector_against_full_unitaries():
    # Complex parent and direction preparation, asymmetric internal spectrum.
    generator = np.array([[.03, .14j, .11], [-.14j, -.08, .04], [.11, .04, .15]])
    parent = np.array([1., 2j, -1.]) / np.sqrt(6)
    spin = np.array([2., 1j]) / np.sqrt(5)
    initial = np.kron(spin, parent)
    values, basis = np.linalg.eigh(generator)
    spectrum = ParentSpectrum(values, np.abs(basis.conj().T @ parent)**2)
    theta = .3
    mass = theta*np.eye(3) + generator
    for k in (0., -.28, .45):
        shift = expm(-1j*k*Z)
        walk = np.kron(shift, np.eye(3)) @ expm(-1j*np.kron(X, mass))
        independent = np.kron(shift @ expm(-1j*theta*X), expm(-1j*generator))
        dirac = expm(-1j*(np.kron(k*Z, np.eye(3)) + np.kron(X, mass)))
        for n in (0, 1, 2, 11, 47):
            def projected(unitary):
                state = (np.linalg.matrix_power(unitary, n) @ initial).reshape(2, 3)
                return np.linalg.norm(state @ parent.conj())**2

            assert projected(walk) == pytest.approx(survival(spectrum, k, theta, n), abs=1e-13, rel=0)
            assert projected(independent) == pytest.approx(spectrum.rest(n), abs=1e-13, rel=0)
            expected_dirac = survival(spectrum, k, theta, n, dispersion="dirac")
            assert projected(dirac) == pytest.approx(expected_dirac, abs=1e-13, rel=0)
            if n == 2:
                p0 = spectrum.rest(2)
                assert projected(walk) == pytest.approx(p0 + (1-p0)*np.sin(k)**2, abs=1e-13, rel=0)


def test_finite_time_certificate_and_narrow_band():
    steps = np.arange(121)
    for width in (.02, .006, .002):
        spectrum = ParentSpectrum(width*np.array([-1., .1, .6]), [.15, .55, .30])
        for k in (0., .18, -.35):
            prediction = spectrum.rest(steps * phase_rate(k, .3))
            error = np.abs(survival(spectrum, k, .3, steps) - prediction)
            assert np.all(error <= error_bound(spectrum, k, steps) + 2e-14)
    assert error_bound(spectrum, -.35, steps[-1]) < .02


def test_weak_coupling_on_lifetime_scale_and_fixed_bath_obstruction():
    width, k, theta = .12, .28, .3
    scaled_times = np.array([.15, .35, .50, .75, 1.0])
    errors = []
    for j in range(4):
        g = .036 / np.sqrt(2**j)
        levels = 16 * 4**j
        scale = np.pi*g**2/(2*width)
        n = np.rint(scaled_times/scale).astype(int)
        spectrum = star_spectrum(levels, width, g)
        expected = np.exp(-2*phase_rate(k, theta)*n*scale)
        errors.append(np.max(np.abs(survival(spectrum, k, theta, n) - expected)))
    assert errors[-1] < .02
    assert errors[-1] < errors[0]/4
    isolated = star_spectrum(16, width, .0005)
    parent_weight = isolated.weights[np.argmin(np.abs(isolated.shifts))]
    assert (2*parent_weight - 1)**2 > .99


def test_reproduce_all_saved_rows():
    directory = Path(__file__).resolve().parents[1] / "directions/d1-duration/phase-survival"
    experiment = runpy.run_path(str(directory / "reproduce.py"))
    with (directory / "results.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        assert tuple(next(reader)) == experiment["HEADER"]
        saved = list(reader)
    computed = list(experiment["rows"]())
    assert len(saved) == len(computed) == 22
    error_column = experiment["HEADER"].index("max_curve_error")
    assert max(row[error_column] for row in computed) < .00434
    for expected, actual in zip(saved, computed):
        assert expected[0] == actual[0]
        np.testing.assert_allclose(np.array(expected[1:], dtype=float), actual[1:], rtol=2e-6, atol=1e-10)
