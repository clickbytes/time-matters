"""Symbolic derivations and exact checks (sympy)."""

import sympy as sp


def christoffel(metric, coords):
    """Gamma[a][b][c] = Gamma^a_{bc} of a (pseudo-)Riemannian metric given as a sympy Matrix."""
    n = len(coords)
    inv = metric.inv()
    return [
        [
            [
                sp.simplify(
                    sum(
                        inv[a, d]
                        * (
                            sp.diff(metric[d, b], coords[c])
                            + sp.diff(metric[d, c], coords[b])
                            - sp.diff(metric[b, c], coords[d])
                        )
                        for d in range(n)
                    )
                    / 2
                )
                for c in range(n)
            ]
            for b in range(n)
        ]
        for a in range(n)
    ]


def ricci(metric, coords):
    """Ricci tensor R_{bc} = d_a Gamma^a_{bc} - d_c Gamma^a_{ba} + Gamma^a_{ad} Gamma^d_{bc} - Gamma^a_{cd} Gamma^d_{ba}."""
    n = len(coords)
    gam = christoffel(metric, coords)
    out = sp.zeros(n, n)
    for b in range(n):
        for c in range(b, n):
            value = sum(
                sp.diff(gam[a][b][c], coords[a])
                - sp.diff(gam[a][b][a], coords[c])
                + sum(gam[a][a][d] * gam[d][b][c] - gam[a][c][d] * gam[d][b][a] for d in range(n))
                for a in range(n)
            )
            out[b, c] = out[c, b] = sp.simplify(value)
    return out


def covariant_hessian(f, metric, coords):
    """D_a D_b f = d_a d_b f - Gamma^c_{ab} d_c f."""
    n = len(coords)
    gam = christoffel(metric, coords)
    return sp.Matrix(
        n,
        n,
        lambda a, b: sp.simplify(
            sp.diff(f, coords[a], coords[b]) - sum(gam[c][a][b] * sp.diff(f, coords[c]) for c in range(n))
        ),
    )


def static_vacuum_residuals(lapse, metric, coords):
    """Residuals of the static vacuum Einstein equations (no shift, no Lambda).

    For ds^2 = -N^2 c^2 dt^2 + h_ab dx^a dx^b the equations are
        Laplace_h N = 0,     Ric_ab[h] = D_a D_b N / N.
    Returns (Laplace_h N, Ric_ab - D_a D_b N / N); both vanish exactly for a
    vacuum solution.
    """
    hess = covariant_hessian(lapse, metric, coords)
    lap = sp.simplify((metric.inv() * hess).trace())
    tensor = (ricci(metric, coords) - hess / lapse).applyfunc(sp.simplify)
    return lap, tensor


def photon_sphere_condition(f, r):
    """r F'(r) - 2 F(r): vanishes at the photon sphere of ds^2 = -F c^2 dt^2 + dr^2/F + r^2 dOmega^2."""
    return sp.simplify(r * sp.diff(f, r) - 2 * f)


def ignatowski_boost(v, k):
    """One-parameter family of linear transformations of (x, t) allowed by the relativity principle.

    k = 0 gives Galilei, k = 1/c^2 gives Lorentz.
    """
    gamma = 1 / sp.sqrt(1 - k * v**2)
    return sp.Matrix([[gamma, -gamma * v], [-gamma * k * v, gamma]])


def jacobi_duration(potential, energy, mass, x, lower, upper):
    """Jacobi time int sqrt(m / (2 (E - V))) dx for one degree of freedom."""
    return sp.simplify(sp.integrate(sp.sqrt(mass / (2 * (energy - potential))), (x, lower, upper)))


def binding_pair_accelerations():
    """Euler-Lagrange accelerations of the coupled pair of HRCM 0.7, iteration 3.

    Returns (x'', b'', symbols) with symbols = (x, b, mu, I, K, b0, kappa, omega0).
    """
    t = sp.symbols("t")
    mu, inertia, stiff, b0, kappa, omega0 = sp.symbols("mu I K b0 kappa omega0", positive=True)
    xf, bf = sp.Function("x")(t), sp.Function("b")(t)
    lagrangian = (
        mu * xf.diff(t) ** 2
        + inertia * bf.diff(t) ** 2 / 2
        - stiff * (bf - b0) ** 2 / 2
        - 2 * kappa * bf * xf**2
        - mu * omega0**2 * xf**2
    )
    x, b = sp.symbols("x b")
    out = []
    for q in (xf, bf):
        eq = sp.diff(lagrangian, q.diff(t)).diff(t) - sp.diff(lagrangian, q)
        acc = sp.solve(eq, q.diff(t, 2))[0]
        out.append(sp.simplify(acc.subs({xf: x, bf: b})))
    return out[0], out[1], (x, b, mu, inertia, stiff, b0, kappa, omega0)
