"""Independently reconstruct D1-035; optionally cross-check a broader family using D1-026."""

import argparse
from functools import lru_cache

import numpy as np
from scipy.stats import binom


def first(prob):
    hit = np.flatnonzero(prob <= .5)
    return int(hit[0]) if hit.size else len(prob)


def audit():
    # Diagonalise the stated generator using NumPy's symmetric eigensolver.
    energy = .12*((2*np.arange(1024)+1)/1024-1)
    matrix = np.diag(np.r_[0., energy])
    matrix[0, 1:] = matrix[1:, 0] = .014/32
    x, basis = np.linalg.eigh(matrix)
    weights = basis[0]**2
    sign = np.where(abs(x) < 1e-13, 0., np.sign(x))
    edges = np.r_[((np.pi*.014**2/.24)**.65)*2.**np.arange(-3,3), .134]
    index = np.searchsorted(edges, abs(x))
    lower = np.r_[0.,edges[:-1]][index]
    upper = edges[index]
    n = np.arange(624)
    m = np.arange(327)
    columns = np.stack((weights, weights*sign), axis=1)

    def q(t):
        raw = weights*(1+t*sign)
        return raw/raw.sum()

    def shifts(w):
        distance = upper-abs(x) if w >= 0 else abs(x)-lower
        return sign*(abs(x)+w*distance)

    @lru_cache(maxsize=256)
    def amplitudes(w, moving):
        pos = shifts(w)
        if not moving:
            return (np.exp(1j*m[:,None]*pos) @ columns)[:,None,:]
        # Iterate the spinor one step at a time, independently of the eigenphase formula.
        rot, off = np.cos(.3+pos), -1j*np.sin(.3+pos)
        phase = np.exp(-.45j)
        up, down = np.ones_like(pos), np.zeros_like(pos)
        values = np.empty((len(n),2,2), complex)
        for j in n:
            values[j,0] = up @ columns
            values[j,1] = down @ columns
            up,down = phase*(rot*up+off*down), phase.conjugate()*(off*up+rot*down)
        return values

    @lru_cache(maxsize=16384)
    def curve(w,t,moving):
        vector = amplitudes(w,moving) @ np.array([1.,t])/(weights.sum()+t*(weights@sign))
        return (abs(vector)**2).sum(axis=1)

    tail_flags = abs(x)[None,:] > edges[:-1,None]

    @lru_cache(maxsize=1024)
    def tails(t):
        return tail_flags @ q(t)

    truth = (-.29,.575)
    rng = np.random.default_rng(11026)
    freqs = rng.binomial(15000, np.clip(curve(*truth,False),0,1))/15000
    hist = rng.multinomial(300000,-np.diff(np.r_[1.,tails(truth[1]),0.]))
    observed_tail = 1-np.cumsum(hist)[:-1]/300000
    er,es = (np.sqrt(np.log(4*k/.05)/(2*r)) for k,r in ((327,15000),(6,300000)))

    def compatible(w,t):
        return max(abs(curve(w,t,False)-freqs)) < er and max(abs(tails(t)-observed_tail)) < es

    source_curve = curve(*truth, True)
    print("source crossing, independent-channel crossing", first(source_curve), first(curve(*truth, False)))
    for w,t in [truth,(-.295,.5625),(-.29875,-.6)]:
        print("witness", w,t, compatible(w,t), first(curve(w,t,True)))

    ws,ts = np.linspace(-.3,.3,31),np.linspace(-.6,.6,25)
    accepted = [first(curve(w,t,True)) for w in ws for t in ts if compatible(w,t)]
    print("grid hits", sorted(accepted))
    pending = [(a,b,c,d,0) for a,b in zip(ws,ws[1:]) for c,d in zip(ts,ts[1:])]
    cells = []
    while pending:
        a,b,c,d,level = pending.pop()
        if np.any(np.minimum(tails(c),tails(d)) > observed_tail+es+2e-10) or np.any(
                np.maximum(tails(c),tails(d)) < observed_tail-es-2e-10):
            continue
        speed = sign*(upper-abs(x) if a >= 0 else abs(x)-lower)
        moment = max(s @ speed**2 for s in (q(c),q(d)))
        warp = moment*(b-a)**2/2
        tilt = np.linalg.norm(q(c)-q(d),1)**2/4

        def limits(moving):
            corners = [curve(w,t,moving) for w in (a,b) for t in (c,d)]
            err = warp*(n if moving else m)**2+1e-10
            return np.min(corners,axis=0)-err-tilt, np.max(corners,axis=0)+err

        low, high = limits(False)
        if np.any(low > freqs+er+1e-10) or np.any(high < freqs-er-1e-10):
            continue
        if level < 4:
            for left,right in ((a,(a+b)/2),((a+b)/2,b)):
                for bot,top in ((c,(c+d)/2),((c+d)/2,d)):
                    pending.append((left,right,bot,top,level+1))
            continue
        low,high = limits(True)
        cells.append((first(low),first(high),low[265],high[265]))

    # Explicit count-by-count hull, followed by a direct binomial PMF sum.
    N = 26249
    earliest,latest = np.full(N+1, 624), np.full(N+1,-1)
    for lo,hi,pmin,pmax in cells:
        accepted_counts = slice(int(binom.ppf(.025,N,max(0.,pmin))),
                                int(binom.ppf(.975,N,min(1.,pmax)))+1)
        earliest[accepted_counts] = np.minimum(earliest[accepted_counts],lo)
        latest[accepted_counts] = np.maximum(latest[accepted_counts],hi)
    mass = binom.pmf(np.arange(N+1),N,source_curve[265])
    keep = (earliest <= first(source_curve)) & (latest >= first(source_curve))
    print("leaves, hull", len(cells),min(c[0] for c in cells),max(c[1] for c in cells))
    print("step 265 return bounds, gap / independent",
          (min(c[2] for c in cells), max(c[3] for c in cells)),
          (freqs[265]-er, freqs[265]+er))
    counts = [mass[keep].sum(), mass[keep & (latest-earliest <= 6)].sum(),
              mass[latest < earliest].sum()]
    print("covered, covered and narrow, empty", *counts)
    return dict(extrema=(min(c[0] for c in cells),max(c[1] for c in cells)),
                crossings=(first(source_curve),first(curve(*truth,False))), counts=counts,
                frequencies=freqs, error=er, edges=edges, caps=np.minimum(1.,observed_tail+es))


def broad_check(record):
    from hrcm.survival_kernel import PairCertificate

    certificate = PairCertificate(record["edges"],record["caps"],.45,.3)
    return certificate.interval(record["frequencies"],record["error"],265)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--broad", action="store_true", help="also evaluate the existing D1-026 certificate")
    record = audit()
    if parser.parse_args().broad:
        print("all calibrated spectral measures, gap return at step 265", broad_check(record))
