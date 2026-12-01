import runpy
from math import comb
from pathlib import Path

import numpy as np

from hrcm.survival import ParentSpectrum

study = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                           "directions/d1-duration/spectral-witnesses/reproduce.py"))


def test_difference_multiplier():
    h, order = .134, 5
    spectrum = ParentSpectrum([-h, h], [.5, .5])
    m = np.arange(order+1)
    weights = [(-1)**(order-int(j))*comb(order, int(j)) for j in m]
    difference = weights @ spectrum.rest(m)
    expected = .5*np.real(np.expm1(2j*h)**order)
    np.testing.assert_allclose(difference, expected, atol=1e-14)
    assert study["alternating_bound"](h, 16, 0) < 1.36e-9
    assert study["alternating_bound"](h, 16, 8) < 1.06e-13


def test_spectral_witness_search():
    fixed, accepted, pair, probabilities, shots = study["experiment"]()
    assert fixed == [(0., 0.)]
    assert accepted == 63
    assert [entry[1][0] for entry in pair] == [259, 271]
    assert all(entry[1][3] > .002 and entry[1][4] <= 0 for entry in pair)
    assert probabilities[0] < .5 < probabilities[1] and shots == 26249
