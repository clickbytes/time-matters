"""Reproduce the two D1-021 tail calibrations and inclusive crossing bounds."""

import numpy as np

from hrcm.survival import phase_rate, star_spectrum, survival
from hrcm.survival_interval import envelope


def experiment(g, levels=1024):
    width, k, theta, noise = .12, .45, .3, .002
    spectrum = star_spectrum(levels, width, g)
    a = np.pi*g**2/(2*width)
    # Fixed rule based on rest parameters, before any moving observations.
    h = a**.65
    eta = np.ceil(1000*spectrum.weights[np.abs(spectrum.shifts) > h].sum())/1000
    n = np.arange(int(1.6/a)+1)
    times = np.arange(int(np.ceil(n[-1]*phase_rate(k, theta)))+1)
    samples = np.concatenate([spectrum.rest(times[i:i+128]) for i in range(0, len(times), 128)])
    samples += noise*(-1.)**times
    lo, hi = envelope(samples, n, k, theta, h, noise, tail_weight=eta, outer_half_width=width+g)
    actual = np.concatenate([survival(spectrum, k, theta, n[i:i+128]) for i in range(0, len(n), 128)])
    assert np.all((lo <= actual+1e-12) & (actual <= hi+1e-12))

    def crossing(curve):
        hits = np.flatnonzero(curve <= .5)
        return int(hits[0]) if hits.size else None

    return h, eta, int(n[-1]), crossing(lo), crossing(actual), crossing(hi)


if __name__ == "__main__":
    print("g levels h tail_cap last_step earliest direct latest")
    for g in (.014, .003):
        for levels in (512, 1024):
            print(g, levels, *experiment(g, levels))
