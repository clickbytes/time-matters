"""The rate of a carried process against the inertia of its internal energy (D1-065).

A carrier with an internal eigenvalue x and quasi-momentum k has the
eigenphase eps(k, x) per step. Its group velocity is d eps / d k, and the
rate at which the relative phases of neighbouring internal levels advance
is d eps / d x. The two are tied by d rate / d k = d velocity / d x.

The functions cover the line a + b = 1 of D1-061: of an internal energy x
the part (1 - share) x enters the gap and share * x is added to the
eigenphase. The walk has eps = share x + arccos(cos k cos gap); the Dirac
control has eps = share x + hypot(k, gap), as in hrcm.survival. Packets on
one branch of the walk and their centroids give the velocity from positions
alone. Which share a physical system has is an input here.
"""

import numpy as np

from . import dilation
from .survival import ParentSpectrum, error_bound


def _gap(theta, x, share):
    return theta + (1 - share) * np.asarray(x, dtype=float)


def line_energy(k, theta, x, share, dispersion="walk"):
    """Eigenphase per step of the fibre x on the positive branch."""
    gap = _gap(theta, x, share)
    if dispersion == "walk":
        return share * np.asarray(x) + dilation.eigenphase(k, gap)
    if dispersion == "dirac":
        return share * np.asarray(x) + np.hypot(k, gap)
    raise ValueError("dispersion must be 'walk' or 'dirac'")


def line_velocity(k, theta, x, share, dispersion="walk"):
    """d line_energy / d k: the group velocity of the carrier in the internal state x."""
    gap = _gap(theta, x, share)
    if dispersion == "walk":
        return dilation.group_velocity(k, gap)
    if dispersion == "dirac":
        return k / np.hypot(k, gap)
    raise ValueError("dispersion must be 'walk' or 'dirac'")


def line_rate(k, theta, x, share, dispersion="walk"):
    """d line_energy / d x: the rate of a carried process at the internal state x."""
    gap = _gap(theta, x, share)
    if dispersion == "walk":
        return share + (1 - share) * dilation.gap_rate(k, gap)
    if dispersion == "dirac":
        return share + (1 - share) * gap / np.hypot(k, gap)
    raise ValueError("dispersion must be 'walk' or 'dirac'")


def velocity_response(k, theta, share, dispersion="walk"):
    """d velocity / d x = d rate / d k at x = 0: how internal energy slows the carrier at fixed momentum."""
    if dispersion == "walk":
        return -(1 - share) * np.sin(k) * np.sin(theta) / np.sin(dilation.eigenphase(k, theta)) ** 3
    if dispersion == "dirac":
        return -(1 - share) * k * theta / np.hypot(k, theta) ** 3
    raise ValueError("dispersion must be 'walk' or 'dirac'")


def line_bound(spectrum, k, steps, share):
    """D1-065 bound on abs(return - P0(rate * n)) for a positive-branch preparation on the line."""
    return error_bound(ParentSpectrum((1 - share) * spectrum.shifts, spectrum.weights), k, steps)


def branch_packet(ring, centre, width, k, gap):
    """A Gaussian packet of the walk on a ring of sites, lying entirely on the positive branch.

    Shape (sites, 2). Each Fourier component carries the positive-branch
    eigenvector of W at its own momentum, so the centroid moves at the
    mean group velocity from the first step on.
    """
    if np.sin(gap) == 0:
        raise ValueError("the packet is defined for a nonzero gap")
    sites = np.arange(ring)
    envelope = np.exp(-((sites - centre) ** 2) / (4 * width**2) + 1j * k * (sites - centre))
    momenta = 2 * np.pi * np.fft.fftfreq(ring)
    phase = dilation.eigenphase(momenta, gap)
    # Eigenvector of W(k, gap) for exp(-i phase), from the second row of W - exp(-i phase).
    forwards = np.exp(1j * momenta)
    spinors = np.stack((forwards * np.cos(gap) - np.exp(-1j * phase), 1j * forwards * np.sin(gap)), axis=-1)
    spinors /= np.linalg.norm(spinors, axis=-1, keepdims=True)
    field = np.fft.ifft(np.fft.fft(envelope)[:, None] * spinors, axis=0)
    return field / np.linalg.norm(field)


def centroid(field):
    """Mean site of a field of shape (sites, 2)."""
    density = np.sum(np.abs(field) ** 2, axis=-1)
    return float(np.arange(len(density)) @ density / density.sum())
