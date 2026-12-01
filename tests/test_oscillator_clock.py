import json
import runpy
from pathlib import Path

import numpy as np

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/oscillator-clock"
study = runpy.run_path(str(folder / "reproduce.py"))


def test_trigger_validation_and_clamped_readout():
    timing = study["clock_calibration"]()
    offsets, pmf = study["response"]()
    np.testing.assert_array_equal(offsets, np.arange(-48, 49))
    np.testing.assert_allclose(pmf, pmf[::-1], atol=1e-12)
    np.testing.assert_allclose(pmf.sum(), 1)
    assert np.all(pmf >= 0)
    assert timing["h"] == 3 and timing["outside"] == 296 and timing["slips"] == 238
    inside = abs(offsets) <= timing["h"]
    assert pmf[~inside].sum() <= timing["tail_upper"]
    assert abs(offsets[inside]) @ pmf[inside] <= timing["mean_core_upper"]

    labels = np.array([0, 1, 265])
    curve = np.cos(.017 * np.arange(314)) ** 2
    timed = study["observed"](curve, labels, offsets, pmf)
    direct = [sum(w * curve[max(0, m + d)] for d, w in zip(offsets, pmf)) for m in labels]
    np.testing.assert_allclose(timed, direct)
    assert np.all(abs(timed - curve[labels]) <= .017 * timing["mean_core_upper"] + timing["tail_upper"])


def test_saved_oscillator_comparison():
    saved = json.loads((folder / "results.json").read_text())
    rows = saved["records"]
    sources = study["window"]["off_grid"]["CENTRES"] + [(0., 0.)]
    expected = [0, 0, 8, 8, 7, 8, 8]
    assert len(rows) == 56
    for j, source in enumerate(sources):
        group = rows[8*j:8*j+8]
        assert all((r["warp"], r["tilt"]) == tuple(source) for r in group)
        assert [r["seed"] for r in group] == list(range(40000+100*j, 40008+100*j))
        assert sum(r["26249"]["separated"] for r in group) == expected[j]
        assert all(not r["1000"]["separated"] for r in group)
    assert sum(r["gap"] > 0 for r in rows) == 50
    for row in rows:
        lo, hi = np.array(row["intervals"]).T
        assert np.all((lo <= row["truth"]) & (row["truth"] <= hi))

    fresh = study["experiment"](replicates=1, sources=sources[:1])
    assert fresh["clock"]["h"] == saved["clock"]["h"]
    for key in ("tail_upper", "mean_core_upper"):
        np.testing.assert_allclose(fresh["clock"][key], saved["clock"][key])
    actual = fresh["records"][0]
    for key in ("intervals", "truth", "timing_error"):
        np.testing.assert_allclose(actual[key], rows[0][key], rtol=0, atol=1e-8)
    for shots in ("1000", "26249"):
        assert actual[shots]["bands"] == rows[0][shots]["bands"]
