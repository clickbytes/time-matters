"""Exactly n + 1 readings for every n >= 4, and readings under weak tunnelling (D5-004, D5-010, D5-011)."""

import math
from itertools import combinations

import numpy as np
import pytest
from scipy.linalg import expm

from hrcm import readings
from hrcm.clocks import network_energies


def random_network(n, seed):
    rng = np.random.default_rng(seed)
    gaps = rng.uniform(0.8, 2.0, n)
    couplings = {pair: rng.uniform(-0.1, 0.1) for pair in combinations(range(n), 2)}
    return gaps, couplings, network_energies(gaps, couplings)


# --- D5-004 ------------------------------------------------------------------------------------


@pytest.mark.parametrize("n", [2, 3, 4, 5, 6])
def test_projector_depends_only_on_the_folded_distance(n):
    """Step 1 of the proof: the projector onto pairwise energies is a function of d (n + 1 - d)."""
    projector = readings.pairwise_projector(n)
    z = np.arange(2**n)
    d = np.bitwise_count(z[:, None] ^ z[None, :]).astype(int)
    expected = (1 + n + math.comb(n, 2) - 2 * d * (n + 1 - d)) / 2**n
    assert projector == pytest.approx(expected, abs=1e-12)
    # the value separates the pairs joined by an elementary flip (d = 1 or d = n) from all others
    assert set(np.unique(d[np.isclose(expected, expected[0, 1])])) == {1, n}


@pytest.mark.parametrize("n", [3, 4, 5])
def test_reading_group_consists_of_automorphisms_of_the_folded_cube(n):
    graph = readings.folded_cube_adjacency(n)
    assert graph.sum(axis=1).tolist() == [n + 1] * 2**n
    group = readings.reading_group(n)
    assert all(readings.is_automorphism(g, graph) for g in list(group)[:: max(1, len(group) // 300)])


def test_three_clocks_all_pairwise_relabellings_are_automorphisms_of_k44():
    graph = readings.folded_cube_adjacency(3)
    stabiliser = readings.pairwise_relabellings(3)
    assert len(stabiliser) == 1152 == 8 * readings.count_automorphisms(graph)
    assert all(readings.is_automorphism(p, graph) for p in stabiliser)
    # the folded 3-cube is the complete bipartite graph on the even and the odd configurations
    parity = np.bitwise_count(np.arange(8)) % 2
    assert np.array_equal(graph, parity[:, None] != parity[None, :])


@pytest.mark.parametrize("n", [4, 5, 6])
def test_folded_cube_has_exactly_the_automorphisms_of_the_reading_group(n):
    """Steps 3 and 4 of the proof, checked by counting: |Aut| = 2^n (n + 1)!."""
    graph = readings.folded_cube_adjacency(n)
    assert readings.count_automorphisms(graph) == math.factorial(n + 1)
    if n <= 5:
        assert 2**n * math.factorial(n + 1) == len(readings.reading_group(n))


@pytest.mark.parametrize("n", [4, 5, 6])
def test_two_steps_apart_means_two_common_neighbours(n):
    """The fact the rigidity argument rests on; it fails for n = 3."""
    graph = readings.folded_cube_adjacency(n).astype(int)
    common = graph @ graph
    two_apart = (common > 0) & ~graph.astype(bool) & ~np.eye(2**n, dtype=bool)
    assert set(common[two_apart]) == {2}
    k44 = readings.folded_cube_adjacency(3).astype(int)
    assert (k44 @ k44)[0, 3] == 4


# --- D5-010, D5-011: weak tunnelling ----------------------------------------------------------


def test_a_wrong_reading_is_good_for_as_long_as_its_reference_does_not_tunnel():
    """D5-010: dropping the tunnelling of clock k costs at most g_k t, and leaves a local description."""
    n, k = 4, 2
    _, _, energies = random_network(n, seed=5)
    amplitudes = np.array([0.05, 0.07, 0.03, 0.06, 0.0])
    full = readings.network_hamiltonian(energies, amplitudes)
    reduced_amplitudes = amplitudes.copy()
    reduced_amplitudes[k] = 0.0
    without = readings.network_hamiltonian(energies, reduced_amplitudes)
    relative = readings.relative_reading(n, k)
    assert readings.interaction_order(readings.relabelled_operator(full, relative)) == n
    assert readings.interaction_order(readings.relabelled_operator(without, relative)) <= 2
    for t in (0.5, 2.0, 10.0, 30.0):
        error = np.linalg.norm(expm(-1j * full * t) - expm(-1j * without * t), 2)
        assert error <= amplitudes[k] * t + 1e-12


def test_off_resonant_tunnelling_keeps_the_wrong_reading_good_for_much_longer():
    """D5-011 (computed): with g much smaller than the frequency of the flip, the error stays near 2 g / omega."""
    n, k = 4, 2
    gaps, couplings, energies = random_network(n, seed=5)
    g = 0.01
    amplitudes = np.array([0.0, 0.0, 0.0, 0.0, 0.0])
    amplitudes[k] = g
    full = readings.network_hamiltonian(energies, amplitudes)
    without = np.diag(energies)
    omega = readings.transition_frequencies(energies, readings.flip_classes(n)[k]).min()
    assert omega > 0.5
    errors = {t: np.linalg.norm(expm(-1j * full * t) - expm(-1j * without * t), 2) for t in (10.0, 100.0, 1000.0)}
    assert errors[100.0] < 3 * g / omega  # while the simple bound g t equals 1
    assert g * 100.0 == pytest.approx(1.0)
    assert errors[10.0] < 3 * g / omega
    # the second-order level shift g^2 / omega takes over on the time scale omega / g^2
    assert errors[1000.0] > 3 * g / omega
    assert errors[1000.0] < 3 * g / omega + g**2 / omega * 1000.0 * 1.5
