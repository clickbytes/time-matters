"""Results reported in the archive of 0.36-0.67, recomputed from their definitions.

The reported numbers are quoted from docs/HRCM_0_36-0_65_pelne_archiwum_prac.md
and docs/HRCM_0_1-0_67_kompletny_kontekst_badawczy.md. Nothing here runs the
archive's own scripts.
"""

import itertools
import math
from fractions import Fraction as F

import numpy as np
import pytest
import sympy as sp

from hrcm import archive_checks as ac

# --- 0.37 ---------------------------------------------------------------------------------

ORDER = [("A", "C"), ("B", "D"), ("C", "D"), ("C", "E")]
QUBITS = {"A": (0,), "B": (2,), "C": (0, 1, 3), "D": (1, 2), "E": (3,)}


def test_orders_allowed_by_a_partial_order_give_one_operator():
    allowed = ac.linear_extensions("ABCDE", ORDER)
    relaxed = ac.linear_extensions("ABCDE", [r for r in ORDER if r != ("C", "D")])
    assert (len(allowed), len(relaxed)) == (7, 10)
    # operations that the order leaves unrelated act on different qubits
    for a, b in itertools.combinations("ABCDE", 2):
        related = any({a, b} == {x, y} for x, y in ORDER) or {a, b} in ({"A", "D"}, {"A", "E"})
        assert related or not set(QUBITS[a]) & set(QUBITS[b])
    operators = {name: ac.embedded_unitary(q, 4, seed) for seed, (name, q) in enumerate(QUBITS.items())}
    reference = ac.product_in_order(allowed[0], operators)
    assert max(np.abs(ac.product_in_order(o, operators) - reference).max() for o in allowed) < 1e-12
    extra = [o for o in relaxed if o not in allowed]
    assert len(extra) == 3
    assert min(np.abs(ac.product_in_order(o, operators) - reference).max() for o in extra) > 1e-2


# --- 0.42, 0.47 ---------------------------------------------------------------------------


def test_twelve_of_256_two_party_processes_are_consistent():
    found = ac.two_party_processes()
    assert len(found) == 12
    kinds = {"none": 0, "A to B": 0, "B to A": 0}
    for table in found:
        own_a = any(table[b][0] != table[2 + b][0] for b in (0, 1))
        own_b = any(table[2 * a][1] != table[2 * a + 1][1] for a in (0, 1))
        a_from_b = any(table[2 * a][0] != table[2 * a + 1][0] for a in (0, 1))
        b_from_a = any(table[b][1] != table[2 + b][1] for b in (0, 1))
        assert not own_a and not own_b and not (a_from_b and b_from_a)
        kinds["B to A" if a_from_b else "A to B" if b_from_a else "none"] += 1
    assert kinds == {"none": 4, "A to B": 4, "B to A": 4}


def test_three_parties_without_an_order_have_one_solution_for_every_operation():
    operations = list(itertools.product(ac.BIT_MAPS, repeat=3))
    assert [ac.fixed_points(ac.loop_process, ops) for ops in operations] == [1] * 64
    assert ac.fixed_point_histogram(ac.loop_process, ac.BIT_MAPS, 3, 2) == {1: 64}
    # every input depends on the outputs of both other parties
    for party in range(3):
        for other in set(range(3)) - {party}:
            changes = []
            for outputs in itertools.product((0, 1), repeat=3):
                flipped = list(outputs)
                flipped[other] ^= 1
                changes.append(ac.loop_process(outputs)[party] != ac.loop_process(tuple(flipped))[party])
            assert any(changes)


def test_two_copies_of_a_consistent_process_need_not_be_consistent():
    permutations = list(itertools.permutations(range(4)))
    joint = ac.two_copies(ac.loop_process)
    histogram = ac.fixed_point_histogram(joint, permutations, 3, 4)
    assert histogram == {1: 8490, 0: 2784, 2: 2370, 3: 126, 4: 54}
    assert sum(histogram.values()) - histogram[1] == 5334
    assert ac.fixed_point_histogram(joint, ac.separate_maps(), 3, 4) == {1: 4096}
    assert ac.fixed_point_histogram(ac.two_copies(ac.ordered_process), permutations, 3, 4) == {1: 13824}
    # the count taken from a table is the plain definition
    sample = permutations[::5]
    plain = {}
    for ops in itertools.product(sample, repeat=3):
        count = ac.fixed_points(joint, ops, 4)
        plain[count] = plain.get(count, 0) + 1
    assert plain == ac.fixed_point_histogram(joint, sample, 3, 4) and len(plain) > 1


# --- 0.45, 0.50 ---------------------------------------------------------------------------

WEAK = [[F(2, 25), F(8, 25), 0], [F(8, 25), F(2, 25), 0], [0, 0, F(1, 5)]]
STRONG = [[F(7, 10), F(-1, 5)], [F(-1, 5), F(7, 10)]]


def test_third_order_interference_vanishes_for_a_quadratic_measure():
    rng = np.random.default_rng(45)
    for _ in range(20):
        m = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        assert abs(ac.third_order_interference((m + m.conj().T).tolist())) < 1e-12
    amplitudes = np.exp(2j * np.pi * np.arange(3) / 3) / 3
    for overlap in (0, 0.25, 0.5, 0.75, 1):
        gram = (1 - overlap) * np.eye(3) + overlap * np.ones((3, 3))
        functional = amplitudes.conj()[:, None] * gram * amplitudes[None, :]
        assert ac.event_measure(functional, (0, 1, 2)).real == pytest.approx((1 - overlap) / 3)
        assert abs(ac.third_order_interference(functional)) < 1e-12
        spectrum = sorted(np.linalg.eigvalsh(gram / 3))
        assert spectrum == pytest.approx([(1 - overlap) / 3] * 2 + [(1 + 2 * overlap) / 3])


def test_a_positive_measure_can_turn_negative_when_systems_are_composed():
    measures = ac.event_measures(WEAK)
    assert len(measures) == 8 and min(measures.values()) >= 0 and measures[(0, 1, 2)] == 1
    assert ac.third_order_interference(WEAK) == 0
    assert min(np.linalg.eigvalsh(np.array(WEAK, dtype=float))) == pytest.approx(-0.24)
    assert min(np.linalg.eigvalsh(np.array(STRONG, dtype=float))) == pytest.approx(0.5)
    joint = ac.event_measures(ac.product_functional(WEAK, STRONG))
    negative = {event: value for event, value in joint.items() if value < 0}
    # index 2 * history + bit: (A, 0) with (B, 1), and (A, 1) with (B, 0)
    assert len(joint) == 64 and negative == {(0, 3): F(-2, 125), (1, 2): F(-2, 125)}
    assert min(ac.event_measures(ac.product_functional(STRONG, STRONG)).values()) >= 0


# --- 0.51 ---------------------------------------------------------------------------------


@pytest.mark.parametrize("p", [0, 0.25, 0.5, 2 / 3, 0.75, 1.0])
def test_transposition_with_noise_is_completely_positive_from_two_thirds(p):
    values = np.linalg.eigvalsh(ac.choi_matrix(ac.transpose_with_noise(p)))
    assert values == pytest.approx(sorted([(3 * p - 2) / 4] + [(2 - p) / 4] * 3), abs=1e-12)
    assert (values[0] >= -1e-12) == (p >= 2 / 3)


def test_valid_channels_differ_in_what_they_signal():
    swap = np.eye(4)[[0, 2, 1, 3]]
    bell = np.zeros((4, 4))
    bell[np.ix_([0, 3], [0, 3])] = 0.5
    channels = [lambda r: r, lambda r: swap @ r @ swap.T, lambda r: bell * np.trace(r)]
    assert [ac.influence_on_second(c) for c in channels] == pytest.approx([0, 1, 0])


# --- 0.48 ---------------------------------------------------------------------------------


def test_pairs_alone_do_not_fix_the_dimension_of_an_order():
    assert ac.ordering_fraction(2) == pytest.approx(1 / 2)
    assert ac.ordering_fraction(4) == pytest.approx(1 / 10)
    order = np.zeros((20, 20), dtype=int)
    for low, high in [(i, 10 + j) for i in range(10) for j in range(10)][:19]:
        order[low, high] = 1
    pairs, triples = ac.chain_counts(order)
    assert (pairs, triples) == (19, 0)
    assert ac.dimension_from_pairs(pairs / math.comb(20, 2)) == pytest.approx(4.0, abs=1e-9)


# --- 0.49, 0.44, 0.59 ---------------------------------------------------------------------


def test_gauge_invariance_fixes_the_kinetic_term_of_a_tensor_field():
    (vector,) = ac.gauge_invariant_combinations([1, 0, 0, 0])
    assert list(vector / vector[0]) == [1, -2, 2, -1]
    momentum = sp.symbols("p0:4", real=True)
    terms, gauge = ac.tensor_kinetic_terms(momentum)
    kinetic = terms[0] - 2 * terms[1] + 2 * terms[2] - terms[3]
    assert (kinetic * gauge).applyfunc(sp.expand) == sp.zeros(10, 4)
    cases = {(1, 0, 0, 0): 0, (0, 0, 1, 0): 0, (2, 1, 1, 3): 0, (1, 0, 0, 1): 2, (5, 3, 4, 0): 2}
    assert {p: ac.physical_tensor_modes(p) for p in cases} == cases


def test_transversality_leaves_three_components_and_a_vanishing_trace_two():
    rng = np.random.default_rng(59)
    for _ in range(10):
        direction = rng.normal(size=3)
        assert ac.spatial_tensor_dimensions(direction) == (3, 2)
        assert ac.transverse_traceless_rank(direction) == 2


# --- 0.53 ---------------------------------------------------------------------------------


@pytest.mark.parametrize("g, count, weight", [(0.2, 0, 0.0), (0.5, 0, 0.0), (1.4, 1, 0.2316), (1.8, 2, 0.5536)])
def test_coupling_to_a_band_of_masses_creates_stable_states(g, count, weight):
    found, share = ac.isolated_states(3.5, 4.0, g)
    assert found == count and share == pytest.approx(weight, abs=5e-5)


def test_thresholds_of_the_stable_states():
    squares = (1.4, 1.6, 2.4, 2.6)
    assert [ac.isolated_states(3.5, 4.0, math.sqrt(g2), sites=2000)[0] for g2 in squares] == [0, 1, 1, 2]


# --- 0.54 ---------------------------------------------------------------------------------


def test_an_energy_cost_suppresses_violations_of_a_constraint_quadratically():
    reported = {0.5: 2.3298e-2, 1: 5.221e-3, 2: 1.264e-3, 4: 3.134e-4, 8: 7.818e-5}
    found = {penalty: ac.toric_code_violation(penalty, 0.1) for penalty in reported}
    for penalty, share in reported.items():
        assert found[penalty] == pytest.approx(share, rel=2e-4)
    assert found[4] / found[8] == pytest.approx(4, rel=0.01)
    assert ac.toric_code_violation(1, 0.0) == pytest.approx(0, abs=1e-12)


# --- 0.55 ---------------------------------------------------------------------------------


def test_records_do_not_keep_local_entropy_from_falling():
    stages = ac.copy_then_reset()
    assert [ac.register_entropy(s, [0]) for s in stages] == [1, 1, 0]
    assert [ac.register_entropy(s, [1, 2, 3, 4]) for s in stages] == [0, 1, 1]
    assert [ac.register_entropy(s, range(5)) for s in stages] == [1, 1, 1]
    initial, _, final = ac.recorded_choice_of_reset()
    assert ac.register_entropy(initial, [0]) == 1
    assert ac.register_entropy(final, [0]) == pytest.approx(0.811278, abs=5e-7)
    assert ac.register_entropy(final, range(5)) == 2
    # the records still fix the earlier value of S and the choice that was made
    assert all(e1 == e2 and r == c and s == e1 * (1 - c) for s, c, e1, e2, r in final)


def test_more_records_make_two_histories_easier_to_tell_apart():
    def success(overlap, fragments):
        one = np.zeros(2**fragments)
        one[0] = 1
        other = np.ones(1)
        for _ in range(fragments):
            other = np.kron(other, [overlap, math.sqrt(1 - overlap**2)])
        distance = 0.5 * np.abs(np.linalg.eigvalsh(np.outer(one, one) - np.outer(other, other))).sum()
        assert distance == pytest.approx(math.sqrt(1 - overlap ** (2 * fragments)))
        return (1 + distance) / 2

    assert success(0.8, 1) == pytest.approx(0.80)
    assert success(0.8, 8) == pytest.approx(0.9929, abs=5e-5)


# --- 0.57 ---------------------------------------------------------------------------------


def test_fluctuating_fields_disfavour_the_cube_among_graphs_of_degree_three():
    census = ac.cubic_census()
    connected = {key: count for key, count in census.items() if key[0] > 0}
    assert sum(census.values()) == 19355 and sum(connected.values()) == 19320
    assert {key: count for key, count in connected.items() if key[1]} == {(384, True): 840}
    reported = {0: 4.348e-2, 4: 3.249e-2, 8: 2.251e-2, 16: 8.22e-3, 32: 4.796e-4, 64: 7.72e-7}
    for fields, share in reported.items():
        assert ac.bipartite_share(census, fields) == pytest.approx(share, rel=1e-3)


# --- 0.59 ---------------------------------------------------------------------------------


def test_ground_states_of_square_ice():
    assert [ac.ice_ground_states(size) for size in range(2, 7)] == [18, 148, 2970, 143224, 16448400]


# --- 0.60 ---------------------------------------------------------------------------------


def test_created_excitations_depend_on_how_the_scale_changed():
    reported = {0.1: 0.04792882, 0.25: 0.02836042, 0.5: 0.00626146, 1.0: 0.00011823}
    for width, number in reported.items():
        assert ac.created_smooth(1, 1, width) == pytest.approx(number, abs=5e-9)
    assert ac.created_smooth(1, 1, 2.0) == pytest.approx(1.892e-8, rel=5e-4)
    assert ac.created_smooth(1, 1, 0.1) / ac.created_smooth(1, 1, 1.0) == pytest.approx(405, abs=1)
    for width in (0.1, 1.0):
        assert ac.created_integrated(1, 1, width) == pytest.approx(ac.created_smooth(1, 1, width), abs=2e-9)
    assert ac.created_integrated(1, 0, 0.1) == pytest.approx(0, abs=1e-12)


def test_two_sudden_changes_leave_a_number_set_by_the_waiting_phase():
    w_in, w_out = math.sqrt(2), math.sqrt(5)
    single = (w_out - w_in) ** 2 / (4 * w_in * w_out)
    assert 4 * single * (single + 1) == pytest.approx(9 / 40)
    for phase in np.linspace(0, 2 * np.pi, 81):
        expected = 4 * single * (single + 1) * math.sin(phase) ** 2
        assert ac.created_in_cycle(w_in, w_out, phase / w_out) == pytest.approx(expected, abs=1e-12)


# --- 0.66, 0.67 ---------------------------------------------------------------------------

# atomic masses in unified mass units, to the digits that the archive quotes or uses
MASS = {
    "H-1": 1.007825, "n": 1.008665, "He-4": 4.002602, "C-12": 12.0, "Fe-56": 55.934936,
    "Pb-208": 207.976652, "Ti-48": 47.947942, "Pt-195": 194.964792,
}
MEV_PER_UNIT = 931.494


def test_a_charge_per_atom_or_per_nucleon_breaks_universal_free_fall():
    atoms = [MASS["H-1"] / MASS[name] for name in ("He-4", "C-12", "Fe-56", "Pb-208")]
    assert atoms == pytest.approx([0.25179, 0.08399, 0.01802, 0.00485], abs=5e-6)
    assert round(MASS["Pb-208"] / MASS["H-1"]) == 206
    titanium, platinum = 48 / MASS["Ti-48"], 195 / MASS["Pt-195"]
    assert (titanium, platinum) == pytest.approx((1.001086, 1.000181), abs=5e-7)
    assert round(ac.eotvos_parameter(titanium, platinum) * 1e4, 2) == 9.05
    deficit = 4 * MASS["H-1"] - MASS["He-4"]
    assert deficit * MEV_PER_UNIT == pytest.approx(26.73, abs=5e-3)
    assert deficit / (4 * MASS["H-1"]) == pytest.approx(0.00712, abs=5e-6)


def test_free_fall_of_two_atoms_bounds_one_combination_of_couplings():
    ratio, linear = ac.passive_mass_ratio()
    assert sp.simplify(ratio - linear) == 0
    e, x, y, d, f_a, f_b, b_a, b_b = sp.symbols("e x y d f_a f_b b_a b_b")
    eta = ac.eotvos_parameter(1 + e * (d + x * f_a - y * b_a), 1 + e * (d + x * f_b - y * b_b))
    assert sp.simplify(sp.diff(eta, e).subs(e, 0) - (x * (f_a - f_b) - y * (b_a - b_b))) == 0

    def shares(name, protons, neutrons):
        binding = protons * MASS["H-1"] + neutrons * MASS["n"] - MASS[name]
        return protons * MASS["H-1"] / MASS[name], binding / MASS[name]

    (h_ti, b_ti), (h_pt, b_pt) = shares("Ti-48", 22, 26), shares("Pt-195", 78, 117)
    assert h_ti - h_pt == pytest.approx(0.05922, abs=1e-5)
    assert b_ti - b_pt == pytest.approx(8.636e-4, abs=1e-7)
    # binding energy that does not fall at all: x = 0, y = -1
    assert ac.eotvos_parameter(1 + b_ti, 1 + b_pt) == pytest.approx(8.56e-4, abs=1e-6)
