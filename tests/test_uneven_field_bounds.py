"""Part B of the uneven-field study (issue #4): the stored table of bounds and the decision.

The inputs are directions/d1-duration/uneven-field/experiments.toml, entered and committed before the
table was computed (addendum 1 of the protocol).
"""

import csv
import math
from pathlib import Path

import pytest
from scipy import constants as sc

from hrcm import uneven_field as uf
from hrcm.constants import C, HBAR

STUDY = Path(__file__).resolve().parents[1] / "directions" / "d1-duration" / "uneven-field"


def stored():
    with open(STUDY / "bounds.csv", newline="") as handle:
        return list(csv.DictReader(handle))


def test_the_inputs_follow_the_conventions_of_addendum_1():
    data = uf.load_experiments(STUDY / "experiments.toml")
    assert data["frame"]["w_m_per_s"] == 369820.0
    (fein,), (cloud,) = data["interferometer"], data["heating"]
    assert fein["mass_kg"] == pytest.approx(26777 * uf.M_U, rel=1e-4)
    assert fein["visibility_ratio"] == pytest.approx(0.93 - 2 * 0.06)
    # a sphere of the molecule's mass at 1000 kg/m^3
    assert fein["size_m"] == pytest.approx(2 * uf.sphere_radius(fein["mass_kg"], 1000.0), rel=0.02)
    # 80 pK/s along a direction whose mean sin^2 against the motion is one half
    assert cloud["h_max_w_per_kg"] == pytest.approx(2 * sc.k * 80e-12 / (86.909 * uf.M_U), rel=1e-4)


def test_the_stored_table_of_bounds_is_reproduced_and_the_rule_gives_its_verdict():
    data = uf.load_experiments(STUDY / "experiments.toml")
    rows = uf.bounds_table(data)
    table = stored()
    assert len(table) == len(rows) == 13
    for old, new in zip(table, rows, strict=True):
        for key in ("l_m", "sigma_max", "m_1s_kg", "m_1s_u", "lambda_eq"):
            assert float(old[key]) == pytest.approx(new[key], rel=1e-12), key
        assert old["experiment"] == new["experiment"]
        assert (old["point_ok"], old["point_like"], old["counts"]) == tuple(
            str(new[k]) for k in ("point_ok", "point_like", "counts"))
    assert uf.event_rule(rows) == "open and within reach"
    # the rows that decide: correlation lengths of 10 nm to 100 nm, set by the heating of free atoms
    near = [r for r in rows if r["counts"] and r["l_m"] <= uf.REACH]
    assert [round(math.log10(r["l_m"]), 1) for r in near] == [-8.0, -7.5, -7.0]
    assert all(r["experiment"].startswith("Kovachy") for r in near)
    assert 5.0e3 < min(r["m_1s_u"] for r in near) < 5.3e3
    assert 5.0e4 < max(r["m_1s_u"] for r in near) < 5.3e4


def test_where_heating_sets_the_bound_the_one_second_mass_is_hbar_over_l_root_h():
    data = uf.load_experiments(STUDY / "experiments.toml")
    h_max = data["heating"][0]["h_max_w_per_kg"]
    for row in uf.bounds_table(data):
        if row["experiment"].startswith("Kovachy"):
            assert row["m_1s_kg"] == pytest.approx(HBAR / (row["l_m"] * math.sqrt(h_max)), rel=1e-12)
            assert row["lambda_eq"] == pytest.approx(uf.M_U**2 * h_max * row["l_m"] ** 2 / HBAR**2, rel=1e-12)


def test_the_heating_row_agrees_in_order_with_the_published_cold_atom_bound_on_collapse_models():
    """Bilardello et al. 2016, Eq. 88: lambda / r_C^2 < 5e6 per m^2 s, from the same cloud (literature.md D3)."""
    data = uf.load_experiments(STUDY / "experiments.toml")
    row = uf.bounds_row(1e-7, data)
    r_c = row["l_m"] / math.sqrt(2)
    assert 0.5 < (row["lambda_eq"] / r_c**2) / 5e6 < 2.0


def test_the_molecules_of_the_interferometer_survive_at_the_bound_set_by_heating():
    """At l = 100 nm the heating bound is the tighter one: the stated visibility ratio is not reached."""
    data = uf.load_experiments(STUDY / "experiments.toml")
    fein, w = data["interferometer"][0], data["frame"]["w_m_per_s"]
    row = uf.bounds_row(1e-7, data)
    var = uf.phase_variance(fein["mass_kg"], row["sigma_max"], 1e-7, fein["time_s"], w,
                            fein["separation_m"] / math.sqrt(2))
    assert fein["visibility_ratio"] < uf.visibility_ratio(var) < 1.0


def test_the_allowed_unevenness_against_the_tilt_of_the_earths_field_over_the_same_length():
    """A yardstick: sigma_max at 100 nm is about fifteen times g l / c^2."""
    data = uf.load_experiments(STUDY / "experiments.toml")
    row = uf.bounds_row(1e-7, data)
    assert row["sigma_max"] / (9.80665 * 1e-7 / C**2) == pytest.approx(15.3, abs=0.2)
