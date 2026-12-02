import csv
from pathlib import Path


def test_three_to_four_increases_exceed_size_sensitivity():
    directory = Path(__file__).resolve().parents[1] / "directions/d1-duration/boson-probes"
    with (directory / "convergence.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    for strength in ("2", "4"):
        for fraction in ("0.5", "0.75"):
            trimer, tetramer = [r for r in rows if r["U"] == strength and
                                r["fraction"] == fraction and r["n"] in ("3", "4")]
            for row in (trimer, tetramer):
                assert row["eligible"] == "True"
                for field in ("motion1", "motion2", "margin"):
                    assert float(row[field]) > float(row[field + "_error"])
            increase = float(tetramer["gap"]) - float(trimer["gap"])
            assert increase > float(trimer["gap_error"]) + float(tetramer["gap_error"])
