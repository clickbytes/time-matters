"""The uneven field: a static random rest phase on the walk, its continuum limit and what it allows (issue #4).

Part L: the coined walk on a ring with a site-dependent rest phase theta_x = theta0 (1 + eps_x), run
on many realisations at once. Part C: the phase variance and the momentum diffusion of a point mass that
moves through a static Gaussian field, as closed formulas and as numerical quadrature. Part B: the
bounds that interferometers and heating measurements put on the amplitude of the field. The protocol
is frozen in directions/d1-duration/uneven-field/protocol.md; this module implements it and decides nothing.

One tick is U = S C(theta_x), as in paradoxes/P04/model.py. Internally the lower component is stored as
w = i d, in which the coin is the real rotation (u, w) -> (c u - s w, s u + c w); the overlaps are the same.
"""

import math
import tomllib
from dataclasses import dataclass

import numpy as np
from scipy import constants as _sc
from scipy import integrate

from .constants import C, HBAR

M_U = _sc.atomic_mass  # kg, CODATA via scipy (hrcm.constants has no atomic mass unit)
SQRT_2PI = math.sqrt(2 * math.pi)

SEED = 20261203
STREAM_A, STREAM_B, STREAM_BOOT = 0, 1, 2
N_REAL = 400
N_BOOT = 200
SAMPLE_TICKS = np.arange(50, 2001, 50)
REFLECT_EVERY = 10
EXPONENT_LIMIT = 2.5
DENSITY = 2000.0  # kg/m^3, the density of Part B


@dataclass(frozen=True)
class Geometry:
    """Ring and packet of the protocol: N = 4096 sites, packet width s = 64, centre x0 = 512, lc = 8."""

    n: int = 4096
    s: float = 64.0
    x0: int = 512
    lc: float = 8.0


GEOMETRY = Geometry()


def rng_for(case, stream):
    """The generator of the protocol: default_rng([20261203, case, stream])."""
    return np.random.default_rng([SEED, case, stream])


# ------------------------------------------------------------------ dispersion of the uniform walk


def omega(k, theta0):
    """Eigenphase in (0, pi): cos(omega) = cos(k) cos(theta0)."""
    return np.arccos(np.cos(k) * np.cos(theta0))


def velocity(k, theta0):
    """Group velocity sin(k) cos(theta0) / sin(omega)."""
    return np.sin(k) * np.cos(theta0) / np.sin(omega(k, theta0))


def rate_d(k, theta0):
    """D = tan(theta0) / tan(omega) = d omega / d theta0."""
    return np.tan(theta0) / np.tan(omega(k, theta0))


def step_matrix(k, theta0):
    """W(k) = exp(-i k Z) exp(-i theta0 X)."""
    c, s = math.cos(theta0), math.sin(theta0)
    return np.array([[np.exp(-1j * k) * c, -1j * np.exp(-1j * k) * s],
                     [-1j * np.exp(1j * k) * s, np.exp(1j * k) * c]])


def eigenvector(k, theta0):
    """Unit eigenvector chi(k) of W(k) with eigenvalue exp(-i omega), shape (2, ...), in a smooth gauge."""
    k = np.asarray(k, dtype=float)
    if theta0 == 0:
        up = (k >= 0).astype(complex)
        return np.array([up, 1 - up])
    c, s = math.cos(theta0), math.sin(theta0)
    lam = np.exp(-1j * omega(k, theta0))
    v = np.array([1j * np.exp(-1j * k) * s, np.exp(-1j * k) * c - lam])
    return v / np.sqrt((np.abs(v) ** 2).sum(axis=0))


X_MATRIX = np.array([[0, 1], [1, 0]], dtype=complex)


def matrix_elements(k, theta0):
    """(|<chi(k)|X|chi(k)>|, |<chi(-k)|X|chi(k)>|) from the eigenvectors: forward (= D) and backward (= 1)."""
    a, b = eigenvector(k, theta0), eigenvector(-k, theta0)
    return abs(a.conj() @ X_MATRIX @ a), abs(b.conj() @ X_MATRIX @ a)


# ------------------------------------------------------------------ patterns


def kernel(geom=GEOMETRY):
    """g(x) = exp(-x^2 / lc^2) on the ring, x the signed distance."""
    x = np.fft.fftfreq(geom.n, 1 / geom.n)
    return np.exp(-(x**2) / geom.lc**2)


def correlation(kind, geom=GEOMETRY):
    """Correlation C(x) of eps / sigma on the ring (index x mod n), from the kernel actually used."""
    if kind == "white":
        out = np.zeros(geom.n)
        out[0] = 1.0
        return out
    g = kernel(geom)
    return np.fft.irfft(np.abs(np.fft.rfft(g)) ** 2, n=geom.n) / (g @ g)


def structure_factor(kind, q, geom=GEOMETRY):
    """Chat(q) = sum over x of C(x) cos(q x); 1 for the white pattern."""
    if kind == "white":
        return 1.0
    x = np.fft.fftfreq(geom.n, 1 / geom.n)
    return float(np.sum(correlation(kind, geom) * np.cos(q * x)))


def draw_pattern(kind, sigma, rng, count, geom=GEOMETRY):
    """eps of `count` realisations, shape (count, n); successive calls continue the stream of `rng`."""
    eta = rng.standard_normal((count, geom.n))
    if kind == "white":
        return sigma * eta
    g = kernel(geom)
    smooth = np.fft.irfft(np.fft.rfft(eta, axis=1) * np.fft.rfft(g), n=geom.n, axis=1)
    return sigma * smooth / math.sqrt(g @ g)


def draw_tracks(kind, sigma, rho, rng_a, rng_b, count, geom=GEOMETRY):
    """eps_A and eps_B = rho eps_A + sqrt(1 - rho^2) eps' of `count` realisations."""
    eps_a = draw_pattern(kind, sigma, rng_a, count, geom)
    eps_p = draw_pattern(kind, sigma, rng_b, count, geom)
    return eps_a, rho * eps_a + math.sqrt(1 - rho**2) * eps_p


# ------------------------------------------------------------------ predictions


def predictions(theta0, k0, kind, sigma, geom=GEOMETRY):
    """v, D, Chat(0), Chat(2 k0), Gamma_f and Gamma_b of the protocol, at the central momentum."""
    v, d = float(velocity(k0, theta0)), float(rate_d(k0, theta0))
    chat0 = structure_factor(kind, 0.0, geom)
    chat2 = structure_factor(kind, 2 * k0, geom)
    pre = theta0**2 * sigma**2 / v if v > 0 else math.nan
    return dict(v=v, D=d, chat0=chat0, chat2k=chat2, gamma_f=pre * d**2 * chat0, gamma_b=pre * chat2)


def plateau(gamma_f, d, v):
    """L3: exp(-Gamma_f d / v)."""
    return math.exp(-gamma_f * d / v)


def l4_rate(theta0, sigma, rho):
    """L4: (1 - rho) theta0^2 sigma^2."""
    return (1 - rho) * theta0**2 * sigma**2


# ------------------------------------------------------------------ second order at a finite number of ticks


def eigenvector_negative(k, theta0):
    """Unit eigenvector of W(k) with eigenvalue exp(+i omega), shape (2, ...)."""
    k = np.asarray(k, dtype=float)
    c, s = math.cos(theta0), math.sin(theta0)
    v = np.array([1j * np.exp(-1j * k) * s, np.exp(-1j * k) * c - np.exp(1j * omega(k, theta0))])
    return v / np.sqrt((np.abs(v) ** 2).sum(axis=0))


def second_order(theta0, k0, kind, sigma, ticks, which="lambda", geom=GEOMETRY, cut=1e-12):
    """Second-order perturbation theory at a finite number of ticks, averaged over the packet of the protocol.

    which = "lambda": Lambda(n), the mean of <(sum over t < n of V(t))^2>, summed over the final states of both
    branches; the mean overlap of two tracks is 1 - (1 - rho) Lambda(n) to this order.
    which = "reflected": the part of Lambda(n) on the positive branch at k' < 0, the reflected weight R(n).

    Each is the sum over final states of theta0^2 sigma^2 Chat(k' - k) |<chi_s(k')|X|chi(k)>|^2 / N times
    sin^2(n Delta / 2) / sin^2(Delta / 2), with Delta the difference of the eigenphases. For n large against
    2 pi over the distance to the band edge they tend to (Gamma_f + Gamma_b) n and Gamma_b n. Different momenta
    of the packet add without interference, because the pattern is stationary. Written after the lattice run
    (addendum 2 of the protocol); no requirement of the protocol uses it.
    """
    n_sites = geom.n
    k = 2 * np.pi * np.fft.fftfreq(n_sites, 1.0 / n_sites) / n_sites
    ticks = np.asarray(ticks, dtype=float)
    chat = np.ones(n_sites) if kind == "white" else np.fft.fft(correlation(kind, geom)).real
    weight = np.exp(-2 * (k - k0) ** 2 * geom.s**2)
    weight /= weight.sum()
    chi_p, chi_m, om = eigenvector(k, theta0), eigenvector_negative(k, theta0), omega(k, theta0)

    def kernel(delta):
        s = np.sin(delta / 2)[None, :]
        safe = np.where(np.abs(s) > 1e-12, s, 1.0)
        return np.where(np.abs(s) > 1e-12, np.sin(ticks[:, None] * delta[None, :] / 2) ** 2 / safe**2,
                        ticks[:, None] ** 2)

    out = np.zeros(len(ticks))
    for i in np.nonzero(weight > cut)[0]:
        x_chi = chi_p[::-1, i]                                   # X chi(k)
        pref = theta0**2 * sigma**2 * chat[(np.arange(n_sites) - i) % n_sites] / n_sites
        same = pref * np.abs(chi_p[0].conj() * x_chi[0] + chi_p[1].conj() * x_chi[1]) ** 2
        if which == "reflected":
            out += weight[i] * (same * kernel(om - om[i]))[:, k < 0].sum(axis=1)
        elif which == "lambda":
            other = pref * np.abs(chi_m[0].conj() * x_chi[0] + chi_m[1].conj() * x_chi[1]) ** 2
            out += weight[i] * ((same * kernel(om - om[i])).sum(axis=1) + (other * kernel(-om - om[i])).sum(axis=1))
        else:
            raise ValueError(which)
    return out


def band_edge_time(k0, theta0):
    """2 pi over the distance of the eigenphase from the nearer edge of its band, in ticks."""
    w = float(omega(k0, theta0))
    return 2 * math.pi / min(w - theta0, math.pi - theta0 - w)


# ------------------------------------------------------------------ the walk


def packet(k0, theta0, geom=GEOMETRY):
    """Positive-branch Gaussian packet (u, d), each of shape (n,), normalised.

    psi0(x) = sum_k g(k) chi(k) exp(i k x), g ~ exp(-(k - k0)^2 s^2) exp(-i k x0), k = 2 pi m / n.
    """
    k = 2 * np.pi * np.fft.fftfreq(geom.n, 1.0 / geom.n) / geom.n
    g = np.exp(-((k - k0) ** 2) * geom.s**2 - 1j * k * geom.x0)
    chi = eigenvector(k, theta0)
    psi = np.fft.ifft(g * chi, axis=1) * geom.n
    psi /= math.sqrt((np.abs(psi) ** 2).sum())
    return psi[0], psi[1]


def positive_branch_weight(u, d, theta0, geom=GEOMETRY, negative=True):
    """Weight of (u, d) of shape (..., n) on the positive branch at k < 0 (or k > 0), summed over k."""
    k = 2 * np.pi * np.fft.fftfreq(geom.n, 1.0 / geom.n) / geom.n
    chi = eigenvector(k, theta0)
    fu, fd = np.fft.fft(u, axis=-1) / math.sqrt(geom.n), np.fft.fft(d, axis=-1) / math.sqrt(geom.n)
    amp = chi[0].conj() * fu + chi[1].conj() * fd
    mask = (k < 0) if negative else (k > 0)
    return (np.abs(amp[..., mask]) ** 2).sum(axis=-1)


def reference_step(u, d, theta_x):
    """One tick in the (u, d) variables, as in paradoxes/P04/model.py, on arrays of shape (..., n)."""
    c, s = np.cos(theta_x), np.sin(theta_x)
    return np.roll(c * u - 1j * s * d, 1, axis=-1), np.roll(c * d - 1j * s * u, -1, axis=-1)


class Walker:
    """Tracks of shape (tracks, batch, n) advanced together; coefficient arrays broadcast against them.

    State arrays are complex (u, w = i d); the step works on their float views for speed.
    """

    def __init__(self, u, d):
        self.u = np.array(u, dtype=complex, order="C")
        self.w = 1j * np.array(d, dtype=complex, order="C")
        self._uf, self._wf = self.u.view(float), self.w.view(float)
        self._t = [np.empty_like(self._uf) for _ in range(4)]

    @staticmethod
    def coefficients(theta_x):
        """(cos, sin) laid out for the float views: every value repeated for real and imaginary part."""
        c, s = np.cos(theta_x), np.sin(theta_x)
        return np.repeat(c, 2, axis=-1), np.repeat(s, 2, axis=-1)

    def step(self, c, s):
        u, w = self._uf, self._wf
        t1, t2, t3, t4 = self._t
        np.multiply(u, c, out=t1)
        np.multiply(w, s, out=t2)
        np.multiply(u, s, out=t3)
        np.multiply(w, c, out=t4)
        np.subtract(t1[..., :-2], t2[..., :-2], out=u[..., 2:])
        np.subtract(t1[..., -2:], t2[..., -2:], out=u[..., :2])
        np.add(t3[..., 2:], t4[..., 2:], out=w[..., :-2])
        np.add(t3[..., :2], t4[..., :2], out=w[..., -2:])

    def d(self):
        """The lower component d = -i w."""
        return -1j * self.w


def overlap(a, b):
    """Sum over sites and both components of conj(psi_a) psi_b; a, b are Walkers' (u, w) pairs of shape (batch, n)."""
    return (a[0].conj() * b[0] + a[1].conj() * b[1]).sum(axis=-1)


def _batches(total, batch):
    start = 0
    while start < total:
        yield start, min(batch, total - start)
        start += batch


def pair_overlaps(theta0, k0, kind, sigma, rho, rng_a, rng_b, ticks, n_real=N_REAL, batch=8, geom=GEOMETRY,
                  shift=0, check_every_tick=False):
    """c_r(n) of two tracks A and B (same packet each, or B shifted by `shift` sites behind on the same pattern).

    With shift = 0 the tracks carry the fields eps_A, eps_B of correlation rho (set `rho`); with shift > 0
    both packets run on one pattern (eps_A) and the second starts `shift` sites behind and is shifted
    forward by `shift` before the overlap (L3). Returns (c of shape (n_real, len(ticks)), max |c - 1|
    over every realisation and tick if check_every_tick).
    """
    ticks = np.asarray(ticks)
    out = np.empty((n_real, len(ticks)), dtype=complex)
    worst = 0.0
    u0, d0 = packet(k0, theta0, geom)
    u1, d1 = (np.roll(u0, -shift), np.roll(d0, -shift)) if shift else (u0, d0)
    last = int(ticks.max())
    for start, size in _batches(n_real, batch):
        eps_a, eps_b = draw_tracks(kind, sigma, rho, rng_a, rng_b, size, geom)
        theta = theta0 * (1 + (eps_a[None] if shift else np.stack([eps_a, eps_b])))
        c, s = Walker.coefficients(theta)
        walker = Walker(np.stack([np.broadcast_to(u0, (size, geom.n)), np.broadcast_to(u1, (size, geom.n))]),
                        np.stack([np.broadcast_to(d0, (size, geom.n)), np.broadcast_to(d1, (size, geom.n))]))
        j = 0
        for n in range(1, last + 1):
            walker.step(c, s)
            record = j < len(ticks) and n == ticks[j]
            if record or check_every_tick:
                wb = walker.w[1]
                ub = walker.u[1]
                if shift:
                    ub, wb = np.roll(ub, shift, axis=-1), np.roll(wb, shift, axis=-1)
                val = overlap((walker.u[0], walker.w[0]), (ub, wb))
                if check_every_tick:
                    worst = max(worst, float(np.abs(val - 1).max()))
                if record:
                    out[start:start + size, j] = val
                    j += 1
    return out, worst


def time_overlaps(theta0, k0, sigma, rho, rng_a, rng_b, ticks, n_real=N_REAL, batch=40, geom=GEOMETRY):
    """L4: a field uniform along each track and redrawn at every tick; c_r(n) at the given ticks."""
    ticks = np.asarray(ticks)
    last = int(ticks.max())
    xi_a = rng_a.standard_normal((n_real, last))
    xi_p = rng_b.standard_normal((n_real, last))
    xi_b = rho * xi_a + math.sqrt(1 - rho**2) * xi_p
    out = np.empty((n_real, len(ticks)), dtype=complex)
    u0, d0 = packet(k0, theta0, geom)
    for start, size in _batches(n_real, batch):
        walker = Walker(np.broadcast_to(u0, (2, size, geom.n)), np.broadcast_to(d0, (2, size, geom.n)))
        theta = theta0 * (1 + sigma * np.stack([xi_a[start:start + size], xi_b[start:start + size]]))
        cos, sin = np.cos(theta), np.sin(theta)
        j = 0
        for n in range(1, last + 1):
            walker.step(cos[:, :, n - 1, None], sin[:, :, n - 1, None])
            if j < len(ticks) and n == ticks[j]:
                out[start:start + size, j] = overlap((walker.u[0], walker.w[0]), (walker.u[1], walker.w[1]))
                j += 1
    return out


def reflected_weights(theta0, k0, kind, sigma, rng_a, ticks, n_real=N_REAL, batch=8, geom=GEOMETRY):
    """R_r(n): weight of psi_A on the positive branch at k < 0, one track, at the given ticks."""
    ticks = np.asarray(ticks)
    out = np.empty((n_real, len(ticks)))
    u0, d0 = packet(k0, theta0, geom)
    last = int(ticks.max())
    for start, size in _batches(n_real, batch):
        eps = draw_pattern(kind, sigma, rng_a, size, geom)
        c, s = Walker.coefficients(theta0 * (1 + eps)[None])
        walker = Walker(np.broadcast_to(u0, (1, size, geom.n)), np.broadcast_to(d0, (1, size, geom.n)))
        j = 0
        for n in range(1, last + 1):
            walker.step(c, s)
            if j < len(ticks) and n == ticks[j]:
                out[start:start + size, j] = positive_branch_weight(walker.u[0], walker.d()[0], theta0, geom)
                j += 1
    return out


# ------------------------------------------------------------------ observables


def visibility(c):
    """V(n) = | mean over r of c_r(n) | for c of shape (realisations, ticks)."""
    return np.abs(c.mean(axis=0))


def fit_through_origin(ticks, y):
    """Least squares of y = Gamma n through the origin; y may have a leading axis of fits."""
    ticks = np.asarray(ticks, dtype=float)
    return (y * ticks).sum(axis=-1) / (ticks**2).sum()


def bootstrap(c, ticks, rng, mask=None, n_boot=N_BOOT, mode="visibility"):
    """Fit and standard errors from the full set and from `n_boot` resamples of the realisations.

    mode "visibility": y = -ln V (V = |mean c|); mode "weight": y = mean of c (the reflected weight).
    Returns dict(value (per tick), se (per tick), gamma, gamma_se); gamma is nan without a mask.
    The standard error is the standard deviation (ddof = 1) over the resamples.
    """
    c = np.asarray(c)
    reals = c.shape[0]
    idx = rng.integers(0, reals, (n_boot, reals))
    if mode == "visibility":
        value = np.abs(c.mean(axis=0))
        boots = np.abs(c[idx].mean(axis=1))
        trans = lambda v: -np.log(v)  # noqa: E731
    else:
        value = c.mean(axis=0)
        boots = c[idx].mean(axis=1)
        trans = lambda v: v  # noqa: E731
    out = dict(value=value, se=boots.std(axis=0, ddof=1), gamma=math.nan, gamma_se=math.nan)
    if mask is not None and mask.sum() >= 1:
        t = np.asarray(ticks)[mask]
        out["gamma"] = float(fit_through_origin(t, trans(value[mask])))
        out["gamma_se"] = float(fit_through_origin(t, trans(boots[:, mask])).std(ddof=1))
    return out


def fit_mask(ticks, exponent_rate, limit=EXPONENT_LIMIT):
    """Sample ticks at which the predicted exponent rate * n is at most `limit`."""
    return exponent_rate * np.asarray(ticks, dtype=float) <= limit


# ------------------------------------------------------------------ Part C: the continuum


def phase_variance(m, sigma, l, T, w, d_perp):
    """C1: variance of the phase difference of two paths d_perp apart (transverse to w), held for T >> l / w."""
    return (2 * (m * C**2 / HBAR) ** 2 * sigma**2 * SQRT_2PI * l * T / w
            * -math.expm1(-d_perp**2 / (2 * l**2)))


def visibility_ratio(variance):
    """exp(-variance / 2)."""
    return math.exp(-variance / 2)


def correlation_function(r, sigma, l):
    """<eps(r) eps(r')> = sigma^2 exp(-|r - r'|^2 / (2 l^2)), r the separation vector (3,)."""
    r = np.asarray(r, dtype=float)
    return sigma**2 * math.exp(-float(r @ r) / (2 * l**2))


def phase_variance_quadrature(m, sigma, l, T, w, d_par, d_perp):
    """C1 by quadrature of the exact double time integral over the correlation function.

    Var = (m c^2 / hbar)^2 int_{-T}^{T} (T - |tau|) [2 C(w tau) - C(w tau + d) - C(w tau - d)] dtau, with w along
    axis 0 and d = (d_par, d_perp, 0). Equals the formula of `phase_variance` for T >> l / w, for any d_par.
    """
    wv, dv = np.array([w, 0.0, 0.0]), np.array([d_par, d_perp, 0.0])

    def integrand(tau):
        r = wv * tau
        return (T - abs(tau)) * (2 * correlation_function(r, sigma, l) - correlation_function(r + dv, sigma, l)
                                 - correlation_function(r - dv, sigma, l))

    reach = 12 * l / w + abs(d_par) / w
    points = sorted({-reach, -abs(d_par) / w, 0.0, abs(d_par) / w, reach})
    total = 0.0
    for a, b in zip(points, points[1:], strict=False):
        total += integrate.quad(integrand, max(a, -T), min(b, T), epsabs=0, epsrel=1e-12, limit=400)[0]
    return (m * C**2 / HBAR) ** 2 * total


def momentum_diffusion(m, sigma, l, wvec):
    """C2: d<p_i p_j>/dt = (m c^2)^2 sigma^2 sqrt(2 pi) / (l w) (delta_ij - w_i w_j / w^2), a 3 x 3 tensor."""
    wvec = np.asarray(wvec, dtype=float)
    w = float(np.linalg.norm(wvec))
    return (m * C**2) ** 2 * sigma**2 * SQRT_2PI / (l * w) * (np.eye(3) - np.outer(wvec, wvec) / w**2)


def momentum_diffusion_quadrature(m, sigma, l, wvec, step=1e-3):
    """C2 by quadrature: the integral over tau of the force correlation -d_i d_j C along the path r = w tau.

    The second derivatives of the correlation function are taken by central differences of
    `correlation_function`, not from a formula.
    """
    wvec = np.asarray(wvec, dtype=float)
    w = float(np.linalg.norm(wvec))
    h = step * l

    def hessian(r):
        out = np.empty((3, 3))
        e = np.eye(3) * h
        for i in range(3):
            for j in range(3):
                out[i, j] = (correlation_function(r + e[i] + e[j], sigma, l)
                             - correlation_function(r + e[i] - e[j], sigma, l)
                             - correlation_function(r - e[i] + e[j], sigma, l)
                             + correlation_function(r - e[i] - e[j], sigma, l)) / (4 * h * h)
        return out

    reach = 12 * l / w
    tensor = np.empty((3, 3))
    for i in range(3):
        for j in range(3):
            tensor[i, j] = integrate.quad(lambda tau, i=i, j=j: -hessian(wvec * tau)[i, j],
                                          -reach, reach, epsabs=0, epsrel=1e-10, limit=200)[0]
    return (m * C**2) ** 2 * tensor


def heating_per_mass(sigma, l, w):
    """C2: h = c^4 sigma^2 sqrt(2 pi) / (l w), in W/kg."""
    return C**4 * sigma**2 * SQRT_2PI / (l * w)


def heating_from_tensor(tensor, m):
    """Heating per unit mass from a momentum-diffusion tensor: trace / (2 m^2)."""
    return float(np.trace(tensor)) / (2 * m**2)


def lattice_exponent(theta0, sigma, chat0, v, n):
    """C3: Gamma_f n of Part L with rho = 0 and D = 1: theta0^2 sigma^2 Chat(0) n / v."""
    return theta0**2 * sigma**2 * chat0 * n / v


def continuum_exponent(m, sigma, l, T, w):
    """C3: half the variance of C1 for d_perp >> l: (m c^2 / hbar)^2 sigma^2 sqrt(2 pi) l T / w."""
    return (m * C**2 / HBAR) ** 2 * sigma**2 * SQRT_2PI * l * T / w


# ------------------------------------------------------------------ Part B: what measurements allow


L_GRID = 10.0 ** (-9 + 0.5 * np.arange(13))


def interferometer_bound(l, mass, time, separation, ratio, w):
    """B1: sigma_max with variance (C1) at most 2 ln(1 / f), d_perp = d / sqrt(2)."""
    if not 0 < ratio < 1:
        raise ValueError("the visibility ratio must lie in (0, 1)")
    d_perp = separation / math.sqrt(2)
    per_sigma2 = (2 * (mass * C**2 / HBAR) ** 2 * SQRT_2PI * l * time / w * -math.expm1(-d_perp**2 / (2 * l**2)))
    return math.sqrt(2 * math.log(1 / ratio) / per_sigma2)


def heating_bound(l, h_max, w):
    """B2: sigma_max with the heating h (C2) at most h_max."""
    return math.sqrt(h_max * l * w / (C**4 * SQRT_2PI))


def mass_one_second(l, sigma, w):
    """M_1s = (hbar / c^2) sqrt(w / (sqrt(2 pi) l sigma^2)), in kg."""
    return HBAR / C**2 * math.sqrt(w / (SQRT_2PI * l * sigma**2))


def sphere_radius(mass, density=DENSITY):
    """Radius of a sphere of the given mass and density."""
    return (3 * mass / (4 * math.pi * density)) ** (1 / 3)


def point_like(mass, l, density=DENSITY):
    """True when a sphere of this mass and density has a radius of at most l / 2."""
    return sphere_radius(mass, density) <= l / 2


def collapse_rate_equivalent(l, sigma, w):
    """lambda_eq = (m0 c^2 / hbar)^2 sigma^2 sqrt(2 pi) l / w, with m0 the atomic mass unit (r_C = l / sqrt 2)."""
    return (M_U * C**2 / HBAR) ** 2 * sigma**2 * SQRT_2PI * l / w


def load_experiments(path):
    """Read experiments.toml: frame.w_m_per_s, [[interferometer]] and [[heating]] with their sources."""
    with open(path, "rb") as handle:
        data = tomllib.load(handle)
    need = dict(interferometer=("name", "mass_kg", "time_s", "separation_m", "size_m", "visibility_ratio", "source"),
                heating=("name", "h_max_w_per_kg", "size_m", "source"))
    if "w_m_per_s" not in data.get("frame", {}):
        raise ValueError("experiments.toml: [frame] needs w_m_per_s")
    for table, keys in need.items():
        for entry in data.get(table, []):
            missing = [k for k in keys if k not in entry]
            if missing:
                raise ValueError(f"experiments.toml: [[{table}]] {entry.get('name', '?')} lacks {missing}")
    return data


def candidate_bounds(l, data):
    """(sigma_max, name, size_m) of every experiment at the correlation length l."""
    w = data["frame"]["w_m_per_s"]
    out = [(interferometer_bound(l, e["mass_kg"], e["time_s"], e["separation_m"], e["visibility_ratio"], w),
            e["name"], e["size_m"]) for e in data.get("interferometer", [])]
    out += [(heating_bound(l, e["h_max_w_per_kg"], w), e["name"], e["size_m"]) for e in data.get("heating", [])]
    return out


def bounds_row(l, data):
    """The row of Part B at l: sigma_max, its experiment, M_1s, the two flags and lambda_eq."""
    w = data["frame"]["w_m_per_s"]
    sigma, name, size = min(candidate_bounds(l, data), key=lambda t: t[0])
    mass = mass_one_second(l, sigma, w)
    ok, like = size < l, point_like(mass, l)
    return dict(l_m=l, sigma_max=sigma, experiment=name, size_m=size, m_1s_kg=mass, m_1s_u=mass / M_U,
                point_ok=ok, point_like=like, counts=ok and like, lambda_eq=collapse_rate_equivalent(l, sigma, w))


def bounds_table(data, ls=L_GRID):
    """Rows of Part B for every l of the grid."""
    return [bounds_row(float(l), data) for l in ls]


REACH = 2.66e-7  # m, the separation already shown for molecules (addendum 1 of the protocol)


def event_rule(rows, reach=REACH):
    """Decision 3 with addendum 1, from the rows with both flags true.

    'open and within reach' and 'open, out of reach' look only at correlation lengths of at most `reach`;
    'closed' needs M_1s of at least 1e-9 kg at every length. A table that meets none of the three is
    reported as 'not decided by the rule'.
    """
    counted = [r for r in rows if r["counts"]]
    if not counted:
        return "no row with both flags"
    near = [r["m_1s_kg"] for r in counted if r["l_m"] <= reach]
    if near and min(near) <= 1e9 * M_U:
        return "open and within reach"
    if near and min(near) < 1e-9:
        return "open, out of reach"
    if min(r["m_1s_kg"] for r in counted) >= 1e-9:
        return "closed"
    return "not decided by the rule"


# ------------------------------------------------------------------ the grid of the protocol

PAIRS = ((0.1, 0.05), (0.1, 0.2), (0.2, 0.1), (0.2, 0.4))


@dataclass(frozen=True)
class Case:
    case: int
    group: str       # L1 smooth, L1 white, L2, L3, L4, L5
    theta0: float
    k0: float
    pattern: str     # smooth, white, uniform
    sigma: float
    rho: float | None
    d: int = 0


def grid():
    """Every case of the protocol, in a stable order; the index is the one that seeds the generator."""
    rows = []
    for theta0, k0 in PAIRS:
        for sigma in (0.05, 0.1):
            for rho in (0.0, 0.5):
                rows.append(("L1 smooth", theta0, k0, "smooth", sigma, rho, 0))
    for theta0, k0 in PAIRS:
        for sigma in (0.1, 0.2):
            rows.append(("L1 white", theta0, k0, "white", sigma, 0.0, 0))
    for theta0, k0 in PAIRS:
        for sigma in (0.1, 0.2):
            rows.append(("L2", theta0, k0, "white", sigma, None, 0))
    for theta0, k0, sigma in ((0.1, 0.2, 0.2), (0.2, 0.4, 0.1)):
        rows.append(("L3", theta0, k0, "smooth", sigma, None, 256))
    for theta0, k0, sigma in ((0.1, 0.0, 0.25), (0.1, 0.2, 0.25), (0.2, 0.0, 0.125), (0.2, 0.0, 0.25)):
        for rho in (0.0, 0.5):
            rows.append(("L4", theta0, k0, "uniform", sigma, rho, 0))
    rows.append(("L5", 0.0, 0.2, "white", 0.2, 0.0, 0))
    return [Case(i, *r) for i, r in enumerate(rows)]


# ------------------------------------------------------------------ one case of the grid


def _blank():
    return dict(gamma_f=None, gamma_b=None, gamma_pred=None, gamma_fit=None, gamma_se=None, n_fit=None,
                eligible=None, passed=None, plateau=None, max_dev=None, margin=None, ratio=None,
                c_dev=None, last_tick=None)


def run_case(case, n_real=N_REAL, batch=8, geom=GEOMETRY):
    """Run one case of the grid. Returns (row, vis) with the fields of lattice.csv and visibility.csv.

    Ticks are run only up to the last one that a requirement uses (the fit window of L1, L2 and L4).
    """
    row = dict(case=case.case, set=case.group, theta0=case.theta0, k0=case.k0, pattern=case.pattern,
               sigma=case.sigma, rho=case.rho, d=case.d or None)
    row.update(_blank())
    p = predictions(case.theta0, case.k0, "white" if case.pattern == "uniform" else case.pattern, case.sigma, geom)
    row.update(v=p["v"], D=p["D"])
    uniform = case.pattern == "uniform"
    if not uniform:
        row.update(chat0=p["chat0"], chat2k=p["chat2k"], gamma_f=p["gamma_f"], gamma_b=p["gamma_b"])
    rng_a, rng_b, rng_boot = (rng_for(case.case, s) for s in (STREAM_A, STREAM_B, STREAM_BOOT))
    vis = []

    def window(rate, ticks):
        mask = fit_mask(ticks, rate)
        return mask, ticks[:int(np.nonzero(mask)[0].max()) + 1] if mask.any() else ticks[:0]

    if case.group in ("L1 smooth", "L1 white"):
        rate = (1 - case.rho) * (p["gamma_f"] + p["gamma_b"])
        mask, ticks = window(rate, SAMPLE_TICKS)
        c, _ = pair_overlaps(case.theta0, case.k0, case.pattern, case.sigma, case.rho, rng_a, rng_b, ticks,
                             n_real, batch, geom)
        fit = bootstrap(c, ticks, rng_boot, mask[:len(ticks)])
        n_fit = int(mask.sum())
        eligible = rate * SAMPLE_TICKS[-1] >= 0.5 and n_fit >= 5
        passed = (abs(fit["gamma"] - rate) <= max(0.10 * rate, 3 * fit["gamma_se"])) if eligible else None
        row.update(gamma_pred=rate, gamma_fit=fit["gamma"], gamma_se=fit["gamma_se"], n_fit=n_fit,
                   eligible=eligible, passed=passed, last_tick=int(ticks[-1]))
        vis = [dict(case=case.case, tick=int(t), V=float(v), se_V=float(s)) for t, v, s in
               zip(ticks, fit["value"], fit["se"], strict=True)]
    elif case.group == "L2":
        all_ticks = np.arange(REFLECT_EVERY, SAMPLE_TICKS[-1] + 1, REFLECT_EVERY)
        mask = p["gamma_b"] * all_ticks <= 0.1
        ticks = all_ticks[:int(np.nonzero(mask)[0].max()) + 1]
        weights = reflected_weights(case.theta0, case.k0, case.pattern, case.sigma, rng_a, ticks, n_real, batch, geom)
        fit = bootstrap(weights, ticks, rng_boot, mask[:len(ticks)], mode="weight")
        n_fit = int(mask.sum())
        eligible = n_fit >= 3
        passed = (abs(fit["gamma"] / p["gamma_b"] - 1) <= 0.15) if eligible else None
        row.update(gamma_pred=p["gamma_b"], gamma_fit=fit["gamma"], gamma_se=fit["gamma_se"], n_fit=n_fit,
                   eligible=eligible, passed=passed, last_tick=int(ticks[-1]))
        vis = [dict(case=case.case, tick=int(t), R=float(r), se_R=float(s)) for t, r, s in
               zip(ticks, fit["value"], fit["se"], strict=True)]
    elif case.group == "L3":
        c, _ = pair_overlaps(case.theta0, case.k0, case.pattern, case.sigma, 0.0, rng_a, rng_b, SAMPLE_TICKS,
                             n_real, batch, geom, shift=case.d)
        fit = bootstrap(c, SAMPLE_TICKS, rng_boot)
        level = plateau(p["gamma_f"], case.d, p["v"])
        late = SAMPLE_TICKS >= 2 * case.d / p["v"]
        dev = np.abs(fit["value"] - level)[late]
        tol = np.maximum(0.05, 3 * fit["se"][late])
        side = math.exp(-(p["gamma_f"] + p["gamma_b"]) * SAMPLE_TICKS[-1])
        ratio = float(fit["value"][-1] / side)
        row.update(n_fit=int(late.sum()), eligible=True, plateau=level, max_dev=float(dev.max()),
                   margin=float((tol - dev).min()), ratio=ratio,
                   passed=bool((dev <= tol).all() and ratio >= 3), last_tick=int(SAMPLE_TICKS[-1]))
        vis = [dict(case=case.case, tick=int(t), V=float(v), se_V=float(s)) for t, v, s in
               zip(SAMPLE_TICKS, fit["value"], fit["se"], strict=True)]
    elif case.group == "L4":
        rate = l4_rate(case.theta0, case.sigma, case.rho)
        mask, ticks = window(rate, SAMPLE_TICKS)
        c = time_overlaps(case.theta0, case.k0, case.sigma, case.rho, rng_a, rng_b, ticks, n_real, batch, geom)
        fit = bootstrap(c, ticks, rng_boot, mask[:len(ticks)])
        passed = abs(fit["gamma"] - rate) <= max(0.05 * rate, 3 * fit["gamma_se"])
        row.update(gamma_pred=rate, gamma_fit=fit["gamma"], gamma_se=fit["gamma_se"], n_fit=int(mask.sum()),
                   eligible=True, passed=bool(passed), last_tick=int(ticks[-1]))
        vis = [dict(case=case.case, tick=int(t), V=float(v), se_V=float(s)) for t, v, s in
               zip(ticks, fit["value"], fit["se"], strict=True)]
    elif case.group == "L5":
        c, worst = pair_overlaps(case.theta0, case.k0, case.pattern, case.sigma, case.rho, rng_a, rng_b,
                                 SAMPLE_TICKS, n_real, batch, geom, check_every_tick=True)
        fit = bootstrap(c, SAMPLE_TICKS, rng_boot)
        row.update(eligible=True, c_dev=worst, passed=bool(worst < 1e-12), n_fit=len(SAMPLE_TICKS),
                   last_tick=int(SAMPLE_TICKS[-1]))
        vis = [dict(case=case.case, tick=int(t), V=float(v), se_V=float(s)) for t, v, s in
               zip(SAMPLE_TICKS, fit["value"], fit["se"], strict=True)]
    else:
        raise ValueError(case.group)
    return row, vis
