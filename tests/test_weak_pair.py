import csv
import math

import numpy as np
import pytest

from hrcm import composite_fall as cf
from hrcm import contact_pair as cp
from hrcm import weak_pair as wp


@pytest.fixture(scope="module")
def saved():
    with open(wp.CSV_PATH, newline="") as handle:
        return list(csv.DictReader(handle))


def test_sparse_operator_equals_the_dense_module_operator():
    for k in (0., .13):
        dense = cp.operator(32, k, (.2, .4), np.pi/3)
        assert abs(wp.operator(32, k, (.2, .4), np.pi/3).toarray()-dense).max() < 1e-14


def test_sparse_path_reproduces_the_dense_derivatives_of_a_deeply_bound_state():
    gaps, phi = (.2, .4), np.pi/3
    psi, sign = cf.rest_sign(32, gaps, phi)
    ex = cf.pair_solution(32, 0., gaps, phi, psi, sign)
    u = wp.operator(32, 0., gaps, phi)
    lam0 = np.exp(-1j*ex["w"])
    vals, vecs = wp.nearest(u, lam0*np.exp(-1e-3j), 3, reference=psi)
    first = [wp.phase_derivative(vals[0], vecs[:, 0], d) for d in wp.derivative_operators(u, 32)]
    for got, key in zip(first, ("d1", "d2", "dphi", "response"), strict=True):
        assert got == pytest.approx(ex[key], abs=1e-8)
    h = .01*ex["w"]
    w = [float(-np.angle(wp.solve_at(32, s*h, gaps, phi, vals[0], vecs[:, 0], 1e-3)[1])) for s in (-1, 1)]
    assert (w[0]+w[1]-2*ex["w"])/h**2 == pytest.approx(ex["j"], rel=1e-4)


def test_free_pair_control_gives_summed_weight_and_inverse_inertia():
    gaps = (.2, .4)
    u = wp.operator(32, 0., gaps, 0.)
    lam0 = np.exp(-1j*sum(gaps))
    vals, vecs = wp.nearest(u, lam0*np.exp(-1e-3j), 3, reference=np.ones(128)/math.sqrt(128))
    d1, d2, _, _ = (wp.phase_derivative(vals[0], vecs[:, 0], d) for d in wp.derivative_operators(u, 32))
    assert gaps[0]*d1 + gaps[1]*d2 == pytest.approx(sum(gaps), abs=1e-9)
    h = .01*sum(gaps)
    w = [float(-np.angle(wp.solve_at(32, s*h, gaps, 0., vals[0], vecs[:, 0], 1e-3)[1])) for s in (-1, 1)]
    expected = (1/math.tan(gaps[0])+1/math.tan(gaps[1]))/4
    assert (w[0]+w[1]-2*sum(gaps))/h**2 == pytest.approx(expected, rel=1e-4)


def test_weak_state_lies_just_below_the_threshold_and_is_localized_on_a_converged_ring():
    gaps, phi = (.05, .1), -.2
    size, state = wp.ring_for(gaps, phi)
    assert size in (1024, 2048, 4096)
    assert 0 < sum(gaps)-state["w"] < .05*sum(gaps)
    assert state["tail"] <= 1e-6
    bigger = wp.weak_state(2*size, gaps, phi, state)
    assert bigger["w"] == pytest.approx(state["w"], abs=1e-9)


def test_decision_rule_logic_on_constructed_values():
    assert wp.classify_order(wp.order(.08, .04)) == "first order"
    assert wp.classify_order(wp.order(.08, .02)) == "second order"
    assert wp.classify_order(wp.order(.08, .06)) == "unresolved"
    assert wp.classify_order(wp.order(.08, -.02)) == "unresolved"
    assert wp.slope(.1, .01, .2, .04) == pytest.approx(2)


def rows_of(saved, kind):
    return [r for r in saved if r["row"] == kind]


def test_saved_table_has_both_rings_converged_and_the_primary_sign_has_the_smaller_binding(saved):
    ring1, ring2 = rows_of(saved, "ring_N1"), rows_of(saved, "ring_2N1")
    assert len(ring1) == len(ring2) > 0
    for a, b in zip(ring1, ring2, strict=True):
        assert int(b["ring"]) == 2*int(a["ring"])
        assert float(b["tail"]) <= 1e-6
        assert abs(float(a["w0"])-float(b["w0"])) < 1e-8
    keyed = {}
    for r in ring2:
        keyed.setdefault((r["family"], r["inverse_lambda"], abs(float(r["phi"]))), []).append(r)
    for group in keyed.values():
        primary = [r for r in group if r["primary"] == "True"]
        assert len(primary) == 1
        assert float(primary[0]["eps"]) == min(float(r["eps"]) for r in group)


def test_a_cheap_point_is_reproduced_from_the_saved_table(saved):
    row = next(r for r in rows_of(saved, "ring_2N1")
               if r["family"] == "0.2:0.4" and r["inverse_lambda"] == "1" and float(r["phi"]) == -.2)
    first, second = wp.case((.2, .4), -.2)
    assert second["size"] == int(row["ring"])
    assert second["F_A"] == pytest.approx(float(row["F_A"]), abs=1e-9)
    assert second["E_A"] == pytest.approx(float(row["E_A"]), abs=1e-9)
    assert second["F_ii"] == pytest.approx(float(row["F_ii"]), abs=1e-12)


def notes(saved, kind, key=None):
    return [r["note"] for r in rows_of(saved, kind) if key is None or r["note"].startswith(key)]


def test_order_in_lambda_of_the_fall_deviation_is_first_order_at_every_phi(saved):
    orders = rows_of(saved, "order")
    assert len(orders) == 12
    for r in orders:
        if r["note"].startswith(("1-F_A", "F_ii-F_A")):
            assert r["note"].endswith("first order"), r["note"]
        else:
            assert r["note"].endswith("unresolved"), r["note"]


def test_first_order_coefficient_vanishes_like_the_contact_phase_and_not_like_the_binding_fraction(saved):
    text = {n.split(": ", 1)[0]: n.split(": ", 1)[1] for n in notes(saved, "rule_b_c")}
    assert text["vanishes"] == "True" and text["monotone"] == "True"
    assert text["class"] == "like |phi|"
    assert .9 < float(text["s_phi"]) < 1.1
    assert .5 < float(text["s_f"]) < .7
    assert text["c_holds"] == "False"


def test_reading_ii_is_not_the_weak_binding_limit_at_phi_02(saved):
    rows = {r["inverse_lambda"]: r for r in rows_of(saved, "ring_2N1")
            if r["primary"] == "True" and abs(float(r["phi"])+.2) < 1e-12 and r["family"] == "0.2:0.4"}
    assert set(rows) == {"1", "2", "4", "8"}
    for r in rows.values():
        gap = abs(float(r["F_A"])-float(r["F_ii"]))
        assert gap > .2*(1-float(r["F_ii"]))+3*float(r["u_F"])


def test_red_shift_deviation_follows_the_binding_fraction_and_not_the_step(saved):
    rows = [r for r in rows_of(saved, "ring_2N1") if r["primary"] == "True" and r["inverse_lambda"] == "8"]
    for r in rows:
        assert 0 < float(r["one_minus_E_A"]) < float(r["fraction"])


def test_hypothetical_form_is_supported_by_the_table_with_exponent_about_one_half(saved):
    fits = {r["inverse_lambda"]: eval(r["note"]) for r in rows_of(saved, "fit")}
    for inv in ("4", "8"):
        assert fits[inv]["points"] == 4 and fits[inv]["rms"] < .1
        assert .5 < fits[inv]["s"] < .6
    assert abs(fits["4"]["s"]-fits["8"]["s"]) < .2


def test_state_is_connected_to_the_threshold(saved):
    verdict = eval(notes(saved, "connect_verdict")[0])
    assert verdict["passed"] and verdict["all_same"] and verdict["monotone"]
    eps = [float(r["eps"]) for r in rows_of(saved, "connect")]
    assert eps == sorted(eps) and eps[0] < 1e-3


# --------------------------------------------- a field that scales the whole step (D1-102)
def test_a_field_that_scales_the_whole_step_gives_a_universal_red_shift_and_the_fall_factor_w0_j():
    import sympy as sp
    x, k = sp.symbols("x k", real=True)
    b, w = sp.Function("b")(x), sp.Function("w")(k)
    hamiltonian = b*w  # ray limit of the step U^b(x): every phase of the pair is multiplied by b
    velocity = sp.diff(hamiltonian, k)
    force = -sp.diff(hamiltonian, x)
    acceleration = sp.diff(velocity, k)*force  # from rest, d/dt of dH/dk
    at_rest = {sp.Derivative(w, k).subs(k, 0): 0}
    general_relativity = -b*sp.diff(b, x)  # static metric N^2 dt^2 - dx^2, body at rest, N = b
    ratio = sp.simplify((acceleration/general_relativity).subs(k, 0))
    w0, j = w.subs(k, 0), sp.diff(w, k, 2).subs(k, 0)
    assert sp.simplify(ratio - w0*j) == 0
    # The rate of a carried process is b times its rate without the field, for every state.
    assert sp.simplify(sp.diff(hamiltonian, w) - b) == 0
    # A gapless excitation w = |k| moves at the speed b, the coordinate speed of light of that metric.
    assert sp.simplify(sp.diff(b*k, k) - b) == 0


def test_inertia_of_the_weakly_bound_pair_differs_from_its_rest_phase_at_first_order(saved):
    rows = [r for r in saved if r["row"] == "ring_2N1" and r["primary"] == "True"]
    table = {(int(r["inverse_lambda"]), float(r["phi"])): r for r in rows}

    def excess(inverse_lambda, phi):
        r = table[inverse_lambda, phi]
        w0 = float(r["w0"])
        return (1 - float(r["J_w0"])) - (1 - w0/math.tan(w0))  # beyond one carrier of the same rest phase

    # At lambda = 1/8 the product of rest phase and inverse inertia falls short of one carrier at every phase.
    values = [excess(8, phi) for phi in (-0.1, -0.2, -0.4, -0.8)]
    assert all(v > 0 for v in values) and values == sorted(values)
    assert values[0] == pytest.approx(0.0012, abs=1e-4) and values[3] == pytest.approx(0.0129, abs=2e-4)
    # For the two stronger bindings the excess halves with the step: first order.
    for phi in (-0.4, -0.8):
        assert 0.85 < math.log2(excess(4, phi)/excess(8, phi)) < 1.1
    # For the weaker ones the excess still rises before it falls: the asymptotic regime is not reached.
    assert excess(4, -0.1) < excess(8, -0.1)
    assert math.log2(excess(4, -0.2)/excess(8, -0.2)) < 0.8
