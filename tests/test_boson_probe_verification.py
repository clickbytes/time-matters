"""Known solutions in the momentum-occupation audit basis."""
from pathlib import Path
import runpy

import numpy as np


def test_free_probe_splitting_and_flat_dimer():
    point = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                               "directions/d1-duration/boson-probes/verify.py"))["independent_point"]
    # For L=12, m=2 the two normalized probe readings have opposite signs.
    np.testing.assert_allclose(point(12,1,2,2), [-1,.5,-.5,np.sqrt(3)], atol=1e-8)
    # At K=pi an onsite pair has no relative hopping and energy exactly -U.
    assert abs(point(12,2,2,6)[0] + 2) < 1e-10
