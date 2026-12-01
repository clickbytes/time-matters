"""Stationary states of the D1-007 walk on a line of sites (D1-054, D1-055).

A stationary state solves U psi = exp(-i omega) psi. It is one state, and no
succession of states enters its definition. In the fibre of an internal
eigenvalue x the step is exp(-i b x) W(k, theta + a x), and its stationary
plane waves exp(i k r) chi have cos(k) cos(theta + a x) = cos(omega - b x).
A beam gives each fibre the wave that travels, or decays, towards larger r.

Sites are labelled by the integer r and the walk has one space dimension.
The amplitudes of the fibres are an input, as the momentum is in
hrcm.survival: the module does not say which stationary state a source
prepares.
"""

import numpy as np

from . import dilation


def position_step(field, gaps, phases=0.0):
    """One step on a ring of sites for fibres with the given gaps.

    field has shape (fibres, sites, 2), the last index being the direction.
    The fibre with gap u and phase p is advanced by exp(-i p) W(k, u): the
    coin exp(-i u X), then one site forwards for the first direction
    component and one site backwards for the second.
    """
    field = np.asarray(field)
    gaps = np.asarray(gaps, dtype=float)
    if field.ndim != 3 or field.shape[0] != len(gaps) or field.shape[2] != 2:
        raise ValueError("supply a field of shape (fibres, sites, 2) and one gap per fibre")
    cosine, sine = np.cos(gaps)[:, None], np.sin(gaps)[:, None]
    forwards = cosine * field[..., 0] - 1j * sine * field[..., 1]
    backwards = -1j * sine * field[..., 0] + cosine * field[..., 1]
    moved = np.stack((np.roll(forwards, 1, axis=1), np.roll(backwards, -1, axis=1)), axis=-1)
    return np.exp(-1j * np.broadcast_to(phases, gaps.shape))[:, None, None] * moved


def transfer_matrix(omega, gap):
    """M with psi(r + 1) = M psi(r) for a pattern of eigenvalue exp(-i omega) (D1-055)."""
    forwards, backwards = np.exp(1j * omega), np.exp(-1j * omega)
    return np.array([[forwards * np.cos(gap), -1j * forwards * np.sin(gap)],
                     [1j * forwards * np.sin(gap), (backwards + forwards * np.sin(gap) ** 2) / np.cos(gap)]])


def wavenumber(omega, gap):
    """k with cos(k) = cos(omega) / cos(gap), as a complex number.

    Inside the band k is real in [0, pi]. Outside it the imaginary part is
    positive, so that exp(i k r) decays towards larger r.
    """
    ratio = np.cos(omega) / np.cos(gap)
    return np.arccos(np.clip(ratio, -1, 1)) + 1j * np.arccosh(np.maximum(1.0, np.abs(ratio)))


def _waves(phases, gaps):
    """Wavenumbers and unit spinors of the forward waves, the first entry being the reference."""
    if np.any(np.abs(gaps) >= np.pi / 2) or np.any((phases <= 0) | (phases >= np.pi)):
        raise ValueError("gaps must lie inside (-pi/2, pi/2) and fibre phases inside (0, pi)")
    k = wavenumber(phases, gaps)
    spinors = np.stack((np.cos(gaps) - np.exp(-1j * (k + phases)), 1j * np.sin(gaps) + 0 * k), axis=-1)
    spinors /= np.linalg.norm(spinors, axis=-1, keepdims=True)
    overlap = spinors.conj() @ spinors[0]
    return k, spinors * (overlap / np.abs(overlap))[:, None]


def central_wave(omega, theta):
    """Wavenumber and unit spinor of the fibre with zero shift."""
    k, spinors = _waves(np.array([omega]), np.array([theta]))
    return k[0], spinors[0]


def fibre_waves(spectrum, omega, theta, a=1.0, b=0.0):
    """Wavenumbers and unit spinors of a beam of quasi-energy omega, one per fibre.

    Each spinor has a positive overlap with the spinor of the fibre with
    zero shift. This fixes the relative phases of the fibres at site 0.
    """
    shifts = spectrum.shifts
    k, spinors = _waves(np.r_[omega, omega - b * shifts], np.r_[theta, theta + a * shifts])
    return k[1:], spinors[1:]


def beam_field(spectrum, omega, theta, sites, a=1.0, b=0.0, amplitudes=None):
    """The beam as an array of shape (fibres, sites, 2).

    amplitudes are the coefficients of the fibres at site 0, by default the
    square roots of the parent weights. A fibre outside its band decays
    towards larger r and is bounded on nonnegative sites only.
    """
    k, spinors = fibre_waves(spectrum, omega, theta, a, b)
    scale = np.sqrt(spectrum.weights) if amplitudes is None else np.asarray(amplitudes, dtype=complex)
    waves = np.exp(1j * np.multiply.outer(k, np.asarray(sites, dtype=float)))
    return (scale[:, None] * waves)[..., None] * spinors[:, None, :]


def parent_weight(field, spectrum):
    """Probability of the parent given the site, summed over direction, for a field as in beam_field."""
    parent = np.einsum("x,xrs->rs", np.sqrt(spectrum.weights), field)
    return np.sum(np.abs(parent) ** 2, axis=-1) / np.sum(np.abs(field) ** 2, axis=(0, 2))


def beam_weight(spectrum, omega, theta, sites, a=1.0, b=0.0, amplitudes=None):
    """parent_weight of beam_field, computed without storing the field (D1-054)."""
    k, spinors = fibre_waves(spectrum, omega, theta, a, b)
    roots = np.sqrt(spectrum.weights)
    scale = roots if amplitudes is None else np.asarray(amplitudes, dtype=complex)
    waves = np.exp(1j * np.multiply.outer(np.asarray(sites, dtype=float), k)) * scale
    parent = (waves * roots) @ spinors
    return np.sum(np.abs(parent) ** 2, axis=-1) / np.sum(np.abs(waves) ** 2, axis=-1)


def weight_outside_band(spectrum, omega, theta, a=1.0, b=0.0):
    """Parent weight of the fibres that cannot propagate at quasi-energy omega (D1-055)."""
    k, _ = fibre_waves(spectrum, omega, theta, a, b)
    return float(spectrum.weights[k.imag > 0].sum())


def decay_length(k, theta, a=1.0, b=0.0):
    """Sites per unit argument of the rest curve, v / (b + a D) (D1-054).

    For gap coupling this is tan(k) / tan(theta), and for the independent
    coupling the group velocity.
    """
    return dilation.group_velocity(k, theta) / (b + a * dilation.gap_rate(k, theta))


def linear_bound(spectrum, omega, theta, sites, a=1.0, b=0.0):
    """D1-054 bound on abs(beam_weight - P0(r / L)) for parent amplitudes.

    L is decay_length at the central wavenumber. Every fibre must lie
    inside its band.
    """
    k, spinors = fibre_waves(spectrum, omega, theta, a, b)
    centre, reference = central_wave(omega, theta)
    if centre.imag > 0 or np.any(k.imag > 0):
        raise ValueError("the bound is stated for fibres inside their bands")
    slope = -1 / decay_length(centre.real, theta, a, b)
    wave_error = np.abs(k.real - centre.real - slope * spectrum.shifts)
    spinor_error = np.linalg.norm(spinors - reference, axis=-1)
    inner = np.minimum(2.0, np.multiply.outer(np.abs(np.asarray(sites, dtype=float)), wave_error) + spinor_error)
    return np.minimum(1.0, 2 * (inner @ spectrum.weights))


def exposure_amplitudes(spectrum, omega, theta, transform, spinor, a=1.0, b=0.0):
    """Fibre amplitudes of sum_n exp(i omega n) U^n psi_0 for a pulse (D1-054).

    psi_0 is g(r) times the direction spinor times the parent, and
    transform(k) returns sum_r g(r) exp(-i k r). The formula holds where the
    transform is negligible at the reflected wavenumbers and every fibre
    lies inside its band.
    """
    shifts = spectrum.shifts
    k, spinors = fibre_waves(spectrum, omega, theta, a, b)
    if np.any(k.imag > 0):
        raise ValueError("the formula is stated for fibres inside their bands")
    speed = np.sin(k.real) * np.cos(theta + a * shifts) / np.sin(omega - b * shifts)
    return np.sqrt(spectrum.weights) * transform(k.real) * (spinors.conj() @ np.asarray(spinor)) / speed
