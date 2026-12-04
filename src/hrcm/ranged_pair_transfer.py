"""Independent infinite-line transfer diagnostic for #14."""

import argparse
import csv
import math
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

STEPS = (0.005, 0.0025, 0.00125)
INV_LAMBDAS = (1, 8, 16, 32)
RANGES = (8, 16)
STILL = np.array([0, 3])
MOVING = np.array([1, 2])
SPEED = np.array([1, 0, 0, -1])
SHIFT = np.array([0, 1, -1, 0])


def coin(theta):
    a, b = np.cos(theta)
    c, d = -1j*np.sin(theta)
    return np.kron([[a, c], [c, a]], [[b, d], [d, b]])


def phase_profile(scale, radius):
    half = int(radius/(2*scale))
    j = np.arange(-half+1, half)
    u = 2*scale*j/radius
    return -half+1, -.04*scale*np.exp(1-1/(1-u*u))


def scatter(w, k, phases, theta):
    """Local scattering in the source-phase gauge; stationary lifts included."""
    q = np.exp(1j*(w-np.asarray(phases)))
    c = coin(theta)
    m = q[..., None, None]*np.exp(-1j*k*SPEED)[:, None]*c
    aa = m[..., STILL[:, None], STILL]
    ab = m[..., STILL[:, None], MOVING]
    ba = m[..., MOVING[:, None], STILL]
    bb = m[..., MOVING[:, None], MOVING]
    lift = np.linalg.solve(np.eye(2)-aa, ab)
    s = bb + ba @ lift
    determinant_phase = 4*(w-np.asarray(phases))-2*np.angle(np.linalg.det(np.eye(2)-aa))
    return s, lift, determinant_phase


def free_discriminant(w, k, theta):
    """Positive exactly outside the union of all signed free bands."""
    x = math.cos(w)
    a, b = np.cos(theta)
    ap, bp = a*a, b*b
    ck, sk = math.cos(k), math.sin(k)
    # This form avoids the cancellation of 2*cos(w)**2 - 2.
    constant = -2*math.sin(w)**2 + (a-b)**2 + 2*a*b*(1-x*ck)
    cosine = (a-b)**2*ck + 2*a*b*(ck-x)
    sine = (bp-ap)*sk
    return (abs(constant)-math.hypot(cosine, sine))


def free_gap(k, theta):
    lo, hi = abs(theta[1]-theta[0]), sum(theta)
    if k == 0:
        return lo, hi
    offset = 1.01*abs(k)
    roots = []
    for w in (lo, hi):
        roots.append(brentq(free_discriminant, w-offset, w+offset, args=(k, theta),
                           xtol=1e-16, rtol=9e-16))
    return tuple(roots)


def exterior(s, delta):
    half = delta/2
    sh, ch = math.sin(half), math.cos(half)
    c = s[0, 1]
    b = s[1, 0]
    # sqrt approaches zero at the free edge. A tiny negative discriminant
    # there is only an exploratory numerical edge evaluation.
    discriminant = abs(c)**2-sh**2
    if discriminant < -1e-10:
        raise ValueError("outside the exterior decay gap")
    z = -math.copysign(math.sqrt(max(0, discriminant)), ch)-1j*sh
    if abs(z) == 0 or abs(c) == 0 or abs(b) == 0:
        raise ValueError("singular exterior reflector")
    y = np.exp(1j*half)*z
    right, left = y/c, y/b
    right /= abs(right)
    left /= abs(left)
    # -z**2 is the exterior product up to a positive real factor.
    phase = math.pi+2*np.angle(z if ch < 0 else -z)
    return right, left, float(phase)


def matching(w, k, phases, theta, get_wave=False):
    s, lift, angles = scatter(w, k, np.r_[0., phases], theta)
    right, left, phase = exterior(s[0], float(angles[0]))
    reflect = np.empty(len(s), complex)
    reflect[-1] = right
    for j in range(len(s)-1, 0, -1):
        factor = 1-s[j, 0, 1]*right
        if factor.real <= 0:
            raise ValueError("reflection chart lost positive real part")
        phase += angles[j]-2*np.angle(factor)
        right *= np.exp(1j*angles[j])*factor.conjugate()/factor
        right /= abs(right)
        reflect[j-1] = right
    if get_wave:
        return float(phase), s, lift, left, reflect
    return float(phase)


def highest_candidate(k, phases, theta):
    """Highest phase-lift crossing; float endpoint evaluation is not certified."""
    lo, hi = free_gap(k, theta)
    lo += 1e-10*sum(theta)
    hi -= 1e-10*sum(theta)
    f = lambda w: matching(w, k, phases, theta)
    f_lo, f_hi = f(lo), f(hi)
    target = 2*math.pi*math.floor(f_hi/(2*math.pi))
    if f_lo >= target or target >= f_hi:
        raise ValueError("no interior lift crossing identified")
    w = brentq(lambda x: f(x)-target, lo, hi, xtol=5e-17, rtol=9e-16)
    return w, (lo, hi), (f_lo, f_hi), abs(f(w)-target)


def wave_array(w, k, start, phases, theta, half):
    """Wave on a centred cut in the original target-phase gauge."""
    _, s, lifts, left, reflect = matching(w, k, phases, theta, get_wave=True)
    psi = np.zeros((2*half, 4), complex)
    stop = start+len(phases)
    incoming = 1.
    for j in range(start, half):
        ix = j-start+1 if j < stop else 0
        r_next = reflect[j-start+1] if j < stop else reflect[-1]
        outgoing = incoming*s[ix, 0, 0]/(1-s[ix, 0, 1]*r_next)
        mobile = np.array([incoming, r_next*outgoing])
        psi[j+half, MOVING] = mobile
        psi[j+half, STILL] = lifts[ix] @ mobile
        if j < stop:
            psi[j+half] *= np.exp(-1j*phases[j-start])
        incoming = outgoing
    incoming = reflect[0]
    for j in range(start-1, -half-1, -1):
        outgoing = incoming*s[0, 1, 1]/(1-s[0, 1, 0]*left)
        mobile = np.array([left*outgoing, incoming])
        psi[j+half, MOVING] = mobile
        psi[j+half, STILL] = lifts[0] @ mobile
        incoming = outgoing
    return psi/np.linalg.norm(psi)


def original_residual(w, k, theta, phases, psi):
    outgoing = psi @ coin(theta).T
    shifted = np.column_stack([np.roll(outgoing[:, i], shift) for i, shift in enumerate(SHIFT)])
    target = np.exp(-1j*(k*SPEED+np.asarray(phases)[..., None]))*shifted
    return float(np.linalg.norm(target-np.exp(-1j*w)*psi))


def stencils(energy):
    def diff(h):
        return ((16*(energy[h]+energy[-h]-2*energy[0.]))
                -(energy[2*h]+energy[-2*h]-2*energy[0.]))/(12*h*h)
    raw = [float(diff(h)) for h in STEPS]
    rich = [(16*fine-coarse)/15 for coarse, fine in zip(raw[:-1], raw[1:], strict=True)]
    return raw, rich


def replication_row(inv, radius):
    scale = 1/inv
    theta = (.2*scale, .4*scale)
    p_grid = sorted({0., *(s*h*i for h in STEPS for s in (-1, 1) for i in (1, 2))})
    start, phases = phase_profile(scale, radius)
    energy, waves, residual, edge_clearance = {}, {}, [], []
    row = dict(inverse_lambda=inv, range=radius, status="unresolved",
               reason="floating phase-lift endpoints, isolation and error not enclosed")
    try:
        for p in p_grid:
            k = scale*p
            w, edges, _, match = highest_candidate(k, phases, theta)
            energy[p] = w/scale
            edge_clearance.append(min(w-edges[0], edges[1]-w))
            half = 256*inv
            waves[p] = wave_array(w, k, start, phases, theta, half)
            ring_phases = np.zeros(2*half)
            ring_phases[half+start:half+start+len(phases)] = phases
            residual.append(original_residual(w, k, theta, ring_phases, waves[p]))
            if p == 0.:
                row.update(w0=w, E0=energy[p], binding=(sum(theta)-w)/scale,
                           fraction=(sum(theta)-w)/sum(theta),
                           rms=float(np.linalg.norm((2*scale*np.arange(-half, half))[:, None]*waves[p])),
                           matching_residual=match)
        raw, rich = stencils(energy)
        row.update(D_coarse=raw[0], D_mid=raw[1], D_fine=raw[2], Q=energy[0.]*rich[-1],
                   u_indicator=abs(rich[-1]-rich[0])*energy[0.],
                   minimum_edge_clearance=min(edge_clearance),
                   max_periodic_residual=max(residual),
                   minimum_overlap=min(abs(np.vdot(waves[a], waves[b]))
                                       for a, b in zip(p_grid[:-1], p_grid[1:], strict=True)))
    except (ValueError, np.linalg.LinAlgError) as exc:
        row["reason"] = str(exc)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    path = parser.parse_args().out
    rows = [replication_row(inv, radius) for radius in RANGES for inv in INV_LAMBDAS]
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fields)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
