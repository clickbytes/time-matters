"""P04: Loschmidt echo and coarse-grained entropy of the coined walk on a ring (see protocol.md).

One tick is U = S C(theta_x): the coin exp(-i theta_x X) on every site, then the shift
(upper component one site to the right, lower component one site to the left).
"""

import numpy as np

N = 2048
BIN = 16
CENTRE = N // 2


def initial():
    """One site, upper component."""
    psi = np.zeros((2, N), dtype=complex)
    psi[0, CENTRE] = 1.0
    return psi


def angles(theta, delta=0.0, kind="uniform", seed=0):
    """Site array of rest phases: theta + delta (uniform) or theta + delta * U[-1, 1] (disordered, seed 0)."""
    if kind == "uniform":
        return np.full(N, theta + delta)
    noise = np.random.default_rng(seed).uniform(-1.0, 1.0, N)
    return theta + delta * noise


def step(psi, theta_x):
    c, s = np.cos(theta_x), np.sin(theta_x)
    u, d = psi
    nu = c * u - 1j * s * d
    nd = c * d - 1j * s * u
    return np.array([np.roll(nu, 1), np.roll(nd, -1)])


def step_back(psi, theta_x):
    """Exact inverse of step: unshift, then the coin with -theta."""
    c, s = np.cos(theta_x), np.sin(theta_x)
    u, d = np.roll(psi[0], -1), np.roll(psi[1], 1)
    return np.array([c * u + 1j * s * d, c * d + 1j * s * u])


def evolve(psi, theta_x, n):
    for _ in range(n):
        psi = step(psi, theta_x)
    return psi


def evolve_back(psi, theta_x, n):
    for _ in range(n):
        psi = step_back(psi, theta_x)
    return psi


def probability(psi):
    return (np.abs(psi) ** 2).sum(axis=0)


def entropy(psi):
    """Shannon entropy of the position distribution in bins of 16 sites."""
    p = probability(psi).reshape(N // BIN, BIN).sum(axis=1)
    p = p[p > 0]
    return float(-(p * np.log(p)).sum())


def entropy_series(theta, n_max=1000):
    """S(n) for n = 0 ... n_max with the clean walk."""
    th = angles(theta)
    psi = initial()
    out = [entropy(psi)]
    for _ in range(n_max):
        psi = step(psi, th)
        out.append(entropy(psi))
    return np.array(out)


def slope_against_log_n(series, lo=50, hi=1000):
    """Least-squares slope of S against ln n over every integer n in [lo, hi]."""
    n = np.arange(lo, hi + 1)
    return float(np.polyfit(np.log(n), series[lo:hi + 1], 1)[0])


def reversal_errors(theta, checkpoints):
    """max |U^-n U^n psi - psi| and |S(after reversal) - S(0)| at each checkpoint n."""
    th = angles(theta)
    psi0 = initial()
    out = []
    for n in checkpoints:
        back = evolve_back(evolve(psi0, th, n), th, n)
        out.append((n, float(np.abs(back - psi0).max()), abs(entropy(back) - entropy(psi0))))
    return out


def echo_series(theta, delta, kind, n_max=1000):
    """M(n) = |<U'^n psi | U^n psi>|^2 for n = 0 ... n_max, equal to |<psi| U'^-n U^n |psi>|^2."""
    th, th2 = angles(theta), angles(theta, delta, kind)
    a = b = initial()
    out = [1.0]
    for _ in range(n_max):
        a, b = step(a, th), step(b, th2)
        out.append(float(np.abs(np.vdot(b, a)) ** 2))
    return np.array(out)


def echo_brute(theta, delta, kind, n):
    """The literal U'^-n U^n psi, then the overlap with psi."""
    th, th2 = angles(theta), angles(theta, delta, kind)
    psi = initial()
    back = evolve_back(evolve(psi, th, n), th2, n)
    return float(np.abs(np.vdot(psi, back)) ** 2)


def fit_regimes(m, floor=0.05):
    """Fits of ln M through the origin over n = 1 ... (last n before M first drops to the floor or below).

    Returns n_fit, the Gaussian coefficient a (ln M = -a n^2), the exponential rate (ln M = -rate n),
    the RMS residuals of ln M of both, and the same residuals divided by the RMS of ln M.
    """
    below = np.nonzero(m[1:] <= floor)[0]
    last = below[0] if len(below) else len(m) - 1  # index in m[1:], so n = last is the final one kept
    n = np.arange(1, last + 1)
    nan = float("nan")
    if len(n) < 3:
        return dict(n_fit=len(n), a_gauss=nan, rate_exp=nan, resid_gauss=nan, resid_exp=nan,
                    rel_gauss=nan, rel_exp=nan)
    y = np.log(m[1:last + 1])
    a = -float((n**2 * y).sum() / (n**4).sum())
    rate = -float((n * y).sum() / (n**2).sum())
    rg = float(np.sqrt(np.mean((y + a * n**2) ** 2)))
    re = float(np.sqrt(np.mean((y + rate * n) ** 2)))
    scale = float(np.sqrt(np.mean(y**2)))
    return dict(n_fit=len(n), a_gauss=a, rate_exp=rate, resid_gauss=rg, resid_exp=re,
                rel_gauss=rg / scale, rel_exp=re / scale)


def exponent(deltas, rates):
    """p in rate ~ delta^p from a least-squares line of ln rate against ln delta."""
    return float(np.polyfit(np.log(deltas), np.log(rates), 1)[0])


def m_at(psi_ref, theta, delta, kind, n):
    """M(n) = |<U'^n psi | psi_ref>|^2 where psi_ref = U^n psi."""
    return float(np.abs(np.vdot(evolve(initial(), angles(theta, delta, kind), n), psi_ref)) ** 2)


def delta_half(theta, kind, n=1000, lo=1e-5, hi=1.0, points=121, tol=1e-3):
    """Smallest error with M(n) = 1/2: log-grid scan for the first crossing, then bisection to tol relative."""
    ref = evolve(initial(), angles(theta), n)
    grid = np.logspace(np.log10(lo), np.log10(hi), points)
    prev = None
    for g in grid:
        if m_at(ref, theta, g, kind, n) < 0.5:
            break
        prev = g
    else:
        return float("nan")
    if prev is None:
        return float("nan")
    low, high = prev, g
    while (high - low) / high > tol:
        mid = 0.5 * (low + high)
        if m_at(ref, theta, mid, kind, n) < 0.5:
            high = mid
        else:
            low = mid
    return 0.5 * (low + high)
