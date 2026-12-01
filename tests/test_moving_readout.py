import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import binom

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/moving-readout"
study = runpy.run_path(str(folder / "reproduce.py"))


def test_count_partition_against_individual_outcomes():
    p = np.array([0., .3, .45, .45, 1.])
    crossings = np.array([1, 3, 5, 14, 20])
    shots = 37
    success, empty, coverage, ranges = study["evaluate"](p, crossings, shots)
    expected = np.zeros((3, len(p)))
    for k in range(shots+1):
        valid = (binom.cdf(k, shots, p) >= .025) & (binom.sf(k-1, shots, p) > .025)
        mass = binom.pmf(k, shots, p)
        low, high = next((lo, hi) for a,b,lo,hi in ranges if a <= k <= b)
        if valid.any():
            assert (low, high) == (min(crossings[valid]), max(crossings[valid]))
            expected[0] += (high-low <= 6)*mass
        else:
            assert low is None and high is None
            expected[1] += mass
        expected[2] += valid*mass
    np.testing.assert_allclose([success, empty, coverage], expected, atol=1e-14)


def test_full_family_and_saved_results():
    result = study["experiment"]()
    saved = json.loads((folder / "results.json").read_text(encoding="utf-8"))
    assert result["count_ranges"] == saved["count_ranges"]
    assert len(result["candidates"]) == len(saved["candidates"]) == 63
    for row, record in zip(result["candidates"], saved["candidates"]):
        for key in row:
            np.testing.assert_allclose(row[key], record[key], atol=1e-9, rtol=0)
        assert row["coverage"] >= .95
    assert result["best_step"] == saved["best_step"] == 538
    np.testing.assert_allclose([result["best_minimum"], result["best_median"]],
                               [saved["best_minimum"], saved["best_median"]], atol=1e-9)
