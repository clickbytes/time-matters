"""D1-057: a fixed Fourier pointer applied to the D1-056 rest spectrum."""

import json
from decimal import Decimal, localcontext

import numpy as np

from .survival import star_spectrum


LEVELS = (256, 1024, 4096, 65536)
EPOCHS = (0, 48, 96, 192, 384)
LAST_STEP = 192
TOLERANCE = .01


def _variance(x, weights):
    return float(weights @ (x - weights @ x)**2)


def _variance_upper(x, weights, energy_error, weight_error):
    centered = abs(x - weights @ x)
    return (_variance(x, weights) + weight_error * centered.max()**2
            + 2 * centered.max() * energy_error + energy_error**2 + 1e-16)


def _crossing_bounds(curve, radii, interpolation):
    """Enclose the first continuous passage of a curve in a tick envelope."""
    steps = np.arange(len(curve))
    # Linear interpolants of the tick envelopes, widened by the curvature bound.
    limits = []
    for sign in (-1, 1):
        bound = curve + sign * (radii + interpolation)
        candidates = steps[bound <= .5]
        if not len(candidates):
            limits.append(None)
        elif candidates[0] == 0:
            limits.append(0.)
        else:
            j = candidates[0]
            limits.append(float(j - 1 + (bound[j-1] - .5) / (bound[j-1] - bound[j])))
    return limits


def _spectral_precision(shifts, weights):
    """Bracket the exact arrowhead roots and bound the induced weight error."""
    with localcontext() as ctx:
        ctx.prec = 38
        width, coupling = Decimal(".12"), Decimal(".014")
        n = len(shifts)-1
        poles = [width*(2*j+1-n)/n for j in range(n)]
        g2 = coupling**2/n
        half = Decimal("1e-12")
        weight_error = 0.
        for value, weight in zip(shifts, weights, strict=True):
            root = Decimal(float(value))
            left = [root-half-pole for pole in poles]
            right = [d+2*half for d in left]
            if any(a*b <= 0 for a,b in zip(left, right, strict=True)):
                raise ArithmeticError("spectral bracket crosses an arrowhead pole")
            l = [1/a for a in left]
            r = [1/b for b in right]
            if not (root-half-g2*sum(l) < -Decimal("1e-20") and
                    root+half-g2*sum(r) > Decimal("1e-20")):
                raise ArithmeticError("secular function does not bracket the root")
            ls, rs = zip(*[(a*a,b*b) for a,b in zip(l, r, strict=True)], strict=True)
            lo = 1/(1+g2*sum(map(max, ls, rs)))
            hi = 1/(1+g2*sum(map(min, ls, rs)))
            weight_error += max(abs(weight-float(lo)), abs(weight-float(hi)))+1e-14
        return float(half), weight_error


def experiment():
    source = star_spectrum(1024, .12, .014)
    shifts, weights = source.shifts, source.weights
    bracket, weight_error = _spectral_precision(shifts, weights)
    ticks = np.arange(LAST_STEP + 1)
    reference = source.rest(ticks)
    rest_interpolation = _variance_upper(shifts, weights, bracket, weight_error) / 4
    dephased = float(weights @ weights)
    ladders = []
    for size in LEVELS:
        spacing = 2 * np.pi / size
        indices = np.rint(-shifts / spacing).astype(int)
        if np.any(abs(abs(shifts + spacing*indices) - spacing/2) < bracket+1e-13):
            raise ArithmeticError("rounding is ambiguous within the energy bracket")
        if np.any((indices < -size//2) | (indices >= size//2)):
            raise ValueError("nearest clock level lies outside the fixed bandwidth")
        encoded = -spacing * indices
        residual = shifts - encoded
        rms = np.sqrt(_variance_upper(residual, weights, bracket+1e-14, weight_error))
        clock_interpolation = _variance_upper(encoded, weights, 1e-14, weight_error) / 4
        epochs = []
        for epoch in EPOCHS:
            phase = np.outer(ticks, encoded) + epoch * residual
            observed = np.abs(np.exp(-1j * phase) @ weights)**2
            radii = np.minimum(1, abs(ticks - epoch) * rms)
            # One for each curve when comparing their continuous evolutions.
            continuous = float(radii.max() + rest_interpolation + clock_interpolation)
            # The fixed observable permits a sharper certificate than a bound
            # for arbitrary binary observables. Enclose finite spectral sums,
            # then bound the two interpolation remainders independently.
            numerical_pad = 4*weight_error + 2*(int(ticks[-1])+epoch)*bracket + 1e-9
            observed_error = float(abs(observed-reference).max())
            survival_bound = observed_error + numerical_pad + rest_interpolation + clock_interpolation
            epochs.append(dict(epoch=epoch, observed_max_error=observed_error,
                               tick_bound=float(radii.max()), continuous_bound=continuous,
                               survival_continuous_bound=survival_bound,
                               first_half_reference_enclosure=_crossing_bounds(
                                   observed, np.minimum(radii, abs(observed-reference)) + numerical_pad,
                                   rest_interpolation),
                               first_half_clock_enclosure=_crossing_bounds(
                                   observed, np.full_like(radii, numerical_pad), clock_interpolation)))
        ladders.append(dict(levels=size, occupied_levels=len(set(indices)), residual_std=float(rms),
                            clock_interpolation=clock_interpolation, epochs=epochs))
    rest_pad = 2*weight_error + 2*LAST_STEP*bracket + 1e-9
    return dict(last_step=LAST_STEP, step_size=1, nominal_bandwidth=2*np.pi,
                spectral_root_half_width=bracket, spectral_weight_l1_error_bound=weight_error,
                reference_first_tick_at_or_below_half=int(np.flatnonzero(reference <= .5)[0]),
                reference_first_half_enclosure=_crossing_bounds(
                    reference, np.full_like(reference, rest_pad), rest_interpolation),
                reference_interpolation=rest_interpolation,
                dephased_probability=dephased, ladders=ladders,
                smallest_at_preparation=next(x["levels"] for x in ladders
                                             if x["epochs"][0]["survival_continuous_bound"] <= TOLERANCE),
                smallest_state_distance_certificate=next(x["levels"] for x in ladders
                                                         if x["epochs"][0]["continuous_bound"] <= TOLERANCE))


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2))
