import numpy as np
import pytest

from hrcm.survival import ParentSpectrum, survival
from hrcm.survival_interval import envelope


def test_unresolved_spectra_and_bounded_readout_errors():
    k, theta, h, noise = .45, .3, .005, .002
    shifts = np.linspace(-h, h, 301)
    n = np.arange(901)
    for weights in (np.ones(301), np.linspace(.2, 1, 301)):
        spectrum = ParentSpectrum(shifts, weights/weights.sum())
        samples = spectrum.rest(np.arange(501)) + noise*(-1.)**np.arange(501)
        lower, upper = envelope(samples, n, k, theta, h, noise)
        actual = survival(spectrum, k, theta, n)
        assert np.all((lower <= actual) & (actual <= upper))
        earliest = np.flatnonzero(lower <= .5)[0]
        latest = np.flatnonzero(upper <= .5)[0]
        assert earliest <= np.flatnonzero(actual <= .5)[0] <= latest
        if np.all(weights == 1):
            assert (earliest, np.flatnonzero(actual <= .5)[0], latest) == (496, 532, 572)


def test_rest_and_window_boundary():
    lo, hi = envelope([1., .8], [0, 1], 0., .3, .02, 0.)
    np.testing.assert_array_equal(lo, [1., .8])
    np.testing.assert_array_equal(lo, hi)
    with pytest.raises(ValueError, match="window"):
        envelope([1.], [1], .45, .3, .02, 0.)
