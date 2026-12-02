"""Phase and parent readouts on continuous D1 momentum itineraries."""

import numpy as np

from hrcm.survival import ParentSpectrum

THETA = 0.3
GAP = 0.01


def _segments(route, ramp):
    if not route or ramp < 1:
        raise ValueError("supply a nonempty route and a positive ramp length")
    previous = 0.0
    for segment, target in enumerate((*route, 0.0)):
        for k in np.linspace(previous, target, ramp + 1)[1:]:
            yield k, False
        if segment < len(route):
            # A zero-momentum plateau is also a valid static calibration.
            yield target, True
        previous = target


def _step(state, cosine, sine, k):
    upper, lower = state
    return np.array([np.exp(-1j*k) * (cosine*upper - 1j*sine*lower),
                     np.exp(1j*k) * (cosine*lower - 1j*sine*upper)])


def clock_candidates(route, ramp, max_steps=2400):
    """Read each candidate's physical-time phase and least contrast.

    Each column is a separate history. Histories waiting at a plateau longer
    than the current step share the same coin and shift operation.
    """
    base = ramp * (len(route) + 1)
    dwells = np.arange(max(0, (max_steps - base) // len(route) + 1))
    steps = base + len(route)*dwells
    angles = THETA + np.array([-GAP/2, GAP/2])[:, None]
    cosine, sine = np.cos(angles), np.sin(angles)
    state = np.full((2, 2, len(dwells)), 1/np.sqrt(2), dtype=complex)
    age_phase = np.zeros(len(dwells))
    previous = np.ones(len(dwells), dtype=complex)
    minimum = np.ones(len(dwells))

    def advance(k, first):
        active = slice(first, None)
        updated = _step(state[:, :, active], cosine, sine, k)
        overlap = np.sum(updated[:, 1].conj() * updated[:, 0], axis=0)
        age_phase[active] += np.angle(overlap * previous[active].conj())
        minimum[active] = np.minimum(minimum[active], np.abs(overlap))
        previous[active] = overlap
        state[:, :, active] = updated

    for k, plateau in _segments(route, ramp):
        if plateau:
            for first in range(1, len(dwells)):
                advance(k, first)
        else:
            advance(k, 0)
    return dict(dwell=dwells, steps=steps, age=age_phase/GAP,
                contrast=np.abs(previous), min_contrast=minimum)


def journey_survival(route, ramp, dwell, spectrum: ParentSpectrum):
    """Propagate each parent spectral component and coherently project once."""
    if dwell < 0:
        raise ValueError("plateau length must be nonnegative")
    angles = THETA + spectrum.shifts
    cosine, sine = np.cos(angles), np.sin(angles)
    state = np.full((2, len(angles)), 1/np.sqrt(2), dtype=complex)
    for k, plateau in _segments(route, ramp):
        for _ in range(dwell if plateau else 1):
            state = _step(state, cosine, sine, k)
    parent = state @ spectrum.weights
    return float(np.vdot(parent, parent).real)

