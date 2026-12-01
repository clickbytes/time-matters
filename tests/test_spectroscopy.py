"""Independent checks for D1-014 to D1-016."""

import csv
import runpy
from pathlib import Path

import numpy as np
import pytest
from scipy.linalg import expm

from hrcm.spectroscopy import compatible_couplings, mode_spacing, recover_parent
from hrcm.survival import ParentSpectrum, survival


def test_beat_from_eigenvalue_ratios_with_common_phase():
    x = np.array([[0, 1], [1, 0]])
    z = np.diag([1, -1])
    theta, lower, upper = .6, .43, .75
    for k in (0., .08, -.28, .75):
        for coupling in ("gap", "independent"):
            eigenvalues = []
            for u in (lower, upper):
                angle = u if coupling == "gap" else theta
                block = expm(-1j*k*z) @ expm(-1j*angle*x)
                base = np.linalg.eigvals(block)
                positive_branch = base[np.argmin(np.angle(base))]
                if coupling == "independent":
                    positive_branch *= np.exp(-1j*(u-theta))
                eigenvalues.append(np.exp(2.94j)*positive_branch)
            spacing = -np.angle(eigenvalues[1]/eigenvalues[0])
            assert spacing == pytest.approx(mode_spacing(k, lower, upper, coupling=coupling), abs=1e-14, rel=0)
            if coupling == "gap" and k != 0:
                assert 0 < spacing < np.cos(k)*(upper-lower)


def test_finite_resolution_accepts_both_or_neither_when_appropriate():
    k, lower, upper = .28, .43, .75
    contraction = upper-lower-mode_spacing(k, lower, upper, coupling="gap")
    assert compatible_couplings(k, lower, upper, contraction, contraction/9) == ("gap",)
    assert compatible_couplings(k, lower, upper, 0., contraction/9) == ("independent",)
    assert len(compatible_couplings(k, lower, upper, contraction/2, contraction/7)) == 2
    assert not compatible_couplings(k, lower, upper, -contraction, contraction/9)
    assert len(compatible_couplings(0., lower, upper, 0., 0.)) == 2


def test_known_support_recovers_parent_then_predicts_unseen_steps():
    spectrum = ParentSpectrum([.27, -.30, .65], [.17, .61, .22])
    # Three distinct positive differences. Four rest samples are sufficient.
    recovered = recover_parent(spectrum.shifts, spectrum.rest(np.arange(4)))
    np.testing.assert_allclose(recovered.weights, spectrum.weights, atol=1e-10, rtol=0)
    np.testing.assert_allclose(survival(recovered, .45, .6, np.arange(60)),
                               survival(spectrum, .45, .6, np.arange(60)), atol=1e-10, rtol=0)
    with pytest.raises(ValueError, match="resolve"):
        recover_parent([-0.25, 0., .25], np.ones(64))


def test_reflected_parent_exact_counterexample():
    theta = k = np.pi/4
    shifts = np.array([-1., 0., 1.])*np.pi/6
    weights = np.array([3., 2., 1.])/6
    original = ParentSpectrum(shifts, weights)
    reflected = ParentSpectrum(shifts, weights[::-1])
    t = np.linspace(0, 50, 201)
    np.testing.assert_allclose(original.rest(t), reflected.rest(t), atol=1e-14)
    expected = [np.sqrt(3)/6 + 7/16, np.sqrt(3)/6 + 55/144]
    np.testing.assert_allclose([survival(s, k, theta, 3) for s in (original, reflected)],
                               expected, atol=1e-14, rtol=0)


def test_reproduce_mode_selection_and_held_out_probabilities():
    directory = Path(__file__).resolve().parents[1] / "directions/d1-duration/mode-spectroscopy"
    experiment = runpy.run_path(str(directory / "reproduce.py"))
    with (directory / "results.csv").open(newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        assert tuple(next(reader)) == experiment["HEADER"]
        rows = list(reader)
    computed = list(experiment["rows"]())
    assert len(rows) == len(computed) == 8
    for saved, row in zip(rows, computed):
        assert row[0] == saved[0] == row[5] == saved[5]
        for i in (1, 2, 3, 4, 6, 7):
            assert row[i] == pytest.approx(float(saved[i]), abs=6e-10, rel=0)
        assert row[6] < 1e-12
        assert row[7] > .08
