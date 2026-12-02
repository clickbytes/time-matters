"""Independently exercise clock winding, survival and the step-counting alternative."""
from pathlib import Path
import runpy

import numpy as np


def test_rest_winding_and_step_counting_alternative():
    verify = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                                 "directions/d1-duration/matched-journeys/verify.py"))
    inspect = verify["inspect"]
    age, contrast, _, survival, rest, _ = inspect([0.] * 704, 40, .014)
    np.testing.assert_allclose([age, contrast, survival], [704, 1, rest], atol=1e-10)
    moving = inspect(verify["itinerary"]((.28,), 1, 110), 160, .014)
    assert moving[2] >= .8 and abs(moving[0] - 64) < .5
    assert moving[4] - moving[5] > .1
