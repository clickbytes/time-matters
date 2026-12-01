"""Change of units and what it cannot remove (HRCM D3).

Rescaling the metric, g -> Omega^2 g, together with every mass and clock
frequency, m -> m / Omega, is a change of units that may depend on position
(Dicke 1962). It moves time dilation between "geometry" and "matter" without
changing any count of clock cycles. This module provides the tools to check
what such a rescaling can and cannot do:

- symbolic: Riemann and Weyl tensors, the optical metric of a static field,
  the acceleration produced by a position-dependent mass scale, the one-form
  behind the Sagnac effect;
- numerical: light deflection in a medium of given refractive index, which is
  how a static field looks once its time coefficient has been made constant.

Assumed, not derived: general relativity and its static solutions, used here
as the description to be reinterpreted.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

from .symbolic import christoffel

# --- symbolic ------------------------------------------------------------------------


def _tidy(expr):
    """Simplify, expanding multiple-angle trigonometric terms when plain simplification leaves them."""
    expr = sp.simplify(expr)
    if expr != 0 and expr.has(sp.sin, sp.cos, sp.tan):
        alternative = sp.simplify(sp.expand_trig(expr))
        if alternative == 0 or sp.count_ops(alternative) < sp.count_ops(expr):
            return alternative
    return expr


def riemann(metric, coords):
    """R[a][b][c][d] = R^a_{bcd} = d_c Gamma^a_{bd} - d_d Gamma^a_{bc} + Gamma^a_{ce} Gamma^e_{bd} - Gamma^a_{de} Gamma^e_{bc}."""
    n = len(coords)
    gam = christoffel(metric, coords)
    out = [[[[sp.Integer(0)] * n for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(c + 1, n):
                    value = (
                        sp.diff(gam[a][b][d], coords[c])
                        - sp.diff(gam[a][b][c], coords[d])
                        + sum(gam[a][c][e] * gam[e][b][d] - gam[a][d][e] * gam[e][b][c] for e in range(n))
                    )
                    value = _tidy(value)
                    out[a][b][c][d] = value
                    out[a][b][d][c] = -value
    return out


def weyl(metric, coords):
    """Weyl tensor C[a][b][c][d] = C^a_{bcd}. In this index position it is unchanged by g -> Omega^2 g."""
    n = len(coords)
    if n < 3:
        raise ValueError("the Weyl tensor is defined for dimension 3 and higher")
    riem = riemann(metric, coords)
    ricci = sp.Matrix(n, n, lambda b, d: sum(riem[a][b][a][d] for a in range(n)))
    ricci_up = metric.inv() * ricci  # R^a_c
    scalar = sum(ricci_up[a, a] for a in range(n))
    delta = sp.eye(n)
    out = [[[[sp.Integer(0)] * n for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(c + 1, n):
                    value = (
                        riem[a][b][c][d]
                        - (
                            delta[a, c] * ricci[b, d]
                            - delta[a, d] * ricci[b, c]
                            + metric[b, d] * ricci_up[a, c]
                            - metric[b, c] * ricci_up[a, d]
                        )
                        / (n - 2)
                        + scalar * (delta[a, c] * metric[b, d] - delta[a, d] * metric[b, c]) / ((n - 1) * (n - 2))
                    )
                    value = _tidy(value)
                    out[a][b][c][d] = value
                    out[a][b][d][c] = -value
    return out


def components(tensor):
    """Flat list of the components of a nested-list tensor."""
    if isinstance(tensor, list):
        return [x for part in tensor for x in components(part)]
    return [tensor]


def static_metric(lapse, spatial_metric, c=1):
    """The 4-metric -N^2 c^2 dt^2 + h_ab dx^a dx^b as a matrix, time first."""
    n = spatial_metric.shape[0]
    out = sp.zeros(n + 1, n + 1)
    out[0, 0] = -(lapse**2) * c**2
    out[1:, 1:] = spatial_metric
    return out


def optical_metric(lapse, spatial_metric):
    """h_ab / N^2: the spatial geometry left over when the time coefficient is made constant.

    Light rays of the static field are the geodesics of this 3-metric (Fermat).
    """
    return (spatial_metric / lapse**2).applyfunc(sp.simplify)


def mass_gradient_acceleration(lapse, spatial_metric, coords, c=1):
    """Coordinate acceleration of a body at rest, -c^2 N^2 h^{ab} d_b ln N.

    In the description with uniform time this is the force of a
    position-dependent mass m N(x) on a slow body (D3-002).
    """
    inv = spatial_metric.inv()
    grad = sp.Matrix([sp.diff(sp.log(lapse), x) for x in coords])
    return (-(c**2) * lapse**2 * inv * grad).applyfunc(sp.simplify)


def cycle_rate_squared(metric, velocity, frequency):
    """(nu d(tau)/dt)^2 for a clock of proper frequency nu moving with coordinate velocity dx^i/dt.

    Units with c = 1; the first coordinate is time. The number of cycles per
    unit coordinate time is the square root of this.
    """
    u = sp.Matrix([1, *velocity])
    return sp.simplify(frequency**2 * -(u.T * metric * u)[0, 0])


def species_clock_rate(frequency, lapse, beta=0):
    """Cycles per unit coordinate time of a clock at rest whose kind of matter has exponent beta.

    beta = 0 is general relativity: the rate is nu N. A kind of matter with
    beta != 0 violates local position invariance: its frequency, compared on
    the spot with ordinary clocks, varies with position as N^beta (D3-008).
    """
    return frequency * lapse ** (1 + beta)


def sagnac_one_form(metric, time_index=0):
    """A_i = g_0i / g_00. Light sent both ways round a closed loop returns with the
    time difference 2 |loop integral of A_i dx^i|. Unchanged by g -> Omega^2 g (D3-005)."""
    n = metric.shape[0]
    return [sp.simplify(metric[time_index, i] / metric[time_index, time_index]) for i in range(n) if i != time_index]


# --- numerical: light in a medium -------------------------------------------------------


def ppn_dlog_index(mu, gamma):
    """d ln n / dr for the weak-field metric N^2 = 1 - 2U, h = (1 + 2 gamma U) delta, U = mu / r.

    The optical metric is n^2 delta with n = sqrt((1 + 2 gamma U) / (1 - 2U)).
    gamma = 1: general relativity; gamma = 0: variable lapse on flat space;
    gamma = -1: conformally flat spacetime, n = 1.
    """

    def dlog(r):
        return -(mu / r**2) * (gamma / (1 + 2 * gamma * mu / r) + 1 / (1 - 2 * mu / r))

    return dlog


def schwarzschild_dlog_index(mu):
    """d ln n / d rho for the exact Schwarzschild field in isotropic coordinates.

    n = (1 + mu/(2 rho))^3 / (1 - mu/(2 rho)), with mu = GM/c^2.
    """

    def dlog(rho):
        u = mu / (2 * rho)
        return -(u / rho) * (3 / (1 + u) + 1 / (1 - u))

    return dlog


def deflection_angle(dlog_index, impact=1.0, extent=1e4, rtol=1e-12):
    """Deflection [rad] of a light ray in a medium with spherically symmetric refractive index.

    The ray starts parallel to the x axis at height `impact` and is followed
    from x = -extent to x = +extent. `dlog_index(r)` is d ln n / dr.
    """

    def rhs(x, state):
        y, psi = state
        r = np.hypot(x, y)
        bend = dlog_index(r) * (-np.sin(psi) * x + np.cos(psi) * y) / r
        return (np.tan(psi), bend / np.cos(psi))

    sol = solve_ivp(rhs, (-extent, extent), (impact, 0.0), method="DOP853", rtol=rtol, atol=1e-20)
    if not sol.success:
        raise RuntimeError(sol.message)
    return -sol.y[1, -1]
