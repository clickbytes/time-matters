import csv
from pathlib import Path
import runpy

import pytest


def test_blinded_reader_reproduces_saturation_and_pause(monkeypatch):
    directory = Path(__file__).resolve().parents[1] / "directions/d3-time-and-matter/trace-clocks"
    monkeypatch.syspath_prepend(str(directory))
    scorer = runpy.run_path(str(directory / "reproduce.py"))
    row = scorer["score"](64, 48, "high")
    with (directory / "results.csv").open() as stream:
        saved = next(r for r in csv.DictReader(stream)
                     if (r["markers"], r["duration"], r["schedule"]) == ("64", "48", "high"))
    for key in ("finite", "mae", "rmse", "coverage", "saturated_any", "both_correct", "both_ties"):
        assert row[key] == pytest.approx(float(saved[key]))
    pause = scorer["pause_control"](64)
    assert pause["identical_snapshot_pairs"]
    assert pause["unknown_duration_count"] == pause["histories"]
