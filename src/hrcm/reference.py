"""Standard-physics reference relations (HRCM 0.1-0.4).

Nothing here follows from HRCM postulates. These are the known results that
any reconstruction has to reproduce, kept in one place so that tests can use
them as targets.
"""

import numpy as np
from scipy.optimize import brentq

from .constants import C, G, H, HBAR


def compton_frequency(mass):
    """nu_C = m c^2 / h [Hz]."""
    return mass * C**2 / H


def schwarzschild_radius(mass):
    """r_s = 2 G M / c^2 [m]."""
    return 2 * G * mass / C**2


def static_lapse(x):
    """N = d(tau)/dt of a static clock at r = x * r_s outside a Schwarzschild mass.

    The same number is the rescaled frequency nu~/nu_0 = sqrt(F) in the conformal
    frame of HRCM 0.4, where the time coefficient of the metric is constant.
    """
    x = np.asarray(x, dtype=float)
    return np.sqrt(1 - 1 / x)


def surface_lapse(gm, radius):
    """Static lapse at distance `radius` from a body with gravitational parameter `gm`."""
    return np.sqrt(1 - 2 * gm / (radius * C**2))


def tolman_factor(x):
    """T(r)/T_infinity at r = x * r_s for thermal equilibrium in a static field."""
    return 1 / static_lapse(x)


def weak_field_shift(g, dh):
    """Fractional frequency difference of two clocks separated by height dh."""
    return g * dh / C**2


def light_deflection(gm, impact, gamma=1.0):
    """PPN light deflection angle [rad] at impact parameter `impact`.

    gamma = 1 is general relativity; gamma = 0 is the "variable lapse on flat
    space" ansatz of HRCM 0.2/0.3, which yields half the observed value.
    """
    return (1 + gamma) * 2 * gm / (C**2 * impact)


def flat_rotation_exponent(v):
    """Exponent p in N(r) ~ r^p needed for a flat rotation curve of speed v."""
    return (v / C) ** 2


def clock_coupling_phase_rate(d_e, r):
    """Phase rate G dE^2 / (hbar r c^4) [rad/s] from H_int = -G H_A H_B / (r c^4)."""
    return G * d_e**2 / (HBAR * r * C**4)


def solar_potential_annual_variation(eccentricity=0.0167, semi_major_axis=1.495978707e11):
    """Change of the Sun's potential U/c^2 at the Earth between perihelion and aphelion.

    This is the modulation that clock comparisons use to test local position
    invariance: two kinds of clocks whose exponents differ by d_beta change
    their frequency ratio by d_beta times this number over half a year (D3-008).
    """
    from .constants import GM_SUN

    return GM_SUN / (C**2 * semi_major_axis) * 2 * eccentricity / (1 - eccentricity**2)


def photon_sphere(eps=0.0):
    """Photon sphere radius and critical impact parameter, in units of GM/c^2.

    For F = 1 - 2u + eps * u^3 with u = GM/(r c^2). This ansatz was withdrawn in
    HRCM 0.3 (it does not follow from the postulates); it is kept only as a
    regression check of the archive. Valid for -20 < eps < 1.6.
    """
    u = brentq(lambda u: 2 - 6 * u + 5 * eps * u**3, 0.2, 0.5, xtol=1e-15)
    f = 1 - 2 * u + eps * u**3
    return 1 / u, 1 / (u * np.sqrt(f))
