import csv
import subprocess

import pytest

from paradoxes.P15 import model, run

RESULTS = run.RESULTS
ROOT = run.Path(__file__).resolve().parents[2]


def decisions():
    with open(RESULTS / "decisions.csv", encoding="utf-8", newline="") as handle:
        return {r["decision"]: r for r in csv.DictReader(handle)}


def test_protocol_was_committed_before_any_result():
    def first_commit(path):
        out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ct", "--", path], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout.split()
        return int(out[-1]) if out else None

    protocol = first_commit("paradoxes/P15/protocol.md")
    if protocol is None:
        pytest.skip("no git history")
    for name in ("decisions.csv", "e1b_interface.csv", "e2_grid.csv", "e3_echo.csv"):
        added = first_commit(f"paradoxes/P15/results/{name}")
        assert added is None or protocol <= added


def test_reversal_is_the_walk_with_the_rest_phase_reversed():
    assert max(model.reversal_defect(t) for t in run.E1A_THETAS) <= run.E1A_LIMIT


def test_interface_formulas_at_one_new_case():
    omega = model.band_omega(0.4, 0.5)
    v = model.p01.group_velocity(omega, 0.4)
    assert abs(model.interface(omega, 0.4, -0.4)[0] - model.formula_flip(v)) <= run.FORMULA_LIMIT
    assert abs(model.interface(omega, 0.4, 0.0)[0] - model.formula_zero(v)) <= run.FORMULA_LIMIT


def test_lloyd_weight_by_projection_equals_partial_trace():
    for a, d, delta in run.E2_EXPLICIT_CASES:
        u = model.circuit(a * 3.141592653589793, d, delta)
        assert abs(model.lloyd_amplitude_explicit(u, 2 * d) - model.lloyd_amplitude_operator(u, 2 * d)[:, 0]).max() <= 1e-12


def test_grandfather_circuit_without_clock():
    import math
    u = model.circuit(math.pi, 1, 0)
    assert model.lloyd_weight(u, 2)[0] <= 1e-12
    assert abs(model.kill_probability_d(u, model.np.eye(2) / 2, 2) - 1) <= 1e-9


def test_tape_density_matrix_equals_enumeration():
    for theta in run.E3_ENUMERATION_THETAS:
        assert abs(model.echo_tape_dense(2, 8, theta) - model.echo_tape_enumeration(2, 8, theta)) <= 1e-12


def test_decisions_recorded_and_controls_pass():
    d = decisions()
    for name, row in d.items():
        if name.startswith(("E1a", "E1b_flux", "E1b_methods", "E2_C", "E3_C")):
            assert row["passed"] == "1", name


def test_echo_does_not_depend_on_the_ring_size():
    with open(RESULTS / "grid_check.csv", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    for theta in ("0.1", "0.3", "0.5", "0.9"):
        for k in ("4", "16"):
            ms = [float(r["M"]) for r in rows if r["theta"] == theta and r["k"] == k]
            assert len(ms) == 3 and max(ms) - min(ms) <= 1e-12
    by_theta = {r["theta"]: float(r["M"]) for r in rows if r["ring"] == "600" and r["k"] == "4"}
    assert by_theta["0.1"] > 10 * by_theta["0.9"]  # the dependence on theta is not a grid effect


def test_step_to_zero_rest_phase_is_the_boundary_condition_of_the_absorber():
    with open(RESULTS / "same_condition.csv", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 20
    assert max(float(r["dev_amplitude_zero"]) for r in rows) <= 1e-12
    assert max(float(r["d_site_minus1_zero"]) for r in rows) <= 1e-12
    assert min(float(r["dev_amplitude_flip"]) for r in rows) >= 0.05  # the step to -theta is another condition
    assert min(float(r["d_site_minus1_flip"]) for r in rows) >= 0.05
