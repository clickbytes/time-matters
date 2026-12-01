"""D1-037. Can a finite-resolution clock reading distinguish two moving couplings?"""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import binom

from hrcm.survival_bands import count_radii
from hrcm.survival_kernel import PairCertificate

off_grid = runpy.run_path(str(Path(__file__).resolve().parents[1] / "off-grid/reproduce.py"))
prior = off_grid["prior"]
binomial_mass = off_grid["readout"]["binomial_mass"]
WIDTHS = (0, 4, 12, 24)


def decisions(intervals, truth, shots):
    """Partition counts into A only, B only, and inconclusive; integrate at each truth."""
    low, high = intervals.T
    left = binom.ppf(.0125, shots, low).astype(int)
    right = binom.ppf(.9875, shots, high).astype(int)
    edges = np.unique(np.r_[0, left, right+1, shots+1])
    a,b = edges[:-1], edges[1:]-1
    valid = (left <= a[:,None]) & (a[:,None] <= right)
    mass = binomial_mass(a, b, shots, truth)
    return dict(separated=bool(right[0] < left[1] or right[1] < left[0]),
                bands=np.stack((left,right), axis=1).tolist(),
                correct=[float(mass[valid[:,i] & ~valid[:,1-i],i].sum()) for i in range(2)],
                wrong=[float(mass[~valid[:,i] & valid[:,1-i],i].sum()) for i in range(2)])


def experiment(replicates=8, sources=None):
    base = prior["star_spectrum"](1024, .12, .014)
    sources = off_grid["CENTRES"] + [(0.,0.)] if sources is None else sources
    steps = np.arange(265-max(WIDTHS), 266+max(WIDTHS))
    records = []
    for j,(warp,tilt) in enumerate(sources):
        source = prior["deform"](base, warp, tilt)
        p_a = prior["direct_curve"](source)[steps]
        p_b = source.rest(steps)
        for rep in range(replicates):
            seed = 30000+100*j+rep
            _,_,freq,tails,_,_ = prior["observations"](source, seed)
            er,es = count_radii(len(freq), len(tails), 15000, 300000, alpha=.025)
            error = er+.005
            cert = PairCertificate(prior["edges"], np.minimum(1,tails+es+.002), .45, .3)
            bound_a = np.array([cert.interval(freq,error,n) for n in steps])
            bound_b = np.column_stack((freq[steps]-error,freq[steps]+error))
            for h in WIDTHS:
                use = abs(steps-265) <= h
                intervals = np.array([[x[use,0].min()-.01, x[use,1].max()+.01]
                                      for x in (bound_a,bound_b)]).clip(0,1)
                truth = np.array([p_a[max(WIDTHS)],p_b[max(WIDTHS)]])
                row = dict(seed=seed, warp=warp, tilt=tilt, half_window=h,
                           intervals=intervals.tolist(), gap=float(intervals[0,0]-intervals[1,1]),
                           truth=truth.tolist())
                for shots in (1000,26249):
                    row[str(shots)] = decisions(intervals,truth,shots)
                records.append(row)
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = experiment()
    for h in WIDTHS:
        selected = [r for r in rows if r["half_window"] == h]
        print(h, len(selected), min(r["gap"] for r in selected),
              *(sum(r[str(s)]["separated"] for r in selected) for s in (1000,26249)))
    if args.output:
        args.output.write_text("\n".join(json.dumps(row) for row in rows)+"\n",
                               encoding="utf-8", newline="\n")
