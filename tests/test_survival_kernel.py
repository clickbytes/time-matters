import runpy
from pathlib import Path

import numpy as np
import pytest

from hrcm.survival import ParentSpectrum, survival
from hrcm.survival_kernel import PairCertificate


def test_pair_bounds_at_edges_and_between_nodes():
    edges = np.array([.019, .067, .141])
    spectrum = ParentSpectrum([-.141, -.067, -.0123, .019, .0987], [.01, .09, .43, .46, .01])
    y = spectrum.rest(np.arange(121)) + .002*(-1.)**np.arange(121)
    caps = np.array([.12, .025])
    for k in (-.45, .45):
        bound = PairCertificate(edges, caps, k, .3, training_cells=1, verification_cells=12)
        for n in (0, 7, 62, 150):
            lo, hi = bound.interval(y, .002, n)
            assert lo <= survival(spectrum, k, .3, n) <= hi


def test_pair_benchmark():
    path = Path(__file__).resolve().parents[1] / "directions/d1-duration/pair-certificate/reproduce.py"
    witness, fixed, shots, planned, counted = runpy.run_path(str(path))["experiment"]()
    assert witness == (267, 266)
    assert fixed == (220, 347)
    assert shots == 5205000
    assert planned == (188, 428)
    assert counted == (203, 383)


def test_common_trigger_convolves_both_kernels_and_clamps_at_preparation():
    spectrum = ParentSpectrum([-.11, -.018, .013, .108], [.12, .47, .36, .05])
    cert = PairCertificate([.02, .12], [.17], .45, .3)
    offsets, weights = np.array([-12, 0, 5]), np.array([.22, .45, .33])
    labels = np.arange(121)
    actual = np.maximum(0, labels[:, None] + offsets)
    observed = spectrum.rest(actual) @ weights
    expected = survival(spectrum, .45, .3, actual) @ weights
    for label in (0, 3, 60, 120):
        lo, hi = cert.interval(observed, 0, label, delay_law=(offsets, weights))
        assert lo <= expected[label] <= hi
    fixed = spectrum.rest(labels)
    np.testing.assert_allclose(cert.interval(fixed, 0, 62, delay_law=([0], [1.])),
                               cert.interval(fixed, 0, 62))
    for invalid in [([.5], [1.]), ([1, 2], [1.]), ([0, 1], [1.1, -.1]), ([0], [.9])]:
        with pytest.raises(ValueError):
            cert.interval(fixed, 0, 62, delay_law=invalid)
