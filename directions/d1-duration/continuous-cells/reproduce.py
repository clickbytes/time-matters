"""D1-035. Enclose every compatible warp and tilt for calibration 11026."""

import runpy
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.stats import binom

prior = runpy.run_path(str(Path(__file__).resolve().parents[1] / "spectral-witnesses/reproduce.py"))
times, steps, edges = prior["times"], prior["steps"], prior["edges"]
PAD = 1e-10


class CellModel:
    def __init__(self, base):
        self.base = base
        self.weights = base.weights
        self.sign = np.where(abs(base.shifts) < 1e-13, 0., np.sign(base.shifts))
        self.mean_sign = self.weights @ self.sign
        self.columns = np.column_stack((self.weights, self.weights*self.sign))
        a = abs(base.shifts)
        if np.any(a[:, None] == edges):
            raise ValueError("tail convention at an exact shell edge requires a separate cell")
        shell = np.searchsorted(edges, a)
        self.speeds = [abs(self.sign)*(a-np.r_[0., edges][shell]),
                       abs(self.sign)*(edges[shell]-a)]
        self.tail_columns = (a[None, :] > edges[:-1, None]) @ self.columns
        self.rest_basis = lru_cache(maxsize=256)(self._rest_basis)
        self.walk_basis = lru_cache(maxsize=256)(self._walk_basis)

    def mix(self, basis, tilt):
        return (basis[..., 0]+tilt*basis[..., 1])/(1+tilt*self.mean_sign)

    def shifts(self, warp):
        return self.sign*abs(self.base.shifts) + warp*self.sign*self.speeds[int(warp >= 0)]

    def _rest_basis(self, warp):
        return np.exp(-1j*np.outer(times, self.shifts(warp))) @ self.columns

    def _walk_basis(self, warp):
        angle = self.shifts(warp)+prior["prior"]["theta"]
        k = prior["prior"]["k"]
        axis = np.stack((np.cos(k)*np.sin(angle), np.sin(k)*np.sin(angle),
                         np.sin(k)*np.cos(angle)), axis=1)
        norm = np.linalg.norm(axis, axis=1)
        phase = np.outer(steps, np.arctan2(norm, np.cos(k)*np.cos(angle)))
        vector_weights = (axis/norm[:, None])[:, :, None]*self.columns[:, None, :]
        vector = (np.sin(phase) @ vector_weights.reshape(-1, 6)).reshape(len(steps), 3, 2)
        return np.concatenate(((np.cos(phase) @ self.columns)[:, None, :], vector), axis=1)

    def bounds(self, cell, moving=False):
        a,b,c,d = cell
        assert not a < 0 < b
        weights = [self.mix(self.columns, t) for t in (c,d)]
        speed2 = self.speeds[int(a >= 0)]**2
        moment = max(w @ speed2 for w in weights)
        n = steps if moving else times
        warp_error = .5 * moment * (n*(b-a))**2
        tilt_error = np.sum(abs(weights[1]-weights[0]))**2/4
        basis = self.walk_basis if moving else self.rest_basis
        curves = []
        for warp in (a,b):
            values = basis(warp)
            for tilt in (c,d):
                squares = abs(self.mix(values, tilt))**2
                curves.append(squares.sum(axis=1) if moving else squares)
        return (np.min(curves, axis=0)-warp_error-tilt_error-PAD,
                np.max(curves, axis=0)+warp_error+PAD, curves)


def first(probability):
    hits = np.flatnonzero(probability <= .5)
    return int(hits[0]) if hits.size else len(steps)


def subdivide(cell):
    a,b,c,d = cell
    for left,right in ((a,(a+b)/2), ((a+b)/2,b)):
        for lower,upper in ((c,(c+d)/2), ((c+d)/2,d)):
            yield left,right,lower,upper


def moving_readout(enclosures, truth, true_probability):
    """Invert the union of conservative cell count intervals at step 265."""
    shots = 26249
    bounds = np.array(enclosures)
    low = binom.ppf(.025, shots, np.clip(bounds[:,2],0,1))
    high = binom.ppf(.975, shots, np.clip(bounds[:,3],0,1))
    edges = np.unique(np.r_[0, low, high+1, shots+1])
    start, stop = edges[:-1], edges[1:]-1
    keep = (start[:,None] >= low) & (start[:,None] <= high)
    earliest = np.where(keep, bounds[:,0], np.inf).min(axis=1)
    latest = np.where(keep, bounds[:,1], -np.inf).max(axis=1)
    covered = (earliest <= truth) & (truth <= latest)
    mass = np.where(start > shots*true_probability,
                    binom.sf(start-1, shots, true_probability)-binom.sf(stop, shots, true_probability),
                    binom.cdf(stop, shots, true_probability)-binom.cdf(start-1, shots, true_probability))
    np.testing.assert_allclose(mass.sum(), 1., atol=2e-12, rtol=0)
    return dict(coverage=float(mass[covered].sum()),
                narrow_covered=float(mass[covered & (latest-earliest <= 6)].sum()),
                empty=float(mass[~keep.any(axis=1)].sum()))


def experiment(max_depth=4):
    base = prior["star_spectrum"](1024, .12, .014)
    model = CellModel(base)
    source = prior["deform"](base, -.29, .575)
    _, _, freq, tail, er, es = prior["observations"](source, 11026)
    ws, ts = np.arange(-15,16)/50, np.arange(-12,13)/20
    cells = [(a,b,c,d) for a,b in zip(ws, ws[1:]) for c,d in zip(ts, ts[1:])]
    witness = {}
    rows = []
    for depth in range(max_depth+1):
        kept = []
        enclosures = []
        early, late = len(steps), -1
        for cell in cells:
            a,b,c,d = cell
            tails = np.array([model.mix(model.tail_columns,t) for t in (c,d)])
            if np.any(tails.min(axis=0) > tail+es+PAD) or np.any(tails.max(axis=0) < tail-es-PAD):
                continue
            lo,hi,rest = model.bounds(cell)
            if np.any(lo > freq+er+PAD) or np.any(hi < freq-er-PAD):
                continue
            kept.append(cell)
            lo,hi,walk = model.bounds(cell, moving=True)
            left, right = first(lo), first(hi)
            early, late = min(early, left), max(late, right)
            enclosures.append((left,right,lo[265],hi[265]))
            for j,(w,t) in enumerate(((a,c),(a,d),(b,c),(b,d))):
                if max(abs(rest[j]-freq)) < er-PAD and max(abs(tails[j%2]-tail)) < es-PAD:
                    witness[first(walk[j])] = (float(w),float(t))
        if not witness:
            raise RuntimeError("no inner witness found on benchmark")
        rows.append((depth, len(kept), early, late, min(witness), max(witness)))
        if (early, late) == (min(witness), max(witness)) or depth == max_depth:
            break
        cells = [child for parent in kept for child in subdivide(parent)]
    truth = prior["direct_curve"](source)
    return (rows, {endpoint: witness[endpoint] for endpoint in (min(witness),max(witness))},
            moving_readout(enclosures, first(truth), truth[265]))


if __name__ == "__main__":
    print(experiment())
