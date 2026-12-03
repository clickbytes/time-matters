"""Independent replication of P14 (quantum twin paradox on the walk).

Method: REAL-SPACE evolution on a ring (np.roll shifts and a per-site coin), not
momentum-space evolution. The initial packets are built once from the positive-band
eigenvectors (gauge: upper component real and non-negative, which is smooth in k).
The translation T of path B is a fractional shift by the centroid separation of the
level-1 packets (done by FFT phases on the final state) followed by the real-space
boost exp(-i dk x). Gaussian amplitude exp(-x^2/(4 sigma_x^2)), so |psi|^2 has
standard deviation sigma_x.

Coherent prediction (V_coh), derived in the report: with w(k) = |a(k)|^2,
    O_j(n) = sum_k w(k) <chi(k; th_jA) | chi(k+dk; th_jB)>
             * exp(-i n [w(k+dk; th_jB) - w(k; th_jA)]) * exp(i (k+dk) s(n)),
    V_coh = |(O_1 + O_2)/2| / |O_1|,
where s(n) is the centroid separation of the level-1 packets, which T removes.
"""

import numpy as np
from scipy.optimize import brentq

SIGMA_X = 20.0
THETA = 0.3


def omega(k, theta):
    return np.arccos(np.cos(k) * np.cos(theta))


def chi(k, theta):
    """Positive-band spinor with real non-negative upper component."""
    k = np.asarray(k, dtype=float)
    lam = np.exp(-1j * omega(k, theta))
    v1 = np.sin(theta) * np.ones_like(k, dtype=complex)
    v2 = -1j * (np.cos(theta) - lam * np.exp(1j * k))
    norm = np.sqrt(np.abs(v1) ** 2 + np.abs(v2) ** 2)
    return v1 / norm, v2 / norm


def speed(k, theta):
    return np.cos(theta) * np.sin(k) / np.sin(omega(k, theta))


def momentum_at_speed(v, theta=THETA):
    if v == 0:
        return 0.0
    return brentq(lambda k: speed(k, theta) - v, 1e-9, 1.0, xtol=1e-15)


def packet(N, k0, theta):
    k = 2 * np.pi * np.fft.fftfreq(N)
    a = np.exp(-(SIGMA_X**2) * (k - k0) ** 2)
    c1, c2 = chi(k, theta)
    psi = np.array([np.fft.ifft(a * c1), np.fft.ifft(a * c2)])
    return psi / np.sqrt(np.sum(np.abs(psi) ** 2))


def thetas_and_momenta(kind, par, eta):
    """Order of states: A1, A2, B1, B2."""
    if kind == "S":
        tb = THETA * (1 + par)
        th = [THETA, THETA * (1 + eta), tb, tb * (1 + eta)]
        ks = [0.0, 0.0, 0.0, 0.0]
    else:
        th = [THETA, THETA * (1 + eta)] * 2
        kv = momentum_at_speed(par)
        ks = [0.0, 0.0, kv, kv]
    return th, ks


def visibility(kind, par, eta, nmax=4000, N=None):
    """Return n, V(n), O1(n), O2(n) from real-space evolution."""
    th, ks = thetas_and_momenta(kind, par, eta)
    if N is None:
        N = 4096 if kind == "S" else 8192
    psi = np.array([packet(N, k, t) for k, t in zip(ks, th)])  # (4, 2, N)
    x = np.fft.fftfreq(N, 1.0 / N)
    q = 2 * np.pi * np.fft.fftfreq(N)
    dk = ks[2] - ks[0]
    boost = np.exp(-1j * dk * x)
    c = np.cos(th)[:, None]
    s = np.sin(th)[:, None]
    O = np.zeros((2, nmax + 1), dtype=complex)
    u, d = psi[:, 0], psi[:, 1]
    for n in range(nmax + 1):
        if n > 0:
            u2 = c * u - 1j * s * d
            d2 = -1j * s * u + c * d
            u, d = np.roll(u2, 1, axis=1), np.roll(d2, -1, axis=1)
        if kind == "S":
            shift = 0.0
        else:
            prob = np.abs(u[:2]) ** 2 + np.abs(d[:2]) ** 2  # A1, B1 are indices 0 and 2 below
            pa = np.abs(u[0]) ** 2 + np.abs(d[0]) ** 2
            pb = np.abs(u[2]) ** 2 + np.abs(d[2]) ** 2
            shift = float(np.sum(x * pb) - np.sum(x * pa))
            del prob
        for j in range(2):
            a_u, a_d = u[j], d[j]
            b_u, b_d = u[2 + j], d[2 + j]
            if kind == "V":
                ph = np.exp(1j * q * shift)
                b_u = np.fft.ifft(np.fft.fft(b_u) * ph) * boost
                b_d = np.fft.ifft(np.fft.fft(b_d) * ph) * boost
            O[j, n] = np.vdot(a_u, b_u) + np.vdot(a_d, b_d)
    V = np.abs(0.5 * (O[0] + O[1])) / np.abs(O[0])
    return np.arange(nmax + 1), V, O[0], O[1]


def k_weights(width_sigmas=9.0, num=4001):
    sk = 1.0 / (2 * SIGMA_X)
    k = np.linspace(-width_sigmas * sk, width_sigmas * sk, num)
    w = np.exp(-(k**2) / (2 * sk**2))
    return k, w / w.sum()


def v_zych(kind, par, eta, n):
    """Protocol V_Z. S: value at k=0. V: |cos(dphi_k/2)| averaged over |a(k)|^2."""
    th, ks = thetas_and_momenta(kind, par, eta)
    if kind == "S":
        d_a = omega(0.0, th[1]) - omega(0.0, th[0])
        d_b = omega(0.0, th[3]) - omega(0.0, th[2])
        return np.abs(np.cos(n * (d_a - d_b) / 2))
    k, w = k_weights()
    dk = ks[2]
    d_a = omega(k, th[1]) - omega(k, th[0])
    d_b = omega(k + dk, th[3]) - omega(k + dk, th[2])
    phi = np.outer(n, d_a - d_b)
    return np.abs(np.cos(phi / 2)) @ w


def v_coherent(kind, par, eta, n, shift=None, spinor=True):
    """Coherent wave-packet prediction (see module docstring).

    shift: centroid separation s(n) of the level-1 packets; default
    s0 + n * (<v>_B - <v>_A), <.> the |a|^2 average at level 1, s0 the initial
    centroid offset (Berry connection of the gauge, ~0.15 site).
    """
    th, ks = thetas_and_momenta(kind, par, eta)
    k, w = k_weights()
    dk = ks[2]
    if shift is None:
        if kind == "V":
            # centroid separation of the level-1 packets: initial (Berry-connection) offset + n * velocity difference
            x = np.fft.fftfreq(8192, 1.0 / 8192)
            cen = lambda p: np.sum(x * (np.abs(p[0]) ** 2 + np.abs(p[1]) ** 2))
            s0 = cen(packet(8192, ks[2], th[2])) - cen(packet(8192, ks[0], th[0]))
            shift = s0 + n * (np.sum(w * speed(k + dk, th[2])) - np.sum(w * speed(k, th[0])))
        else:
            shift = 0 * n
    O = []
    for j in range(2):
        pa, pb = th[j], th[2 + j]
        if spinor:
            a1, a2 = chi(k, pa)
            b1, b2 = chi(k + dk, pb)
            ov = np.conj(a1) * b1 + np.conj(a2) * b2
        else:
            ov = np.ones_like(k, dtype=complex)
        dw = omega(k + dk, pb) - omega(k, pa)
        phase = np.exp(-1j * np.outer(n, dw) + 1j * np.outer(shift, k + dk))
        O.append(phase @ (w * ov))
    return np.abs(0.5 * (O[0] + O[1])) / np.abs(O[0])


CASES = [("S", b, e) for b in (1e-3, 1e-2) for e in (1e-3, 1e-2)] + [
    ("V", v, e) for v in (0.1, 0.3) for e in (1e-3, 1e-2)
]


def main():
    import csv
    import sys

    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    for kind, par, eta in CASES:
        n, V, O1, O2 = visibility(kind, par, eta, nmax)
        vz = v_zych(kind, par, eta, n)
        # coherent prediction with the exact (measured) shift is implicit in the analytic one
        vc = v_coherent(kind, par, eta, n)
        vc_ns = v_coherent(kind, par, eta, n, spinor=False)
        print(
            f"{kind} par={par:g} eta={eta:g}  max|V-VZ|={np.max(np.abs(V - vz)):.3e}"
            f"  max|V-Vcoh|={np.max(np.abs(V - vc)):.3e}  (no spinor ov: {np.max(np.abs(V - vc_ns)):.3e})"
            f"  min V={V.min():.6f}"
        )


if __name__ == "__main__":
    main()
