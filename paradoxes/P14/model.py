"""The quantum twin paradox on the walk (P14): visibility of a carrier with two internal rest phases.

Follows paradoxes/P14/protocol.md. Each external path is a Gaussian packet on the positive
band of a uniform walk, cos(omega) = cos(k) cos(theta). The state is evolved exactly in
momentum space, one path and one internal level at a time, so each packet lives in an
unbounded uniform region and never reaches a boundary. All overlaps are sums over a
momentum grid of spacing dk.
"""

from dataclasses import dataclass

import numpy as np

from hrcm import dispersion

THETA = 0.3  # rest phase theta_1 of level 1 on path A (q_1 b_A); the protocol fixes only ratios
SIGMA_X = 20.0  # Gaussian width of the packets in sites
KMAX = 0.25  # momentum window |k| <= KMAX; the amplitude exp(-sigma^2 k^2) is 1e-11 there
DK = 1e-4
WEIGHT = 0.5  # |c_j|^2
N_LIMIT = 4000


def omega(k, theta):
    """Positive eigenphase, cos(omega) = cos(k) cos(theta), written to keep small angles accurate."""
    return 2 * np.arcsin(np.sqrt(np.sin(theta / 2) ** 2 + np.cos(theta) * np.sin(np.asarray(k) / 2) ** 2))


def velocity(k, theta):
    """Group velocity d omega / d k."""
    return np.sin(k) * np.cos(theta) / np.sin(omega(k, theta))


def spinor(k, theta):
    """Positive-band eigenvector of diag(e^{-ik}, e^{ik}) C(theta), upper component real and positive."""
    k = np.asarray(k, dtype=float)
    lam = np.exp(-1j * omega(k, theta))
    m11 = np.exp(-1j * k) * np.cos(theta)
    top = -1j * np.exp(-1j * k) * np.sin(theta)
    bottom = lam - m11
    phase = top / np.abs(top)
    top, bottom = top / phase, bottom / phase
    norm = np.sqrt(np.abs(top) ** 2 + np.abs(bottom) ** 2)
    return top / norm, bottom / norm


@dataclass(frozen=True)
class Case:
    kind: str  # "S" height, "V" speed
    eta: float
    par: float  # beta in case S, group velocity v in case V
    theta: float = THETA
    k0_fixed: float = None  # test hook: use this momentum instead of the one of group velocity v

    @property
    def name(self):
        label = "beta" if self.kind == "S" else "v"
        return f"{self.kind}_eta{self.eta:g}_{label}{self.par:g}"

    @property
    def k0(self):
        if self.k0_fixed is not None:
            return self.k0_fixed
        if self.kind == "S" or self.par == 0:
            return 0.0
        return float(dispersion.split_momentum_at_speed(self.par, self.theta, 0.0))

    def thetas(self):
        """theta[path][level] for path A, B and level 1, 2."""
        a1 = self.theta
        b1 = self.theta * (1 + self.par) if self.kind == "S" else self.theta
        return {"A": (a1, a1 * (1 + self.eta)), "B": (b1, b1 * (1 + self.eta))}


def grid(dk):
    m = int(np.ceil(KMAX / dk))
    k = dk * np.arange(-m, m + 1)
    density = np.exp(-2 * SIGMA_X**2 * k**2)  # |a(k)|^2
    return k, density / density.sum()


def dk_for(n, speed_bound):
    """Grid spacing that resolves the phase slope n * speed_bound of the overlap integrand."""
    return min(DK, 1.0 / (max(n, 1) * speed_bound))


class Levels:
    """Everything of one case on one momentum grid that does not depend on the tick n."""

    def __init__(self, case, dk=DK):
        self.case = case
        self.k, self.w = grid(dk)
        k, w, k0 = self.k, self.w, case.k0
        th = case.thetas()
        self.s, self.d, self.dv = [], [], []
        for j in (0, 1):
            ta, tb = th["A"][j], th["B"][j]
            ua, da = spinor(k, ta)
            ub, db = spinor(k + k0, tb)
            self.s.append(w * (np.conj(ua) * ub + np.conj(da) * db))
            self.d.append(omega(k + k0, tb) - omega(k, ta))
            self.dv.append(float(np.sum(w * velocity(k + k0, tb)) - np.sum(w * velocity(k, ta))))
        # Rate of the internal phase difference of each path, per momentum, for the prediction.
        self.dw_a = omega(k, th["A"][1]) - omega(k, th["A"][0])
        self.dw_b = omega(k + k0, th["B"][1]) - omega(k + k0, th["B"][0])

    def overlap(self, j, ns, translation="common"):
        """<phi_{j,A}(n) | T phi_{j,B}(n)> for an array of ticks.

        T is boost by -k0 followed by a translation of B onto the centre of A. "common": one T for
        both levels, set by the carrier without splitting (level 1); "per_level": T_j set by level j.
        """
        ns = np.asarray(ns, dtype=float)
        out = np.empty(ns.shape, dtype=complex)
        shift = self.dv[0] if translation == "common" else self.dv[j]
        rate = self.d[j] - self.k * shift
        for lo in range(0, len(ns), 256):
            block = ns[lo : lo + 256]
            out[lo : lo + 256] = np.exp(-1j * np.outer(block, rate)) @ self.s[j]
        return out

    def visibility(self, ns, translation="common"):
        """V(n) of the protocol: the denominator is the level-1 overlap, i.e. theta_1 for both levels."""
        o1, o2 = self.overlap(0, ns, translation), self.overlap(1, ns, translation)
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.abs(WEIGHT * (o1 + o2)) / np.abs(o1)

    def prediction(self, ns, averaged=None):
        """V_Z(n) = |cos(dphi / 2)|, dphi = n (dw_A - dw_B); averaged over |a(k)|^2 in case V."""
        ns = np.asarray(ns, dtype=float)
        if averaged is None:
            averaged = self.case.kind == "V"
        if not averaged:
            i0 = len(self.k) // 2  # k = 0 for A and k = k0 for B; in case S both are the band bottom
            rate = self.dw_a[i0] - self.dw_b[i0]
            return np.abs(np.cos(ns * rate / 2))
        rate = self.dw_a - self.dw_b
        out = np.empty(ns.shape)
        for lo in range(0, len(ns), 256):
            block = ns[lo : lo + 256]
            out[lo : lo + 256] = np.abs(np.cos(np.outer(block, rate) / 2)) @ self.w
        return out

    def central_rate(self):
        """Phase difference per tick at the central momenta (k = 0 for A, k0 for B)."""
        i0 = len(self.k) // 2
        return float(self.dw_a[i0] - self.dw_b[i0])


def n_max(levels):
    """Smaller of 4000 and the tick of the second zero of V_Z (central rate)."""
    rate = abs(levels.central_rate())
    return N_LIMIT if rate == 0 else int(min(N_LIMIT, np.floor(3 * np.pi / rate)))


def sweep(case, translation="common"):
    """V, V_Z and the central V_Z at every tick 0 .. n_max."""
    lev = Levels(case)
    ns = np.arange(n_max(lev) + 1)
    return ns, lev.visibility(ns, translation), lev.prediction(ns), lev.prediction(ns, averaged=False)


def _minimum(func, lo, hi, tol):
    """Golden-section search for the minimum of a function that is unimodal on [lo, hi]."""
    g = (np.sqrt(5) - 1) / 2
    a, b = lo, hi
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = func(c), func(d)
    while b - a > tol:
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - g * (b - a)
            fc = func(c)
        else:
            a, c, fc = c, d, fd
            d = a + g * (b - a)
            fd = func(d)
    return 0.5 * (a + b)


def first_minimum(func, centre, span=(0.4, 2.0), points=81, rel_tol=1e-5):
    """First local minimum of func(n) found by a scan over centre * span, then refined."""
    ns = centre * np.linspace(span[0], span[1], points)
    vals = np.asarray(func(ns))
    inner = [i for i in range(1, points - 1) if vals[i] <= vals[i - 1] and vals[i] <= vals[i + 1]]
    if not inner:
        return float("nan"), float("nan")
    i = inner[0]
    n0 = _minimum(lambda x: float(func(np.array([x]))[0]), ns[i - 1], ns[i + 1], max(rel_tol * ns[i], 1e-3))
    return n0, float(func(np.array([n0]))[0])


def first_zeros(case):
    """(n0 of V, V there, n0 of V_Z, V_Z there, n0 from the central rate) beyond the 4000-tick sweep."""
    lev0 = Levels(case)
    rate = abs(lev0.central_rate())
    if rate == 0:
        return (float("nan"),) * 5
    centre = np.pi / rate
    speed = 0.5 if case.kind == "V" else max(abs(case.par), 1e-3)
    lev = Levels(case, dk_for(2.0 * centre, speed))
    n_pred, v_pred = first_minimum(lev0.prediction, centre)
    n_walk, v_walk = first_minimum(lev.visibility, centre)
    return n_walk, v_walk, n_pred, v_pred, centre
