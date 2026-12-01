"""D1-018 outer envelope from integer rest readouts and a known spectral support."""

import numpy as np

from .survival import phase_rate


def envelope(samples, steps, k, theta, half_width, noise):
    """Bounds for gap coupling, support |x| <= half_width and absolute readout error."""
    data = np.asarray(samples, dtype=float)
    n = np.asarray(steps)
    if data.ndim != 1 or not data.size or not np.all(np.isfinite(data)):
        raise ValueError("supply finite consecutive rest measurements starting at zero")
    if not (0 < theta < np.pi/2 and abs(k) < np.pi/2 and 0 <= half_width < np.inf and 0 <= noise < np.inf):
        raise ValueError("invalid calibration or momentum")
    if not np.issubdtype(n.dtype, np.integer) or np.any(n < 0):
        raise ValueError("use nonnegative integer steps")
    t = n * (phase_rate(k, theta) if k else 1.)
    if np.any(t > len(data)-1):
        raise ValueError("prediction exceeds the rest observation window")
    estimate = np.interp(t, np.arange(len(data)), data)
    fraction = t - np.floor(t)
    radius = noise + half_width**2 * fraction * (1-fraction)
    if k:
        radius += 2*half_width/abs(np.sin(k)) + n*half_width**2/abs(np.tan(k))
    return np.maximum(0., estimate-radius), np.minimum(1., estimate+radius)
