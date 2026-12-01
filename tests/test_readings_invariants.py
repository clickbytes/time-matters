"""What is the same in every reading, and what selects one (D5-007 to D5-009)."""

from itertools import combinations

import numpy as np
import pytest

from hrcm import clocks, readings
from hrcm.clocks import network_energies


def random_network(n, seed):
    rng = np.random.default_rng(seed)
    gaps = rng.uniform(0.5, 2.0, n)
    couplings = {pair: rng.uniform(-0.3, 0.3) for pair in combinations(range(n), 2)}
    return gaps, couplings, network_energies(gaps, couplings)


# --- D5-007: a reading is a choice of n of the n + 1 elementary flips ----------------------


@pytest.mark.parametrize("n", [3, 4, 5])
def test_every_reading_uses_n_of_the_elementary_flips(n):
    cube = readings.cube_symmetries(n)
    group = readings.reading_group(n)
    omitted = {}
    for g in list(group)[:: max(1, len(group) // 400)]:
        a = readings.omitted_flip(g)
        assert a is not None
        omitted.setdefault(a, []).append(g)
    assert set(omitted) == set(range(n + 1))
    # cube symmetries keep the original clocks: they omit the flip of everything
    assert all(readings.omitted_flip(c) == n for c in list(cube)[:: max(1, len(cube) // 50)])
    # the reading relative to clock k omits the flip of clock k and uses the flip of everything instead
    for k in range(n):
        assert readings.omitted_flip(readings.relative_reading(n, k)) == k


def test_a_relabelling_outside_the_group_uses_other_flips():
    p = list(range(16))
    p[0b0000], p[0b0110] = p[0b0110], p[0b0000]
    assert readings.omitted_flip(p) is None


@pytest.mark.parametrize("n", [3, 4, 5])
def test_frequencies_of_a_flip_do_not_depend_on_the_reading(n):
    gaps, couplings, energies = random_network(n, seed=20 + n)
    classes = readings.flip_classes(n)
    # original reading: flip i has the frequencies of clock i
    for i in range(n):
        assert readings.transition_frequencies(energies, classes[i]) == pytest.approx(
            readings.clock_frequencies(gaps, couplings, i)
        )
    for k in range(n):
        new_gaps, new_couplings = readings.relative_parameters(gaps, couplings, k)
        for i in range(n):
            # clock i keeps its flip; the reference clock is the flip of everything
            flip = classes[n] if i == k else classes[i]
            assert readings.clock_frequencies(new_gaps, new_couplings, i) == pytest.approx(
                readings.transition_frequencies(energies, flip)
            )


def test_frequencies_of_the_flip_of_everything():
    gaps, couplings, energies = random_network(4, seed=3)
    j = np.zeros((4, 4))
    for (a, b), value in couplings.items():
        j[a, b] = j[b, a] = value
    spins = 1 - 2 * clocks.occupations(4)[:8]  # one configuration of each complementary pair
    expected = np.sort(np.abs(spins @ (gaps - j.sum(axis=1) / 2)))
    assert readings.transition_frequencies(energies, readings.flip_classes(4)[4]) == pytest.approx(expected)


# --- D5-008: contrast and entanglement depend on the reading -------------------------------


def contrast_formula(couplings, n, i, t):
    return np.prod([abs(np.cos(couplings[tuple(sorted((i, j)))] * t / 2)) for j in range(n) if j != i])


def test_uniform_state_is_the_same_in_every_reading():
    plus = clocks.plus_state(4)
    for g in list(readings.reading_group(4))[::97]:
        assert np.array_equal(readings.relabelled_state(plus, g), plus)


@pytest.mark.parametrize("n", [3, 4])
def test_contrast_in_a_relative_reading(n):
    gaps, couplings, energies = random_network(n, seed=30 + n)
    for t in (1.0, 4.0, 11.0):
        psi = clocks.evolve(energies, clocks.plus_state(n), t)
        for i in range(n):
            assert clocks.visibility(psi, i) == pytest.approx(contrast_formula(couplings, n, i, t), abs=1e-12)
        for k in range(n):
            relative = readings.relabelled_state(psi, readings.relative_reading(n, k))
            _, new_couplings = readings.relative_parameters(gaps, couplings, k)
            for i in range(n):
                assert clocks.visibility(relative, i) == pytest.approx(
                    contrast_formula(new_couplings, n, i, t), abs=1e-12
                )


def test_archive_clock_loses_contrast_much_sooner_in_a_relative_reading():
    gaps, couplings = np.array([1.0, 1.3, 1.7]), {(0, 1): 0.12, (1, 2): 0.08}
    energies = network_energies(gaps, couplings)
    _, relative_couplings = readings.relative_parameters(gaps, couplings, 2)
    assert relative_couplings[(0, 2)] == pytest.approx(1.88)
    assert relative_couplings[(1, 2)] == pytest.approx(2.40)
    t = 1.6
    psi = clocks.evolve(energies, clocks.plus_state(3), t)
    relative = readings.relabelled_state(psi, readings.relative_reading(3, 2))
    assert clocks.visibility(psi, 0) == pytest.approx(abs(np.cos(0.06 * t)), abs=1e-12)  # 0.995
    assert clocks.visibility(relative, 0) == pytest.approx(abs(np.cos(0.06 * t) * np.cos(0.94 * t)), abs=1e-12)
    assert clocks.visibility(psi, 0) > 0.99 and clocks.visibility(relative, 0) < 0.07


def test_free_clocks_entangle_only_in_the_relative_reading():
    gaps = np.array([1.0, 1.3, 1.7, 2.1])
    energies = network_energies(gaps, {})
    k = 3
    for i in range(3):
        t = np.pi / (2 * gaps[i])  # clock i is then unreadable relative to clock k
        psi = clocks.evolve(energies, clocks.plus_state(4), t)
        assert all(clocks.visibility(psi, j) == pytest.approx(1.0) for j in range(4))
        relative = readings.relabelled_state(psi, readings.relative_reading(4, k))
        assert clocks.visibility(relative, i) == pytest.approx(0.0, abs=1e-12)
        assert float(clocks.clock_entropy(clocks.visibility(relative, i))) == pytest.approx(1.0)
        for j in range(3):
            assert clocks.visibility(relative, j) == pytest.approx(abs(np.cos(gaps[j] * t)), abs=1e-12)
        assert clocks.visibility(relative, k) == pytest.approx(np.prod(np.abs(np.cos(gaps[:3] * t))), abs=1e-12)


def test_a_product_state_can_be_entangled_in_another_reading_at_once():
    plus_zero = np.kron(clocks.plus_state(1), np.array([1.0, 0.0]))  # clock 0 in |+>, clock 1 in its lower level
    assert clocks.visibility(plus_zero, 0) == pytest.approx(1.0)
    relative = readings.relabelled_state(plus_zero, readings.relative_reading(2, 0))
    assert relative == pytest.approx(np.array([1, 0, 0, 1]) / np.sqrt(2))  # a Bell state
    assert clocks.visibility(relative, 0) == pytest.approx(0.0)


def test_what_every_reading_agrees_on():
    gaps, couplings, energies = random_network(4, seed=7)
    rng = np.random.default_rng(1)
    psi0 = rng.normal(size=16) + 1j * rng.normal(size=16)
    psi0 /= np.linalg.norm(psi0)
    psi = clocks.evolve(energies, psi0, 2.3)
    for k in range(4):
        p = readings.relative_reading(4, k)
        e_new, psi0_new, psi_new = energies[list(p)], readings.relabelled_state(psi0, p), readings.relabelled_state(psi, p)
        # the same levels with the same weights, and the same return amplitude
        order_old, order_new = np.argsort(energies), np.argsort(e_new)
        assert e_new[order_new] == pytest.approx(energies[order_old])
        assert np.abs(psi0_new[order_new]) ** 2 == pytest.approx(np.abs(psi0[order_old]) ** 2)
        assert np.vdot(psi0_new, psi_new) == pytest.approx(np.vdot(psi0, psi))
        # the relabelled state evolves under the relabelled energies
        assert psi_new == pytest.approx(clocks.evolve(e_new, psi0_new, 2.3))


# --- D5-009: tunnelling selects the reading -------------------------------------------------


def local_readings(energies, amplitudes):
    """The omitted flips of those readings in which H has only single-clock and pairwise terms."""
    n = energies.size.bit_length() - 1
    hamiltonian = readings.network_hamiltonian(energies, amplitudes)
    labellings = [tuple(range(2**n))] + [readings.relative_reading(n, k) for k in range(n)]
    out = []
    for labelling in labellings:
        order = readings.interaction_order(readings.relabelled_operator(hamiltonian, labelling))
        if order <= 2:
            out.append(readings.omitted_flip(labelling))
    return sorted(out)


def test_pauli_weights_of_simple_operators():
    n = 3
    assert readings.interaction_order(readings.flip_operator(n, 1)) == 1
    assert readings.interaction_order(readings.flip_operator(n, n)) == 3
    assert readings.interaction_order(np.diag(network_energies([1.0, 1.3, 1.7], {(0, 1): 0.12, (1, 2): 0.08}))) == 2
    three_body = np.diag(np.prod(clocks.occupations(n), axis=1).astype(float))
    assert readings.interaction_order(three_body) == 3


@pytest.mark.parametrize("n", [3, 4, 5])
def test_tunnelling_of_every_clock_selects_the_original_reading(n):
    _, _, energies = random_network(n, seed=40 + n)
    amplitudes = [0.3 + 0.1 * a for a in range(n)] + [0.0]
    assert local_readings(energies, amplitudes) == [n]  # only the reading that omits the flip of everything
    hamiltonian = readings.network_hamiltonian(energies, amplitudes)
    for k in range(n):
        relative = readings.relabelled_operator(hamiltonian, readings.relative_reading(n, k))
        assert readings.interaction_order(relative) == n


@pytest.mark.parametrize("n", [3, 4, 5])
def test_number_of_local_readings_is_the_number_of_absent_flips(n):
    _, _, energies = random_network(n, seed=50 + n)
    rng = np.random.default_rng(n)
    for _ in range(6):
        present = rng.random(n + 1) < 0.5
        amplitudes = np.where(present, rng.uniform(0.2, 1.0, n + 1), 0.0)
        expected = sorted(a for a in range(n + 1) if not present[a])
        assert local_readings(energies, amplitudes) == expected
    assert local_readings(energies, np.zeros(n + 1)) == list(range(n + 1))  # no tunnelling: all n + 1
    assert local_readings(energies, np.ones(n + 1)) == []  # every flip present: none


def test_flip_of_everything_is_one_clock_in_a_relative_reading():
    n = 4
    collective = readings.flip_operator(n, n)
    for k in range(n):
        relative = readings.relabelled_operator(collective, readings.relative_reading(n, k))
        assert np.array_equal(relative, readings.flip_operator(n, k))
        single = readings.relabelled_operator(readings.flip_operator(n, k), readings.relative_reading(n, k))
        assert np.array_equal(single, readings.flip_operator(n, n))
