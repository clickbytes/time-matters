"""Independent replication of Part L of the uneven-field protocol (issue #4).

Method that differs from a position-space loop: the coin acts in position space,
the shift in momentum space (FFT, phases exp(-ik) on the upper and exp(+ik) on the
lower component); the smooth pattern is built in Fourier space from its structure
factor. Own seeds: default_rng([977, case, stream]).
"""

import csv
import time
from pathlib import Path

import numpy as np

N = 4096
S_WIDTH = 64.0
X0 = 512
LC = 8.0
REALISATIONS = 200
BOOT = 200
SAMPLE = np.arange(50, 2001, 50)
HERE = Path(__file__).resolve().parent


# ---------------------------------------------------------------- uniform step
def wmat(k, theta):
    z = np.diag([np.exp(-1j * k), np.exp(1j * k)])
    x = np.cos(theta) * np.eye(2) - 1j * np.sin(theta) * np.array([[0, 1], [1, 0]])
    return z @ x


def omega_of(k, theta):
    return np.arccos(np.cos(k) * np.cos(theta))


def velocity(k, theta):
    return np.sin(k) * np.cos(theta) / np.sin(omega_of(k, theta))


def rate_d(k, theta):
    return np.tan(theta) / np.tan(omega_of(k, theta))


def chi_positive(k, theta):
    """Eigenvector of W(k) with eigenvalue exp(-i omega); first component real, >= 0 (smooth gauge)."""
    k = np.atleast_1d(np.asarray(k, dtype=float))
    out = np.zeros((k.size, 2), dtype=complex)
    for i, kk in enumerate(k):
        w, v = np.linalg.eig(wmat(kk, theta))
        j = int(np.argmin(w.imag))  # exp(-i omega), omega in (0, pi): imaginary part negative
        vec = v[:, j]
        ref = vec[0] if abs(vec[0]) > 1e-9 else vec[1]
        vec = vec * np.exp(-1j * np.angle(ref))
        out[i] = vec / np.linalg.norm(vec)
    return out


def matrix_elements(theta, k):
    """(|<chi(k)|X|chi(k)>|^2, |<chi(-k)|X|chi(k)>|^2) from eigenvectors of W."""
    x = np.array([[0, 1], [1, 0]])
    c1 = chi_positive(k, theta)[0]
    c2 = chi_positive(-k, theta)[0]
    return abs(c1.conj() @ x @ c1) ** 2, abs(c2.conj() @ x @ c1) ** 2


# --------------------------------------------------------------------- patterns
def kgrid(n=N):
    return 2 * np.pi * np.fft.fftfreq(n)


def smooth_kernel_ft(n=N, lc=LC):
    """Fourier transform of g(x) = exp(-x^2/lc^2) on the periodic ring."""
    x = np.arange(n)
    x = np.minimum(x, n - x)
    return np.fft.fft(np.exp(-(x / lc) ** 2)).real, np.exp(-(x / lc) ** 2)


def smooth_correlation(n=N, lc=LC):
    """C(x) of the kernel actually used, and its structure factor on the k grid."""
    gh, g = smooth_kernel_ft(n, lc)
    chat = gh ** 2 / np.sum(g ** 2)  # structure factor, real, even, mean over q equals C(0) = 1
    corr = np.fft.ifft(chat).real
    return corr, chat


def chat_at(q, pattern, n=N, lc=LC):
    """Chat(q) = sum_x C(x) cos(q x) for the pattern (white: 1)."""
    if pattern == "white":
        return 1.0
    corr, _ = smooth_correlation(n, lc)
    x = np.arange(n)
    x = np.where(x > n // 2, x - n, x)
    return float(np.sum(corr * np.cos(q * x)))


def draw_pattern(rng, count, pattern, n=N, lc=LC):
    """Unit-variance Gaussian patterns, array (count, n)."""
    eta = rng.standard_normal((count, n))
    if pattern == "white":
        return eta
    _, chat = smooth_correlation(n, lc)
    return np.fft.ifft(np.sqrt(chat) * np.fft.fft(eta, axis=-1), axis=-1).real


def draw_pair(case, count, pattern, rho):
    ea = draw_pattern(np.random.default_rng([977, case, 0]), count, pattern)
    ep = draw_pattern(np.random.default_rng([977, case, 1]), count, pattern)
    return ea, rho * ea + np.sqrt(1 - rho ** 2) * ep


# ------------------------------------------------------------------- the walk
def phases(n=N):
    k = kgrid(n)
    return np.exp(-1j * k), np.exp(1j * k)


def step(psi, c, s, ph):
    """psi (..., 2, n); coin in position space, shift in momentum space."""
    u, d = psi[..., 0, :], psi[..., 1, :]
    nu = c * u - 1j * s * d
    nd = c * d - 1j * s * u
    out = np.empty_like(psi)
    out[..., 0, :] = np.fft.ifft(np.fft.fft(nu, axis=-1) * ph[0], axis=-1)
    out[..., 1, :] = np.fft.ifft(np.fft.fft(nd, axis=-1) * ph[1], axis=-1)
    return out


def dense_step(theta_x):
    """Explicit 2n x 2n matrix, index = comp * n + x: shift matrix times site coin."""
    n = theta_x.size
    coin = np.zeros((2 * n, 2 * n), dtype=complex)
    for x in range(n):
        c, s = np.cos(theta_x[x]), np.sin(theta_x[x])
        coin[x, x] = coin[n + x, n + x] = c
        coin[x, n + x] = coin[n + x, x] = -1j * s
    shift = np.zeros((2 * n, 2 * n))
    for x in range(n):
        shift[(x + 1) % n, x] = 1.0  # upper: one site to the right
        shift[n + (x - 1) % n, n + x] = 1.0  # lower: one site to the left
    return shift @ coin


def packet(theta0, k0, x0=X0, n=N, s=S_WIDTH):
    k = kgrid(n)
    g = np.exp(-((k - k0) ** 2) * s ** 2) * np.exp(-1j * k * x0)
    chi = chi_positive(k, theta0)
    hat = g[:, None] * chi  # (n, 2)
    psi = np.fft.ifft(hat.T, axis=-1)
    return psi / np.sqrt(np.sum(np.abs(psi) ** 2))


def overlap(a, b):
    return np.sum(a.conj() * b, axis=(-2, -1))


def run_batches(psi0, coin_at, ticks, measure, count, batch=25):
    ph = phases(psi0.shape[-1])
    out = []
    for lo in range(0, count, batch):
        hi = min(count, lo + batch)
        psi = np.broadcast_to(psi0, (hi - lo,) + psi0.shape).astype(complex).copy()
        rows = []
        tset = set(ticks)
        for t in range(1, max(ticks) + 1):
            c, s = coin_at(t, lo, hi)
            psi = step(psi, c, s, ph)
            if t in tset:
                rows.append(measure(psi))
        out.append(np.stack(rows, axis=1))
    return np.concatenate(out, axis=0)


def static_coin(theta_x):
    """theta_x (R, T, n) -> coin_at returning cos, sin broadcast to (hi-lo, T, n)."""
    c_all, s_all = np.cos(theta_x), np.sin(theta_x)
    return lambda t, lo, hi: (c_all[lo:hi], s_all[lo:hi])


# ---------------------------------------------------------------- statistics
def fit_through_origin(n, y):
    n = np.asarray(n, float)
    return float(np.sum(n * y) / np.sum(n * n))


def visibility(c):
    """c (R, ticks) complex -> |mean over realisations|."""
    return np.abs(c.mean(axis=0))


def boot_fit(c, ticks, boot_rng, mode="log"):
    """Bootstrap over realisations; returns (fit, standard error). mode log: -ln V = Gamma n."""
    r = c.shape[0]
    fit = fit_through_origin(ticks, -np.log(visibility(c)))
    fits = []
    for _ in range(BOOT):
        idx = boot_rng.integers(0, r, r)
        fits.append(fit_through_origin(ticks, -np.log(visibility(c[idx]))))
    return fit, float(np.std(fits, ddof=1))


def boot_visibility_se(c, boot_rng):
    r = c.shape[0]
    vs = []
    for _ in range(BOOT):
        idx = boot_rng.integers(0, r, r)
        vs.append(visibility(c[idx]))
    return np.std(np.array(vs), axis=0, ddof=1)


def predictions(theta0, k0, pattern):
    v = velocity(k0, theta0)
    d = rate_d(k0, theta0)
    gf = theta0 ** 2 * d ** 2 * chat_at(0.0, pattern) / v
    gb = theta0 ** 2 * chat_at(2 * k0, pattern) / v
    return v, d, gf, gb  # rates per unit sigma^2 are applied by the caller


# ---------------------------------------------------------------------- cases
def case_l1(case, name, theta0, k0, pattern, sigma, rho):
    v, d, gf, gb = predictions(theta0, k0, pattern)
    gamma_pred = (1 - rho) * sigma ** 2 * (gf + gb)
    ticks = [int(n) for n in SAMPLE if gamma_pred * n <= 2.5 + 1e-12]
    eligible = gamma_pred * 2000 >= 0.5 and len(ticks) >= 5
    ea, eb = draw_pair(case, REALISATIONS, pattern, rho)
    th = np.stack([theta0 * (1 + sigma * ea), theta0 * (1 + sigma * eb)], axis=1)
    psi0 = np.broadcast_to(packet(theta0, k0), (2, 2, N))
    c = run_batches(psi0, static_coin(th), ticks, lambda p: overlap(p[:, 0], p[:, 1]), REALISATIONS)
    fit, se = boot_fit(c, ticks, np.random.default_rng([977, case, 9]))
    ok = abs(fit - gamma_pred) <= max(0.10 * gamma_pred, 3 * se)
    note = f"eligible={eligible}; ticks={len(ticks)}; v={v:.4f}; D={d:.4f}; Gf={sigma**2*gf:.3e}; Gb={sigma**2*gb:.3e}"
    return dict(case=case, set=name, params=f"theta0={theta0};k0={k0};{pattern};sigma={sigma};rho={rho}",
                predicted=gamma_pred, fitted=fit, se=se, passed=bool(ok if eligible else False), note=note)


def case_l2(case, theta0, k0, sigma, pattern="white"):
    v, d, gf, gb = predictions(theta0, k0, pattern)
    gamma_b = sigma ** 2 * gb
    ticks = [n for n in range(10, 2001, 10) if gamma_b * n <= 0.1 + 1e-12]
    eligible = len(ticks) >= 3
    ea = draw_pattern(np.random.default_rng([977, case, 0]), REALISATIONS, pattern)
    th = (theta0 * (1 + sigma * ea))[:, None, :]
    psi0 = packet(theta0, k0)[None]
    k = kgrid()
    chi = chi_positive(k, theta0)  # (n, 2)
    neg = k < 0

    def measure(p):
        ph = np.fft.fft(p[:, 0], axis=-1)  # (B, 2, n)
        amp = np.conj(chi[:, 0]) * ph[:, 0] + np.conj(chi[:, 1]) * ph[:, 1]
        tot = np.sum(np.abs(ph) ** 2, axis=(-2, -1))
        return np.sum(np.abs(amp[:, neg]) ** 2, axis=-1) / tot

    r = run_batches(psi0, static_coin(th), ticks, measure, REALISATIONS)  # (R, ticks)
    nn = np.array(ticks, float)
    fit = fit_through_origin(nn, r.mean(axis=0))
    rng = np.random.default_rng([977, case, 9])
    fits = [fit_through_origin(nn, r[rng.integers(0, REALISATIONS, REALISATIONS)].mean(axis=0)) for _ in range(BOOT)]
    se = float(np.std(fits, ddof=1))
    ok = abs(fit / gamma_b - 1) <= 0.15
    note = f"eligible={eligible}; ticks={len(ticks)}; ratio={fit/gamma_b:.3f}; v={v:.4f}"
    return dict(case=case, set="L2", params=f"theta0={theta0};k0={k0};{pattern};sigma={sigma};one track",
                predicted=gamma_b, fitted=fit, se=se, passed=bool(ok if eligible else False), note=note)


def case_l3(case, theta0, k0, sigma, dsep=256):
    v, d, gf, gb = predictions(theta0, k0, "smooth")
    gamma_f = sigma ** 2 * gf
    gamma_b = sigma ** 2 * gb
    plateau = np.exp(-gamma_f * dsep / v)
    ticks = [int(n) for n in SAMPLE]
    ea = draw_pattern(np.random.default_rng([977, case, 0]), REALISATIONS, "smooth")
    th = np.repeat((theta0 * (1 + sigma * ea))[:, None, :], 2, axis=1)  # same pattern for both packets
    psi0 = np.stack([packet(theta0, k0, X0), packet(theta0, k0, X0 - dsep)])

    def measure(p):
        return overlap(p[:, 0], np.roll(p[:, 1], dsep, axis=-1))  # T_d: shift forward by d

    c = run_batches(psi0, static_coin(th), ticks, measure, REALISATIONS)
    vis = visibility(c)
    se = boot_visibility_se(c, np.random.default_rng([977, case, 9]))
    sel = np.array(ticks) >= 2 * dsep / v
    dev = np.abs(vis - plateau)
    thr = np.maximum(0.05, 3 * se)
    ok1 = bool(np.all(dev[sel] <= thr[sel]))
    side = np.exp(-(gamma_f + gamma_b) * 2000)
    ratio = vis[-1] / side
    ok = ok1 and ratio >= 3
    note = (f"ticks>={2*dsep/v:.0f}: {int(sel.sum())}; max|V-plateau|={dev[sel].max():.4f}; "
            f"worst margin thr-dev={np.min(thr[sel]-dev[sel]):.4f}; V(2000)={vis[-1]:.4f}; "
            f"side-by-side pred={side:.4f}; ratio={ratio:.2f}; Gf={gamma_f:.3e}; Gb={gamma_b:.3e}")
    return dict(case=case, set="L3", params=f"theta0={theta0};k0={k0};smooth;sigma={sigma};d={dsep}",
                predicted=plateau, fitted=float(vis[-1]), se=float(se[-1]), passed=bool(ok), note=note)


def case_l4(case, theta0, k0, sigma, rho):
    gamma_pred = (1 - rho) * theta0 ** 2 * sigma ** 2
    ticks = [int(n) for n in SAMPLE if gamma_pred * n <= 2.5 + 1e-12]
    nmax = max(ticks)
    xa = np.random.default_rng([977, case, 2]).standard_normal((REALISATIONS, nmax + 1))
    xp = np.random.default_rng([977, case, 3]).standard_normal((REALISATIONS, nmax + 1))
    xb = rho * xa + np.sqrt(1 - rho ** 2) * xp
    th_t = theta0 * (1 + sigma * np.stack([xa, xb], axis=1))  # (R, 2, t)

    def coin_at(t, lo, hi):
        th = th_t[lo:hi, :, t][:, :, None]
        return np.cos(th), np.sin(th)

    psi0 = np.broadcast_to(packet(theta0, k0), (2, 2, N))
    c = run_batches(psi0, coin_at, ticks, lambda p: overlap(p[:, 0], p[:, 1]), REALISATIONS)
    fit, se = boot_fit(c, ticks, np.random.default_rng([977, case, 9]))
    ok = abs(fit - gamma_pred) <= max(0.05 * gamma_pred, 3 * se)
    return dict(case=case, set="L4", params=f"theta0={theta0};k0={k0};uniform redrawn;sigma={sigma};rho={rho}",
                predicted=gamma_pred, fitted=fit, se=se, passed=bool(ok), note=f"ticks={len(ticks)}")


def case_l5(case, theta0, k0, sigma, count=5):
    ea, eb = draw_pair(case, count, "white", 0.0)
    th = np.stack([theta0 * (1 + sigma * ea), theta0 * (1 + sigma * eb)], axis=1)  # theta0 = 0: all zero
    psi0 = np.broadcast_to(packet(theta0, k0), (2, 2, N))
    ticks = list(range(1, 2001))
    c = run_batches(psi0, static_coin(th), ticks, lambda p: overlap(p[:, 0], p[:, 1]), count, batch=count)
    dev = float(np.max(np.abs(c - 1)))
    return dict(case=case, set="L5", params=f"theta0={theta0};k0={k0};white;sigma={sigma};realisations={count}",
                predicted=0.0, fitted=dev, se=float("nan"), passed=bool(dev < 1e-12),
                note="fitted = max |c-1| over all realisations and ticks 1..2000")


FIELDS = ["case", "set", "params", "predicted", "fitted", "se", "passed", "note"]


def main():
    t0 = time.time()
    rows = []
    for fn in (lambda: case_l1(1, "L1 smooth", 0.1, 0.05, "smooth", 0.05, 0.0),
               lambda: case_l1(2, "L1 smooth", 0.2, 0.4, "smooth", 0.1, 0.5),
               lambda: case_l1(3, "L1 white", 0.2, 0.1, "white", 0.1, 0.0),
               lambda: case_l2(4, 0.1, 0.05, 0.2),
               lambda: case_l3(5, 0.2, 0.4, 0.1),
               lambda: case_l4(6, 0.2, 0.0, 0.125, 0.5),
               lambda: case_l5(7, 0.0, 0.2, 0.2)):
        t = time.time()
        r = fn()
        rows.append(r)
        print(r["case"], r["set"], f"pred={r['predicted']:.6g} fit={r['fitted']:.6g} se={r['se']:.3g} "
              f"passed={r['passed']} [{time.time()-t:.0f}s]", flush=True)
        print("   ", r["note"], flush=True)
    with open(HERE / "replication.csv", "w", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        for r in rows:
            out = dict(r)
            for key in ("predicted", "fitted", "se"):
                out[key] = f"{r[key]:.6g}"
            w.writerow(out)
    print("matrix elements (theta0, k0, |<chi|X|chi>|^2, D^2, |<chi(-k)|X|chi(k)>|^2):")
    for th, k in [(0.1, 0.05), (0.1, 0.2), (0.2, 0.1), (0.2, 0.4)]:
        a, b = matrix_elements(th, k)
        print(th, k, f"{a:.12f}", f"{rate_d(k, th)**2:.12f}", f"{b:.12f}")
    print(f"wall time {time.time()-t0:.0f} s")


if __name__ == "__main__":
    main()
