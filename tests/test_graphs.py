"""Graph realisations of binding (HRCM 0.6, 0.7)."""

import numpy as np
import pytest

from hrcm import graphs

# N, side of the 2D torus, side of the 3D torus, reported mean distances
FAMILIES = [
    (64, 8, 4, 5.7619, 3.1429, 3.0476, 2.4611),
    (729, 27, 9, 61.1676, 10.5082, 6.6758, 3.9842),
    (4096, 64, 16, 341.7502, 24.8923, 12.0029, 5.0625),
]


@pytest.mark.parametrize("n, m2, m3, ring, triangular, cubic, _random", FAMILIES)
def test_mean_distance_of_regular_families(n, m2, m3, ring, triangular, cubic, _random):
    for graph, reported in (
        (graphs.ring_lattice(n), ring),
        (graphs.triangular_torus(m2), triangular),
        (graphs.cubic_torus(m3), cubic),
    ):
        assert graph.shape[0] == n
        assert set(graphs.degrees(graph)) == {6}
        assert graphs.mean_distance(graph, sources=[0]) == pytest.approx(reported, abs=6e-5)


@pytest.mark.parametrize("n, _m2, _m3, _ring, _tri, _cubic, reported", FAMILIES)
def test_mean_distance_of_rewired_graph(n, _m2, _m3, _ring, _tri, _cubic, reported):
    """Statistical agreement only: the archive's random seed is unknown."""
    values = []
    for seed in (1, 2, 3):
        graph = graphs.rewire(graphs.ring_lattice(n), seed=seed)
        assert set(graphs.degrees(graph)) == {6}
        sources = None if n <= 729 else np.random.default_rng(seed).choice(n, 150, replace=False)
        values.append(graphs.mean_distance(graph, sources))
    assert np.mean(values) == pytest.approx(reported, rel=2e-2)


def test_single_source_equals_all_pairs_on_transitive_graph():
    graph = graphs.triangular_torus(8)
    assert graphs.mean_distance(graph, sources=[0]) == pytest.approx(graphs.mean_distance(graph))


def test_degree_does_not_fix_dimension():
    assert [graphs.tree_ball_size(6, r) for r in range(4)] == [1, 7, 37, 187]
    assert graphs.tree_ball_size(6, 5) == 1 + 3 * (5**5 - 1) // 2
    cubic = graphs.ball_sizes(graphs.cubic_torus(16))
    # octahedral numbers: polynomial (cubic) growth while the ball does not wrap around
    assert list(cubic[:5]) == [1, 7, 25, 63, 129]


def test_triangle_bound_is_attained_by_cliques():
    k7 = graphs.complete_graph(7)
    assert graphs.count_triangles(k7) == 35 == graphs.triangle_bound(7, 6)
    union = graphs.disjoint_union(k7, k7, k7)
    assert graphs.count_triangles(union) == graphs.triangle_bound(21, 6) == 5 * 21
    assert graphs.mean_distance(union) == np.inf
    for graph in (graphs.ring_lattice(64), graphs.triangular_torus(8), graphs.cubic_torus(4)):
        assert graphs.count_triangles(graph) < graphs.triangle_bound(graph.shape[0], 6)


def test_four_cycle_bound_is_attained_by_bipartite_blocks():
    k66 = graphs.complete_bipartite(6, 6)
    assert set(graphs.degrees(k66)) == {6}
    assert graphs.count_four_cycles(k66) == 225 == graphs.four_cycle_bound(12, 6)
    assert graphs.four_cycle_bound(1, 6) == 18.75
    assert graphs.count_four_cycles(graphs.complete_graph(4)) == 3
    for graph in (graphs.ring_lattice(64), graphs.triangular_torus(8), graphs.cubic_torus(4), graphs.complete_graph(7)):
        assert graphs.count_four_cycles(graph) < graphs.four_cycle_bound(graph.shape[0], 6)


def test_shortest_path_does_not_fix_the_response():
    chain = graphs.from_edges(3, [(0, 1), (1, 2)])
    diamond = graphs.from_edges(4, [(0, 1), (1, 3), (0, 2), (2, 3)])
    assert graphs.ball_sizes(chain, 0).size - 1 == 2
    assert graphs.ball_sizes(diamond, 0).size - 1 == 2
    assert graphs.effective_resistance(chain, 0, 2) == pytest.approx(2.0)
    assert graphs.effective_resistance(diamond, 0, 3) == pytest.approx(1.0)


def test_closed_graph_rejects_net_source():
    graph = graphs.cubic_torus(4)
    lap = graphs.laplacian(graph)
    assert np.allclose(np.ones(64) @ lap.toarray(), 0)
    q = np.zeros(64)
    q[0] = 1.0
    with pytest.raises(ValueError):
        graphs.solve_poisson(graph, q)
    u = graphs.solve_poisson(graph, q - q.mean())
    assert np.allclose(lap @ u, q - q.mean())
    assert abs(u.sum()) < 1e-10


def test_like_sources_attract_through_the_eliminated_field():
    graph = graphs.cubic_torus(6)
    n = graph.shape[0]

    def energy(separation):
        q = np.full(n, -2.0 / n)
        q[0] += 1.0
        q[separation] += 1.0  # same row along the last axis
        return graphs.effective_potential(graph, q)

    assert energy(1) < energy(2) < energy(3)


def test_interaction_energy_is_the_resistance_distance():
    """ARC-031: on a vertex-transitive graph two sources interact with energy (q_a q_b / 2 kappa) R_ab."""
    graph = graphs.cubic_torus(6)
    n = graph.shape[0]
    kappa = 1.7

    def energy(b, qa, qb):
        q = np.full(n, -(qa + qb) / n)
        q[0] += qa
        q[b] += qb
        return graphs.effective_potential(graph, q, kappa)

    for qa, qb in ((1.0, 0.6), (1.0, -0.6)):
        for b1, b2 in ((1, 2), (2, 3), (1, 43)):
            resistance = graphs.effective_resistance(graph, 0, b1) - graphs.effective_resistance(graph, 0, b2)
            assert energy(b1, qa, qb) - energy(b2, qa, qb) == pytest.approx(qa * qb / (2 * kappa) * resistance, abs=1e-12)
    # equal signs attract, opposite signs repel
    assert energy(1, 1.0, 0.6) < energy(3, 1.0, 0.6)
    assert energy(1, 1.0, -0.6) > energy(3, 1.0, -0.6)
