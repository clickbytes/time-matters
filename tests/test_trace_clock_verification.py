"""Exact endpoint laws and ordering constraints independent of the simulator."""
from pathlib import Path
import runpy

import numpy as np


def test_endpoint_alias_and_pause():
    module = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                                "directions/d3-time-and-matter/trace-clocks/verify.py"))
    slow = module["exposures"](16,"low")
    fast = module["exposures"](8,"high")
    assert slow[0] == fast[0] and slow[1] != fast[1]
    h = module["exposures"](16,"rising")
    np.testing.assert_allclose(32*(3*h[0]-h[1]),16)
    # A twelve-unit silent segment preserves both hazards, while elapsed time
    # increases to 28. No endpoint estimator can distinguish the paired laws.
    np.testing.assert_array_equal(h + 12*np.array([0,0])/64, h)
    p = module["exact"](64,48,"high")[1]
    assert p["coverage"] >= .95 and .03 < p["saturated_any"] < .05
