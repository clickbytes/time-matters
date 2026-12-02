import csv
import math

import numpy as np
import pytest

from hrcm import composite_fall as cf
from hrcm.contact_pair import trace_band

CASE_A = ((.2, .4), np.pi/3)


@pytest.fixture(scope="module")
def saved():
    with open(cf.CSV_PATH, newline="") as handle:
        return list(csv.DictReader(handle))


def cases(saved, variant):
    return [r for r in saved if r["row"] == "case" and r["variant"] == variant]


def test_single_carrier_control_reproduces_weight_theta_and_inertia_cot_theta():
    for theta in (.2, .4, .7):
        r = cf.carrier_analysis(theta)
        assert r["w0"] == pytest.approx(theta, abs=1e-12)
        assert r["v0"] == pytest.approx(0, abs=1e-12)
        assert r["W"] == pytest.approx(theta, abs=1e-12)
        assert r["J"] == pytest.approx(1/math.tan(theta), rel=1e-12)
        assert r["F"] == pytest.approx(theta/math.tan(theta), rel=1e-12)


def test_free_pair_control_adds_weights_and_quarter_inverse_inertias():
    for gaps in ((.2, .2), (.2, .4)):
        r = cf.free_pair_analysis(16, gaps)
        assert r["w0"] == pytest.approx(sum(gaps), abs=1e-12)
        assert r["W"] == pytest.approx(sum(gaps), abs=1e-12)
        assert r["J"] == pytest.approx(r["J_expected"], rel=1e-11)
        assert r["v0"] == pytest.approx(0, abs=1e-12)


def test_single_carrier_red_shift_exponent_is_one():
    assert cf.carrier_analysis(.4)["E"] == pytest.approx(1, abs=1e-8)


def test_exact_derivatives_agree_with_finite_differences_at_two_steps():
    gaps, phi = CASE_A
    r = cf.analyse_pair(32, gaps, phi)
    for a, b in zip(r["j_fd"], (r["j"], r["j"])):
        assert a == pytest.approx(b, rel=2e-3)
    for v in "AB":
        for step_value in r[f"W_{v}_fd"]:
            assert step_value == pytest.approx(r[f"W_{v}"], abs=1e-6)
        assert r[f"u_fd_F_{v}"] < 5e-3
    # the module's internal response is the mean of the two gap derivatives, and agrees with trace_band
    psi, sign = cf.rest_sign(32, gaps, phi)
    ex = cf.pair_solution(32, 0., gaps, phi, psi, sign)
    assert ex["response"] == pytest.approx((ex["d1"]+ex["d2"])/2, abs=1e-12)
    assert ex["response"] == pytest.approx(abs(trace_band(32, gaps, phi, (0.,))[0]["rate"]), abs=1e-12)
    assert ex["v"] == pytest.approx(0, abs=1e-10)


def test_fall_factors_do_not_change_when_the_sign_of_the_phase_is_flipped():
    gaps, phi = CASE_A
    a, b = cf.analyse_pair(16, gaps, phi), cf.analyse_pair(16, gaps, phi, sign_flip=-1.)
    for key in ("F_A", "F_B", "E_A", "E_B", "w0"):
        assert a[key] == pytest.approx(b[key], abs=1e-12)
    # W and J change sign together under the flip, so their product is unchanged
    assert b["W_A"] == pytest.approx(-a["W_A"], abs=1e-12)
    assert b["j"] == pytest.approx(-a["j"], abs=1e-9)


def test_saved_results_are_reproduced_on_small_rings_and_on_ring_64(saved):
    saved_rings = {(r["gap1"], r["gap2"], r["contact"], r["variant"], r["ring"]): r
                   for r in saved if r["row"] == "ring"}
    for gaps, phi in ((CASE_A), ((.2, .2), -np.pi/2), ((.2, .2), np.pi/3), ((.2, .4), np.pi/2)):
        for size in (16, 32):
            r = cf.analyse_pair(size, gaps, phi)
            for v in "AB":
                row = saved_rings[(repr(gaps[0]), repr(gaps[1]), repr(float(phi)), v, str(size))]
                assert float(row["F"]) == pytest.approx(r[f"F_{v}"], abs=1e-12)
                assert float(row["E"]) == pytest.approx(r[f"E_{v}"], abs=1e-9)
                assert float(row["w0"]) == pytest.approx(r["w0"], abs=1e-12)
    r = cf.analyse_pair(64, *CASE_A)
    row = saved_rings[("0.2", "0.4", repr(float(np.pi/3)), "A", "64")]
    assert float(row["F"]) == pytest.approx(r["F_A"], abs=1e-12)


def test_every_case_is_eligible_and_the_rings_agree(saved):
    assert len(cases(saved, "A")) == len(cases(saved, "B")) == 8
    for gaps, phi in cf.CASES:
        ok, margin, radius = cf.eligibility(gaps, phi)
        assert ok and margin > 0 and radius >= .4
    for r in saved:
        if r["row"] == "case":
            assert r["eligible"] == "True"
            assert float(r["u_ring"]) < 1e-5


def test_decision_per_case_is_neither_reading_for_both_variants(saved):
    for v in "AB":
        for r in cases(saved, v):
            gaps = (float(r["gap1"]), float(r["gap2"]))
            refs = cf.references(gaps, float(r["w0"]))
            assert float(r["F_i"]) == pytest.approx(refs["i"], abs=1e-12)
            assert float(r["F_ii"]) == pytest.approx(refs["ii"], abs=1e-12)
            fits, outcome = cf.decide(float(r["F"]), float(r["u"]), refs)
            assert (fits, outcome) == ([], "neither") and r["outcome"] == "neither"
            # F is far outside the tolerance of every reading, not a marginal miss
            assert min(abs(float(r["F"])-x) for x in refs.values()) > 10*max(3*float(r["u"]), cf.FLOOR)
    overall = {r["variant"]: r["outcome"] for r in saved if r["row"] == "overall"}
    assert overall == {"A": "none supported", "B": "none supported"}


def test_decision_rule_logic_on_constructed_values():
    refs = {"i": .99, "i'": .95, "ii": .985}
    assert cf.decide(.95, 1e-6, refs) == (["i'"], "i'")
    assert cf.decide(.987, 2e-3, refs)[1] == "ambiguous"
    assert cf.decide(.7, 1e-3, refs) == ([], "neither")
    assert cf.overall(["i", "i"]) == "i"
    assert cf.overall(["i", "ii"]) == "none supported"
    assert cf.overall(["neither", "neither"]) == "none supported"


def test_red_shift_exponent_of_the_pair_deviates_from_one(saved):
    for v in "AB":
        for r in cases(saved, v):
            assert r["E_met"] == "False"
            assert abs(float(r["E"])-1) > 10*max(3*float(r["u_E"]), cf.FLOOR)
    # contact sign does not matter (conjugation, reflection), within numerical error
    a = {(r["gap1"], r["gap2"], round(abs(float(r["contact"])), 6), r["variant"]): [] for r in saved if r["row"] == "case"}
    for r in cases(saved, "A") + cases(saved, "B"):
        a[(r["gap1"], r["gap2"], round(abs(float(r["contact"])), 6), r["variant"])].append(float(r["E"]))
    for pair in a.values():
        assert pair[0] == pytest.approx(pair[1], abs=1e-5)


# ------------------------------------------- small step (protocol-scaling.md)
@pytest.fixture(scope="module")
def scaling():
    with open(cf.SCALING_PATH, newline="") as handle:
        rows = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(handle)]
    table = {}
    for row in rows:
        base = (round(row["gap1"]*row["inverse_lambda"], 9), round(row["gap2"]*row["inverse_lambda"], 9))
        table[int(row["inverse_lambda"]), base, round(row["contact"], 6), int(row["ring"])] = row
    return table


def large_ring(scaling, inverse_lambda, gaps, phi):
    return scaling[inverse_lambda, gaps, round(phi, 6), cf.scaling_rings(inverse_lambda)[1]]


def test_small_step_points_are_reproduced_on_the_rings_of_64_sites(scaling):
    for inverse_lambda in (1, 2):
        for gaps, phi in cf.SCALING_CASES:
            point = cf.small_step_point(64, inverse_lambda, gaps, phi)
            saved_row = scaling[inverse_lambda, gaps, round(phi, 6), 64]
            for key in ("w0", "W_A", "W_B", "J", "F_A", "F_B", "E_A", "E_B", "F_i", "F_i_prime", "F_ii"):
                assert point[key] == pytest.approx(saved_row[key], rel=1e-7, abs=1e-9), (inverse_lambda, key)


def test_fall_deviation_of_the_pair_is_of_first_order_in_the_step_when_the_contact_phase_is_fixed(scaling):
    for gaps, phi in cf.SCALING_CASES:
        deviation = [1 - large_ring(scaling, inv, gaps, phi)["F_A"] for inv in (1, 2, 4, 8)]
        assert deviation[0] > deviation[1] > deviation[2] > deviation[3] > 0
        # Halving the gaps halves the deviation: first order, not the second order of one carrier.
        assert cf.scaling_order(deviation[2], deviation[3]) == pytest.approx(1.0, abs=0.07)
        assert cf.scaling_order(deviation[1], deviation[2]) == pytest.approx(1.0, abs=0.1)
        # The frozen threshold of 0.02 at lambda = 1/8 is not met: it was set expecting second order.
        assert 0.03 < deviation[3] < 0.06
        # Every reading of D1-073 predicts a deviation at least twenty times smaller at lambda = 1/8.
        fine = large_ring(scaling, 8, gaps, phi)
        assert max(1 - fine[key] for key in ("F_i", "F_i_prime", "F_ii")) < deviation[3]/20
        # Weight and inertia approach the rest phase separately, each with about half of the deviation.
        assert fine["W_A"]/fine["w0"] == pytest.approx(1 - deviation[3]/2, abs=0.004)
        assert fine["J"]*fine["w0"] == pytest.approx(1 - deviation[3]/2, abs=0.004)


def test_red_shift_of_the_pair_approaches_the_universal_one_at_first_order(scaling):
    for gaps, phi in cf.SCALING_CASES:
        deviation = [1 - large_ring(scaling, inv, gaps, phi)["E_A"] for inv in (2, 4, 8)]
        assert deviation[0] > deviation[1] > deviation[2] > 0.03
        assert 0.75 < cf.scaling_order(deviation[1], deviation[2]) < 1.1
        assert deviation[2] < 0.08


def test_scaling_the_contact_phase_with_the_field_does_not_restore_free_fall(scaling):
    for gaps, phi in cf.SCALING_CASES:
        fine = large_ring(scaling, 8, gaps, phi)
        assert abs(fine["F_B"] - 1) > 0.5
        assert abs(fine["E_B"] - 1) > 0.8


def test_rest_phase_of_the_equal_pair_tends_to_the_sum_of_gaps_times_the_sine_of_half_the_contact_phase(scaling):
    for phi in (np.pi/3, np.pi/2):
        ratio = [large_ring(scaling, inv, (.2, .2), phi)["w0"]*inv/(.4*math.sin(phi/2)) for inv in (1, 2, 4, 8)]
        assert ratio[0] < ratio[1] < ratio[2] < ratio[3] < 1
        assert ratio[3] == pytest.approx(1, abs=0.025)


def test_rings_of_the_small_step_points_agree_to_a_few_parts_in_a_thousand(scaling):
    worst = 0.
    for inverse_lambda in (1, 2, 4, 8):
        for gaps, phi in cf.SCALING_CASES:
            small, large = (scaling[inverse_lambda, gaps, round(phi, 6), ring] for ring in cf.scaling_rings(inverse_lambda))
            worst = max(worst, abs(small["F_A"] - large["F_A"]))
    # Above the 1e-3 of the addendum for the equal pair at pi/2, and far below the deviations of 0.03 to 0.4.
    assert 1e-3 < worst < 4e-3


def test_first_order_deviation_of_atoms_would_bound_the_step_near_the_planck_scale():
    from scipy import constants as sc
    step = cf.first_order_step_illustration()
    assert step == pytest.approx(3.50e-41, rel=5e-3)
    planck_time = math.sqrt(sc.hbar*sc.G/sc.c**5)
    assert 500 < step/planck_time < 800
