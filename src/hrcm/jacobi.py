"""Timeless (Jacobi) dynamics and the coupled state/binding pair (HRCM 0.5, 0.7).

Jacobi's principle  delta int sqrt(2 (E - V)) dl = 0,  dl^2 = sum_i m_i dq_i^2,
contains no time variable. A duration is reconstructed from the path alone:

    dt = dl / sqrt(2 (E - V)).

Assumed, not derived: the configuration space, its metric, the potential and
the energy. Reconstructing the parameter is a property of this formalism, not
evidence that time is absent.
"""

from dataclasses import dataclass

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline


def jacobi_time(path, masses, potential, energy):
    """Cumulative Jacobi time along an ordered sequence of configurations.

    path      : array (K, n), or (K,) for one degree of freedom
    masses    : array (n,), the diagonal configuration-space metric
    potential : callable mapping an array (..., n) to V with shape (...)
    energy    : total energy E

    Only the order of the configurations matters: the curve is interpolated by
    a cubic spline in the index of the sample, and any re-labelling of the same
    path returns the same durations up to interpolation error. Each segment is
    integrated with 3-point Gauss-Legendre, so the result is fourth order in the
    spacing on regular stretches; accuracy drops at turning points where E = V.
    """
    path = np.asarray(path, dtype=float)
    if path.ndim == 1:
        path = path[:, None]
    masses = np.broadcast_to(np.asarray(masses, dtype=float), (path.shape[1],))
    curve = CubicSpline(np.arange(len(path)), path)
    nodes, weights = np.polynomial.legendre.leggauss(3)
    s = np.arange(len(path) - 1)[:, None] + 0.5 * (nodes + 1)
    dl = np.sqrt((masses * curve(s, 1) ** 2).sum(axis=-1))
    speed = np.sqrt(2 * (energy - potential(curve(s))))
    return np.concatenate([[0.0], np.cumsum((dl / speed) @ (0.5 * weights))])


@dataclass(frozen=True)
class BindingPair:
    """Two systems phi_1 = x, phi_2 = -x joined by one dynamical binding b (HRCM 0.7, iteration 3).

        V = K/2 (b - b0)^2 + 2 kappa b x^2 + mu omega0^2 x^2
        T = mu x'^2 + I/2 b'^2

    State vector: (x, x', b, b'). Arbitrary units.
    """

    mu: float = 1.0
    inertia: float = 1.0
    stiffness: float = 10.0
    b0: float = 0.8
    kappa: float = 0.5
    omega0: float = 0.5

    @property
    def masses(self):
        """Configuration metric for the path (x, b): dl^2 = 2 mu dx^2 + I db^2."""
        return np.array([2 * self.mu, self.inertia])

    def potential(self, q):
        q = np.asarray(q, dtype=float)
        x, b = q[..., 0], q[..., 1]
        return (
            0.5 * self.stiffness * (b - self.b0) ** 2
            + 2 * self.kappa * b * x**2
            + self.mu * self.omega0**2 * x**2
        )

    def energy(self, state):
        state = np.asarray(state, dtype=float)
        x, v, b, bd = (state[..., k] for k in range(4))
        kinetic = self.mu * v**2 + 0.5 * self.inertia * bd**2
        return kinetic + self.potential(np.stack([x, b], axis=-1))

    def rhs(self, _t, state):
        x, v, b, bd = state
        return (
            v,
            -(2 * self.kappa * b / self.mu + self.omega0**2) * x,
            bd,
            (-self.stiffness * (b - self.b0) - 2 * self.kappa * x**2) / self.inertia,
        )

    def integrate(self, state0, t_eval, rtol=1e-12, atol=1e-14):
        """States at the increasing times `t_eval`, array (len(t_eval), 4)."""
        t_eval = np.asarray(t_eval, dtype=float)
        sol = solve_ivp(
            self.rhs, (0.0, t_eval[-1]), state0, method="DOP853", t_eval=t_eval, rtol=rtol, atol=atol
        )
        if not sol.success:
            raise RuntimeError(sol.message)
        return sol.y.T

    def fixed_binding_x(self, x0, v0, t):
        """x(t) of the control with the binding frozen at b = b0."""
        w = np.sqrt(2 * self.kappa * self.b0 / self.mu + self.omega0**2)
        t = np.asarray(t, dtype=float)
        return x0 * np.cos(w * t) + v0 / w * np.sin(w * t)
