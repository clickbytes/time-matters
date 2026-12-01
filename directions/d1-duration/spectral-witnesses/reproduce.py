"""Screen shell-preserving deformations and independently verify the extremal witnesses."""

import runpy
from math import ceil, comb, log
from pathlib import Path

import numpy as np

from hrcm.survival import ParentSpectrum, star_spectrum, survival
from hrcm.survival_bands import count_radii

prior = runpy.run_path(str(Path(__file__).resolve().parents[1] / "pair-certificate/reproduce.py"))
edges, times, steps = (prior[name] for name in ("edges", "times", "steps"))


def deform(s, warp, tilt):
    a = abs(s.shifts)
    shell = np.searchsorted(edges, a)
    room = edges[shell]-a if warp >= 0 else a-np.r_[0., edges][shell]
    sign = np.where(a < 1e-13, 0., np.sign(s.shifts))
    weights = s.weights*(1+tilt*sign)
    return ParentSpectrum(sign*(a+warp*room), weights/weights.sum())


def observations(s, seed=20261201):
    rest, tail = s.rest(times), prior["tails"](s)
    rng = np.random.default_rng(seed)
    r, h = 15000, 300000
    counts = rng.binomial(r, np.clip(rest, 0, 1))
    bins = rng.multinomial(h, -np.diff(np.r_[1., tail, 0.]))
    er, es = count_radii(len(times), len(tail), r, h)
    return (rest+.002*(-1.)**times, np.ceil(1000*tail)/1000,
            counts/r, 1-np.cumsum(bins)[:-1]/h, er, es)


def verify(s, candidate, data):
    trial = deform(s, *candidate)
    fixed, caps, frequency, tails, er, es = data
    assert min(trial.weights) >= 0 and max(abs(trial.shifts)) <= edges[-1]
    rest = trial.rest(times)
    radial = prior["tails"](trial)
    assert max(abs(rest-frequency)) <= er and max(abs(radial-tails)) <= es
    hits = np.flatnonzero(survival(trial, prior["k"], prior["theta"], steps) <= .5)
    return (int(hits[0]), float(max(abs(rest-frequency))), float(max(abs(radial-tails))),
            float(max(abs(rest-fixed))), float(max(radial-caps)))


def alternating_bound(h, order, index, slack=0.):
    """D1-028 for a block with index in 0..order, including adverse reading slack."""
    return (2*(2*np.sin(h))**order + 2**order*slack)/comb(order, index)


def direct_curve(s):
    """Propagate a direction spinor through the gap rotation and momentum shift."""
    angle = prior["theta"]+s.shifts
    c, b = np.cos(angle), -1j*np.sin(angle)
    phase = np.exp(-1j*prior["k"])
    up, down = np.ones_like(c), np.zeros_like(c)
    curve = []
    for _ in steps:
        curve.append(abs(s.weights@up)**2 + abs(s.weights@down)**2)
        up, down = phase*(c*up+b*down), phase.conjugate()*(b*up+c*down)
    return np.array(curve)


def calibration_grid(s):
    tilts = np.arange(-12, 13)/20
    for warp in np.arange(-15, 16)/50:
        base = deform(s, warp, 0)
        signs = np.sign(base.shifts)
        weights = base.weights[:, None]*(1+signs[:, None]*tilts)
        weights /= weights.sum(axis=0)
        # Two characteristic amplitudes suffice for every tilt at a fixed warp.
        phase = np.exp(-1j*np.outer(times, base.shifts))
        even, odd = (phase @ np.column_stack((base.weights, base.weights*signs))).T
        rest = abs((even[:, None]+odd[:, None]*tilts)/(1+(base.weights@signs)*tilts))**2
        radial = (abs(base.shifts)[None, :] > edges[:-1, None]) @ weights
        yield warp, tilts, rest, radial


def screen(s, data):
    fixed, caps, frequency, tails, er, es = data
    fixed_candidates, counted = [], []
    for warp, tilts, rest, radial in calibration_grid(s):
        fixed_ok = (np.max(abs(rest-fixed[:, None]), axis=0) <= .002+1e-13)
        fixed_ok &= np.all(radial <= caps[:, None], axis=0)
        fixed_candidates.extend((warp, tilt) for tilt in tilts[fixed_ok])
        ok = np.max(abs(rest-frequency[:, None]), axis=0) <= er
        ok &= np.max(abs(radial-tails[:, None]), axis=0) <= es
        for tilt in tilts[ok]:
            candidate = float(warp), float(tilt)
            counted.append((verify(s, candidate, data)[0], candidate))
    return fixed_candidates, counted


def experiment():
    s = star_spectrum(1024, .12, .014)
    data = observations(s)
    fixed_candidates, counted = screen(s, data)
    low, high = min(counted), max(counted)
    pair = [(p, verify(s, p, data)) for _, p in (low, high)]
    probabilities = []
    for p, result in pair:
        curve = direct_curve(deform(s, *p))
        assert np.flatnonzero(curve <= .5)[0] == result[0]
        probabilities.append(float(curve[265]))
    shots = ceil(2*log(20)/(probabilities[1]-probabilities[0])**2)
    return fixed_candidates, len(counted), pair, probabilities, shots


if __name__ == "__main__":
    for label, item in zip(("fixed candidates", "count-compatible", "pair and residuals",
                            "moving probabilities at 265", "discrimination shots"), experiment()):
        print(label, item)
    print("ideal 16th-difference endpoint and centre bounds",
          [alternating_bound(edges[-1], 16, j) for j in (0, 8)])
