"""Resolved direction-band spacings and parent weights for D1-014 and D1-015.

The same internal modes and the same direction branch are followed at rest
and in motion. Weight inversion uses exact integer-time rest samples from
a known finite support. Its conditioning depends on the observation window.
"""

from itertools import combinations

import numpy as np

from .survival import ParentSpectrum


def mode_spacing(k, lower, upper, *, coupling):
    """Positive-branch beat frequency per step, in radians."""
    if not (0 < lower < upper < np.pi / 2 and abs(k) < np.pi / 2):
        raise ValueError("use ordered rest angles in (0, pi/2) and |k| < pi/2")
    if coupling not in ("gap", "independent"):
        raise ValueError("coupling must be 'gap' or 'independent'")
    if coupling == "independent" or k == 0:
        return upper - lower
    angles = np.array([lower, upper])
    phases = np.arctan2(np.hypot(np.sin(k), np.cos(k) * np.sin(angles)),
                        np.cos(k) * np.cos(angles))
    # Difference of cosines avoids subtracting two nearly equal eigenphases.
    half_difference = (np.cos(k) * np.sin((upper + lower) / 2)
                       * np.sin((upper - lower) / 2) / np.sin(phases.mean()))
    return 2 * np.arcsin(half_difference)


def compatible_couplings(k, lower, upper, contraction, phase_error):
    """Candidates consistent with four bounded phase readings and known rest angles."""
    if not np.isfinite(phase_error) or phase_error < 0 or not np.isfinite(contraction):
        raise ValueError("use finite contraction and nonnegative finite phase error")
    compatible = []
    for model in ("gap", "independent"):
        prediction = (upper - lower) - mode_spacing(k, lower, upper, coupling=model)
        if abs(prediction - contraction) <= 4 * phase_error:
            compatible.append(model)
    return tuple(compatible)


def recover_parent(shifts, rest_probabilities):
    """Recover positive weights on at least three modes from P0(0),P0(1),...

    Requires distinct, resolvable pair-difference cosines. Rejects numerical
    rank loss and data inconsistent with the noiseless finite-support model.
    """
    shifts = np.asarray(shifts, dtype=float)
    samples = np.asarray(rest_probabilities, dtype=float)
    if shifts.ndim != 1 or len(shifts) < 3 or not np.all(np.isfinite(shifts)):
        raise ValueError("supply at least three finite internal shifts")
    pairs = list(combinations(range(len(shifts)), 2))
    if samples.ndim != 1 or len(samples) <= len(pairs) or not np.all(np.isfinite(samples)):
        raise ValueError("supply finite consecutive samples for every cosine and the constant")
    gaps = np.array([shifts[j] - shifts[i] for i, j in pairs])
    times = np.arange(len(samples))
    design = np.column_stack((np.ones(len(times)), 2 * np.cos(np.outer(times, gaps))))
    coefficients, _, rank, _ = np.linalg.lstsq(design, samples, rcond=None)
    if rank != design.shape[1]:
        raise ValueError("the rest samples do not resolve all pair differences")
    products = dict(zip(pairs, coefficients[1:]))
    if min(products.values()) <= 0:
        raise ValueError("the reconstruction requires positive parent weights")
    first = np.sqrt(products[0, 1] * products[0, 2] / products[1, 2])
    weights = np.array([first] + [products[0, j] / first for j in range(1, len(shifts))])
    if not np.isclose(weights.sum(), 1, atol=1e-8, rtol=0):
        raise ValueError("the inferred weights are inconsistent with normalisation")
    spectrum = ParentSpectrum(shifts, weights / weights.sum())
    if not np.allclose(spectrum.rest(times), samples, atol=1e-8, rtol=0):
        raise ValueError("the inferred spectrum does not reproduce the rest samples")
    return spectrum
