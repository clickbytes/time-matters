"""Clocks made of subsystems: the duration a part reads from its own motion (HRCM D1).

The whole system reads a duration from its path through Jacobi's principle
(hrcm.jacobi). A subsystem can try the same with its own path q, its own
masses, its own potential V and a fixed *nominal* energy E0:

    dt_local = dl / sqrt(2 (E0 - V)),     dl^2 = sum_i m_i dq_i^2.

Its true energy E(t) = T + V changes through exchange with the rest, so the
reading runs at the rate (D1-001)

    dt_local / dt = (1 + (E0 - E) / T)^(-1/2)

relative to the duration of the whole. The reading does not exist where V > E0.

Assumed, not derived: the split of the system into this subsystem and the
rest, and the choice of the subsystem's own potential and nominal energy.
"""

import numpy as np

from .jacobi import jacobi_time


def defined(path, potential, nominal_energy):
    """Boolean array: True where the subsystem's reading exists (V < E0)."""
    path = np.asarray(path, dtype=float)
    if path.ndim == 1:
        path = path[:, None]
    return potential(path) < nominal_energy


def local_time(path, masses, potential, nominal_energy):
    """Cumulative duration a subsystem reads from its own path with a nominal energy.

    Raises ValueError if the path enters the region V >= E0, where the reading
    is undefined.
    """
    if not np.all(defined(path, potential, nominal_energy)):
        raise ValueError("the reading is undefined where the potential reaches the nominal energy")
    return jacobi_time(path, masses, potential, nominal_energy)


def rate_ratio(kinetic, energy, nominal_energy):
    """dt_local / dt = (1 + (E0 - E) / T)^(-1/2); NaN where the reading is undefined."""
    kinetic = np.asarray(kinetic, dtype=float)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (1 + (nominal_energy - np.asarray(energy, dtype=float)) / kinetic) ** -0.5


def first_order_rate(kinetic, energy, nominal_energy):
    """1 + (E - E0) / (2 T): the rate to first order in the energy mismatch."""
    return 1 + (np.asarray(energy, dtype=float) - nominal_energy) / (2 * np.asarray(kinetic, dtype=float))


def oscillator_loss(eps):
    """Fraction of each period that an oscillator clock undercounts (D1-002).

    The oscillator reads its own time with nominal energy (1 + eps) times its
    true energy, eps >= 0. The loss is (2/pi) arctan(sqrt(eps)), about
    (2/pi) sqrt(eps) for small eps.
    """
    eps = np.asarray(eps, dtype=float)
    return 2 / np.pi * np.arctan(np.sqrt(eps))


def free_motion_loss(eps):
    """Fraction that a clock in free motion undercounts: 1 - (1 + eps)^(-1/2), about eps/2."""
    return 1 - (1 + np.asarray(eps, dtype=float)) ** -0.5


def path_length_rate_bound(max_mismatch, min_kinetic):
    """Bound on |dt_local/dt - 1| for a clock read from the length of its path (D1-004).

    Valid when the energy mismatch |E - E0| stays below `max_mismatch`, the
    kinetic energy stays above `min_kinetic`, and max_mismatch <= min_kinetic / 2.
    """
    ratio = max_mismatch / min_kinetic
    if ratio > 0.5:
        raise ValueError("the bound needs max_mismatch <= min_kinetic / 2")
    return ratio / 2 + 4 * (np.sqrt(2) - 1.25) * ratio**2


# --- clocks that count their periods (D1-005) ---------------------------------------------


def period_count_rate(period, energy, nominal_energy):
    """Rate of a clock that counts its periods and credits each with the nominal period.

    `period` is the function E -> P(E). N periods last N P(E) but are read as
    N P(E0), so the rate is P(E0) / P(E).
    """
    return period(nominal_energy) / period(energy)


def log_period_slope(period, energy, step=1e-6):
    """d ln P / dE by central difference: the sensitivity of a period-counting clock to its energy."""
    return (np.log(period(energy + step)) - np.log(period(energy - step))) / (2 * step)


def oscillator_period(stiffness=1.0, mass=1.0):
    """Period function of a harmonic oscillator: independent of the energy."""
    return lambda energy: 2 * np.pi * np.sqrt(mass / stiffness) + 0.0 * energy


def rotor_period(circumference=1.0, mass=1.0):
    """Period function of a body moving freely round a ring: L sqrt(m / (2E))."""
    return lambda energy: circumference * np.sqrt(mass / (2 * energy))


def pendulum_period(omega0=1.0):
    """Period function of a pendulum with H = v^2 / 2 + omega0^2 (1 - cos x), for E < 2 omega0^2."""
    from scipy.special import ellipk

    return lambda energy: 4 / omega0 * ellipk(energy / (2 * omega0**2))


def upward_crossings(t, x):
    """Times at which a sampled signal crosses zero from below, by linear interpolation."""
    t, x = np.asarray(t, dtype=float), np.asarray(x, dtype=float)
    i = np.where((x[:-1] < 0) & (x[1:] >= 0))[0]
    return t[i] - x[i] * (t[i + 1] - t[i]) / (x[i + 1] - x[i])


def mean_period(t, x):
    """Mean period of a sampled oscillation, from its first to its last upward zero crossing."""
    crossings = upward_crossings(t, x)
    if len(crossings) < 2:
        raise ValueError("fewer than two periods in the signal")
    return (crossings[-1] - crossings[0]) / (len(crossings) - 1)
