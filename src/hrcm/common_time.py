"""A common time as rank one of the matrix of rates (ARC-058, D1-068 to D1-072).

Several processes are compared under several conditions. R[i, j] is the rate
of process i under condition j, relative to rest. The processes share a
common time when R[i, j] = a[i] * c[j]: every 2 x 2 minor vanishes and every
cross ratio is one.

Two cases of the D1-007 walk are covered. Processes carried by one
excitation have rates b_i + (1 - b_i) D_j on the line of D1-061, with b_i
the share of process i that advances with the step and D_j the gap-coupled
rate at momentum k_j. Processes carried by excitations of different gaps,
compared at equal speeds, have rates b_i + (1 - b_i) sqrt(1 - v_j^2 / cos^2
theta_i). The Dirac control has sqrt(1 - v_j^2) for every gap.

The last functions read two measurements through the walk under the
assumption D1-071, that one step serves all carriers and the gap of a
carrier is its rest energy times the step. That assumption, the walk and the
shares are inputs here.
"""

import numpy as np
from scipy import constants

from . import dilation, inertia


def minors(matrix):
    """All 2 x 2 minors M[i, k, j, l] = R[i, j] R[k, l] - R[i, l] R[k, j]."""
    r = np.asarray(matrix, dtype=float)
    return np.einsum("ij,kl->ikjl", r, r) - np.einsum("il,kj->ikjl", r, r)


def cross_ratios(matrix):
    """All cross ratios K[i, k, j, l] = R[i, j] R[k, l] / (R[i, l] R[k, j])."""
    r = np.asarray(matrix, dtype=float)
    return np.einsum("ij,kl->ikjl", r, r) / np.einsum("il,kj->ikjl", r, r)


def singular_values(matrix):
    """Singular values divided by the largest; a matrix of rank one has a single nonzero entry."""
    values = np.linalg.svd(np.asarray(matrix, dtype=float), compute_uv=False)
    return values / values[0]


def shared_carrier_rates(shares, momenta, theta, dispersion="walk"):
    """R[i, j] = b_i + (1 - b_i) D(k_j): first-order rates of processes on one carrier."""
    b = np.asarray(shares, dtype=float)[:, None]
    return inertia.line_rate(np.asarray(momenta, dtype=float)[None, :], theta, 0.0, b, dispersion)


def finite_rates(energies, shares, momenta, theta, dispersion="walk"):
    """Rates from eigenphases: (eps(k, x) - eps(k, 0)) / x for the internal energy x of each process."""
    x = np.asarray(energies, dtype=float)[:, None]
    b = np.asarray(shares, dtype=float)[:, None]
    k = np.asarray(momenta, dtype=float)[None, :]
    moving = inertia.line_energy(k, theta, x, b, dispersion) - inertia.line_energy(k, theta, 0.0, b, dispersion)
    return moving / x


def momentum_at_speed(speed, theta):
    """The momentum in the central zone at which the walk's group velocity equals the speed."""
    v = np.asarray(speed, dtype=float)
    if np.any(np.abs(v) >= np.cos(theta)):
        raise ValueError("the speed must stay below the limiting speed cos(theta)")
    return np.arcsin(v * np.tan(theta) / np.sqrt(1 - v**2))


def carrier_rates(gaps, speeds, shares=0.0, dispersion="walk"):
    """R[i, j] for carriers of the given gaps at common speeds, with one share per carrier."""
    theta = np.asarray(gaps, dtype=float)[:, None]
    v = np.asarray(speeds, dtype=float)[None, :]
    b = np.broadcast_to(np.asarray(shares, dtype=float), theta.shape[:1])[:, None]
    if dispersion == "walk":
        gap_coupled = np.sqrt(1 - v**2 / np.cos(theta) ** 2)
    elif dispersion == "dirac":
        gap_coupled = np.sqrt(1 - v**2) + 0 * theta
    else:
        raise ValueError("dispersion must be 'walk' or 'dirac'")
    return b + (1 - b) * gap_coupled


def beat_rate(k, theta, energy, steps):
    """Rate of a two-level process from returns: the rest half-beat step over the moving one.

    The parent has two equally weighted levels whose energies differ by the
    given amount; both enter through the gap. Its return on the positive
    branch falls to its first minimum after half a beat.
    """
    from .survival import ParentSpectrum

    spectrum = ParentSpectrum(np.array([-energy / 2, energy / 2]), np.array([0.5, 0.5]))
    count = np.arange(steps)
    spinor = dilation.branch_spinors(k, theta)[0]
    moving = dilation.family_return(spectrum, k, theta, count, 1.0, 0.0, spinor)
    return _first_minimum(spectrum.rest(count)) / _first_minimum(moving)


def _first_minimum(returns):
    """Step of the first local minimum of a return curve below one half."""
    low = (returns[1:-1] < 0.5) & (returns[1:-1] <= returns[:-2]) & (returns[1:-1] <= returns[2:])
    if not low.any():
        raise ValueError("the return does not reach a minimum in the steps given")
    return int(np.argmax(low)) + 1


def tangent_bound(speed, tolerance):
    """Largest tan(theta)^2 for which the gap-coupled rate is within the tolerance of sqrt(1 - v^2).

    The rate over the special-relativistic one is sqrt(1 - g tan^2 theta)
    with g = v^2 / (1 - v^2), by D1-069.
    """
    if not 0 < abs(speed) < 1 or not 0 < tolerance < 1:
        raise ValueError("expected a speed between 0 and 1 and a tolerance between 0 and 1")
    return (1 - (1 - tolerance) ** 2) * (1 - speed**2) / speed**2


def rate_deficit(speed, tangent_squared):
    """1 - rate / sqrt(1 - v^2) for a gap-coupled carrier with the given tan(theta)^2."""
    return 1 - np.sqrt(1 - speed**2 / (1 - speed**2) * tangent_squared)


def common_step(speed, tolerance, rest_energy):
    """Largest step in seconds for which a carrier of the given rest energy in joules passes the test."""
    gap = np.arctan(np.sqrt(tangent_bound(speed, tolerance)))
    return dilation.step_duration(gap, rest_energy)


def gap_for_step(step, rest_energy):
    """Gap of a carrier of the given rest energy in joules on a lattice with the given step (D1-071)."""
    return rest_energy * step / constants.hbar
