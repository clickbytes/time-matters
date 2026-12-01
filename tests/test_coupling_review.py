import runpy
from pathlib import Path

import numpy as np


def test_independent_reconstruction_and_model_separation():
    path = Path(__file__).resolve().parents[1] / "directions/d1-duration/coupling-review/reproduce.py"
    study = runpy.run_path(str(path))
    record = study["audit"]()
    assert record["extrema"] == (316, 328)
    assert record["crossings"] == (318, 165)
    np.testing.assert_allclose(record["counts"], [.98929003,.53470341,.00357090], atol=1e-7)
    low, high = study["broad_check"](record)
    assert .472 < low < .474 and .673 < high < .675
    assert low-(record["frequencies"][265]+record["error"]) > .099
