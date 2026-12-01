"""Readings of clock networks (D5-001 to D5-003)."""

import math

import numpy as np
import pytest

from hrcm import readings
from hrcm.clocks import network_energies


def random_network(n, seed):
    rng = np.random.default_rng(seed)
    gaps = rng.uniform(0.5, 2.0, n)
    couplings = {pair: rng.uniform(-0.3, 0.3) for pair in readings.combinations(range(n), 2)}
    return gaps, couplings, network_energies(gaps, couplings)


@pytest.mark.parametrize("n", [2, 3, 4, 5, 6])
def test_relative_reading_keeps_pairwise_form(n):
    gaps, couplings, energies = random_network(n, seed=n)
    identity = tuple(range(2**n))
    for k in range(n):
        p = readings.relative_reading(n, k)
        assert tuple(p[i] for i in p) == identity  # its own inverse
        assert readings.preserves_pairwise(p)
        assert readings.is_pairwise(energies[list(p)])


@pytest.mark.parametrize("n", [2, 3, 4, 5])
def test_closed_form_of_the_relative_parameters(n):
    gaps, couplings, energies = random_network(n, seed=10 + n)
    for k in range(n):
        new_gaps, new_couplings = readings.relative_parameters(gaps, couplings, k)
        relabelled = energies[list(readings.relative_reading(n, k))]
        assert network_energies(new_gaps, new_couplings) == pytest.approx(relabelled)


def test_an_arbitrary_relabelling_breaks_pairwise_form():
    _, _, energies = random_network(4, seed=1)
    p = list(range(16))
    p[0b0000], p[0b0110] = p[0b0110], p[0b0000]
    assert not readings.preserves_pairwise(p)
    assert not readings.is_pairwise(energies[p])
    with pytest.raises(ValueError):
        readings.pairwise_coefficients(energies[p])


@pytest.mark.parametrize("n", [3, 4, 5])
def test_order_of_the_reading_group(n):
    cube = readings.cube_symmetries(n)
    group = readings.reading_group(n)
    assert len(cube) == 2**n * math.factorial(n)
    assert len(group) == 2**n * math.factorial(n + 1)
    assert cube <= group
    assert len(group) // len(cube) == n + 1
    assert all(readings.preserves_pairwise(g) for g in list(group)[:: max(1, len(group) // 200)])


def test_relative_readings_are_not_cube_symmetries():
    n = 4
    cube = readings.cube_symmetries(n)
    relative = [readings.relative_reading(n, k) for k in range(n)]
    assert not any(r in cube for r in relative)
    # different reference clocks give different readings: r_k r_l is not a cube symmetry either
    for a in range(n):
        for b in range(a + 1, n):
            composed = tuple(relative[a][i] for i in relative[b])
            assert composed not in cube


def test_four_clocks_have_exactly_five_readings():
    """Computational step of proofs/D5-002.md."""
    n = 4
    subsets = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3), (0, 1, 2, 3)]
    characters = [readings.character(n, s) for s in subsets]
    expected = {tuple(c) for c in characters} | {tuple(-c) for c in characters}
    found = {tuple(int(v) for v in s) for s in readings.sign_functions_orthogonal_to_pairwise(n)}
    assert found == expected
    assert np.all(np.prod(characters, axis=0) == 1)  # the one relation among the five characters
    assert len(readings.reading_group(n)) == 2**4 * math.factorial(5) == 1920


def test_three_clocks_are_exceptional():
    stabiliser = readings.pairwise_relabellings(3)
    assert len(stabiliser) == 1152
    assert len(readings.reading_group(3)) == 192
    generic = network_energies([1.0, 1.31, 1.73], {(0, 1): 0.12, (1, 2): 0.083, (0, 2): 0.057})
    relabellings = readings.pairwise_relabellings(3, generic)
    assert len(relabellings) == 1152
    assert readings.reading_classes(generic, relabellings) == 24


def test_archive_chain_has_48_readings():
    chain = network_energies([1.0, 1.3, 1.7], {(0, 1): 0.12, (1, 2): 0.08})
    relabellings = readings.pairwise_relabellings(3, chain)
    assert len(relabellings) == 2304
    assert readings.reading_classes(chain, relabellings) == 48


def test_free_clocks_look_coupled_in_a_relative_reading():
    gaps = np.array([1.0, 1.3, 1.7, 2.1])
    free = network_energies(gaps, {})
    all_readings = readings.readings(free)
    assert [r[0] for r in all_readings] == [None, 0, 1, 2, 3]
    assert all(abs(j) < 1e-12 for j in all_readings[0][3].values())
    k, constant, new_gaps, couplings = all_readings[-1]
    assert k == 3 and constant == pytest.approx(0, abs=1e-12)
    assert new_gaps == pytest.approx([1.0, 1.3, 1.7, gaps.sum()])
    assert [couplings[(i, 3)] for i in range(3)] == pytest.approx([2.0, 2.6, 3.4])
    assert [couplings[pair] for pair in ((0, 1), (0, 2), (1, 2))] == pytest.approx([0, 0, 0], abs=1e-12)
    # the same levels, differently attributed
    assert sorted(network_energies(new_gaps, couplings)) == pytest.approx(sorted(free))
