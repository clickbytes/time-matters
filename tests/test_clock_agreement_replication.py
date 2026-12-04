import csv
from pathlib import Path
import runpy

import numpy as np
import pytest

from hrcm.clock_agreement_replication import (
    EPSILONS,
    GAPS,
    clock_case,
    evolve,
    perm_matrix,
    rank_info,
    rotor_observation,
    rotor_pair,
    rotor_rate_rank,
    turning_point,
)


def test_rotor_rate_and_actual_kinetic_bound():
    row = rotor_observation("different", .25, 4., 0)
    assert row["kinetic"] == .75 and row["mismatch"] == .25
    assert row["ratio"] == pytest.approx(1/3)
    assert row["reading"] == pytest.approx(4*np.sqrt(.75))
    assert row["success"]
    assert rotor_pair("different", .25, 4., 0, 2)["success"]
    assert not turning_point(.25)["eligible"] and turning_point(.25)["bound"] is None


def test_permutations_preserve_basis_and_are_involutions():
    for k in (None, 0, 1, 2, 3):
        p = perm_matrix(k)
        np.testing.assert_array_equal(p @ p, np.eye(16))
    # Source as reference takes the physical source-only state to 1111.
    assert perm_matrix(3)[15, 1] == 1


def test_phase_evolution_retains_a_negative_signed_gap():
    h = np.diag([3., 1.])
    out = evolve(h, np.array([1., 0.]), np.array([0., 1.]))
    assert out["phase_frequency"] == pytest.approx(-2, abs=1e-10)
    assert max(out["norm_error"], out["magnitude_error"]) <= 1e-12


def test_same_transition_transported_and_collective_control():
    lam = 1/16
    original = clock_case(lam, "standard", None, 1)
    reference = clock_case(lam, "standard", 1, 1)
    assert reference["physical"] == pytest.approx(GAPS[1]*(1-lam*GAPS[3]))
    assert original["physical"] == pytest.approx(reference["physical"])
    assert reference["coordinate_changed_bits"] == 4 and reference["collective"]
    assert reference["comparison"] == "resolved_difference"
    assert reference["physical_ok"] and reference["coordinate_ok"]
    other_reference = clock_case(lam, "standard", 3, 1)
    assert other_reference["mapped_ground"] == 15
    assert other_reference["comparison"] == "numerically_compatible"
    assert other_reference["coordinate_changed_bits"] == 1


def test_rank_thresholds_and_scoped_failure():
    assert rank_info(np.diag([1., 1e-10]))["status"] == "compatible_rank_one"
    assert rank_info(np.diag([1., 1e-8]))["status"] == "unresolved"
    assert rank_info(np.diag([1., 1e-6]))["status"] == "resolved_incompatibility"
    assert rank_info(np.ones((3, 3)), False)["status"] == "unresolved"
    assert rank_info(np.zeros((3, 3)))["ratio"] is None


def test_rotor_rate_rank_does_not_depend_on_the_bound_verdict():
    rows = {(e, i): rotor_observation("different", e, .25, i)
            for e in EPSILONS for i in range(3)}
    rows[.25, 0]["success"] = False  # A bound failure does not alter a measured rate.
    assert rotor_rate_rank(rows)["status"] == "resolved_incompatibility"


def _verifier():
    path = (Path(__file__).resolve().parents[1]
            /"directions/d5-subsystems/clock-agreement/verify.py")
    return runpy.run_path(str(path))


@pytest.mark.parametrize(("payload", "message"),
                         [("key,value\na,1\n", "missing"),
                          ("key,value\na,1\na,2\n", "duplicate")])
def test_verifier_rejects_bad_inventory(tmp_path, payload, message):
    p = tmp_path/"example.csv"
    p.write_text(payload, encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        _verifier()["load"](p, lambda row: row["key"], {"a", "b"}, ("key", "value"))


def test_verifier_rejects_nonfinite_or_tampered_frequencies():
    methods = _verifier()
    with pytest.raises(ValueError, match="must be finite"):
        methods["close"]({"omega": "nan"}, "omega", 1., 1e-10)
    with pytest.raises(ValueError, match="differs from independent"):
        methods["close"]({"omega": "1.001"}, "omega", 1., 1e-10)


def test_verifier_rejects_unsupported_rank_verdict(tmp_path):
    checker = _verifier()
    matrix = [[1., 1., 1.]]*4
    expected = dict(rank_info(matrix), matrix=matrix)
    row = dict(family="rotor", variant="common", reading="identity", mode="path",
               n_conditions=4, n_clocks=3, ratio=expected["ratio"],
               status="incompatible", reason="contrary to the ratio")
    row.update({f"condition_{i}": e for i, e in enumerate((0., .01, .1, .25))})
    row.update({f"rate_{i}{j}": 1. for i in range(4) for j in range(3)})
    row.update({f"sigma{i}": value
                for i, value in enumerate(expected["singular_values"], start=1)})
    path = tmp_path/"ranks.csv"
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, checker["RANK_FIELDS"])
        writer.writeheader()
        writer.writerow(row)
    with pytest.raises(ValueError, match="unsupported rank decision"):
        checker["ranks_table"](path, {"common": expected}, {})
