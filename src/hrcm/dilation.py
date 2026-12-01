"""Kinematics of the D1-007 walk and the couplings spanned by its two models.

The free step is W(k, u) = exp(-i k Z) exp(-i u X), with eigenvalues
exp(-+ i omega) and cos(omega) = cos(k) cos(u). An internal generator with
eigenvalue x enters the step as exp(-i b x) W(k, theta + a x). Gap coupling
(model A) is a = 1, b = 0. The independent coupling (model B) is a = 0, b = 1.

Units are one lattice spacing and one step. Momenta lie in the central zone
abs(k) < pi/2 and gaps in (0, pi/2). The module does not derive which member
of the family describes a physical system (D1-042 is an assumption).
"""

import numpy as np
from scipy import constants

PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def eigenphase(k, gap):
    """Positive eigenphase omega of the free step."""
    return np.arccos(np.cos(k) * np.cos(gap))


def group_velocity(k, theta):
    """d omega / d k, in lattice spacings per step."""
    return np.sin(k) * np.cos(theta) / np.sin(eigenphase(k, theta))


def gap_rate(k, theta):
    """d omega / d theta. Agrees with survival.phase_rate and accepts arrays."""
    return np.cos(k) * np.sin(theta) / np.sin(eigenphase(k, theta))


def limiting_speed(theta):
    """Supremum of the group velocity over the central zone (D1-043)."""
    return np.cos(theta)


def relativity_rate(speed, limit=1.0):
    """sqrt(1 - K v^2) with K = 1 / limit^2: the rate of a moving clock under ARC-026."""
    return np.sqrt(1 - (np.asarray(speed) / limit) ** 2)


def energy_momentum(omega, k):
    """(sin(omega) / cos(k), tan(k)): every gap lies on a hyperbola in these variables."""
    return np.sin(omega) / np.cos(k), np.tan(k)


def deformed_boost(omega, k, beta):
    """A Lorentz boost of energy_momentum, mapped back to (omega, k) with 0 < omega < pi/2.

    The transformation of Bibeau-Delisle et al., arXiv:1310.6760, equation (7).
    """
    if not abs(beta) < 1:
        raise ValueError("the boost parameter must lie strictly between -1 and 1")
    energy, momentum = energy_momentum(omega, k)
    gamma = 1 / np.sqrt(1 - beta**2)
    new_k = np.arctan(gamma * (momentum - beta * energy))
    return np.arcsin(gamma * (energy - beta * momentum) * np.cos(new_k)), new_k


def branch_rates(k, theta, a, b):
    """First-order phase rates b + a D and b - a D of the two branches (D1-044)."""
    rate = gap_rate(k, theta)
    return b + a * rate, b - a * rate


def free_step(k, gap):
    """The 2x2 matrix W(k, gap)."""
    axis = (np.cos(k) * np.sin(gap), np.sin(k) * np.sin(gap), np.sin(k) * np.cos(gap))
    return np.cos(k) * np.cos(gap) * np.eye(2) - 1j * np.tensordot(axis, PAULI, axes=1)


def branch_spinors(k, theta):
    """Unit eigenvectors of W(k, theta) for exp(-i omega) and exp(+i omega), in that order."""
    values, vectors = np.linalg.eig(free_step(k, theta))
    order = np.argsort(np.angle(values))
    return vectors[:, order[0]], vectors[:, order[1]]


def family_return(spectrum, k, theta, steps, a, b, spinor):
    """Exact parent return for the step exp(-i b x) W(k, theta + a x).

    The initial direction is the unit spinor given; the readout sums over
    direction. For a = 1, b = 0 this equals survival.survival, and for
    a = 0, b = 1 it equals spectrum.rest.
    """
    steps = np.asarray(steps)
    spinor = np.asarray(spinor, dtype=complex)
    if not np.issubdtype(steps.dtype, np.integer) or np.any(steps < 0):
        raise ValueError("supply nonnegative integer steps")
    if spinor.shape != (2,) or not np.isclose(np.linalg.norm(spinor), 1, atol=1e-12, rtol=0):
        raise ValueError("supply a unit direction spinor")
    gaps = theta + a * spectrum.shifts
    axis = np.stack((np.cos(k) * np.sin(gaps), np.sin(k) * np.sin(gaps), np.sin(k) * np.cos(gaps)), axis=-1)
    length = np.linalg.norm(axis, axis=-1)
    phase = np.arctan2(length, np.cos(k) * np.cos(gaps))
    unit = np.divide(axis, length[:, None], out=np.zeros_like(axis), where=length[:, None] != 0)
    weights = spectrum.weights * np.exp(-1j * b * np.multiply.outer(steps, spectrum.shifts))
    turned = np.multiply.outer(steps, phase)
    scalar = (weights * np.cos(turned)).sum(axis=-1)
    vector = (weights * np.sin(turned)) @ unit
    amplitude = scalar[..., None] * spinor - 1j * np.einsum("...a,aij,j->...i", vector, PAULI, spinor)
    return np.sum(np.abs(amplitude) ** 2, axis=-1)


def gap_bound(lorentz_factor, tolerance):
    """Largest gap whose gap-coupled lengthening exceeds lorentz_factor by at most tolerance.

    lorentz_factor is (1 - v^2)^(-1/2) for the group velocity in units of one
    site per step. The lengthening is lorentz_factor * cos(theta) /
    sqrt(1 - lorentz_factor^2 sin(theta)^2) by D1-043.
    """
    if not lorentz_factor > 1 or not tolerance > 0:
        raise ValueError("expected a Lorentz factor above one and a positive tolerance")
    ratio = (1 + tolerance) ** 2
    return np.arcsin(np.sqrt((ratio - 1) / (ratio * lorentz_factor**2 - 1)))


def step_duration(gap, rest_energy):
    """Step in seconds for which a rest energy in joules advances the phase by gap per step."""
    return gap * constants.hbar / rest_energy
