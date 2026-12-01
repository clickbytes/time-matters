"""The rate of a carried process as an expectation on the direction register (D1-060, D1-061).

The free step W(k, theta) = exp(-i k Z) exp(-i theta X) acts on a
two-component direction register. Z is the direction of motion along the
line. The coin exp(-i theta X) exchanges the two directions: this module
calls X the binding operator and theta its strength. An internal eigenvalue
x enters the step through exp(-i x (b + a . sigma)) applied after the coin,
with a real vector a. The vector (a, 0, 0) gives the family of D1-044.

Calling the coin the binding is a reading of the author's hypothesis inside
this walk (D1-058, D1-059). Nothing here derives the coin or its strength.
"""

import numpy as np

from . import dilation


def expectations(spinor):
    """(<X>, <Y>, <Z>) of a direction spinor."""
    spinor = np.asarray(spinor, dtype=complex)
    if spinor.shape != (2,) or not np.any(spinor):
        raise ValueError("supply a nonzero direction spinor")
    values = np.einsum("i,aij,j->a", spinor.conj(), dilation.PAULI, spinor)
    return values.real / np.vdot(spinor, spinor).real


def branch_vector(k, theta):
    """(<X>, <Y>, <Z>) in the positive-branch eigenvector: (D, v tan(theta), v) (D1-060).

    The first index of the result runs over the three components.
    """
    k = np.asarray(k, dtype=float)
    axis = np.stack((np.cos(k) * np.sin(theta), np.sin(k) * np.sin(theta), np.sin(k) * np.cos(theta)))
    return axis / np.sin(dilation.eigenphase(k, theta))


def coupling_rate(k, theta, vector, b=0.0):
    """First-order rate b + a . (D, v tan(theta), v) of a process that enters through b + a . sigma."""
    return b + np.tensordot(np.asarray(vector, dtype=float), branch_vector(k, theta), axes=1)


def coupled_steps(k, theta, shifts, vector, b=0.0):
    """Fibre steps W(k, theta) exp(-i x (b + a . sigma)), one 2x2 matrix per shift x."""
    shifts = np.asarray(shifts, dtype=float)
    vector = np.asarray(vector, dtype=float)
    if vector.shape != (3,):
        raise ValueError("supply the three components of the coupling vector")
    length = np.linalg.norm(vector)
    unit = np.tensordot(vector / length, dilation.PAULI, axes=1) if length else np.zeros((2, 2))
    angle = (length * shifts)[:, None, None]
    coupling = np.cos(angle) * np.eye(2) - 1j * np.sin(angle) * unit
    return np.exp(-1j * b * shifts)[:, None, None] * (dilation.free_step(k, theta) @ coupling)


def coupled_return(spectrum, k, theta, steps, vector, b, spinor):
    """Exact parent return when the internal generator enters through b + a . sigma.

    The initial direction is the unit spinor given and the readout sums over
    direction. For the vector (a, 0, 0) this equals dilation.family_return.
    """
    steps = np.asarray(steps)
    spinor = np.asarray(spinor, dtype=complex)
    if not np.issubdtype(steps.dtype, np.integer) or np.any(steps < 0):
        raise ValueError("supply nonnegative integer steps")
    if spinor.shape != (2,) or not np.isclose(np.linalg.norm(spinor), 1, atol=1e-12, rtol=0):
        raise ValueError("supply a unit direction spinor")
    values, vectors = np.linalg.eig(coupled_steps(k, theta, spectrum.shifts, vector, b))
    coefficients = np.linalg.solve(vectors, np.broadcast_to(spinor, values.shape)[..., None])[..., 0]
    powers = values[None] ** steps.reshape(-1, 1, 1)
    amplitude = np.einsum("x,nxj,xj,xij->ni", spectrum.weights, powers, coefficients, vectors)
    return np.sum(np.abs(amplitude) ** 2, axis=-1).reshape(steps.shape)


def turn_amplitudes(k, theta, steps, spinor):
    """<spinor| W(k, theta)^steps |spinor> split by the number of turns: an array of length steps + 1.

    In one step the coin keeps the direction with the factor cos(theta) or
    turns it with the factor -i sin(theta); the shift follows either.
    """
    spinor = np.asarray(spinor, dtype=complex)
    shift = np.diag([np.exp(-1j * k), np.exp(1j * k)])
    keep, turn = np.cos(theta) * shift, -1j * np.sin(theta) * shift @ dilation.PAULI[0]
    parts = np.zeros((steps + 1, 2), dtype=complex)
    parts[0] = spinor
    for _ in range(steps):
        moved = parts @ keep.T
        moved[1:] += parts[:-1] @ turn.T
        parts = moved
    return parts @ spinor.conj()


def turn_fraction(k, theta):
    """Amplitude-weighted mean number of turns per step on the positive branch (D1-060)."""
    return np.sin(theta) ** 2 - 1j * dilation.gap_rate(k, theta) * np.sin(theta) * np.cos(theta)


def share_interval(lorentz_factor, tolerance):
    """Interval for the share b of a process that runs on the step, from a measured lengthening.

    On the line a + b = 1 of D1-061 the rate is b + (1 - b) / lorentz_factor.
    A lengthening equal to lorentz_factor within the relative tolerance
    gives the interval returned. lorentz_factor is the excitation's own
    factor of D1-043.
    """
    if not lorentz_factor > 1 or not 0 < tolerance < 1:
        raise ValueError("expected a Lorentz factor above one and a tolerance between zero and one")
    span = lorentz_factor - 1
    return -tolerance / ((1 + tolerance) * span), tolerance / ((1 - tolerance) * span)
