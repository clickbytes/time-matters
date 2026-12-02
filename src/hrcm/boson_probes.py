"""Attractive Bose-Hubbard rings reduced to lattice-translation sectors."""

from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from math import sqrt

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh


@dataclass(frozen=True)
class GroundPoint:
    energy: float
    cos1: float
    cos2: float
    velocity: float
    residual: float


@lru_cache(maxsize=12)
def _orbits(L, N):
    """Represent an occupation basis by sorted occupied positions."""
    translations = {}
    representatives = []
    periods = []
    for state in combinations_with_replacement(range(L), N):
        if state in translations:
            continue
        i = len(representatives)
        representatives.append(state)
        for t in range(L):
            shifted = tuple(sorted((p + t) % L for p in state))
            if shifted in translations:
                break
            translations[shifted] = i, t
        else:
            t = L
        periods.append(t)
    return representatives, np.asarray(periods), translations


@lru_cache(maxsize=12)
def _hops(L, N):
    reps, periods, translations = _orbits(L, N)
    out = []
    interactions = []
    for d in (1, 2):
        rows, cols, shifts, weights = [], [], [], []
        for j, state in enumerate(reps):
            counts = Counter(state)
            if d == 1:
                interactions.append(sum(n*(n-1)//2 for n in counts.values()))
            for p, occupancy in counts.items():
                target = (p+d) % L
                moved = list(state)
                moved.remove(p)
                moved.append(target)
                i, t = translations[tuple(sorted(moved))]
                rows.append(i)
                cols.append(j)
                shifts.append(t)
                weights.append(sqrt(occupancy * (counts[target] + 1)
                                    * periods[j] / periods[i]))
        out.append(tuple(np.asarray(v) for v in (rows, cols, shifts, weights)))
    return periods, np.asarray(interactions), out


@lru_cache(maxsize=64)
def _operators(L, N, m):
    periods, interaction, hops = _hops(L, N)
    keep = (periods*m) % L == 0
    size = int(keep.sum())
    compact = np.cumsum(keep) - 1
    right = []
    for rows, cols, shift, weight in hops:
        valid = keep[rows] & keep[cols]
        phase = np.exp((-2j*np.pi*m/L)*shift[valid])
        right.append(coo_matrix((weight[valid]*phase,
                                 (compact[rows[valid]], compact[cols[valid]])),
                                shape=(size, size)).tocsr())
    nearest, second = right
    cos1 = (nearest + nearest.getH()) / (2*N)
    cos2 = (second + second.getH()) / (2*N)
    # A total-momentum increment dK distributes a twist dK/N per particle.
    velocity = 1j * (nearest - nearest.getH()) / N
    return diags(interaction[keep], dtype=float), cos1, cos2, velocity


def ground_point(L, N, U, m, *, probe=(0., 0.)):
    """Lowest state at momentum 2 pi m/L; probe terms are added to H."""
    if L < 3 or N < 1 or U < 0:
        raise ValueError("supply L>=3, N>=1 and attraction U>=0")
    attraction, cos1, cos2, velocity = _operators(L, N, int(m) % L)
    h = (-2*N + probe[0])*cos1 + probe[1]*cos2 - U*attraction
    if h.shape[0] <= 24:
        energies, vectors = np.linalg.eigh(h.toarray())
    else:
        rng = np.random.default_rng(4137)
        start = rng.normal(size=h.shape[0]) + 1j*rng.normal(size=h.shape[0])
        energies, vectors = eigsh(h, k=1, which="SA", v0=start, tol=1e-12)
    energy = float(energies[0])
    state = vectors[:, 0]
    observables = [float(np.vdot(state, op @ state).real)
                   for op in (cos1, cos2, velocity)]
    residual = float(np.linalg.norm(h @ state - energy*state))
    return GroundPoint(energy, *observables, residual)
