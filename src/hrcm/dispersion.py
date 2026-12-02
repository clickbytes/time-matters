"""Families of dispersions and a common time for all gaps (D1-047, D1-074 to D1-077).

A family of steps has an eigenphase omega(k, m), with m the rest phase:
omega(0, m) = m. The group velocity is v = d omega / d k. An internal energy
is assumed to shift m (gap coupling), so the rate of a carried process is
R = d omega / d m. Carriers of all rest phases are slowed alike at equal
speed exactly when R is a function of v alone, and that holds exactly when
the determinant omega_kk omega_mm - omega_km^2 vanishes (D1-074).

The split-step walk is W = T_down C(theta_2) T_up C(theta_1) with the coin
C(theta) = exp(-i theta X), T_up = diag(exp(-i k), 1) and
T_down = diag(1, exp(i k)). For theta_2 = 0 it is the D1-007 step. Its
dispersion is cos(omega) = cos(k) cos(theta_1) cos(theta_2) -
sin(theta_1) sin(theta_2). The module does not derive which family, if any,
describes matter.
"""

import numpy as np
import sympy as sp

X = np.array([[0, 1], [1, 0]], dtype=complex)


def coin(theta):
    """exp(-i theta X)."""
    return np.cos(theta) * np.eye(2) - 1j * np.sin(theta) * X


def split_step(k, theta_1, theta_2):
    """The 2 x 2 matrix of one split step at quasi-momentum k."""
    up = np.diag([np.exp(-1j * k), 1])
    down = np.diag([1, np.exp(1j * k)])
    return down @ coin(theta_2) @ up @ coin(theta_1)


def split_eigenphase(k, theta_1, theta_2):
    """Positive eigenphase of the split step."""
    cosine = np.cos(k) * np.cos(theta_1) * np.cos(theta_2) - np.sin(theta_1) * np.sin(theta_2)
    return np.arccos(cosine)


def split_velocity(k, theta_1, theta_2):
    """d omega / d k."""
    return np.sin(k) * np.cos(theta_1) * np.cos(theta_2) / np.sin(split_eigenphase(k, theta_1, theta_2))


def split_rate(k, theta_1, theta_2):
    """d omega / d theta_1: the rate of a process whose energy enters the first coin."""
    numerator = np.cos(k) * np.sin(theta_1) * np.cos(theta_2) + np.cos(theta_1) * np.sin(theta_2)
    return numerator / np.sin(split_eigenphase(k, theta_1, theta_2))


def split_limiting_speed(theta_1, theta_2):
    """Largest group velocity of the split step: the smaller of the two cosines (D1-075)."""
    return min(abs(np.cos(theta_1)), abs(np.cos(theta_2)))


def split_fastest_momentum(theta_1, theta_2):
    """The momentum in (0, pi) at which the group velocity is largest."""
    small, large = sorted((theta_1, theta_2), key=lambda angle: abs(np.tan(angle)))
    return np.arccos(-np.tan(small) / np.tan(large))


def split_momentum_at_speed(speed, theta_1, theta_2):
    """The momentum between 0 and the fastest one at which the group velocity equals the speed."""
    from scipy.optimize import brentq

    top = split_fastest_momentum(theta_1, theta_2)
    if not 0 < speed < split_limiting_speed(theta_1, theta_2):
        raise ValueError("the speed must lie between 0 and the limiting speed")
    return brentq(lambda k: split_velocity(k, theta_1, theta_2) - speed, 1e-12, top, xtol=1e-15, rtol=1e-14)


def hessian_determinant(omega, k, m):
    """omega_kk omega_mm - omega_km^2 for a sympy expression omega(k, m)."""
    return sp.diff(omega, k, 2) * sp.diff(omega, m, 2) - sp.diff(omega, k, m) ** 2


def two_band_condition():
    """The polynomial in c = cos(k) that must vanish for cos(omega) = A(m) c - B(m) to have R = F(v).

    Returns the symbols (c, A, B, A1, B1, A2, B2), the last four standing for
    the first and second derivatives of A and B, the numerator of the
    Jacobian of (v^2, R^2) in (c, m), and its last factor, a cubic in c. The
    other factors are A, A1 c - B1 and 1 - (A c - B)^2.
    """
    c, a, b, a1, b1, a2, b2 = symbols = sp.symbols("c A B A1 B1 A2 B2")
    den = 1 - (a * c - b) ** 2
    speed = a**2 * (1 - c**2) / den
    rate = (a1 * c - b1) ** 2 / den

    def in_m(expr):
        return sp.diff(expr, a) * a1 + sp.diff(expr, b) * b1 + sp.diff(expr, a1) * a2 + sp.diff(expr, b1) * b2

    jacobian = sp.together(sp.diff(speed, c) * in_m(rate) - in_m(speed) * sp.diff(rate, c))
    numerator = sp.expand(sp.numer(jacobian))
    cubic = (
        a * b * (a * a2 - a1**2) * c**3
        + ((a**2 - 1) * (a1**2 - a * a2) + a**2 * (b1**2 - b * b2) + b**2 * (a1**2 - a * a2)) * c**2
        + a * (a**2 * b2 - 2 * a * a1 * b1 + a * a2 * b + b**2 * b2 - b * b1**2 - b2) * c
        + (1 - b**2) * a1**2 + 2 * a * a1 * b * b1 - a**2 * b * b2
    )
    return symbols, numerator, cubic


def two_band_hessian():
    """H S^6 and Omega_kk S^3 for Omega = arccos(A c - B), as polynomials in c = cos(kappa).

    S = sin(Omega). The symbols are those of two_band_condition. The first
    polynomial equals -(1 - (A c - B)^2) times the cubic of that function.
    """
    (c, a, b, a1, b1, a2, b2), _, _ = two_band_condition()
    u = a * c - b
    first, second = a1 * c - b1, a2 * c - b2
    in_kk = a * c * (1 - u**2) - a**2 * (1 - c**2) * u
    in_mm = -(second * (1 - u**2) + first**2 * u)
    in_km_over_sine = a1 * (1 - u**2) + a * first * u
    return sp.expand(in_kk * in_mm - (1 - c**2) * in_km_over_sine**2), sp.expand(in_kk)


def split_excess(beta, mass, phi):
    """Rate of the split-step walk with fixed coin phi over Lorentz's rate with the common speed, minus one.

    beta is the group velocity divided by the common limiting speed cos(phi).
    """
    return np.sqrt((1 - (beta * np.cos(phi) / np.cos(mass - phi)) ** 2) / (1 - beta**2)) - 1


def split_mass_bound(beta, tolerance, phi):
    """Largest rest phase up to phi whose rate exceeds Lorentz's by at most the tolerance."""
    cosine_squared = (beta * np.cos(phi)) ** 2 / (1 - (1 + tolerance) ** 2 * (1 - beta**2))
    if cosine_squared >= 1:
        return phi
    return phi - np.arccos(np.sqrt(cosine_squared))


def relativistic_vector(k, theta):
    """(E, P, M) = (sin omega, cos theta sin k, sin theta) of the D1-007 walk, with E^2 = P^2 + M^2.

    The vector of Apadula, Bisio, D'Ariano and Perinotti (2020). The group
    velocity is P / E and the gap-coupled rate is (M / E) cos k (D1-081).
    """
    omega = np.arccos(np.cos(k) * np.cos(theta))
    return np.sin(omega), np.cos(theta) * np.sin(k), np.sin(theta) + 0 * np.asarray(k)


def level_curvature(u, k, m):
    """Q = u_kk u_m^2 - 2 u_km u_k u_m + u_mm u_k^2 for a sympy expression u(k, m)."""
    return (
        sp.diff(u, k, 2) * sp.diff(u, m) ** 2
        - 2 * sp.diff(u, k, m) * sp.diff(u, k) * sp.diff(u, m)
        + sp.diff(u, m, 2) * sp.diff(u, k) ** 2
    )


def momentum_deficit(momentum_phase):
    """1 - cos(p a / hbar): how slow a gap-coupled process of the single-step walk runs against special relativity."""
    return 1 - np.cos(momentum_phase)


def spacing_bound(momentum, tolerance):
    """Largest lattice spacing in metres for which a carrier of the given momentum (kg m / s) stays within the tolerance."""
    from scipy import constants

    return np.arccos(1 - tolerance) * constants.hbar / momentum


def dirac_form_step(momentum_function, mass):
    """The step exp(-i (P Z + m X)) for a value P of a momentum function; its eigenphase is sqrt(m^2 + P^2)."""
    phase = np.hypot(momentum_function, mass)
    generator = np.array([[momentum_function, mass], [mass, -momentum_function]], dtype=complex)
    return np.cos(phase) * np.eye(2) - 1j * np.sinc(phase / np.pi) * generator


def sawtooth_hopping(distance, speed=1.0):
    """Amplitude at the given distance of the momentum function P(k) = speed * k on (-pi, pi)."""
    return 0.0 if distance == 0 else 1j * speed * (-1) ** distance / distance
