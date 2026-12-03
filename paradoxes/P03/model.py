"""P03: the walk as a Page-Wootters history (H1 history state, H2 two-time test, H3 fifth coordinate).

Walk convention of P01/protocol.md: one tick is U = S C(theta), C = exp(-i theta X), S moves the upper component
one site to the right and the lower one to the left. On a ring of N_s sites the vector index is 2 x + c. A plane
wave exp(i k x) chi has the step matrix diag(exp(-ik), exp(ik)) C(theta) with eigenphase cos(omega) = cos k cos theta
and the positive-band eigenvalue exp(-i omega).
"""

import numpy as np
import scipy.linalg as sla

from hrcm import dispersion as disp

X = np.array([[0, 1], [1, 0]], dtype=complex)


# --- the walk on a ring -----------------------------------------------------------------------------


def ring_step(n_sites, theta):
    """Dense step U = S (1 x C(theta)) on a ring of n_sites sites, index 2 x + c."""
    coin = disp.coin(theta)
    shift = np.zeros((2 * n_sites, 2 * n_sites), dtype=complex)
    for x in range(n_sites):
        shift[2 * ((x + 1) % n_sites), 2 * x] = 1  # upper component moves right
        shift[2 * ((x - 1) % n_sites) + 1, 2 * x + 1] = 1  # lower component moves left
    return shift @ np.kron(np.eye(n_sites), coin)


def power(step, n):
    """U^n of a unitary matrix through its (complex) Schur form, which is diagonal for a normal matrix."""
    t, z = sla.schur(step, output="complex")
    return (z * np.diag(t) ** n) @ z.conj().T


def positive_spinor(k, theta):
    """Eigenvector of the 2 x 2 step at momentum k with eigenvalue exp(-i omega), upper component real and >= 0."""
    uk = np.diag([np.exp(-1j * k), np.exp(1j * k)]) @ disp.coin(theta)
    omega = np.arccos(np.cos(k) * np.cos(theta))
    values, vectors = np.linalg.eig(uk)
    vec = vectors[:, np.argmin(np.abs(values - np.exp(-1j * omega)))]
    vec = vec / np.linalg.norm(vec)
    if abs(vec[0]) > 1e-12:
        vec = vec * (abs(vec[0]) / vec[0])
    return vec


def gaussian_packet(n_sites, theta, k0, centre, width):
    """Normalised ring state: Gaussian envelope, momentum k0, positive-band spinor of the step."""
    x = np.arange(n_sites)
    d = (x - centre + n_sites / 2) % n_sites - n_sites / 2
    env = np.exp(-d**2 / (4 * width**2) + 1j * k0 * x)
    psi = np.kron(env, positive_spinor(k0, theta))
    return psi / np.linalg.norm(psi)


# --- H1: history state ----------------------------------------------------------------------------


def apply_w(history, step):
    """W = T x U on an array (N_t, d): (W Psi)[n + 1] = U Psi[n], clock index cyclic."""
    return np.roll(history @ step.T, 1, axis=0)


def history_state(step, psi, n_ticks):
    """Psi = N_t^(-1/2) sum_j W^j |0> x psi, built by applying W (no formula for U^n is used)."""
    d = len(psi)
    current = np.zeros((n_ticks, d), dtype=complex)
    current[0] = psi
    total = current.copy()
    for _ in range(n_ticks - 1):
        current = apply_w(current, step)
        total += current
    return total / np.sqrt(n_ticks)


def constraint_defect(step, psi, n_ticks):
    """(||W Psi - Psi||, closed form sqrt(2/N_t) ||U^N_t psi - psi|| / sqrt 2).

    Derivation: (W Psi)[n + 1] = U Psi[n] = Psi[n + 1] for n = 0 .. N_t - 2, so only the clock slice 0 differs:
    (W Psi)[0] - Psi[0] = N_t^(-1/2) (U^N_t psi - psi).
    """
    hist = history_state(step, psi, n_ticks)
    measured = np.linalg.norm(apply_w(hist, step) - hist)
    closed = np.sqrt(2 / n_ticks) * np.linalg.norm(power(step, n_ticks) @ psi - psi) / np.sqrt(2)
    return measured, closed


def conditional_state_error(step, psi, n_ticks):
    """max over n of || sqrt(N_t) <n|Psi> - U^n psi ||, with U^n from the Schur form."""
    hist = history_state(step, psi, n_ticks) * np.sqrt(n_ticks)
    t, z = sla.schur(step, output="complex")
    diag = np.diag(t)
    coef = z.conj().T @ psi
    return max(np.linalg.norm(hist[n] - z @ (diag**n * coef)) for n in range(n_ticks))


def minimal_period(step, max_ticks=64, tol=1e-10):
    """Smallest N <= max_ticks with U^N = 1, or 0 if none."""
    t, z = sla.schur(step, output="complex")
    diag = np.diag(t)
    for n in range(1, max_ticks + 1):
        if np.max(np.abs(diag**n - 1)) < tol:
            return n
    return 0


# --- H2: two-time test --------------------------------------------------------------------------------


def site_projector(n_sites, x):
    """Projector on both coin components of site x (matrix 2 N_s x 2 N_s)."""
    p = np.zeros(2 * n_sites)
    p[2 * x : 2 * x + 2] = 1
    return np.diag(p).astype(complex)


def p_naive(history, n_sites, x1, n1, x2, n2):
    """(a) Condition Psi on (n1, x1) with |n1><n1| x P_x1, then ask for (n2, x2) with |n2><n2| x P_x2."""
    cond = np.zeros_like(history)
    cond[n1] = site_projector(n_sites, x1) @ history[n1]
    norm = np.linalg.norm(cond) ** 2
    final = np.zeros_like(history)
    final[n2] = site_projector(n_sites, x2) @ cond[n2]
    return np.linalg.norm(final) ** 2 / norm


def p_sequential(step, psi, n_sites, x1, n1, x2, n2):
    """(b) ||P_x2 U^(n2-n1) P_x1 U^n1 psi||^2 / ||P_x1 U^n1 psi||^2."""
    first = site_projector(n_sites, x1) @ (power(step, n1) @ psi)
    second = site_projector(n_sites, x2) @ (power(step, n2 - n1) @ first)
    return np.linalg.norm(second) ** 2 / np.linalg.norm(first) ** 2, np.linalg.norm(first) ** 2


def memory_history(step, psi, n_sites, n_ticks, x1, n1):
    """History state of the clock x system x memory qubit with the recording interaction at clock reading n1.

    Memory M starts in |0>. At clock reading n1 the unitary V = P_x1 x X_M + (1 - P_x1) x 1_M acts on S x M
    (it flips the memory iff the system is at x1). The constraint is W' = (T x U x 1_M) . (control-V) and
    Psi' = N_t^(-1/2) sum_j W'^j |0> x psi x |0>. Array shape (N_t, d, 2).
    """
    d = len(psi)
    p = site_projector(n_sites, x1)
    q = np.eye(d) - p
    xm = np.array([[0, 1], [1, 0]], dtype=complex)
    v = np.kron(p, xm) + np.kron(q, np.eye(2))  # on S x M, index 2 s + m

    def apply(arr):
        arr = arr.copy()
        sm = arr[n1].reshape(2 * d)
        arr[n1] = (v @ sm).reshape(d, 2)
        arr = np.einsum("ab,nbm->nam", step, arr)
        return np.roll(arr, 1, axis=0)

    current = np.zeros((n_ticks, d, 2), dtype=complex)
    current[0, :, 0] = psi
    total = current.copy()
    for _ in range(n_ticks - 1):
        current = apply(current)
        total += current
    return total / np.sqrt(n_ticks)


def p_memory(history_m, n_sites, x2, n2):
    """(c) P(x2 | clock n2, memory = 1) = ||P_x2 <1|Psi'[n2]>||^2 / ||<1|Psi'[n2]>||^2."""
    branch = history_m[n2][:, 1]
    num = np.linalg.norm(site_projector(n_sites, x2) @ branch) ** 2
    return num / np.linalg.norm(branch) ** 2


# --- H3: fifth coordinate against Page-Wootters --------------------------------------------------------


def two_mass_state(n_sites, thetas, weights, j):
    """psi0 = sum_m c_m (plane wave k = 2 pi j / N_s, band spinor of theta_m) x |theta_m>; vector over (2 N_s) x 2."""
    k = 2 * np.pi * j / n_sites
    x = np.arange(n_sites)
    cols = []
    for theta in thetas:
        cols.append(np.kron(np.exp(1j * k * x), positive_spinor(k, theta)) / np.sqrt(n_sites))
    return k, np.array(cols).T * np.asarray(weights)[None, :]  # column m is c_m psi_m


def pw_conditional(n_sites, thetas, weights, j, n):
    """(i) Page-Wootters: U^n psi0 with U = sum_m U_theta_m x |theta_m><theta_m|, built from the step matrices.
    Returns the (2 N_s, 2) array of the history conditioned on clock reading n (column = mass label)."""
    _, cols = two_mass_state(n_sites, thetas, weights, j)
    out = cols.copy()
    for m, theta in enumerate(thetas):
        step = ring_step(n_sites, theta)
        v = out[:, m]
        for _ in range(n):
            v = step @ v
        out[:, m] = v
    return out


def s_bra(thetas, s):
    """<s| on the mass label: <s|theta_m> = exp(i theta_m s) (the phase +ims of D1-099)."""
    return np.exp(1j * np.asarray(thetas) * s)


def fifth_conditional(n_sites, thetas, weights, j, s, t):
    """(ii) D1-099: amplitude sum_m c_m a exp(i (theta_m s - omega(k, theta_m) t)) with the band spinor attached,
    contracted state <s|Psi(t)> of the (x, coin) space for plane-wave momentum k = 2 pi j / N_s."""
    k, cols = two_mass_state(n_sites, thetas, weights, j)
    omegas = np.array([disp.split_eigenphase(k, th, 0.0) for th in thetas])
    return cols @ np.exp(1j * (np.asarray(thetas) * s - omegas * t))


def rate(k, theta):
    """d omega / d theta of the walk at momentum k (hrcm.dispersion.split_rate with theta_2 = 0)."""
    return float(disp.split_rate(k, theta, 0.0))
