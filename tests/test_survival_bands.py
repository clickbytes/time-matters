import csv
import runpy
from pathlib import Path

import numpy as np
import pytest

from hrcm.survival import ParentSpectrum, survival
from hrcm.survival_bands import band_envelope


def test_band_enclosures_hold_for_asymmetric_spectra():
    spectrum = ParentSpectrum([-.10, -.004, .014, .12], [.03, .57, .38, .02])
    edges = [.01, .04, .134]
    samples = spectrum.rest(np.arange(301)) + .002*(-1.)**np.arange(301)
    steps = np.arange(301)
    for k in (-.45, .28):
        actual = survival(spectrum, k, .3, steps)
        for centre in (None, 0, 1):
            low, high = band_envelope(samples, steps, k, .3, edges, [.44, .06], .002, centre_edge=centre)
            assert np.all((low <= actual+1e-13) & (actual <= high+1e-13))
    with pytest.raises(ValueError):
        band_envelope(samples, steps, .45, .3, edges, [.3], .002)


def test_ambiguity_multiband_and_finite_counts():
    script = Path(__file__).resolve().parents[1] / "directions/d1-duration/finite-counts/reproduce.py"
    study = runpy.run_path(str(script))
    witnesses, fixed, design, counted = study["experiment"]()
    assert [w[1] for w in witnesses[0]] == [268, 265]
    assert [w[1] for w in witnesses[1]] == [521, None]
    assert fixed == [(101, 592), (194, 381)]
    assert design == (10810000, 30000, 1000000, 177, 422)
    assert counted[0] <= 266 <= counted[1]
    assert counted[1]-counted[0] <= 250
    with script.with_name("counts.csv").open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    rest = np.array([int(row["hits"]) for row in rows if row["measurement"] == "rest"])
    bins = np.array([int(row["hits"]) for row in rows if row["measurement"] == "spectrum"])
    assert len(rest) == 327 and bins.sum() == 1000000
    assert study["analyse_counts"](rest, 30000, bins) == (185, 398)
