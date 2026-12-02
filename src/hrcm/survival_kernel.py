"""D1-026. Bound parent survival by linear combinations of rest observations.

Optimisation proposes coefficients on a coarse grid. A second calculation
bounds their residual on every continuous pair of shifts in the support.
"""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import linprog

from .dilation import PAULI, branch_spinors
from .survival import phase_rate


class _PairGrid:
    def __init__(self, edges, cells, k, theta, share=0.):
        inner = np.r_[0., edges[:-1]]
        positive = np.linspace(inner, edges, cells+1).T
        x = np.concatenate((-positive, positive), axis=1).ravel()
        self.i, self.j = np.triu_indices(len(x))
        shell = np.repeat(np.arange(len(edges)), 2*(cells+1))
        self.delta = x[self.i]-x[self.j]
        self.shell_i, self.shell_j = shell[self.i], shell[self.j]
        gaps = (edges-inner)/cells
        self.interpolation = (gaps[self.shell_i]**2 + gaps[self.shell_j]**2)/8
        u = theta+(1-share)*x
        axis = np.stack((np.cos(k)*np.sin(u), np.sin(k)*np.sin(u), np.sin(k)*np.cos(u)), axis=1)
        length = np.linalg.norm(axis, axis=1)
        self.phase = np.arctan2(length, np.cos(k)*np.cos(u))
        unit = axis/length[:, None]
        self.dot = np.sum(unit[self.i]*unit[self.j], axis=1)
        self.share = share
        if share:
            self.spinor = branch_spinors(k, theta)[0]
            self.rotated = (unit @ PAULI.reshape(3, 4)).reshape(-1, 2, 2) @ self.spinor
            self.shift = share*x

    def kernel(self, n):
        c, s = np.cos(n*self.phase), np.sin(n*self.phase)
        if self.share:
            state = np.exp(-1j*n*self.shift)[:, None] * (
                c[:, None]*self.spinor - 1j*s[:, None]*self.rotated)
            return np.real(np.einsum("ij,ij->i", state[self.i], state[self.j].conj()))
        return c[self.i]*c[self.j] + s[self.i]*s[self.j]*self.dot

    def observation_kernels(self, moving_steps, rest_steps, weights):
        if len(weights) == 1:
            return self.kernel(moving_steps[0]), np.cos(np.outer(self.delta, rest_steps[0]))
        target = np.zeros_like(self.delta)
        rest = np.zeros((len(self.delta), rest_steps.shape[1]))
        for n, times, weight in zip(moving_steps, rest_steps, weights, strict=True):
            target += weight * self.kernel(n)
            rest += weight * np.cos(np.outer(self.delta, times))
        return target, rest


@dataclass
class _Majorant:
    constant: float
    times: np.ndarray
    coeff: np.ndarray
    penalties: np.ndarray
    errors: np.ndarray

    def evaluate(self, y, noise, caps):
        masses = -np.diff(np.r_[1., np.minimum.accumulate(caps), 0.])
        correction = masses @ self.errors @ masses
        return (self.constant + self.coeff @ y[self.times] + noise*np.sum(np.abs(self.coeff))
                + self.penalties @ caps + correction + 1e-10)


class PairCertificate:
    """Finite-support calibration in radial shells, with known fixed coupling A."""

    def __init__(self, edges, caps, k, theta, *, training_cells=2, verification_cells=24, share=0.):
        edges = np.asarray(edges, dtype=float)
        self.caps = np.asarray(caps, dtype=float)
        if (edges.ndim != 1 or not edges.size or not 0 < edges[0] or not np.all(np.isfinite(edges))
                or not np.all(np.diff(edges) > 0) or self.caps.shape != (len(edges)-1,)
                or not np.all((0 <= self.caps) & (self.caps <= 1))):
            raise ValueError("use positive increasing radial edges and one cap per interior edge")
        if not (0 < abs(k) < np.pi/2 and 0 < theta < np.pi/2):
            raise ValueError("invalid direction or central gap")
        for count in (training_cells, verification_cells):
            if not isinstance(count, (int, np.integer)) or count < 1:
                raise ValueError("positive integer cell counts required")
        if not 0 <= share <= 1:
            raise ValueError("use a share in [0, 1]")
        self.rate = share + (1-share)*phase_rate(k, theta)
        self.train = _PairGrid(edges, training_cells, k, theta, share)
        self.verify = _PairGrid(edges, verification_cells, k, theta, share)
        thresholds = np.arange(len(self.caps))
        self.indicators = ((self.train.shell_i[:, None] > thresholds).astype(float)
                           + (self.train.shell_j[:, None] > thresholds))/2

    def interval(self, samples, noise, n, *, design=None, delay_law=None):
        """Bound return at label n. Optional (offsets, weights) times all observations.

        For a fixed finite delay law the true step is max(0, label + offset).
        Callers with an estimated law must supply their calibration uncertainty.
        """
        y = np.asarray(samples, dtype=float)
        if (y.ndim != 1 or not y.size or not np.all(np.isfinite(y)) or not 0 <= noise < np.inf
                or not isinstance(n, (int, np.integer)) or n < 0):
            raise ValueError("invalid rest data, readout error or step")
        if delay_law is None:
            offsets, weights = np.array([0]), np.array([1.])
        else:
            offsets = np.asarray(delay_law[0])
            weights = np.asarray(delay_law[1], dtype=float)
            if (offsets.ndim != 1 or not np.issubdtype(offsets.dtype, np.signedinteger)
                    or weights.shape != offsets.shape or not np.all(weights >= 0)
                    or not np.isclose(weights.sum(), 1, atol=1e-12, rtol=0)):
                raise ValueError("use integer offsets and nonnegative weights summing to one")
            active = weights > 0
            offsets, weights = offsets[active], weights[active] / weights.sum()
        moving_steps = np.maximum(0, offsets + n)
        if not moving_steps.any():
            return 1., 1.
        # Optional fixed design chooses coefficients before the measurements arrive.
        fit_y, fit_noise, fit_caps = (y, noise, self.caps) if design is None else design
        around = round(n*self.rate)
        choices = [1, 16, 48, around-16, around-5, around, around+5, around+16]
        times = np.array(sorted({m for m in choices if 0 < m < len(y)}), dtype=int)
        rest_steps = np.maximum(0, offsets[:, None] + times)
        target, training_cos = self.train.observation_kernels(moving_steps, rest_steps, weights)
        design = np.column_stack((np.ones(len(training_cos)), training_cos, -training_cos, self.indicators))
        obj = np.r_[1., fit_y[times]+fit_noise, -fit_y[times]+fit_noise, fit_caps]
        fine = self.verify
        exact, fine_cos = fine.observation_kernels(moving_steps, rest_steps, weights)
        moving_curvature = weights @ moving_steps.astype(float)**2
        rest_curvature = weights @ rest_steps.astype(float)**2
        answers = []
        for sign in (-1, 1):
            fit = linprog(obj, A_ub=-design, b_ub=-sign*target,
                          bounds=[(None, None)] + [(0, 4)]*(2*len(times)) + [(0, 4)]*len(self.caps),
                          method="highs")
            if not fit.success:
                raise RuntimeError(fit.message)
            c = fit.x[0]
            pos, neg = np.split(fit.x[1:1+2*len(times)], 2)
            coeff = pos-neg
            penalties = np.maximum(0., fit.x[1+2*len(times):])
            cumulative = np.r_[0., np.cumsum(penalties)]
            shells = (cumulative[fine.shell_i]+cumulative[fine.shell_j])/2
            residual = sign*exact-c-fine_cos@coeff-shells
            curvature = moving_curvature + np.abs(coeff) @ rest_curvature
            count = len(self.caps)+1
            errors = np.zeros((count, count))
            np.maximum.at(errors, (fine.shell_i, fine.shell_j), residual + curvature*fine.interpolation)
            errors = np.maximum(errors, errors.T)
            errors = np.maximum.accumulate(np.maximum.accumulate(errors, axis=0), axis=1)
            majorant = _Majorant(c, times, coeff, penalties, errors)
            answers.append(majorant.evaluate(y, noise, self.caps))
        return max(0., -answers[0]), min(1., answers[1])
