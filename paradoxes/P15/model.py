"""P15: the grandfather paradox as a test of the record rule (see protocol.md).

E1: the reversal of a tick and the reflection at a step of the rest phase (two methods).
E2: the grandfather circuit of Lloyd et al. under the rules of Deutsch and of Lloyd, with a count register.
E3: the echo of a walker whose passage over detector sites is written once into fresh record cells (tape).

Conventions of the walk are those of paradoxes/P01/protocol.md: one tick is U = S C(theta_x), C(theta) = exp(-i theta X),
S moves the upper component one site to the right and the lower one to the left.
"""

from functools import reduce
from itertools import product

import numpy as np

from hrcm.dispersion import coin
from paradoxes.P01 import model as p01

# ------------------------------------------------------------------ E1a: reversal of a tick


def _shift_matrix(n_sites):
    s = np.zeros((2 * n_sites, 2 * n_sites))
    for x in range(n_sites):
        s[0 * n_sites + (x + 1) % n_sites, 0 * n_sites + x] = 1.0  # upper component moves right
        s[1 * n_sites + (x - 1) % n_sites, 1 * n_sites + x] = 1.0  # lower component moves left
    return s


def _coin_matrix(theta, n_sites):
    c = coin(theta)
    m = np.zeros((2 * n_sites, 2 * n_sites), dtype=complex)
    for x in range(n_sites):
        for a in range(2):
            for b in range(2):
                m[a * n_sites + x, b * n_sites + x] = c[a, b]
    return m


def reversal_defect(theta, n_sites=24):
    """max |Q U^-1 Q - S^-1 U(-theta) S| with U = S C(theta) and Q the swap of the two components."""
    s = _shift_matrix(n_sites)
    u = s @ _coin_matrix(theta, n_sites)
    u_rev = s @ _coin_matrix(-theta, n_sites)
    q = np.zeros((2 * n_sites, 2 * n_sites))
    for x in range(n_sites):
        q[n_sites + x, x] = 1.0
        q[x, n_sites + x] = 1.0
    lhs = q @ u.conj().T @ q
    rhs = s.T @ u_rev @ s
    return float(np.abs(lhs - rhs).max())


# ------------------------------------------------------------------ E1b: a step of the rest phase


def band_omega(theta0, f):
    """omega = lo + f (hi - lo) in the positive band [theta0, pi - theta0] of the region theta0."""
    lo, hi = theta0, np.pi - theta0
    return float(lo + f * (hi - lo))


def right_mover(omega, theta):
    """Right-moving eigenvector of the step of a uniform region at frequency omega, flux |u|^2 - |d|^2 = 1.

    Found by diagonalising diag(e^{-ik}, e^{ik}) C(theta) at k = arccos(cos(omega)/cos(theta)) > 0 and taking the
    eigenvalue nearest e^{-i omega}; it also works at theta = 0 and for negative theta.
    """
    k = float(np.arccos(np.cos(omega) / np.cos(theta)))
    step = np.diag([np.exp(-1j * k), np.exp(1j * k)]) @ coin(theta)
    values, vectors = np.linalg.eig(step)
    vector = vectors[:, int(np.argmin(np.abs(values - np.exp(-1j * omega))))]
    flux = abs(vector[0]) ** 2 - abs(vector[1]) ** 2
    if flux <= 0:
        raise ValueError("not a right mover")
    return vector / np.sqrt(flux), k


def left_mover(omega, theta):
    k = float(np.arccos(np.cos(omega) / np.cos(theta)))
    step = np.diag([np.exp(1j * k), np.exp(-1j * k)]) @ coin(theta)  # wave number -k
    values, vectors = np.linalg.eig(step)
    vector = vectors[:, int(np.argmin(np.abs(values - np.exp(-1j * omega))))]
    flux = abs(vector[0]) ** 2 - abs(vector[1]) ** 2
    if flux >= 0:
        raise ValueError("not a left mover")
    return vector / np.sqrt(-flux), -k


def interface(omega, theta0, thetab):
    """Method 1. Unit flux from the region theta0 (sites <= -1) onto the semi-infinite region thetab (sites >= 0).

    The transmitted wave is the unit-flux right mover of the thetab region. It is carried to site -1 by the recursion of
    P01 (`back` in paradoxes/P01/model.py: d_x from the second equation at site x+1, then u_x from the first) and split
    into the right and left movers of the theta0 region. Returns (R, T).
    """
    chi_r, k = right_mover(omega, theta0)
    chi_l, _ = left_mover(omega, theta0)
    psi0, _ = right_mover(omega, thetab)
    m_out, m_b, phase = coin(theta0), coin(thetab), np.exp(1j * omega)
    d = phase * (m_b[1, 0] * psi0[0] + m_b[1, 1] * psi0[1])
    u = (psi0[0] / phase - m_out[0, 1] * d) / m_out[0, 0]
    basis = np.column_stack([np.exp(-1j * k) * chi_r, np.exp(1j * k) * chi_l])
    alpha, beta = np.linalg.solve(basis, np.array([u, d]))
    return float(abs(beta / alpha) ** 2), float(1.0 / abs(alpha) ** 2)


def interface_slab(omega, theta0, thetab, l_max=400):
    """Method 2. R of one interface from the slab of thetab in the theta0 region: min over L of T_slab is ((1-R)/(1+R))^2."""
    t_min = min(abs(p01.scatter(omega, theta0, thetab, length)["t"]) ** 2 for length in range(1, l_max + 1))
    return float((1 - np.sqrt(t_min)) / (1 + np.sqrt(t_min)))


def formula_flip(v):
    return 1.0 - v * v


def formula_zero(v):
    return (1.0 - v) / (1.0 + v)


# ------------------------------------------------------------------ E2: the grandfather circuit

_I2 = np.eye(2)
_X = np.array([[0, 1], [1, 0]], dtype=complex)
_P0, _P1 = np.diag([1.0, 0.0]), np.diag([0.0, 1.0])


def _cnot(control, target, n):
    def term(value):
        factors = []
        for j in range(n):
            if j == control:
                factors.append(_P0 if value == 0 else _P1)
            elif j == target and value == 1:
                factors.append(_X)
            else:
                factors.append(_I2)
        return reduce(np.kron, factors)

    return term(0) + term(1)


def increment(d, delta):
    m = np.zeros((d, d))
    for j in range(d):
        m[(j + delta) % d, j] = 1.0
    return m


def circuit(alpha, d, delta):
    """U on B (x) A, B = (register Z_d, qubit c) of dimension 2d, A = (A1, A2) of dimension 4, A in |00> at the start.

    U = (Inc^delta on the register) . CNOT(c -> A2) . (G(alpha) on c) . CNOT(c -> A1), G(alpha) = cos(alpha/2) I - i sin(alpha/2) X.
    The factors are applied right to left; the order of the tensor factors is (register, c, A1, A2).
    """
    g = np.cos(alpha / 2) * _I2 - 1j * np.sin(alpha / 2) * _X
    u3 = _cnot(0, 2, 3) @ np.kron(g, np.eye(4)) @ _cnot(0, 1, 3)
    return np.kron(increment(d, delta), u3)


A_ZERO = np.diag([1.0, 0, 0, 0])


def deutsch_channel(u, d_b):
    """The matrix of E(rho) = Tr_A[U (rho (x) |00><00|) U^dagger] on row-major vectorised d_b x d_b matrices."""
    ch = np.zeros((d_b * d_b, d_b * d_b), dtype=complex)
    for i in range(d_b * d_b):
        unit = np.zeros(d_b * d_b, dtype=complex)
        unit[i] = 1.0
        out = u @ np.kron(unit.reshape(d_b, d_b), A_ZERO) @ u.conj().T
        ch[:, i] = out.reshape(d_b, 4, d_b, 4).trace(axis1=1, axis2=3).reshape(-1)
    return ch


def fixed_space(ch, tol=1e-9):
    """Orthonormal basis (columns) of the eigenvalue-1 space of the channel matrix."""
    _, s, vh = np.linalg.svd(ch - np.eye(ch.shape[0]))
    rank_deficit = int(np.sum(s < tol))
    return vh.conj().T[:, ch.shape[0] - rank_deficit:] if rank_deficit else np.zeros((ch.shape[0], 0), dtype=complex)


def uniform_residual(ch, d_b):
    uniform = (np.eye(d_b) / d_b).reshape(-1)
    return float(np.linalg.norm(ch @ uniform - uniform))


def kill_probability_d(u, rho, d_b):
    """P(A1 != A2) after one traversal, the loop system in rho."""
    out = u @ np.kron(rho, A_ZERO) @ u.conj().T
    pa = np.real(np.einsum("iaib->ab", out.reshape(d_b, 4, d_b, 4)))
    return float(pa[1, 1] + pa[2, 2])


def orbit_spread(basis, d, delta):
    """u_count: the largest spread of p_m = sum_c <m, c| X |m, c> inside an orbit of m -> m + delta (mod d)."""
    if d == 1 or basis.shape[1] == 0:
        return 0.0
    seen, orbits = set(), []
    for start in range(d):
        if start in seen:
            continue
        orbit, m = [], start
        while m not in orbit:
            orbit.append(m)
            m = (m + delta) % d
        seen.update(orbit)
        orbits.append(orbit)
    worst = 0.0
    for column in basis.T:
        x = column.reshape(2 * d, 2 * d)
        p = np.array([x[2 * m, 2 * m] + x[2 * m + 1, 2 * m + 1] for m in range(d)])
        for orbit in orbits:
            vals = p[orbit]
            worst = max(worst, float(np.abs(vals[:, None] - vals[None, :]).max()))
    return worst


def lloyd_amplitude_operator(u, d_b):
    """K = Tr_B(U) / dim B, an operator on A (4 x 4)."""
    return np.einsum("iaib->ab", u.reshape(d_b, 4, d_b, 4)) / d_b


def lloyd_amplitude_explicit(u, d_b):
    """The vector (<Phi|_{TB} (I_T (x) U)) (|Phi>_{TB} (x) |00>_A), built with the partner T, as the definition says."""
    phi = np.eye(d_b).reshape(-1) / np.sqrt(d_b)  # sum_j |j>_T |j>_B / sqrt(d_b)
    state = np.kron(phi, np.eye(4)[:, 0])  # order (T, B, A)
    full = np.kron(np.eye(d_b), u)
    out = (full @ state).reshape(d_b * d_b, 4)
    return phi.conj() @ out


def lloyd_weight(u, d_b):
    k = lloyd_amplitude_operator(u, d_b)
    v = k[:, 0]
    w = float(np.vdot(v, v).real)
    kill = (abs(v[1]) ** 2 + abs(v[2]) ** 2) / w if w > 1e-14 else float("nan")
    return w, float(kill)


def e2_case(alpha, d, delta):
    """All quantities of E2 for one case."""
    u = circuit(alpha, d, delta)
    d_b = 2 * d
    ch = deutsch_channel(u, d_b)
    basis = fixed_space(ch)
    uniform = np.eye(d_b) / d_b
    w, kill_p = lloyd_weight(u, d_b)
    trace_defect = float(np.abs(ch.reshape(d_b, d_b, d_b * d_b).trace(axis1=0, axis2=1) - np.eye(d_b).reshape(-1)).max())  # Tr E(X) = Tr X
    return dict(n_fix=int(basis.shape[1]), r_unif=uniform_residual(ch, d_b),
                p_kill_d=kill_probability_d(u, uniform, d_b), u_count=orbit_spread(basis, d, delta),
                w=w, p_kill_p=kill_p, trace_defect=trace_defect, u=u, d_b=d_b)


# ------------------------------------------------------------------ E3: the tape of records

N_RING = 600
SPREAD = 7


def detector_sites(k, n_sites=N_RING, spread=SPREAD):
    x0 = n_sites // 2
    return [x0 + (1 if j % 2 == 0 else -1) * spread * (j // 2 + 1) for j in range(k)]


def _tick_rho(rho, c):
    """rho[a, x, b, y] -> S C rho C^dagger S^dagger."""
    rho = np.einsum("ab,bxdy->axdy", c, rho)
    rho = np.einsum("de,bxey->bxdy", c.conj(), rho)
    out = np.empty_like(rho)
    out[0] = np.roll(rho[0], 1, axis=0)
    out[1] = np.roll(rho[1], -1, axis=0)
    out2 = np.empty_like(out)
    out2[:, :, 0] = np.roll(out[:, :, 0], 1, axis=2)
    out2[:, :, 1] = np.roll(out[:, :, 1], -1, axis=2)
    return out2


def _tick_psi(psi, c):
    mixed = np.einsum("ab,bx->ax", c, psi)
    return np.array([np.roll(mixed[0], 1), np.roll(mixed[1], -1)])


def echo_tape(k, theta, checkpoints, n_sites=N_RING, spread=SPREAD):
    """M(k, n, theta) at each n in checkpoints, with diagnostics. The density matrix of the walker with k detectors.

    After every tick each detector site copies its occupation into a fresh cell. Tracing the cells out removes the
    coherence between the sites of different classes: every detector site is a class of its own and all the other sites
    are one class. Coherence between the two components at one site is kept.
    """
    x0 = n_sites // 2
    c = coin(theta)
    sites = detector_sites(k, n_sites, spread)
    classes = np.zeros(n_sites, dtype=int)
    for j, s in enumerate(sites):
        classes[s] = j + 1
    keep = (classes[:, None] == classes[None, :]).astype(float)[None, :, None, :]
    psi = np.zeros((2, n_sites), dtype=complex)
    psi[0, x0] = 1.0
    phi = psi.copy()
    rho = np.einsum("ax,by->axby", psi, psi.conj())
    out = {}
    for n in range(1, max(checkpoints) + 1):
        rho = _tick_rho(rho, c)
        if k:
            rho = rho * keep
        phi = _tick_psi(phi, c)
        if n in checkpoints:
            echo = float(np.einsum("ax,axby,by->", phi.conj(), rho, phi).real)
            trace = float(np.einsum("axax->", rho).real)
            herm = float(np.abs(rho - rho.transpose(2, 3, 0, 1).conj()).max())
            p_site = np.einsum("axax->x", rho).real
            reach = np.abs(np.arange(n_sites) - x0)
            beyond = float(p_site[reach > n].sum())
            out[n] = dict(M=echo, trace=trace, hermitian_defect=herm, beyond_light_cone=beyond)
    return out


def echo_tape_enumeration(k, n, theta, n_sites=41, spread=3):
    """M by the sum over every tape: each tape's unnormalised walker vector overlapped with phi_n, squared and added."""
    x0 = n_sites // 2
    c = coin(theta)
    sites = detector_sites(k, n_sites, spread)
    start = np.zeros((2, n_sites), dtype=complex)
    start[0, x0] = 1.0
    branches = {(): start}
    phi = start.copy()
    for _ in range(n):
        new = {}
        for tape, psi in branches.items():
            moved = _tick_psi(psi, c)
            rest = moved.copy()
            for j, s in enumerate(sites):
                part = np.zeros_like(moved)
                part[:, s] = moved[:, s]
                rest[:, s] = 0.0
                if np.any(part):
                    new[tape + (j + 1,)] = part
            if np.any(rest):
                new[tape + (0,)] = rest
        branches = new
        phi = _tick_psi(phi, c)
    return float(sum(abs(np.vdot(phi, psi)) ** 2 for psi in branches.values()))


def echo_tape_dense(k, n, theta, n_sites=41, spread=3):
    """The density-matrix model on the small ring of the enumeration control."""
    return echo_tape(k, theta, (n,), n_sites, spread)[n]["M"]


# ------------------------------------------------------------------ Addendum: the boundary condition of the interface


def interface_amplitude(omega, theta0, thetab):
    """r = beta/alpha of the interface of `interface`, and the lower component d of the wave at site -1 (before the coin),
    for a unit-flux transmitted wave. Same conventions as `interface`."""
    chi_r, k = right_mover(omega, theta0)
    chi_l, _ = left_mover(omega, theta0)
    psi0, _ = right_mover(omega, thetab)
    m_out, m_b, phase = coin(theta0), coin(thetab), np.exp(1j * omega)
    d = phase * (m_b[1, 0] * psi0[0] + m_b[1, 1] * psi0[1])
    u = (psi0[0] / phase - m_out[0, 1] * d) / m_out[0, 0]
    basis = np.column_stack([np.exp(-1j * k) * chi_r, np.exp(1j * k) * chi_l])
    alpha, beta = np.linalg.solve(basis, np.array([u, d]))
    return complex(beta / alpha), complex(d)


def absorber_amplitude(omega, theta0):
    """r of a unit absorber at site 0 (both components removed after every tick, D1-105 with gamma = 1) in the theta0 region.

    Stationary condition: the state at site 0 is zero after the tick, so the lower component fed into site -1 is zero,
    i.e. the wave of sites <= -1, alpha e^{-ik} chi_r + beta e^{ik} chi_l, has zero lower component at site -1.
    """
    chi_r, k = right_mover(omega, theta0)
    chi_l, _ = left_mover(omega, theta0)
    return complex(-np.exp(-2j * k) * chi_r[1] / chi_l[1])
