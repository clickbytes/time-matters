import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import binom

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/clock-window"
study = runpy.run_path(str(folder / "reproduce.py"))


def test_decision_with_overlap_and_inconclusive_counts():
    intervals = np.array([[.4,.7],[.2,.43]])
    truth = np.array([.59,.37])
    n = 50
    result = study["decisions"](intervals, truth, n)
    counts = np.arange(n+1)
    accepted = []
    for lo,hi in intervals:
        accepted.append((binom.cdf(counts,n,lo) >= .0125) & (binom.sf(counts-1,n,hi) > .0125))
    for i,p in enumerate(truth):
        mass = binom.pmf(counts,n,p)
        exclusive = accepted[i] & ~accepted[1-i]
        np.testing.assert_allclose(result["correct"][i],sum(mass[exclusive]))
        np.testing.assert_allclose(result["wrong"][i],sum(mass[accepted[1-i] & ~accepted[i]]))
        assert result["wrong"][i] <= .025
    assert not result["separated"]


def test_saved_window_design():
    rows = [json.loads(line) for line in (folder / "results.jsonl").read_text().splitlines()]
    assert len(rows) == 56*4
    expected = {0:(56,37), 4:(56,14), 12:(56,0), 24:(0,0)}
    for h, counts in expected.items():
        group = [r for r in rows if r["half_window"] == h]
        assert tuple(sum(r[s]["separated"] for r in group) for s in ("26249","1000")) == counts
    sample = study["experiment"](replicates=1, sources=[study["off_grid"]["CENTRES"][0]])
    for actual, saved in zip(sample, rows[:4], strict=True):
        assert actual["seed"] == saved["seed"] == 30000 and actual["half_window"] == saved["half_window"]
        np.testing.assert_allclose(actual["intervals"], saved["intervals"], rtol=0, atol=1e-8)
        assert actual["26249"]["bands"] == saved["26249"]["bands"]
    for i in range(0,len(rows),4):
        window_rows = rows[i:i+4]
        assert tuple(r["half_window"] for r in window_rows) == study["WIDTHS"]
        bounds = np.array([r["intervals"] for r in window_rows])
        assert np.all(np.diff(bounds[:,:,0],axis=0) <= 0)
        assert np.all(np.diff(bounds[:,:,1],axis=0) >= 0)
