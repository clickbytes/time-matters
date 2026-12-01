import runpy
from pathlib import Path

import numpy as np
import pytest

from hrcm.survival import ParentSpectrum, survival
from hrcm.survival_interval import envelope


def test_far_tail_and_real_rest_samples():
    n = np.arange(120)
    k, theta = -.42, .3
    spectrum = ParentSpectrum([-.001, .001, 91.3], [.49, .505, .005])
    samples = spectrum.rest(np.arange(121)) + .001*(-1.)**np.arange(121)
    for outer in (None, 92.):
        lo, hi = envelope(samples, n, k, theta, .001, .001, tail_weight=.006, outer_half_width=outer)
        actual = survival(spectrum, k, theta, n)
        assert np.all((lo <= actual+1e-14) & (actual <= hi+1e-14))
    with pytest.raises(ValueError):
        envelope(samples, n, k, theta, .001, .001, tail_weight=-.1)


def test_star_crossing_certificates():
    path = Path(__file__).resolve().parents[1] / "directions/d1-duration/tail_experiment.py"
    run = runpy.run_path(str(path))["experiment"]
    for levels, weak in ((512, (3458, 5644, 10292)), (1024, (3416, 5644, 10476))):
        assert run(.003, levels)[3:] == weak
        assert run(.014, levels)[3:] == (57, 266, None)
