"""Networks of two-level clocks with energy-energy couplings (HRCM 0.3).

    H = sum_i delta_i n_i - sum_{i<j} J_ij n_i n_j,     n_i = |1><1|_i

H is diagonal in the occupation basis. Basis index z encodes the occupations
with clock 0 as the most significant bit. Units: hbar = 1.

Assumed, not derived: the Hilbert-space formalism, the couplings and the
tensor-product split into clocks.
"""

import numpy as np


def occupations(n):
    """Array (2^n, n) of occupation numbers n_i for every basis state."""
    z = np.arange(2**n)
    return (z[:, None] >> np.arange(n - 1, -1, -1)) & 1


def _coupling_matrix(n, couplings):
    j = np.zeros((n, n))
    for (a, b), value in couplings.items():
        j[a, b] = j[b, a] = value
    return j


def network_energies(deltas, couplings):
    """Diagonal of H for gaps `deltas` and couplings {(i, j): J_ij}."""
    deltas = np.asarray(deltas, dtype=float)
    occ = occupations(len(deltas))
    j = _coupling_matrix(len(deltas), couplings)
    return occ @ deltas - 0.5 * np.einsum("zi,ij,zj->z", occ, j, occ)


def plus_state(n):
    """|+>^n, every clock in an equal superposition of its two levels."""
    return np.full(2**n, 2 ** (-n / 2), dtype=complex)


def evolve(energies, psi0, t):
    """exp(-i H t) psi0 for diagonal H."""
    return np.exp(-1j * np.asarray(energies) * t) * psi0


def reduced_clock(psi, i):
    """2x2 reduced density matrix of clock i."""
    n = psi.size.bit_length() - 1
    m = np.moveaxis(psi.reshape((2,) * n), i, 0).reshape(2, -1)
    return m @ m.conj().T


def visibility(psi, i):
    """Interference contrast V_i = 2 |rho_01| of clock i."""
    return 2 * abs(reduced_clock(psi, i)[0, 1])


def binary_entropy(p):
    """h_2(p) in bits."""
    p = np.asarray(p, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        h = -p * np.log2(p) - (1 - p) * np.log2(1 - p)
    return np.where((p <= 0) | (p >= 1), 0.0, h)


def clock_entropy(v):
    """Entropy [bits] of a clock whose reduced state has populations 1/2 and contrast v."""
    return binary_entropy((1 + np.asarray(v)) / 2)


def clock_frequency_moments(deltas, couplings, psi, i):
    """Mean and standard deviation of the conditional frequency of clock i.

    The frequency operator is delta_i - sum_j J_ij n_j; it is diagonal, so only
    the occupation distribution |psi|^2 of the other clocks matters.
    """
    n = len(deltas)
    freq = deltas[i] - occupations(n) @ _coupling_matrix(n, couplings)[i]
    p = np.abs(psi) ** 2
    mean = float(p @ freq)
    return mean, float(np.sqrt(max(p @ freq**2 - mean**2, 0.0)))


def visibility_from_shifts(shifts, probs, t):
    """|E[exp(i * shift * t)]|: contrast of a clock with a random frequency shift.

    `probs` is the distribution of the sources' occupation patterns and `shifts`
    the frequency shift each pattern induces. Only this diagonal distribution
    enters, so entangling (pure) and classically mixed sources with the same
    distribution give the same local contrast: dephasing alone does not prove
    entanglement.
    """
    return abs(np.sum(np.asarray(probs) * np.exp(1j * np.asarray(shifts) * t)))


def visibility_independent(j0, n, t):
    """Contrast for n independent sources in |+>, each coupled with j0/n."""
    return abs(np.cos(j0 * t / (2 * n))) ** n


def visibility_ghz(j0, t):
    """Contrast for n GHZ-correlated sources with total coupling j0 (independent of n)."""
    return abs(np.cos(j0 * t / 2))


def rate_sigma_independent(j0, n):
    """Frequency spread j0 / (2 sqrt(n)) for n independent sources in |+>."""
    return j0 / (2 * np.sqrt(n))


# --- Page-Wootters history states -------------------------------------------------


def history_state(energies, psi0, omega, d=None):
    """Stationary state of reference clock + network satisfying (H_R + H - E) Psi = 0.

    The reference clock has levels m = 0..d-1 with H_R = omega * m. Network
    energies must be integer multiples of omega: E_z = omega * q_z. Then

        Psi = sum_z psi0[z] |Q - q_z>_R |z>,     Q = max q_z,   E = omega * Q.

    Returns (Psi as an array of shape (d, dim), E).
    """
    q = np.asarray(energies, dtype=float) / omega
    qi = np.rint(q).astype(int)
    if not np.allclose(q, qi, atol=1e-9):
        raise ValueError("network energies must be integer multiples of omega")
    big_q = int(qi.max())
    levels = big_q - qi
    if d is None:
        d = int(levels.max()) + 1
    if levels.max() >= d:
        raise ValueError(f"reference clock needs at least {int(levels.max()) + 1} levels")
    psi = np.zeros((d, qi.size), dtype=complex)
    psi[levels, np.arange(qi.size)] = psi0
    return psi, omega * big_q


def constraint_residual(history, energies, omega, e_total):
    """Norm of (H_R + H - E) Psi."""
    d = history.shape[0]
    h = omega * np.arange(d)[:, None] + np.asarray(energies)[None, :] - e_total
    return float(np.linalg.norm(h * history))


def reading_time(k, d, omega):
    """Time t_k = 2 pi k / (d omega) associated with the k-th reading of the reference clock."""
    return 2 * np.pi * k / (d * omega)


def conditional_state(history, k):
    """sqrt(d) <t_k|Psi>, with |t_k> = d^(-1/2) sum_m exp(-i m omega t_k) |m>.

    Equals exp(i E t_k) exp(-i H t_k) psi0: the network evolves relative to the
    reading of the reference clock although the total state is stationary.
    """
    d = history.shape[0]
    return np.exp(2j * np.pi * np.arange(d) * k / d) @ history


def network_marginal(history):
    """Reduced density matrix of the network after tracing out the reference clock."""
    return history.T @ history.conj()


def fidelity(a, b):
    """|<a|b>|^2 for normalised-on-the-fly state vectors."""
    return float(abs(np.vdot(a, b)) ** 2 / (np.vdot(a, a).real * np.vdot(b, b).real))
