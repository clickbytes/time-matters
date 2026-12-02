import json
from pathlib import Path
import runpy

import numpy as np

from hrcm.dilation import branch_spinors, family_return
from hrcm.survival import ParentSpectrum
from hrcm.survival_kernel import _PairGrid

ROOT = Path(__file__).parents[1] / "directions/d1-duration/weighted-trigger"
ESTIMATE = runpy.run_path(str(ROOT / "estimate_share.py"))


def test_pair_kernel_matches_the_full_mixed_fibre():
    k, theta, n, b = .45, .3, 265, .4
    grid = _PairGrid([.03], 1, k, theta, share=b)
    spectrum = ParentSpectrum([0., -.03, 0., .03], [.2, .3, .1, .4])
    w = spectrum.weights
    factor = np.where(grid.i == grid.j, 1, 2)
    recovered = (factor*w[grid.i]*w[grid.j]) @ grid.kernel(n)
    spinor = branch_spinors(k, theta)[0]
    np.testing.assert_allclose(recovered, family_return(spectrum, k, theta, [n], 1-b, b, spinor)[0],
                               atol=2e-13, rtol=0)


def test_saved_share_inversion_and_frozen_endpoints():
    rows = (ROOT / "share-results.jsonl").read_text().splitlines()
    saved = {r["seed"]: r for line in (ROOT / "results.jsonl").read_text().splitlines()
             if (r := json.loads(line))["cohort"] == "holdout"}
    assert len(rows) == len(saved) == 56
    for line in rows:
        row = json.loads(line)
        old = saved.pop(row["seed"])
        np.testing.assert_allclose(row["endpoints"], old["intervals"], atol=2e-10, rtol=0)
        for n in (1000, 26249):
            got = ESTIMATE["invert"](np.array(row["cell_intervals"]), old["truth"][0], n)
            assert got["bands"] == row["results"][str(n)]["bands"]
            assert got["below_point_05"] < 1e-10
            np.testing.assert_allclose(sum(r[1] for r in got["distributions"]), 1, atol=1e-12)
    summary = ESTIMATE["summarize"](ROOT / "share-results.jsonl")
    assert sum(count for _, count in summary[26249]["median_histogram"]) == 56
