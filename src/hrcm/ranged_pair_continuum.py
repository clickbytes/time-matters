"""Exterior-decay matching for the independent continuum benchmark of #14."""

from dataclasses import dataclass
from math import atan2, cos, exp, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad_vec, solve_ivp


def potential(x, radius):
    s = x / radius
    return -0.04 * exp(1 - 1 / (1 - s * s)) if abs(s) < 1 else 0.0


def thresholds(momentum):
    return np.hypot(0.2, momentum), np.hypot(0.6, momentum)


def coefficients(e, momentum):
    # Factor differences of squares to retain accuracy near the thresholds.
    d = (e - momentum) * (e + momentum)
    a = e * (e - np.hypot(0.6, momentum)) * (e + np.hypot(0.6, momentum)) / d
    b = e * (e - np.hypot(0.2, momentum)) * (e + np.hypot(0.2, momentum)) / d
    t = -0.12 * momentum / d
    return a, b, t


def exterior(energy, momentum):
    a, b, t = coefficients(energy, momentum)
    # beta is also well-defined at either open-gap endpoint by continuity.
    beta = atan2(sqrt(max(0.0, -a)), sqrt(max(0.0, b)))
    kappa = sqrt(max(0.0, -a * b)) / 2
    return beta, kappa, t / 2


def shoot(energy, momentum, radius, tol, state=False):
    beta, _, _ = exterior(energy, momentum)

    def rhs(x, z):
        a, b, t = coefficients(energy - potential(x, radius), momentum)
        c, s = cos(z[0]), sin(z[0])
        angle = (a * c * c + b * s * s) / 2
        if not state:
            return (angle,)
        return angle, (a - b) * s * c / 2, t / 2

    solution = solve_ivp(
        rhs, (-radius, radius), (-beta, 0.0, 0.0) if state else (-beta,),
        method="DOP853", rtol=tol, atol=tol, dense_output=state,
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    return (solution.y[0, -1] - beta, solution) if state else solution.y[0, -1] - beta


def expand_state(e, momentum, angle, log_amplitude, gauge):
    u = cos(angle)
    y = 1j * sin(angle)
    b, c = (u + y) / sqrt(2), (u - y) / sqrt(2)
    a = (0.4 * b + 0.2 * c) / (e - momentum)
    d = (0.2 * b + 0.4 * c) / (e + momentum)
    return np.array([a, b, c, d]) * np.exp(log_amplitude + 1j * gauge)


@dataclass
class BoundState:
    energy: float
    momentum: float
    radius: float
    tol: float

    def __post_init__(self):
        _, self.solution = shoot(self.energy, self.momentum, self.radius, self.tol, state=True)
        self.beta, self.kappa, self.omega = exterior(self.energy, self.momentum)

    def interior(self, x):
        return expand_state(
            self.energy - potential(x, self.radius), self.momentum, *self.solution.sol(x),
        )

    def boundary(self, side):
        return self.interior(side * self.radius)

    def inner(self, other):
        if self.radius != other.radius:
            raise ValueError("Compare states at the same radius")
        # Exterior wave functions are boundary vectors times a scalar.
        alpha = self.kappa + other.kappa
        omega = other.omega - self.omega
        tails = sum(
            np.vdot(self.boundary(s), other.boundary(s)) / (alpha - 1j * s * omega)
            for s in (-1, 1)
        )
        interior, _ = quad_vec(
            lambda x: np.vdot(self.interior(x), other.interior(x)), -self.radius,
            self.radius, epsabs=self.tol, epsrel=self.tol,
        )
        return tails + interior

    def rms(self):
        q = 2 * self.kappa
        tails = sum(np.vdot(self.boundary(s), self.boundary(s)).real for s in (-1, 1))
        tails *= self.radius**2 / q + 2 * self.radius / q**2 + 2 / q**3
        def weighted_density(x):
            wave = self.interior(x)
            return np.vdot(wave, wave).real * x * x
        interior, _ = quad_vec(
            weighted_density, -self.radius, self.radius, epsrel=self.tol, epsabs=self.tol,
        )
        return sqrt((tails + interior) / self.inner(self).real)

    def overlap(self, other):
        return abs(self.inner(other)) / sqrt(self.inner(self).real * other.inner(other).real)


def bracket_level(momentum, radius, integration_tol, root_tol, level, interval):
    """Keep both endpoints and their signed shooting phases, including roundoff."""
    lo, hi = interval
    left = shoot(lo, momentum, radius, integration_tol) - level * pi
    right = shoot(hi, momentum, radius, integration_tol) - level * pi
    if not left < 0 < right:
        raise ValueError("No sign-bracket for this unwrapped phase level")
    while hi - lo > root_tol:
        mid = lo + (hi - lo) / 2
        value = shoot(mid, momentum, radius, integration_tol) - level * pi
        if value < 0:
            lo, left = mid, value
        else:
            hi, right = mid, value
    return lo, hi, left, right


def curvature(energies, h):
    e0 = energies[0.0]
    return (
        -(energies[2*h]-e0) + 16*(energies[h]-e0)
        + 16*(energies[-h]-e0) - (energies[-2*h]-e0)
    ) / (12 * h * h)


def curvature_uncertainty(errors, h):
    return (
        errors[2*h] + 16*errors[h] + 30*errors[0.0]
        + 16*errors[-h] + errors[-2*h]
    ) / (12 * h * h)
