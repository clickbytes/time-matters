import numpy as np
import pytest

from hrcm.journey_clock import GAP, THETA, clock_candidates, journey_survival
from hrcm.survival import ParentSpectrum, star_spectrum


def test_rest_calibration_across_wrap():
    rows = clock_candidates((0.,), 1, 708)
    np.testing.assert_allclose(rows["age"], rows["steps"], atol=1e-10)
    np.testing.assert_allclose(rows["min_contrast"], 1., atol=1e-12)
    assert rows["age"][-1]*GAP > 2*np.pi


def test_parent_readout_at_rest_and_without_decay():
    star = star_spectrum(32, .12, .014)
    assert journey_survival((0.,), 3, 10, star) == pytest.approx(star.rest(16))
    sharp = ParentSpectrum(np.array([0.]), np.array([1.]))
    assert journey_survival((.12, .45), 8, 29, sharp) == pytest.approx(1.)


def test_step_control_at_constant_momentum():
    from hrcm.survival import survival

    # Final evolution at k=0 still acts on every internal shift. Explicit
    # parent projection of its two spinor components catches a plateau reset.
    spectrum = star_spectrum(16, .12, .022)
    k = .28
    steps = 9
    state = np.array([1., 1.])/np.sqrt(2)
    projected = np.zeros(2, dtype=complex)
    projected_before_stop = np.zeros_like(projected)
    for shift, weight in zip(spectrum.shifts, spectrum.weights):
        c, s = np.cos(THETA+shift), np.sin(THETA+shift)
        coin = np.array([[c, -1j*s], [-1j*s, c]])
        shift_matrix = np.diag(np.exp([-1j*k, 1j*k]))
        moving = np.linalg.matrix_power(shift_matrix @ coin, steps) @ state
        projected_before_stop += weight*moving
        projected += weight * (coin @ moving)
    assert np.vdot(projected_before_stop, projected_before_stop).real == pytest.approx(
        survival(spectrum, k, THETA, steps))
    assert journey_survival((k,), 1, steps-1, spectrum) == pytest.approx(
        np.vdot(projected, projected).real)

