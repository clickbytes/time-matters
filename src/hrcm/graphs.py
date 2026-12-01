"""Graphs as one concrete realisation of "binding" (HRCM 0.6, 0.7).

"Binding" is an open name in the programme; a graph is only one candidate, and
every result here is about that candidate. Graphs are symmetric scipy sparse
adjacency matrices.
"""

import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import shortest_path


def from_edges(n, edges):
    """Simple undirected graph on n vertices from an iterable of pairs."""
    edges = np.asarray(list(edges), dtype=int).reshape(-1, 2)
    data = np.ones(len(edges))
    a = sparse.coo_matrix((data, (edges[:, 0], edges[:, 1])), shape=(n, n))
    a = (a + a.T).tocsr()
    a.data[:] = 1.0
    return a


def edge_list(adj):
    """Array (E, 2) of edges with i < j."""
    upper = sparse.triu(adj, k=1).tocoo()
    return np.column_stack([upper.row, upper.col])


def degrees(adj):
    return np.asarray(adj.sum(axis=1)).ravel().astype(int)


def ring_lattice(n, k=3):
    """Ring where each vertex is joined to its k nearest neighbours on each side."""
    return from_edges(n, ((i, (i + s) % n) for i in range(n) for s in range(1, k + 1)))


def triangular_torus(m):
    """m x m triangular lattice with periodic boundaries (degree 6)."""
    steps = ((1, 0), (0, 1), (1, 1))
    return from_edges(
        m * m,
        ((i * m + j, ((i + a) % m) * m + (j + b) % m) for i in range(m) for j in range(m) for a, b in steps),
    )


def cubic_torus(m):
    """m x m x m cubic lattice with periodic boundaries (degree 6)."""
    idx = np.arange(m**3).reshape(m, m, m)
    edges = [np.column_stack([idx.ravel(), np.roll(idx, -1, axis=ax).ravel()]) for ax in range(3)]
    return from_edges(m**3, np.vstack(edges))


def complete_graph(n):
    return from_edges(n, ((i, j) for i in range(n) for j in range(i + 1, n)))


def complete_bipartite(a, b):
    return from_edges(a + b, ((i, a + j) for i in range(a) for j in range(b)))


def disjoint_union(*graphs):
    return sparse.block_diag(graphs, format="csr")


def rewire(adj, swaps_per_edge=10.0, seed=0):
    """Degree-preserving randomisation by double edge swaps; no coordinates involved."""
    rng = np.random.default_rng(seed)
    edges = [tuple(e) for e in edge_list(adj)]
    present = {frozenset(e) for e in edges}
    target = int(swaps_per_edge * len(edges))
    done = 0
    while done < target:
        i, j = rng.integers(len(edges), size=2)
        a, b = edges[i]
        c, d = edges[j] if rng.random() < 0.5 else edges[j][::-1]
        if len({a, b, c, d}) < 4:
            continue
        new1, new2 = frozenset((a, d)), frozenset((c, b))
        if new1 in present or new2 in present:
            continue
        present -= {frozenset((a, b)), frozenset((c, d))}
        present |= {new1, new2}
        edges[i], edges[j] = (a, d), (c, b)
        done += 1
    return from_edges(adj.shape[0], edges)


def mean_distance(adj, sources=None):
    """Mean shortest-path length from `sources` (default: all vertices) to all other vertices.

    For vertex-transitive graphs a single source gives the exact mean. Returns
    inf if some vertex is unreachable.
    """
    n = adj.shape[0]
    idx = np.arange(n) if sources is None else np.atleast_1d(sources)
    total = 0.0
    for chunk in np.array_split(idx, max(1, len(idx) // 256)):
        d = shortest_path(adj, unweighted=True, indices=chunk)
        if np.isinf(d).any():
            return np.inf
        total += d.sum()
    return total / (len(idx) * (n - 1))


def ball_sizes(adj, source=0):
    """B(r) for r = 0, 1, ...: number of vertices within distance r of `source`."""
    d = shortest_path(adj, unweighted=True, indices=source)
    return np.cumsum(np.bincount(d[np.isfinite(d)].astype(int)))


def tree_ball_size(degree, r):
    """B(r) on the infinite regular tree: exponential growth, no finite dimension."""
    return 1 + degree * ((degree - 1) ** r - 1) // (degree - 2)


def count_triangles(adj):
    return int(round((adj @ adj).multiply(adj).sum())) // 6


def count_four_cycles(adj):
    """Number of 4-cycles: each is counted once per ordered pair of opposite vertices (4 times)."""
    common = (adj @ adj).tocoo()
    c = common.data[common.row != common.col]
    return int(round((c * (c - 1)).sum())) // 8


def triangle_bound(n, degree):
    """Max number of triangles in a graph of max degree `degree`; attained by disjoint K_{d+1}."""
    return n * degree * (degree - 1) / 6


def four_cycle_bound(n, degree):
    """Max number of 4-cycles in a `degree`-regular graph; attained by disjoint K_{d,d}.

    Each vertex u has d(d-1) two-step walks to other vertices and at most d
    common neighbours with any of them, so sum_v C(codeg(u,v), 2) <= (d-1) C(d,2).
    """
    return n * (degree - 1) * degree * (degree - 1) / 8


# --- response of a graph to sources ------------------------------------------------


def laplacian(adj):
    """Positive graph Laplacian L = D - A (edge weights are taken from `adj`)."""
    return sparse.diags(np.asarray(adj.sum(axis=1)).ravel()) - adj


def solve_poisson(adj, q):
    """Zero-mean solution of L u = q on a connected graph (dense solve).

    Because 1^T L = 0, a solution exists only if the sources sum to zero: on a
    closed graph a net positive mass is inconsistent with the static equation
    (HRCM 0.3, section 6). That case raises ValueError.
    """
    q = np.asarray(q, dtype=float)
    if abs(q.sum()) > 1e-9 * max(1.0, np.abs(q).sum()):
        raise ValueError("sources must sum to zero: the Laplacian of a closed graph has a zero mode")
    n = len(q)
    return np.linalg.solve(laplacian(adj).toarray() + np.full((n, n), 1.0 / n), q)


def effective_resistance(adj, i, j):
    """Resistance between i and j with unit resistors on the edges."""
    q = np.zeros(adj.shape[0])
    q[i], q[j] = 1.0, -1.0
    u = solve_poisson(adj, q)
    return float(u[i] - u[j])


def effective_potential(adj, q, kappa=1.0):
    """V_eff = -(1/2 kappa) q^T L^+ q after eliminating the field u statically.

    From V_u = kappa/2 u^T L u + q^T u. Like-signed sources attract.
    """
    q = np.asarray(q, dtype=float)
    return float(-q @ solve_poisson(adj, q) / (2 * kappa))
