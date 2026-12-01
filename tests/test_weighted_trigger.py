import json
import runpy
from pathlib import Path

import numpy as np

from hrcm.survival import ParentSpectrum, survival

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/weighted-trigger"
study = runpy.run_path(str(folder / "reproduce.py"))


def test_delay_limits_cover_unseen_bins_and_overflow():
    bins = study["BINS"]
    counts = study["bin_counts"](np.array([-90, -32, 0, 0, 1, 150]))
    centre = np.flatnonzero(bins == 0)[0]
    assert counts.sum() == 6 and counts[-1] == 2 and counts[centre] == 2
    low, high = study["bin_limits"](counts)
    assert np.all((low <= counts / 6) & (counts / 6 <= high))
    assert np.all(low[counts == 0] == 0) and np.all(high[counts == 0] > 0)
    all_zero_delay = study["bin_counts"](np.zeros(20_000, dtype=int))
    assert study["bin_limits"](all_zero_delay)[1][centre] == 1


def test_timing_allowance_for_asymmetric_delays_and_unbounded_overflow():
    # Construct a second compatible distribution and place its overflow far from the named bins.
    bins = study["BINS"]
    counts = study["bin_counts"](study["osc"]["triggers"](41001, 20000)[0])
    low, high = study["bin_limits"](counts)
    empirical = counts / counts.sum()
    perturbed = empirical.copy()
    centre = np.flatnonzero(bins == 0)[0]
    moved = min((high[-1] - perturbed[-1]) / 2, (perturbed[centre] - low[centre]) / 2)
    perturbed[-1] += moved
    perturbed[centre] -= moved
    source = ParentSpectrum([-.13, -.025, .09], [.07, .78, .15])
    mean_abs_shift = abs(source.shifts) @ source.weights
    reference, allowance = study["reference_response"](counts, mean_abs_shift)
    np.testing.assert_allclose(reference.sum(), 1)
    assert reference[centre] == empirical[centre] + empirical[-1]
    labels = np.array([0, 4, 17, 265])
    named_steps = np.maximum(0, labels[:, None] + bins)
    actual_steps = np.column_stack((named_steps, labels + 500))
    for curve in (source.rest, lambda n: survival(source, .45, .3, n)):
        residual = curve(actual_steps) @ perturbed - curve(named_steps) @ reference
        assert np.all(abs(residual) <= allowance)
        p = curve(np.arange(766))
        assert np.max(abs(np.diff(p))) <= 2 * mean_abs_shift


def test_paired_and_heldout_weighted_predictions():
    rows = [json.loads(line) for line in (folder / "results.jsonl").read_text().splitlines()]
    assert len(rows) == 112 and len({r["seed"] for r in rows}) == 112
    for cohort, worst in (("replay", 40100), ("holdout", 50004)):
        group = [r for r in rows if r["cohort"] == cohort]
        assert len(group) == 56
        assert all(r["covered"] and r["clock_covered"] for r in group)
        assert all(r["26249"]["separated"] and not r["1000"]["separated"] for r in group)
        assert min(group, key=lambda r: r["gap"])["seed"] == worst
        if cohort == "holdout":
            assert len({r["clock_seed"] for r in group}) == len(group)
        else:
            assert {r["clock_seed"] for r in group} == {41001}
            assert sum(not r["old_separated"] for r in group) == 17
    fresh = study["experiment"](replicates=1, source_indices=[1])
    for row in fresh:
        saved = next(r for r in rows if r["seed"] == row["seed"])
        np.testing.assert_allclose(row["intervals"], saved["intervals"], atol=1e-8, rtol=0)
        assert row["delay_counts"] == saved["delay_counts"]
        for shots in ("1000", "26249"):
            assert row[shots]["bands"] == saved[shots]["bands"]
