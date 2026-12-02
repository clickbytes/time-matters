import json
from pathlib import Path

import numpy as np

from hrcm.decay_clock import experiment


def test_fixed_decay_clock_smallest_and_stationary_control():
    got = experiment()
    saved = json.loads((Path(__file__).parents[1] / "output/decay-clock.json").read_text())
    assert got["smallest_at_preparation"] == saved["smallest_at_preparation"] == 4096
    assert got["smallest_state_distance_certificate"] == 65536
    assert got["reference_first_tick_at_or_below_half"] == 139
    np.testing.assert_allclose(got["dephased_probability"], .01443004473, atol=1e-10)
    for row, expected in zip(got["ladders"], saved["ladders"], strict=True):
        np.testing.assert_allclose(
            [x["survival_continuous_bound"] for x in row["epochs"]],
            [x["survival_continuous_bound"] for x in expected["epochs"]], atol=2e-8, rtol=0)
    assert got["ladders"][1]["epochs"][0]["observed_max_error"] > .019
    a, b = got["ladders"][2]["epochs"][0]["first_half_clock_enclosure"]
    assert 137.80 < a < b < 137.85
