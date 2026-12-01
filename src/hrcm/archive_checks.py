"""Independent recomputation of exact results reported in the archive of 0.36-0.67.

The chat-based research sequence went on to version 0.67 outside this
repository (docs/README.md). Its reports give numbers that were not recomputed
when the material was handed over. The functions here recompute the results
that are exact or cheap, from their definitions and without the archive's
scripts. The models are known formalisms that the archive used as controls
and counterexamples. Nothing here follows from an HRCM postulate.
"""

import itertools
import math
from collections import Counter

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

# --- orders of operations (archive 0.37) -------------------------------------------------


def linear_extensions(elements, relations):
    """Every ordering of the elements in which a comes before b for each relation (a, b)."""
    return [
        order
        for order in itertools.permutations(elements)
        if all(order.index(a) < order.index(b) for a, b in relations)
    ]


def embedded_unitary(qubits, total, seed):
    """A seeded random unitary on the listed qubits of a register, the identity on the others."""
    rng = np.random.default_rng(seed)
    dim = 2 ** len(qubits)
    unitary, _ = np.linalg.qr(rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim)))
    rest = [q for q in range(total) if q not in qubits]
    full = np.kron(unitary, np.eye(2 ** len(rest))).reshape([2] * (2 * total))
    back = np.argsort(list(qubits) + rest)
    return full.transpose(list(back) + [total + axis for axis in back]).reshape(2**total, 2**total)


def product_in_order(order, operators):
    """Operator of a sequence of operations; the first element of the order acts first."""
    total = np.eye(len(operators[order[0]]), dtype=complex)
    for name in order:
        total = operators[name] @ total
    return total


# --- classical processes without a fixed order (archive 0.42, 0.47) ----------------------

BIT_MAPS = ((0, 0), (0, 1), (1, 0), (1, 1))
"""The four maps of one bit: constant 0, identity, negation, constant 1."""


def fixed_points(process, operations, levels=2):
    """Number of inputs that a process returns to the parties that produced its outputs.

    Each party turns its input i into the output operations[party][i]. The
    process turns the outputs of all parties into their inputs. A process is
    logically consistent when this loop has exactly one solution for every
    choice of local operations.
    """
    count = 0
    for inputs in itertools.product(range(levels), repeat=len(operations)):
        outputs = tuple(operation[value] for operation, value in zip(operations, inputs))
        count += tuple(process(outputs)) == inputs
    return count


def fixed_point_histogram(process, maps, parties, levels):
    """How many choices of local maps leave 0, 1, 2, ... solutions of the loop.

    The same count as fixed_points for every choice, taken from a table of the process.
    """
    table = np.zeros((levels,) * parties + (parties,), dtype=np.int64)
    for outputs in itertools.product(range(levels), repeat=parties):
        table[outputs] = process(outputs)
    inputs = np.array(list(itertools.product(range(levels), repeat=parties)))
    maps = np.asarray(maps)
    histogram = Counter()
    for choice in itertools.product(range(len(maps)), repeat=parties):
        outputs = tuple(maps[c][inputs[:, party]] for party, c in enumerate(choice))
        histogram[int(np.all(table[outputs] == inputs, axis=1).sum())] += 1
    return dict(histogram)


def two_party_processes():
    """The consistent ones among the 256 deterministic processes of two parties with one bit each.

    A process is returned as a table: entry 2 * o_A + o_B holds the inputs (i_A, i_B).
    """
    found = []
    for table in itertools.product(range(4), repeat=4):
        pairs = tuple(divmod(value, 2) for value in table)
        if fixed_point_histogram(lambda o: pairs[2 * o[0] + o[1]], BIT_MAPS, 2, 2) == {1: 16}:
            found.append(pairs)
    return found


def loop_process(outputs):
    """Three parties, each input fixed by the outputs of the other two (Baumeler and Wolf)."""
    a, b, c = outputs
    return ((1 - b) * c, (1 - c) * a, (1 - a) * b)


def ordered_process(outputs):
    """Three parties in a fixed order: A receives 0, B the output of A, C the output of B."""
    return (0, outputs[0], outputs[1])


def two_copies(process):
    """Two independent copies of a process of bits as one process of two-bit systems.

    A two-bit value is 2 * first + second; the copies do not interact.
    """

    def joint(outputs):
        first = process(tuple(value // 2 for value in outputs))
        second = process(tuple(value % 2 for value in outputs))
        return tuple(2 * x + y for x, y in zip(first, second))

    return joint


def separate_maps():
    """The sixteen maps of a two-bit system that act on each bit by itself."""
    return [tuple(2 * a[v // 2] + b[v % 2] for v in range(4)) for a in BIT_MAPS for b in BIT_MAPS]


# --- measures of sets of histories (archive 0.45, 0.50) ----------------------------------


def event_measure(functional, event):
    """Measure of a set of alternatives: the decoherence functional summed over the set."""
    return sum(functional[i][j] for i in event for j in event)


def event_measures(functional):
    """The measure of every set of alternatives."""
    n = len(functional)
    return {
        event: event_measure(functional, event)
        for size in range(n + 1)
        for event in itertools.combinations(range(n), size)
    }


def third_order_interference(functional, triple=(0, 1, 2)):
    """Sorkin's I_3 of three alternatives; it vanishes for every measure that is quadratic in amplitudes."""
    a, b, c = triple
    pairs = event_measure(functional, (a, b)) + event_measure(functional, (a, c)) + event_measure(functional, (b, c))
    singles = sum(event_measure(functional, (x,)) for x in triple)
    return event_measure(functional, triple) - pairs + singles


def product_functional(first, second):
    """Decoherence functional of two independent systems: the Kronecker product."""
    return [[x * y for x in row_a for y in row_b] for row_a in first for row_b in second]


# --- positive and completely positive maps (archive 0.51) --------------------------------


def choi_matrix(channel, dim=2):
    """Normalised Choi matrix of a linear map on dim x dim matrices."""
    total = np.zeros((dim * dim, dim * dim), dtype=complex)
    for a in range(dim):
        for b in range(dim):
            unit = np.zeros((dim, dim), dtype=complex)
            unit[a, b] = 1
            total += np.kron(unit, channel(unit))
    return total / dim


def transpose_with_noise(p):
    """The map rho -> (1 - p) rho^T + p tr(rho) 1/2 on one qubit."""
    return lambda rho: (1 - p) * rho.T + p * np.trace(rho) * np.eye(2) / 2


def influence_on_second(channel):
    """Trace distance of the second qubit's states after the first is prepared in |0> or in |1>."""
    states = []
    for bit in (0, 1):
        first = np.zeros((2, 2))
        first[bit, bit] = 1
        out = channel(np.kron(first, np.diag([1.0, 0.0])))
        states.append(np.trace(out.reshape(2, 2, 2, 2), axis1=0, axis2=2))
    return 0.5 * np.abs(np.linalg.eigvalsh(states[0] - states[1])).sum()


# --- dimension from an order (archive 0.48) ----------------------------------------------


def ordering_fraction(dimension):
    """Probability that two events sprinkled into a causal diamond of Minkowski space are related."""
    d = dimension
    return math.exp(math.lgamma(d + 1) + math.lgamma(d / 2) - math.lgamma(3 * d / 2)) / 2


def dimension_from_pairs(fraction):
    """The dimension whose causal diamond has the given fraction of related pairs."""
    return brentq(lambda d: ordering_fraction(d) - fraction, 1.0, 100.0)


def chain_counts(order):
    """Numbers of chains of two and of three elements in a transitive order given as a 0/1 matrix."""
    a = np.asarray(order, dtype=np.int64)
    return int(a.sum()), int((a @ a).sum())


# --- a symmetric tensor field (archive 0.44, 0.49, 0.59) ---------------------------------

SYMMETRIC_PAIRS = list(itertools.combinations_with_replacement(range(4), 2))


def tensor_kinetic_terms(momentum):
    """The four invariant quadratic terms of second order in the momentum, and the gauge directions.

    A symmetric tensor h has ten components. With the metric diag(-1, 1, 1, 1)
    the terms are p^2 h_mn h^mn, (p h)_n (p h)^n, p^m p^n h_mn h and p^2 h^2,
    each returned as a 10 x 10 matrix. The 10 x 4 matrix holds the directions
    p_m xi_n + p_n xi_m.
    """
    eta = sp.diag(-1, 1, 1, 1)
    p = sp.Matrix(momentum)
    up = eta * p
    square = (p.T * up)[0]
    basis = []
    for i, j in SYMMETRIC_PAIRS:
        h = sp.zeros(4)
        h[i, j] = h[j, i] = 1
        basis.append(h)
    trace = [(eta * h).trace() for h in basis]
    vector = [h * up for h in basis]
    double = [(up.T * h * up)[0] for h in basis]
    terms = [
        sp.Matrix(10, 10, lambda i, j: square * (eta * basis[i] * eta * basis[j]).trace()),
        sp.Matrix(10, 10, lambda i, j: (vector[i].T * eta * vector[j])[0]),
        sp.Matrix(10, 10, lambda i, j: (double[i] * trace[j] + double[j] * trace[i]) / 2),
        sp.Matrix(10, 10, lambda i, j: square * trace[i] * trace[j]),
    ]
    gauge = sp.Matrix(
        10, 4, lambda i, c: p[SYMMETRIC_PAIRS[i][0]] * int(SYMMETRIC_PAIRS[i][1] == c)
        + p[SYMMETRIC_PAIRS[i][1]] * int(SYMMETRIC_PAIRS[i][0] == c)
    )
    return terms, gauge


def gauge_invariant_combinations(momentum):
    """Coefficients of the four kinetic terms for which every gauge direction drops out."""
    terms, gauge = tensor_kinetic_terms(momentum)
    system = sp.Matrix.hstack(*[(term * gauge).reshape(40, 1) for term in terms])
    return system.nullspace()


def physical_tensor_modes(momentum, coefficients=(1, -2, 2, -1)):
    """Solutions of the tensor field equation at a momentum that are not gauge directions."""
    terms, gauge = tensor_kinetic_terms(momentum)
    kinetic = sum((c * term for c, term in zip(coefficients, terms)), sp.zeros(10))
    return 10 - kinetic.rank() - gauge.rank()


def spatial_tensor_dimensions(direction):
    """Components of a symmetric 3 x 3 tensor left by k_i E_ij = 0, and by a vanishing trace as well."""
    n = np.asarray(direction, dtype=float)
    basis = []
    for i in range(3):
        for j in range(i, 3):
            e = np.zeros((3, 3))
            e[i, j] = e[j, i] = 1
            basis.append(e)
    divergence = np.array([e @ n for e in basis]).T
    with_trace = np.vstack([divergence, [np.trace(e) for e in basis]])
    return 6 - np.linalg.matrix_rank(divergence), 6 - np.linalg.matrix_rank(with_trace)


def transverse_traceless_rank(direction):
    """Rank of T -> P T P - P tr(P T) / 2 on symmetric 3 x 3 tensors, P projecting across the direction."""
    n = np.asarray(direction, dtype=float)
    n = n / np.linalg.norm(n)
    p = np.eye(3) - np.outer(n, n)
    images = []
    for i in range(3):
        for j in range(i, 3):
            e = np.zeros((3, 3))
            e[i, j] = e[j, i] = 1
            images.append((p @ e @ p - p * np.trace(p @ e) / 2).ravel())
    return np.linalg.matrix_rank(np.array(images), tol=1e-10)


# --- a level coupled to a band of masses (archive 0.53) ----------------------------------


def impurity_levels(local, centre, coupling, sites):
    """Eigenvalues of a level coupled to the end of a chain with unit hopping, and the level's weights."""
    values, vectors = eigh_tridiagonal(np.r_[local, np.full(sites, centre)], np.r_[coupling, np.ones(sites - 1)])
    return values, vectors[0] ** 2


def isolated_states(local, centre, coupling, sites=1200):
    """Number of eigenvalues outside the band [centre - 2, centre + 2] and the level's weight in them."""
    values, weights = impurity_levels(local, centre, coupling, sites)
    outside = (values < centre - 2) | (values > centre + 2)
    return int(outside.sum()), float(weights[outside].sum())


# --- a constraint protected by an energy cost (archive 0.54) -----------------------------


def toric_code_violation(penalty, field, size=2):
    """Share of violated star constraints in the ground state of a small toric code.

    H = -U sum_v A_v - sum_f B_f - h sum_e Z_e on a periodic size x size
    lattice with one qubit on each edge. A_v is the product of X over the four
    edges at a vertex, B_f the product of Z around a face. The field h does not
    commute with the stars; the penalty U makes their violation cost energy.
    """
    edges = [(x, y, a) for x in range(size) for y in range(size) for a in (0, 1)]
    index = {edge: i for i, edge in enumerate(edges)}
    x_gate = np.array([[0.0, 1.0], [1.0, 0.0]])
    z_gate = np.diag([1.0, -1.0])

    def on(qubits, gate):
        total = np.ones((1, 1))
        for i in range(len(edges)):
            total = np.kron(total, gate if i in qubits else np.eye(2))
        return total

    stars = np.zeros((2 ** len(edges),) * 2)
    faces = np.zeros_like(stars)
    for x in range(size):
        for y in range(size):
            left, below = ((x - 1) % size, y, 0), (x, (y - 1) % size, 1)
            stars += on({index[(x, y, 0)], index[left], index[(x, y, 1)], index[below]}, x_gate)
            top, right = (x, (y + 1) % size, 0), ((x + 1) % size, y, 1)
            faces += on({index[(x, y, 0)], index[top], index[(x, y, 1)], index[right]}, z_gate)
    fields = sum(on({i}, z_gate) for i in range(len(edges)))
    _, vectors = np.linalg.eigh(-penalty * stars - faces - field * fields)
    ground = vectors[:, 0]
    vertices = size * size
    return float(ground @ ((vertices * np.eye(len(stars)) - stars) / (2 * vertices)) @ ground)


# --- records and entropy (archive 0.55) --------------------------------------------------


def register_entropy(states, registers):
    """Entropy in bits of the listed registers when the given joint states are equally likely."""
    counts = Counter(tuple(state[r] for r in registers) for state in states)
    return -sum(c / len(states) * math.log2(c / len(states)) for c in counts.values())


def copy_then_reset():
    """A random bit S is copied into four record bits and then reset from one of them.

    Returns the joint states (S, E1, E2, E3, E4) at the three stages. Every step is reversible.
    """
    initial = [(b, 0, 0, 0, 0) for b in (0, 1)]
    copied = [(s, *(e ^ s for e in rest)) for s, *rest in initial]
    reset = [(s ^ e1, e1, *rest) for s, e1, *rest in copied]
    return initial, copied, reset


def recorded_choice_of_reset():
    """A recorded random bit C decides whether S is reset; registers (S, C, E1, E2, R).

    E1 and E2 keep the old value of S, and R records the choice. Every step is reversible.
    """
    initial = [(b, c, 0, 0, 0) for b in (0, 1) for c in (0, 1)]
    logged = [(s, c, e1 ^ s, e2 ^ s, r ^ c) for s, c, e1, e2, r in initial]
    reset = [(s ^ (c & e1), c, e1, e2, r) for s, c, e1, e2, r in logged]
    return initial, logged, reset


# --- which graphs a fluctuating field prefers (archive 0.57) -----------------------------


def regular_graphs(vertices, degree):
    """Every labelled simple graph whose vertices all have the given degree, as a tuple of edges."""

    def extend(vertex, remaining, edges):
        while vertex < vertices and remaining[vertex] == 0:
            vertex += 1
        if vertex == vertices:
            yield tuple(edges)
            return
        candidates = [j for j in range(vertex + 1, vertices) if remaining[j] > 0]
        for targets in itertools.combinations(candidates, remaining[vertex]):
            left = list(remaining)
            left[vertex] = 0
            for j in targets:
                left[j] -= 1
            yield from extend(vertex + 1, left, edges + [(vertex, j) for j in targets])

    yield from extend(0, [degree] * vertices, [])


def spanning_trees(vertices, edges):
    """Number of spanning trees, by the matrix-tree theorem; zero when the graph is not connected."""
    laplacian = np.zeros((vertices, vertices))
    for i, j in edges:
        laplacian[i, i] += 1
        laplacian[j, j] += 1
        laplacian[i, j] -= 1
        laplacian[j, i] -= 1
    return int(round(np.linalg.det(laplacian[1:, 1:])))


def is_bipartite(vertices, edges):
    """Whether the vertices can be coloured with two colours so that every edge joins different colours."""
    neighbours = [[] for _ in range(vertices)]
    for i, j in edges:
        neighbours[i].append(j)
        neighbours[j].append(i)
    colour = {}
    for start in range(vertices):
        if start in colour:
            continue
        colour[start] = 0
        stack = [start]
        while stack:
            v = stack.pop()
            for w in neighbours[v]:
                if w not in colour:
                    colour[w] = 1 - colour[v]
                    stack.append(w)
                elif colour[w] == colour[v]:
                    return False
    return True


def cubic_census(vertices=8):
    """Labelled graphs of degree three, counted by (number of spanning trees, bipartite).

    On eight vertices the cube is the only connected graph of degree three that is bipartite.
    """
    return dict(
        Counter(
            (spanning_trees(vertices, edges), is_bipartite(vertices, edges))
            for edges in regular_graphs(vertices, 3)
        )
    )


def bipartite_share(census, fields):
    """Share of the connected bipartite graphs when a graph weighs det'(L)^(-fields / 2).

    The product of the nonzero eigenvalues of the Laplacian is the number of
    spanning trees times the number of vertices, so the trees give the weight.
    """
    weights = {key: count * key[0] ** (-fields / 2) for key, count in census.items() if key[0] > 0}
    return sum(w for key, w in weights.items() if key[1]) / sum(weights.values())


# --- square ice (archive 0.59) -----------------------------------------------------------


def ice_ground_states(size):
    """Arrow configurations on a periodic size x size square lattice with two in and two out at every vertex."""
    rows = np.array(list(itertools.product((-1, 1), repeat=size)))
    flux = Counter(map(tuple, rows - np.roll(rows, 1, axis=1)))
    transfer = np.array([[flux.get(tuple(bottom - top), 0) for top in rows] for bottom in rows], dtype=np.int64)
    return int(np.trace(np.linalg.matrix_power(transfer, size)))


# --- excitations created by a changing scale (archive 0.60) ------------------------------


def created_smooth(k, mass, width, low=1.0, high=4.0):
    """Occupation of a mode after the squared scale goes from low to high as a tanh (closed form)."""
    w_in = math.sqrt(k * k + mass * mass * low)
    w_out = math.sqrt(k * k + mass * mass * high)
    numerator = math.sinh(math.pi * width * (w_out - w_in) / 2) ** 2
    return numerator / (math.sinh(math.pi * width * w_in) * math.sinh(math.pi * width * w_out))


def created_integrated(k, mass, width, low=1.0, high=4.0):
    """The same occupation from the mode equation y'' + (k^2 + m^2 a^2) y = 0, integrated numerically."""
    w_in = math.sqrt(k * k + mass * mass * low)
    w_out = math.sqrt(k * k + mass * mass * high)
    middle, half = (high + low) / 2, (high - low) / 2
    span = max(12 * width, 8.0)

    def rhs(eta, y):
        return [y[1], -(k * k + mass * mass * (middle + half * np.tanh(eta / width))) * y[0]]

    start = np.array([1, -1j * w_in]) / math.sqrt(2 * w_in)
    solution = solve_ivp(
        rhs, [-span, span], start, rtol=1e-11, atol=1e-13, method="DOP853", max_step=min(width / 3, 0.15)
    )
    y, dy = solution.y[:, -1]
    return abs(math.sqrt(w_out / 2) * y - 1j * dy / math.sqrt(2 * w_out)) ** 2


def created_in_cycle(w_in, w_out, wait):
    """Occupation after two sudden changes of the frequency, w_in -> w_out -> w_in, a time wait apart."""
    y0 = 1 / math.sqrt(2 * w_in)
    v0 = -1j * w_in * y0
    phase = w_out * wait
    y = y0 * math.cos(phase) + v0 / w_out * math.sin(phase)
    v = -w_out * y0 * math.sin(phase) + v0 * math.cos(phase)
    return abs(math.sqrt(w_in / 2) * y - 1j * v / math.sqrt(2 * w_in)) ** 2


# --- free fall of atoms (archive 0.66, 0.67) ---------------------------------------------


def eotvos_parameter(first, second):
    """Difference of two accelerations of free fall divided by their mean."""
    return 2 * (first - second) / (first + second)


def passive_mass_ratio():
    """Passive gravitational mass over inertial mass of a neutral atom, and its linear form.

    The atom has Z hydrogen atoms and N neutrons worth of rest energy, minus
    the binding energy B. Each part falls with its own factor 1 + delta. The
    function returns the ratio M_G / M and the expression
    1 + delta_n + x f_H - y f_B with x = delta_H - delta_n, y = delta_B - delta_n,
    f_H = Z m_H / M and f_B = B / M; the two are equal identically.
    """
    z, n, m_h, m_n, b, d_h, d_n, d_b = sp.symbols("Z N m_H m_n B delta_H delta_n delta_B", positive=True)
    inertial = z * m_h + n * m_n - b
    passive = (1 + d_h) * z * m_h + (1 + d_n) * n * m_n - (1 + d_b) * b
    linear = 1 + d_n + (d_h - d_n) * z * m_h / inertial - (d_b - d_n) * b / inertial
    return passive / inertial, linear
