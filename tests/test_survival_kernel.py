import runpy
from pathlib import Path

import numpy as np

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
