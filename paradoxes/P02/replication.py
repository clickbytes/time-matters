"""Independent replication of P02 (time of arrival on the walk).

Method (different from tick-by-tick vector iteration of the lattice state):

* Renewal / first-detection amplitude recursion, matrix valued on the 2-dim coin
  space at D.  With a_n = <D|U^n|psi0> (2-vector), G_m = <D|U^m|D> (2x2) and
  mu = 1 - sqrt(1 - gamma), the pre-absorption amplitude at D at tick n obeys
      chi_n = a_n - mu * sum_{m<n} G_{n-m} chi_m ,    F(n) = gamma |chi_n|^2 .
  For gamma = 1 (mu = 1) this is the projective first-detection amplitude phi_n.
  It is used for every gamma here.  a_n and G_m come from the Bloch
  decomposition of the free walk (k space), never from a real-space evolution.
* Cross-check for every gamma: the one-tick operator M = diag(sqrt(1-gamma) on D) U
  as a sparse non-unitary matrix on the segment [-3400, 3400] with open (absorbing)
  ends; psi_n = M psi_{n-1} (sparse matrix powers), F(n) = gamma |P_D U psi_{n-1}|^2.
"""

import numpy as np
import scipy.sparse as sp

from hrcm.dispersion import coin, split_momentum_at_speed, split_velocity

X0 = -300
RING = 16384  # sites of the ring that defines the initial state and the free amplitudes
CUT = 6.0  # keep |k - k0| sigma < CUT (amplitude < 2e-16)
TICKS = 6000
LO = 3400  # half-length of the sparse segment: round trips from D within 6000 ticks stay inside
GAMMAS = (0.01, 0.03, 0.1, 0.3, 1.0)


def eigvec_plus(k, theta):
    """Positive-band eigenvector chi_+(k) (eigenvalue e^{-i omega}) and omega."""
    k = np.asarray(k, float)
    c, s = np.cos(theta), np.sin(theta)
    om = np.arccos(np.cos(k) * c)
    d = np.exp(-1j * k) * c - np.exp(-1j * om)
    u = 1j * np.exp(-1j * k) * s + 0 * d
    chi = np.stack([u, d], -1)
    return om, chi / np.linalg.norm(chi, axis=-1, keepdims=True)


def band_state(theta, velocities, sigma, ring=RING):
    """k indices, wrapped k values, omega, eigenvectors and coefficients c of the initial state."""
    kgrid = 2 * np.pi * np.arange(ring) / ring
    kgrid = (kgrid + np.pi) % (2 * np.pi) - np.pi
    c = np.zeros(ring, complex)
    for v0 in velocities:
        k0 = split_momentum_at_speed(v0, theta, 0.0)
        dk = kgrid - k0
        part = np.where(np.abs(dk) * sigma < CUT, np.exp(-((dk * sigma) ** 2)), 0.0)
        c += part / np.linalg.norm(part)
    c /= np.linalg.norm(c)
    idx = np.nonzero(np.abs(c) > 0)[0]
    om, chi = eigvec_plus(kgrid[idx], theta)
    return kgrid[idx], om, chi, c[idx]


def psi_real_space(xs, k, chi, c, ring=RING):
    """psi_x = ring^{-1/2} sum_j c_j chi_j e^{i k_j (x - X0)} on the sites xs."""
    out = np.zeros((len(xs), 2), complex)
    for a in range(0, len(xs), 256):
        ph = np.exp(1j * np.outer(xs[a : a + 256] - X0, k))
        out[a : a + 256] = (ph * c) @ chi / np.sqrt(ring)
    return out


def free_amplitudes(theta, k, om, chi, c, ticks=TICKS, ring=RING):
    """a_n = <D|U^n|psi0>, n = 1..ticks, from the band decomposition (D = site 0)."""
    w = c * np.exp(-1j * k * X0)
    cv = chi * w[:, None] / np.sqrt(ring)
    out = np.zeros((ticks, 2), complex)
    for a in range(0, ticks, 400):
        n = np.arange(a + 1, min(a + 400, ticks) + 1)
        out[a : a + len(n)] = np.exp(-1j * np.outer(n, om)) @ cv
    return out


def return_matrices(theta, ticks=TICKS, size=8192):
    """G_m = <D|U^m|D> = mean_k U(k)^m, m = 0..ticks, exact because m < size (trig polynomial)."""
    k = 2 * np.pi * np.arange(size) / size
    om, chi = eigvec_plus(k, theta)
    proj = np.einsum("ja,jb->jab", chi, chi.conj())  # P_+
    g = np.zeros((ticks + 1, 2, 2), complex)
    for a in range(0, ticks + 1, 400):
        m = np.arange(a, min(a + 400, ticks + 1))
        ang = np.outer(m, om)
        ce, se = np.cos(ang), np.sin(ang)
        # e^{-i w m} P + e^{i w m} (1 - P) = cos(wm) 1 + i sin(wm) (1 - 2P)
        mean_c = ce.mean(1)
        mean_s = se.mean(1)
        sp_ = np.einsum("mj,jab->mab", se, proj) / size
        eye = np.eye(2)
        g[a : a + len(m)] = (
            mean_c[:, None, None] * eye + 1j * mean_s[:, None, None] * eye - 2j * sp_
        )
    return g


def renewal(a, g, gammas):
    """F[g, n-1] = gamma |chi_n|^2 for every gamma (vectorised over gamma)."""
    ticks = len(a)
    gam = np.asarray(gammas, float)
    mu = 1 - np.sqrt(1 - gam)
    chi = np.zeros((ticks, len(gam), 2), complex)
    for n in range(1, ticks + 1):
        acc = np.zeros((len(gam), 2), complex)
        if n > 1:
            kern = g[n - 1 : 0 : -1]  # G_{n-1} .. G_1
            acc = np.einsum("mab,mgb->ga", kern, chi[: n - 1])
        chi[n - 1] = a[n - 1][None, :] - mu[:, None] * acc
    return gam[:, None] * np.sum(np.abs(chi) ** 2, axis=2).T


def sparse_step(theta, gamma, lo=-LO, hi=LO):
    """One-tick operator M = diag(s at D) S C on sites lo..hi, ordering index = 2 (x - lo) + comp."""
    n = hi - lo + 1
    c = coin(theta)
    cm = sp.kron(sp.identity(n), sp.csr_matrix(c), format="csr")
    rows, cols = [], []
    for x in range(lo, hi + 1):
        i = x - lo
        if x + 1 <= hi:  # u moves right
            rows.append(2 * (i + 1))
            cols.append(2 * i)
        if x - 1 >= lo:  # d moves left
            rows.append(2 * (i - 1) + 1)
            cols.append(2 * i + 1)
    shift = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(2 * n, 2 * n))
    u = shift @ cm
    diag = np.ones(2 * n)
    diag[2 * (0 - lo) : 2 * (0 - lo) + 2] = np.sqrt(1 - gamma)
    return u.tocsr(), sp.diags(diag).tocsr() @ u


def sparse_fpt(theta, gamma, psi0_full, ticks=TICKS, lo=-LO, hi=LO):
    """Same, but safe for gamma = 1: uses U and the projector separately."""
    u, m = sparse_step(theta, gamma, lo, hi)
    d0 = 2 * (0 - lo)
    psi = psi0_full.copy()
    f = np.zeros(ticks)
    for n in range(ticks):
        w = u @ psi
        f[n] = gamma * np.sum(np.abs(w[d0 : d0 + 2]) ** 2)
        w[d0 : d0 + 2] *= np.sqrt(1 - gamma)
        psi = w
    return f


def initial_segment(theta, velocities, sigma, lo=-LO, hi=LO):
    k, om, chi, c = band_state(theta, velocities, sigma)
    xs = np.arange(lo, hi + 1)
    psi = psi_real_space(xs, k, chi, c)
    return psi.reshape(-1), (k, om, chi, c), xs


def tv(f1, f2):
    return 0.5 * np.sum(np.abs(f1 / f1.sum() - f2 / f2.sum()))


def plane_wave_detection(k, theta):
    """Stationary scattering at gamma = 1: T = 0, R = (1-v)/(1+v), detection A = 2v/(1+v)."""
    v = split_velocity(k, theta, 0.0)
    return np.where(v > 0, 2 * v / (1 + v), 0.0)  # components with v < 0 never reach D


def run_state(theta, velocities, sigma, ticks=TICKS, gammas=GAMMAS, with_sparse=True):
    psi_seg, (k, om, chi, c), xs = initial_segment(theta, velocities, sigma)
    a = free_amplitudes(theta, k, om, chi, c, ticks)
    g = return_matrices(theta, ticks)
    f = renewal(a, g, gammas)
    out = {"gammas": np.asarray(gammas), "F": f}
    v = split_velocity(k, theta, 0.0)
    out["planewave_pdet1"] = float(np.sum(np.abs(c) ** 2 * plane_wave_detection(k, theta)))
    prob = np.sum(np.abs(psi_seg.reshape(-1, 2)) ** 2, axis=1)
    out["norm_segment"] = float(prob.sum())
    out["rightmost_site"] = int(xs[np.nonzero(prob > 1e-20)[0].max()])
    out["cone_tick"] = -out["rightmost_site"]
    if with_sparse:
        out["F_sparse"] = np.array([sparse_fpt(theta, gm, psi_seg, ticks) for gm in gammas])
    return out


STATES = {
    "single": [(th, v0) for th in (0.1, 0.3) for v0 in (0.3, 0.6)],
}


def main():
    rows = []
    for th, v0 in STATES["single"]:
        rows.append((f"theta={th} v0={v0}", th, [v0]))
    rows.append(("two-packet theta=0.1", 0.1, [0.3, 0.6]))
    rows.append(("slow theta=0.1 v0=0.1", 0.1, [0.1]))
    rows.append(("slow theta=0.3 v0=0.1", 0.3, [0.1]))
    for name, th, vel in rows:
        r = run_state(th, vel, 10.0)
        f, fs = r["F"], r["F_sparse"]
        gam = list(r["gammas"])
        pd = f.sum(1)
        i = {g: gam.index(g) for g in gam}
        first = [int(np.nonzero(f[i[g]] > 1e-12)[0][0]) + 1 for g in (0.03, 1.0)]
        print(name)
        print("  P_det", {g: round(float(pd[i[g]]), 6) for g in gam})
        print("  sparse-vs-renewal max|dF|", float(np.abs(f - fs).max()), " max rel dP", float(np.max(np.abs(fs.sum(1) / pd - 1))))
        print("  TV(0.03,1)", float(tv(f[i[0.03]], f[i[1.0]])), " planewave P1", r["planewave_pdet1"])
        print("  earliest tick F>1e-12 (g=.03,1):", first, " cone tick", r["cone_tick"], "norm", r["norm_segment"])


if __name__ == "__main__":
    main()
