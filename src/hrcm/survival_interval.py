"""D1-018 outer envelope from integer rest readouts and a known spectral support."""

import numpy as np

from .survival import phase_rate


def envelope(samples, steps, k, theta, half_width, noise, *, tail_weight=0., outer_half_width=None):
    """Bounds with at most tail_weight outside the bin and bounded readout error."""
    data = np.asarray(samples, dtype=float)
    n = np.asarray(steps)
    if data.ndim != 1 or not data.size or not np.all(np.isfinite(data)):
        raise ValueError("supply finite consecutive rest measurements starting at zero")
    if not (0 < theta < np.pi/2 and abs(k) < np.pi/2 and 0 <= half_width < np.inf and 0 <= noise < np.inf):
        raise ValueError("invalid calibration or momentum")
    if not 0 <= tail_weight <= 1:
        raise ValueError("tail weight must lie in [0,1]")
    if outer_half_width is not None and not half_width <= outer_half_width < np.inf:
        raise ValueError("outer support must contain the inner bin")
    if not np.issubdtype(n.dtype, np.integer) or np.any(n < 0):
        raise ValueError("use nonnegative integer steps")
    t = n * (phase_rate(k, theta) if k else 1.)
    if np.any(t > len(data)-1):
        raise ValueError("prediction exceeds the rest observation window")
    estimate = np.interp(t, np.arange(len(data)), data)
    fraction = t - np.floor(t)
    remainder = fraction * (1-fraction)
    interpolation = half_width**2 * remainder + np.where(fraction == 0, 0., 2*tail_weight*(2-tail_weight))
    if outer_half_width is not None:
        interpolation = np.minimum(interpolation, outer_half_width**2 * remainder)
    radius = noise + interpolation
    if k:
        sine_floor = abs(np.sin(k))
        if tail_weight and half_width < min(theta, np.pi/2-theta):
            sine_floor = np.hypot(np.sin(k), np.cos(k)*np.sin(theta-half_width))
        axis_bound = abs(np.sin(k))/sine_floor**2
        curvature = np.cos(k)*np.sin(k)**2/sine_floor**3
        radius += 2*half_width*axis_bound + n*half_width**2*curvature
        radius += 4*tail_weight
    return np.maximum(0., estimate-radius), np.minimum(1., estimate+radius)
