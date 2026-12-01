import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import binom

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/off-grid"
study = runpy.run_path(str(folder / "reproduce.py"))


def test_held_out_truth_and_empty_counts():
    ranges = [(0, 3, None, None), (4, 6, 8, 15), (7, 9, 11, 14), (10, 10, 15, 15)]
    mass = binom.pmf(np.arange(11), 10, .63)
    stats = study["moving_outcomes"](ranges, 12, .63, 10)
    np.testing.assert_allclose(list(stats.values()), [sum(mass[4:10]), sum(mass[7:10]), sum(mass[:4])])


def test_calibration_excludes_crossing_despite_compatible_source():
    prior = study["prior"]
    base = prior["star_spectrum"](1024, .12, .014)
    source = prior["deform"](base, -.29, .575)
    _, _, freq, tail, er, es = prior["observations"](source, 11026)
    model = prior["prior"]

    def passes(s):
        return (max(abs(s.rest(prior["times"])-freq)) <= er
                and max(abs(model["tails"](s)-tail)) <= es)

    def crossing(s):
        curve = prior["survival"](s, model["k"], model["theta"], prior["steps"])
        return int(np.flatnonzero(curve <= .5)[0])

    assert passes(source) and crossing(source) == 318
    kept = []
    for warp in np.arange(-15, 16)/50:
        for tilt in np.arange(-12, 13)/20:
            trial = prior["deform"](base, warp, tilt)
            if passes(trial):
                kept.append(crossing(trial))
    assert (len(kept), min(kept), max(kept)) == (6, 320, 328)


def test_saved_controlled_comparison():
    saved = json.loads((folder / "results.json").read_text(encoding="utf-8"))
    assert len(saved) == 18
    for group, fresh in zip(saved, study["experiment"](replicates=1), strict=True):
        assert len(group["records"]) == 30
        assert group["crossing"] == fresh["crossing"]
        row, expected = fresh["records"][0], group["records"][0]
        assert row.keys() == expected.keys()
        for k in row:
            np.testing.assert_allclose(row[k], expected[k], atol=1e-8, rtol=0)
    for midpoint, target in [(True, .90498675), (False, .96331805)]:
        values = [r["coverage"] for g in saved if (g["position"]=="centre") == midpoint for r in g["records"]]
        np.testing.assert_allclose(np.mean(values), target, atol=1e-8, rtol=0)
