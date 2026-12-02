"""D1-067: propagate packets in a spatially varying unitary coin."""

import json

import numpy as np
from scipy.integrate import solve_ivp


def archive_controls(v=.6):
    results = []
    for theta in (.01, .05, .2, .6):
        k = np.arcsin(np.tan(theta)*v/np.sqrt(1-v*v))
        phase = np.arctan2(np.hypot(np.sin(k), np.cos(k)*np.sin(theta)),
                           np.cos(k)*np.cos(theta))-v*k
        da = theta/np.tan(theta)-1
        dp = phase/(theta*np.sqrt(1-v*v))-1
        results.append([theta, da, dp, dp/da])
    return dict(speed=v, limit=v*v/(2*(1-v*v)), rows=results)


def walk(q, scale, gradient=.2):
    last = round(.6*scale)
    h = 2e-6
    half_size = 2*scale
    x = np.arange(-half_size, half_size)
    width = 1.5*np.sqrt(scale)
    envelope = np.exp(-x*x/(4*width**2))
    envelope /= np.linalg.norm(envelope)
    if q:
        # Project a broad rest packet onto the positive homogeneous branch.
        k = 2*np.pi*np.fft.fftfreq(len(x))
        axis = np.stack((np.cos(k)*np.sin(q), np.sin(k)*np.sin(q),
                         np.sin(k)*np.cos(q)), axis=-1)
        ax, ay, az = (axis/np.linalg.norm(axis, axis=1)[:, None]).T
        pol = np.column_stack((1+az+ax-1j*ay, 1-az+ax+1j*ay))
        pol /= np.maximum(np.linalg.norm(pol, axis=1)[:, None], 1e-14)
        initial = np.fft.ifft(np.fft.fft(envelope)[:, None]*pol, axis=0)
    else:
        initial = np.column_stack((envelope, np.zeros_like(envelope)))
    initial /= np.linalg.norm(initial)
    field = np.repeat(initial[None, :, :], 3, axis=0)
    b = 1+gradient*np.tanh(x/scale)
    qs = q+np.array([-h/2, 0, h/2]) if q else np.zeros(3)
    cs, ss = np.cos(qs[:, None]*b), np.sin(qs[:, None]*b)
    centres, phase, norm = [], [], []
    for n in range(last+1):
        density = np.sum(abs(field[1])**2, axis=1)
        norm.append(density.sum())
        centres.append(density@x)
        phase.append(-np.angle(np.vdot(field[0], field[2]))/h)
        if n != last:
            forward = cs*field[..., 0]-1j*ss*field[..., 1]
            backward = cs*field[..., 1]-1j*ss*field[..., 0]
            field = np.stack((np.roll(forward, 1, axis=1), np.roll(backward, -1, axis=1)), axis=-1)
    times = np.arange(last+1)
    centres = np.asarray(centres)
    phase = np.asarray(phase)
    if not q:
        return dict(q=q, scale=scale, gradient=gradient, steps=last,
                    ballistic_error=float(abs(centres-centres[0]-times).max()),
                    maximum_phase=float(abs(phase).max()), norm_error=float(abs(np.array(norm)-1).max()))

    def rays(_, state):
        pos, k, _ = state
        bpos = 1+gradient*np.tanh(pos/scale)
        slope = gradient/(scale*np.cosh(pos/scale)**2)
        gap = q*bpos
        sine = np.hypot(np.sin(k), np.cos(k)*np.sin(gap))
        rate = np.cos(k)*np.sin(gap)/sine
        velocity = np.sin(k)*np.cos(gap)/sine
        return velocity, -rate*q*slope, rate*bpos

    ray = solve_ivp(rays, (0, last), (centres[0], 0, 0), t_eval=times, rtol=1e-11, atol=1e-12).y
    early = slice(0, scale//8+1)
    # Apply the same finite-window fit to the ray, in addition to reporting
    # the exact initial acceleration of the ray.
    fits = [2*np.polyfit(times[early], curve[early], 2)[0] for curve in (centres, ray[0])]
    a0 = -gradient*q/(scale*np.tan(q))
    end = last//2
    return dict(q=q, scale=scale, gradient=gradient, steps=last, start_acceleration=a0,
                packet_early_acceleration=fits[0], ray_early_acceleration=fits[1],
                maximum_centre_error=float(abs(centres-ray[0]).max()), end_centre=float(centres[-1]),
                ray_end_centre=float(ray[0, -1]), norm_error=float(abs(np.array(norm)-1).max()),
                maximum_phase_error_per_step=float(abs(phase-ray[2]).max()/last),
                late_phase_rate=float((phase[-1]-phase[end])/(last-end)),
                late_ray_rate=float((ray[2, -1]-ray[2, end])/(last-end)))


def experiment():
    return dict(archive=archive_controls(),
                rows=[walk(q, scale, gradient) for scale in (128, 256, 512)
                      for q in (0., .2, .4) for gradient in (0., .2)])


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2))
