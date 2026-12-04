"""The saved study fails its frozen acceptance contract, reproducibly."""
import csv
from pathlib import Path

ROOT = Path(__file__).parents[1] / "directions/d1-duration/ranged-pair"


def rows(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def test_frozen_inventory_and_literal_execution_limits():
    primary = rows("results.csv")
    assert {(float(r["lambda"]), int(r["R"]), int(r["N"])) for r in primary} == {
        (1/inv, radius, n*inv) for inv in (1, 2, 4, 8, 16, 32)
        for radius in (8, 16) for n in (256, 512)}
    assert len(primary) == 24
    failed = {8: 0, 16: 0}
    for r in primary:
        assert r["status"] == "unresolved"
        assert r["u_Q_certified"] == r["u_E0_certified"] == ""
        bad = False
        for p in (0., -.0025, -.005, -.01, .0025, .005, .01):
            prefix = f"P{p:+g}_"
            violation = float(r[prefix+"eta"]) > min(1e-10, float(r[prefix+"delta_observed"])/100)
            assert (r[prefix+"tail_observed_ok"] == "False") == violation
            bad |= violation
        failed[int(r["R"])] += bad
    assert failed == {8: 11, 16: 6}
    continuum = rows("continuum.csv")
    assert len(continuum) == 36
    fine_rest = [r for r in continuum if float(r["momentum"]) == 0
                 and float(r["integration_tol"]) == 1e-12]
    assert len(fine_rest) == 2
    assert all(float(r["q_total_empirical"]) > 1e-7 for r in fine_rest)
    assert all(r["status"] == "unresolved" for r in continuum)


def test_independent_discrete_agreement_does_not_promote_failed_cases():
    primary, replica = rows("results.csv"), rows("replication.csv")
    assert {(int(r["inverse_lambda"]), int(r["range"])) for r in replica} == {
        (inv, radius) for inv in (1, 8, 16, 32) for radius in (8, 16)}
    assert len(replica) == 8
    for r in replica:
        inv, radius = int(r["inverse_lambda"]), int(r["range"])
        p = next(p for p in primary if float(p["lambda"]) == 1/inv
                 and int(p["R"]) == radius and int(p["N"]) == 512*inv)
        assert abs(float(p["Q_exploratory"])-float(r["Q"])) <= 2e-7
        assert abs(float(p["E0"])-float(r["E0"])) <= 1e-8
        assert r["status"] == "unresolved"
    decisions = rows("decisions.csv")
    assert len(decisions) == 2
    for r in decisions:
        assert r["discrete_agreement"] == "True"
        assert r["status"] == r["relativistic_order"] == r["discretization_order"] == r["continuum_offset"] == "unresolved"
