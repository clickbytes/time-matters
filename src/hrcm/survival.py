"""Phase and parent-sector survival in the two unitary walks of D1-007.

G acts on a parent and its product states. Only its spectral measure in
the parent enters the observable. Momentum, the preparation and the final
projector are inputs. Units are one lattice spacing and one step.
"""

from dataclasses import dataclass

import numpy as np
from scipy.linalg import eigh


@dataclass(frozen=True)
class ParentSpectrum:
    """Eigenvalues of G and their probabilities in the prepared parent."""

    shifts: np.ndarray
    weights: np.ndarray

    def __post_init__(self):
        x = np.asarray(self.shifts, dtype=float)
        p = np.asarray(self.weights, dtype=float)
        if x.ndim != 1 or x.shape != p.shape or not np.all(np.isfinite(x)):
            raise ValueError("supply one finite shift per weight")
        if np.any(p < 0) or not np.isclose(p.sum(), 1, atol=1e-12, rtol=0):
            raise ValueError("spectral weights must form a probability measure")
        object.__setattr__(self, "shifts", x)
        object.__setattr__(self, "weights", p)

    def rest(self, times):
        """P0(t) for real times, also the exact independent-channel control."""
        phases = np.multiply.outer(np.asarray(times), self.shifts)
        return np.abs(np.exp(-1j * phases) @ self.weights) ** 2


def star_spectrum(levels, width, coupling):
    """One parent at zero coupled equally to midpoint levels in [-width,width]."""
    if levels < 1 or width <= 0 or coupling < 0:
        raise ValueError("expected positive level count and width, nonnegative coupling")
    energies = width * (2 * (np.arange(levels) + 0.5) / levels - 1)
    generator = np.diag(np.r_[0., energies])
    generator[0, 1:] = generator[1:, 0] = coupling / np.sqrt(levels)
    shifts, basis = eigh(generator)
    return ParentSpectrum(shifts, np.abs(basis[0]) ** 2)


def phase_rate(k, theta):
    """Derivative of the positive free eigenphase with respect to the gap."""
    sine = np.hypot(np.sin(k), np.cos(k) * np.sin(theta))
    if sine == 0:
        raise ValueError("the phase derivative is undefined at a band crossing")
    return np.cos(k) * np.sin(theta) / sine


def survival(spectrum, k, theta, steps, *, dispersion="walk"):
    """Exact parent probability, summing over both final direction states.

    The Dirac control uses H=k Z + (theta+G) X with the identical preparation
    and readout. The independent model B is spectrum.rest(steps).
    """
    steps = np.asarray(steps)
    if not np.issubdtype(steps.dtype, np.integer) or np.any(steps < 0):
        raise ValueError("supply nonnegative integer steps")
    angles = theta + spectrum.shifts
    if dispersion == "walk":
        sine = np.sin(angles)
        axis = np.stack((np.cos(k)*sine, np.sin(k)*sine, np.sin(k)*np.cos(angles)), axis=-1)
        length = np.linalg.norm(axis, axis=-1)
        phase = np.arctan2(length, np.cos(k)*np.cos(angles))
    elif dispersion == "dirac":
        axis = np.stack((angles, np.zeros_like(angles), np.full_like(angles, k)), axis=-1)
        length = phase = np.hypot(angles, k)
    else:
        raise ValueError("dispersion must be 'walk' or 'dirac'")
    unit_axis = np.divide(axis, length[:, None], out=np.zeros_like(axis), where=length[:, None] != 0)
    accumulated = np.multiply.outer(steps, phase)
    scalar = np.cos(accumulated) @ spectrum.weights
    vector = np.sin(accumulated) @ (spectrum.weights[:, None] * unit_axis)
    return scalar**2 + np.sum(vector**2, axis=-1)


def error_bound(spectrum, k, steps):
    """D1-010 pointwise bound on |P_A(n,k)-P0(n D)|, for |k| < pi/2."""
    if abs(k) >= np.pi/2:
        raise ValueError("the bound is stated inside the central momentum band")
    n = np.asarray(steps)
    if np.any(n < 0) or not np.issubdtype(n.dtype, np.integer):
        raise ValueError("supply nonnegative integer steps")
    if k == 0:
        return np.zeros_like(n, dtype=float)
    x = np.abs(spectrum.shifts)
    axis_error = x / abs(np.sin(k))
    phase_error = np.multiply.outer(n, x**2) / (2 * abs(np.tan(k)))
    return np.minimum(1., 2 * (np.minimum(2., axis_error + phase_error) @ spectrum.weights))
