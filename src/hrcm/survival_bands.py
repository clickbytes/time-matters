"""D1-023. Parent survival from rest samples and cumulative radial-bin caps."""

import numpy as np

from .survival import phase_rate


def band_envelope(samples, steps, k, theta, edges, caps, noise, *, centre_edge=None):
    """edges[-1] is a hard support bound. caps[j] bounds Pr(|x| > edges[j])."""
    edges = np.asarray(edges, dtype=float)
    caps = np.asarray(caps, dtype=float)
    n = np.asarray(steps)
    data = np.asarray(samples, dtype=float)
    if (edges.ndim != 1 or not edges.size or not np.all(np.isfinite(edges))
            or edges[0] < 0 or np.any(np.diff(edges) <= 0)):
        raise ValueError("use finite increasing nonnegative radial edges")
    if caps.shape != (len(edges)-1,) or not np.all((0 <= caps) & (caps <= 1)):
        raise ValueError("supply one probability cap at each interior edge")
    if not (0 < abs(k) < np.pi/2 and 0 < theta < np.pi/2 and 0 <= noise < np.inf):
        raise ValueError("invalid calibration")
    if not np.issubdtype(n.dtype, np.integer) or np.any(n < 0):
        raise ValueError("use nonnegative integer steps")
    t = n * phase_rate(k, theta)
    if data.ndim != 1 or not data.size or not np.all(np.isfinite(data)) or np.any(t > len(data)-1):
        raise ValueError("supply finite rest readings covering the prediction window")
    # sin(omega) stays above this lower bound throughout each centred bin.
    inner = np.where(edges < min(theta, np.pi/2-theta), theta-edges, 0.)
    floor = np.hypot(np.sin(k), np.cos(k)*np.sin(inner))
    axis = abs(np.sin(k))/floor**2
    curvature = np.cos(k)*np.sin(k)**2/floor**3
    remainder = .5*n[..., None]*edges**2*curvature
    if centre_edge is not None:
        if edges[-1] >= min(theta, np.pi/2-theta) or centre_edge not in range(len(edges)):
            raise ValueError("phase centring requires a calibrated edge and a convex band")
        offset = remainder[..., [centre_edge]]/2
        remainder = np.maximum(offset, np.abs(remainder-offset))
    cost = np.minimum(2., edges*axis + remainder)
    discrepancy = cost[..., 0] + np.diff(cost, axis=-1) @ caps
    rest = np.interp(t, np.arange(len(data)), data)
    r = t-np.floor(t)
    uncertainty = noise + edges[-1]**2*r*(1-r)
    lower = np.maximum(0., np.sqrt(np.clip(rest-uncertainty, 0, 1))-discrepancy)**2
    upper = np.minimum(1., np.sqrt(np.clip(rest+uncertainty, 0, 1))+discrepancy)**2
    return lower, upper


def count_radii(rest_times, interior_edges, shots_rest, shots_spectrum, alpha=.05):
    """Simultaneous Hoeffding radii, half of alpha for each observation type."""
    if min(rest_times, interior_edges, shots_rest, shots_spectrum) < 1 or not 0 < alpha < 1:
        raise ValueError("positive counts and a confidence level in (0,1) required")
    return (np.sqrt(np.log(4*rest_times/alpha)/(2*shots_rest)),
            np.sqrt(np.log(4*interior_edges/alpha)/(2*shots_spectrum)))
