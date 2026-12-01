import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import binom

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/split-readout"
study = runpy.run_path(str(folder / "reproduce.py"))


def test_joint_inversion_against_individual_counts():
    a = np.array([0., .25, .6, .7, 1.])
    b = np.array([1., .4, .45, .2, 0.])
    crossings = np.array([20, 25, 30, 35, 40])
    tail = (1-np.sqrt(.95))/2
    expected = np.zeros((2, len(a)))
    for x in range(18):
        for y in range(20):
            valid = ((binom.cdf(x, 17, a) >= tail) & (binom.sf(x-1, 17, a) > tail)
                     & (binom.cdf(y, 19, b) >= tail) & (binom.sf(y-1, 19, b) > tail))
            mass = binom.pmf(x, 17, a)*binom.pmf(y, 19, b)
            if valid.any() and np.ptp(crossings[valid]) <= 6:
                expected[0] += mass
            expected[1] += valid*mass
    obtained = study["split_scores"](crossings, a, b, shots=(17, 19))
    np.testing.assert_allclose(obtained, expected, atol=1e-13)
    assert np.min(obtained[1]) >= .95


def test_split_against_calibration_selected_step():
    rows = study["experiment"]()
    saved = json.loads((folder / "results.json").read_text(encoding="utf-8"))
    assert len(rows) == len(saved) == 100
    for seed, (row, record) in enumerate(zip(rows, saved), start=101):
        assert row["seed"] == seed and row["coverage_min"] >= .95
        assert row.keys() == record.keys()
        for key in row:
            np.testing.assert_allclose(row[key], record[key], atol=1e-8, rtol=0)
    result = study["transfer"]["summary"](rows)
    assert (result["eligible"], result["wins"], result["ties"]) == (100, 53, 0)
    assert result["win_interval"][0] < .5 < result["win_interval"][1]
