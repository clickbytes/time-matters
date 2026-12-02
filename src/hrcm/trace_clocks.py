"""Persistent marker histories and blinded half-time/end-point snapshots."""

import numpy as np


def simulate_pairs(rng, markers, histories, segments):
    """Shuffle half/full snapshot pairs and return their private order bit.

    Each (duration, activity) segment contributes integrated Poisson hazard.
    The same exponential threshold follows an individual marker through both
    observations, making its identity and recorded state persistent.
    """
    segments = tuple(segments)
    if not segments or markers < 1 or histories < 1:
        raise ValueError("supply positive marker/history counts and a schedule")
    half = sum(duration for duration, _ in segments) / 2
    partial, total = np.zeros(2), np.zeros(2)
    elapsed = 0.
    for duration, activity in segments:
        if duration < 0 or activity not in (0, 1, 1.5, 2):
            raise ValueError("invalid segment duration or activity")
        rate = np.array([activity, activity**2])/64
        partial += rate * np.clip(half-elapsed, 0, duration)
        total += rate * duration
        elapsed += duration
    threshold = rng.exponential(size=(histories, 2, markers))
    early = np.packbits(threshold < partial[None, :, None], axis=-1)
    late = np.packbits(threshold < total[None, :, None], axis=-1)
    swapped = rng.integers(2, size=histories, dtype=np.uint8).astype(bool)
    early[swapped], late[swapped] = late[swapped], early[swapped]
    early.setflags(write=False)
    late.setflags(write=False)
    return early, late, swapped


def read_order(first, second):
    """+1 if first precedes second, -1 if reversed, 0 if identical."""
    new_in_second = np.any(second & ~first, axis=(1, 2))
    new_in_first = np.any(first & ~second, axis=(1, 2))
    if np.any(new_in_second & new_in_first):
        raise ValueError("snapshot pair violates persistent marker identities")
    return new_in_second.astype(int) - new_in_first.astype(int)

