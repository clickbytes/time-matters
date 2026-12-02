import csv
from pathlib import Path

from hrcm.journey_clock import journey_survival
from hrcm.survival import star_spectrum


def test_abrupt_switch_misses_rest_and_smooth_pairs_stay_below_threshold():
    data = Path(__file__).resolve().parents[1] / "directions/d1-duration/matched-journeys"
    spectrum = star_spectrum(320, .12, .022)
    actual = journey_survival((.28,), 1, 110, spectrum)
    assert .0928 < spectrum.rest(64.1256588608) - actual < .0930
    with (data / "pairs.csv").open() as stream:
        matched = [r for r in csv.DictReader(stream) if r["status"] != "unmatched"]
    assert len(matched) == 20
    assert all(float(r["upper_difference"]) < .01 for r in matched)
