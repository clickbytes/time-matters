"""Cross-check site-basis band measurements by solving in occupation of momenta."""
import argparse
import csv
import itertools
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh


@lru_cache(maxsize=32)
def momentum_sector(sites, n, sector):
    """Hopping and both probes are diagonal; contact scatters a pair at fixed sum."""
    basis = []
    for prefix in itertools.combinations_with_replacement(range(sites), n - 1):
        last = (sector - sum(prefix)) % sites
        if not prefix or last >= prefix[-1]:
            basis.append(prefix + (last,))
    lookup = {state: idx for idx, state in enumerate(basis)}
    angles = 2 * np.pi * np.array(basis) / sites
    probes = np.array([np.cos(d * angles).mean(axis=1) for d in (1, 2)])
    rows, cols, values = [], [], []
    for column, state in enumerate(basis):
        occupancy = np.bincount(state, minlength=sites)
        partial = {}
        for p in set(state):
            destroy_p = np.sqrt(occupancy[p])
            occupancy[p] -= 1
            for q in np.flatnonzero(occupancy):
                destroy_pq = destroy_p * np.sqrt(occupancy[q])
                occupancy[q] -= 1
                spectators = tuple(np.repeat(np.arange(sites), occupancy))
                for r in range(sites):
                    s = (p + q - r) % sites
                    create_rs = np.sqrt((occupancy[r] + 1) * (occupancy[s] + 1 + (s == r)))
                    row = lookup[tuple(sorted((*spectators, r, s)))]
                    partial[row] = partial.get(row, 0.) - destroy_pq * create_rs / (2 * sites)
                occupancy[q] += 1
            occupancy[p] += 1
        for row, value in partial.items():
            rows.append(row)
            cols.append(column)
            values.append(value)
    interaction = coo_matrix((values, (rows, cols)), shape=(len(basis), len(basis))).tocsr()
    return interaction, probes, np.sin(angles).mean(axis=1)


def independent_point(sites, n, u, sector, epsilon=1e-4):
    interaction, probes, sine = momentum_sector(sites, n, sector)
    h = u * interaction + diags(-2 * n * probes[0])

    def ground(perturbation):
        a = h + diags(perturbation)
        if a.shape[0] <= 12:
            return np.linalg.eigvalsh(a.toarray())[0]
        return eigsh(a, k=1, which="SA", v0=np.ones(a.shape[0]), tol=2e-13,
                     return_eigenvectors=False)[0]

    energy = ground(np.zeros_like(probes[0]))
    slopes = [(ground(epsilon * p) - ground(-epsilon * p)) / (2 * epsilon) for p in probes]
    # A total twist h moves every constituent momentum by h/n.
    # Their averaged sine is the derivative of the kinetic diagonal.
    twist = 2 * n * (1 - np.cos(epsilon/n)) * probes[0]
    drift = 2 * n * np.sin(epsilon/n) * sine
    velocity = (ground(twist + drift) - ground(twist - drift)) / (2 * epsilon)
    return np.array([energy, *slopes, velocity])


def verify(directory):
    """Rebuild the U=2 bands, speed ceiling and trimer/tetramer assessment."""
    u = 2
    rings = (12, 18, 24)
    bands = {(l,n): np.array([independent_point(l,n,u,m) for m in range(l//2+1)])
             for l in rings for n in range(1,5)}
    with (directory / "bands.csv").open(newline="", encoding="utf-8-sig") as file:
        rows = [r for r in csv.DictReader(file) if int(r["U"]) == u]
    assert len(rows) == sum(map(len, bands.values()))
    errors = np.zeros(4)
    for r in rows:
        l,n,m = [int(r[k]) for k in ("L","n","m")]
        reported = [float(r[k]) for k in ("E","cos1","cos2","velocity")]
        errors = np.maximum(errors, np.abs(bands[l,n][m] - reported))
    assert np.max(errors) < 1e-7, errors

    def extent(points):
        speed = points[:,3]
        return next((i for i in range(1,len(speed)-1) if speed[i+1] <= speed[i]), len(speed)-1)

    ceiling = min(points[extent(points),3] for points in bands.values())
    target = .75 * ceiling
    def breakup_margin(l, n, k):
        def energy(count, q):
            m = q % l
            return bands[l,count][min(m,l-m),0]
        possible = (energy(r,q) + energy(n-r,k-q)
                    for r in range(1,n) for q in range(l))
        return min(possible) - energy(n,k)

    gaps = {}
    gap_err = {}
    for n in (3,4):
        values = []
        for l in rings:
            b = bands[l,n][:extent(bands[l,n])+1]
            upper = np.searchsorted(b[:,3], target)
            bracket = slice(upper-1, upper+1)
            rates = [np.interp(target, b[bracket,3], b[bracket,j]/b[0,j]) for j in (1,2)]
            margin = min(breakup_margin(l,n,m) for m in (upper-1,upper))
            values.append([abs(1-rates[0]), abs(1-rates[1]), abs(rates[0]-rates[1]), margin])
        values = np.asarray(values)
        error = np.maximum(np.max(abs(np.diff(values,axis=0)),axis=0),1e-8)
        assert np.all(values[:,3]>0) and np.all(values[-1,[0,1,3]] > error[[0,1,3]])
        gaps[n], gap_err[n] = values[-1,2], error[2]

    assert gaps[4]-gaps[3] > gap_err[3]+gap_err[4]
    with (directory / "decisions.csv").open(newline="", encoding="utf-8-sig") as file:
        decision, = [r for r in csv.DictReader(file) if int(r["U"])==u and float(r["fraction"])==.75]
    assert decision["status"]=="counterexample" and abs(float(decision["velocity"])-target)<1e-7
    return target, gaps, gap_err, errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    speed, gaps, uncertainty, discrepancies = verify(args.data)
    print(f"U=2, v={speed:.10f}, trimer/tetramer gaps {gaps}, size sensitivities {uncertainty}; "
          f"max errors (energy, cos-p, cos-2p, speed): {discrepancies}")
