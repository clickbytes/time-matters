import runpy
from pathlib import Path

import pytest

from hrcm.study_tools import compare_table

STUDY = Path(__file__).resolve().parents[1] / "directions/d3-time-and-matter/third-activity"


def test_midlevel_challenge(monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(STUDY))
    runner = runpy.run_path(str(STUDY / "reproduce.py"))
    runner["main"](tmp_path)
    assert runpy.run_path(str(STUDY / "verify.py"))["verify"](tmp_path) < 1e-9
    for table in ("results.csv", "counts.csv"):
        assert compare_table(STUDY/table, tmp_path/table) > 0


def test_precommitted_sample_size_and_radius():
    design = runpy.run_path(str(STUDY / "design.py"))["design"]
    m,h,radius = design()
    assert (m,h) == (256,4096)
    assert radius == pytest.approx(.745097476, abs=1e-8)
