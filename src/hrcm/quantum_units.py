"""The change of units for one quantum particle, and the time carried by matter (HRCM D3-015, D1-099).

Part 1 (D3-015). The change of units g -> Omega^2 g, m -> m / Omega (D3-001) is checked at the level of
one quantum particle:

- the Hamiltonian of a particle with internal energy in a static field (``hamiltonians``);
- the scalar wave equation with curvature coupling xi (``scalar_residual``): covariant iff xi = (n-2)/(4(n-1));
- the massive Dirac equation in two dimensions, built from a zweibein (``dirac_residual``);
- a two-level clock on two paths (``clock_overlap``, ``first_dark_time``).

Part 2 (D1-099). The carried time s, conjugate to the rest phase m, of a packet with eigenphase
omega(k, m) (``packet_covariance``, ``growth_matrix``, ``packet_density``, ``two_level_overlap``).

Conventions. Signature (+, -, ..., -); hbar = c = 1 unless a function says otherwise.
Box = g^{mu nu} nabla_mu nabla_nu. The curvature scalar is R = -g^{bd} R^a_{bad}, with
R^a_{bcd} = d_c Gamma^a_{bd} - d_d Gamma^a_{bc} + ..., so that R > 0 for a sphere and for de Sitter space.
With these conventions the wave operator is K[g, m, xi] = Box + m^2 + xi R.
"""

import numpy as np
import sympy as sp

# --- Part 1: curvature, wave operators ----------------------------------------------------------


def christoffel_all(metric, coords):
    """Gamma^a_{bc} for a metric matrix (general, not necessarily diagonal), simplified entry by entry."""
    n = len(coords)
    inv = metric.inv()
    gam = [[[0] * n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(b, n):
                value = sum(
                    inv[a, d]
                    * (sp.diff(metric[d, b], coords[c]) + sp.diff(metric[d, c], coords[b]) - sp.diff(metric[b, c], coords[d]))
                    for d in range(n)
                ) / 2
                value = sp.simplify(value)
                gam[a][b][c] = value
                gam[a][c][b] = value
    return gam


def curvature_scalar(metric, coords, gam=None):
    """R = -g^{bd} R_{bd} with the Ricci tensor R_{bd} = R^a_{bad} of the convention in the module docstring."""
    n = len(coords)
    gam = gam or christoffel_all(metric, coords)
    inv = metric.inv()
    total = 0
    for b in range(n):
        for d in range(n):
            if inv[b, d] == 0:
                continue
            ric = sum(sp.diff(gam[a][b][d], coords[a]) - sp.diff(gam[a][b][a], coords[d]) for a in range(n))
            ric += sum(gam[a][a][e] * gam[e][b][d] - gam[a][d][e] * gam[e][b][a] for a in range(n) for e in range(n))
            total += inv[b, d] * ric
    return sp.simplify(-total)


def box(metric, coords, phi):
    """g^{mu nu} nabla_mu nabla_nu phi = (1/sqrt|g|) d_mu (sqrt|g| g^{mu nu} d_nu phi)."""
    inv = metric.inv()
    root = sp.sqrt(sp.simplify(-metric.det()))  # Lorentzian signature: det g < 0
    n = len(coords)
    return sum(sp.diff(root * inv[a, b] * sp.diff(phi, coords[b]), coords[a]) for a in range(n) for b in range(n)) / root


def wave_operator(metric, coords, phi, mass, xi, curvature=None):
    """K[g, m, xi] phi = Box phi + m^2 phi + xi R phi."""
    curvature = curvature_scalar(metric, coords) if curvature is None else curvature
    return box(metric, coords, phi) + (mass**2 + xi * curvature) * phi


def conformal_coupling(n):
    """xi_c = (n - 2) / (4 (n - 1))."""
    return sp.Rational(n - 2, 4 * (n - 1))


def scalar_residual(metric, coords, omega, phi, mass, xi):
    """LHS - (first term of RHS) of the identity of D3-015 part 2, divided by (xi - xi_c) * phi~.

    With g~ = omega^2 g, m~ = m / omega, phi~ = omega^((2-n)/2) phi the identity is
    K[g~, m~, xi] phi~ = omega^(-(n+2)/2) K[g, m, xi] phi + (xi - xi_c) (R~ - R / omega^2) phi~.
    Returns (lhs - first, second) where second = (xi - xi_c) (R~ - R/omega^2) phi~; a zero difference
    lhs - first - second proves the identity.
    """
    n = len(coords)
    tilde = (omega**2 * metric).applyfunc(sp.simplify)
    phi_t = omega ** sp.Rational(2 - n, 2) * phi
    r = curvature_scalar(metric, coords)
    r_t = curvature_scalar(tilde, coords)
    lhs = wave_operator(tilde, coords, phi_t, mass / omega, xi, r_t)
    first = omega ** (-sp.Rational(n + 2, 2)) * wave_operator(metric, coords, phi, mass, xi, r)
    second = (xi - conformal_coupling(n)) * (r_t - r / omega**2) * phi_t
    return sp.simplify(lhs - first - second), sp.simplify(lhs - first), r, r_t


# --- Part 1: Hamiltonian -----------------------------------------------------------------------


def hamiltonians():
    """H = N sqrt(M^2 + h^{ij} p_i p_j) and the same in the units with lapse 1, spatial metric h / N^2, mass M N.

    The spatial inverse metric is a general symmetric 3 x 3 matrix with functions of x as entries. Returns
    (H, H_tilde) as sympy expressions; M = m + E_int (c = 1).
    """
    x = sp.symbols("x1:4", real=True)
    p = sp.symbols("p1:4", real=True)
    m, e = sp.symbols("m E_int", positive=True)
    lapse = sp.Function("N", positive=True)(*x)
    hinv = sp.Matrix(3, 3, lambda i, j: sp.Function(f"hinv{min(i, j) + 1}{max(i, j) + 1}")(*x))
    quad = sum(hinv[i, j] * p[i] * p[j] for i in range(3) for j in range(3))
    mass = m + e
    h_orig = lapse * sp.sqrt(mass**2 + quad)
    # Spatial metric h / N^2 has inverse N^2 h^{ij}; mass M N; lapse 1.
    quad_t = sum(lapse**2 * hinv[i, j] * p[i] * p[j] for i in range(3) for j in range(3))
    h_tilde = 1 * sp.sqrt((mass * lapse) ** 2 + quad_t)
    return h_orig, h_tilde


# --- Part 1: Dirac, n = 2 ------------------------------------------------------------------------

GAMMA = (sp.Matrix([[0, 1], [-1, 0]]), sp.Matrix([[0, 1], [1, 0]]))  # gamma^0, gamma^1 for eta = diag(+1, -1)
ETA2 = sp.diag(1, -1)


def spin_connection_2d(sigma, coords, sign=-1):
    """Spinor connection Omega_mu = sign/4 omega_{mu ab} gamma^a gamma^b for e^a_mu = exp(sigma) delta^a_mu.

    omega_mu^a_b = e^a_nu (d_mu E_b^nu + Gamma^nu_{mu lambda} E_b^lambda), E the inverse zweibein. With this
    definition of omega the sign that makes the gamma matrices covariantly constant is -1 (the default);
    ``spin_connection_defect`` is the check, and the opposite sign fails it.
    """
    e = sp.exp(sigma) * sp.eye(2)  # e[a, mu]
    einv = e.inv()  # einv[mu, a] = E_a^mu
    metric = (e.T * ETA2 * e).applyfunc(sp.simplify)
    gam = christoffel_all(metric, coords)
    omegas = []
    for mu in range(2):
        w = sp.zeros(2, 2)
        for a in range(2):
            for b in range(2):
                w[a, b] = sum(
                    e[a, nu] * (sp.diff(einv[nu, b], coords[mu]) + sum(gam[nu][mu][lam] * einv[lam, b] for lam in range(2)))
                    for nu in range(2)
                )
        w = (ETA2 * w).applyfunc(sp.simplify)  # lower first index: omega_{mu ab}
        omegas.append(
            sp.simplify(sign * sp.Rational(1, 4) * sum((w[a, b] * GAMMA[a] * GAMMA[b] for a in range(2) for b in range(2)), sp.zeros(2, 2)))
        )
    return metric, gam, einv, omegas


def spin_connection_defect(sigma, coords, sign=-1):
    """nabla_mu gamma^nu = d_mu gamma^nu + Gamma^nu_{mu lambda} gamma^lambda + [Omega_mu, gamma^nu], gamma^nu = E_a^nu gamma^a.

    This vanishes exactly when the spinor connection has the right sign; it is the independent check of ``sign``.
    """
    metric, gam, einv, omegas = spin_connection_2d(sigma, coords, sign)
    gam_up = [sum((einv[nu, a] * GAMMA[a] for a in range(2)), sp.zeros(2, 2)) for nu in range(2)]
    out = []
    for mu in range(2):
        for nu in range(2):
            value = sp.diff(gam_up[nu], coords[mu]) + sum((gam[nu][mu][lam] * gam_up[lam] for lam in range(2)), sp.zeros(2, 2))
            value += omegas[mu] * gam_up[nu] - gam_up[nu] * omegas[mu]
            out.append(value.applyfunc(sp.simplify))
    return out


def dirac_operator_2d(sigma, coords, psi, mass):
    """(i D - m) psi with D = gamma^a E_a^mu (d_mu + Omega_mu), on the metric exp(2 sigma) eta."""
    metric, gam, einv, omegas = spin_connection_2d(sigma, coords)
    total = sp.zeros(2, 1)
    for mu in range(2):
        covariant = sp.diff(psi, coords[mu]) + omegas[mu] * psi
        total += sum((einv[mu, a] * GAMMA[a] for a in range(2)), sp.zeros(2, 2)) * covariant
    return (sp.I * total - mass * psi).applyfunc(sp.simplify)


def dirac_residual():
    """(i D~ - m~) psi~ - exp(-3 lam / 2) (i D - m) psi for general sigma(t, x), lam(t, x), psi(t, x)."""
    t, x = sp.symbols("t x", real=True)
    coords = (t, x)
    sigma = sp.Function("sigma", real=True)(t, x)
    lam = sp.Function("lam", real=True)(t, x)
    m = sp.symbols("m", positive=True)
    psi = sp.Matrix([sp.Function("psi0")(t, x), sp.Function("psi1")(t, x)])
    original = dirac_operator_2d(sigma, coords, psi, m)
    transformed = dirac_operator_2d(sigma + lam, coords, sp.exp(-lam / 2) * psi, m * sp.exp(-lam))
    return (transformed - sp.exp(-3 * lam / 2) * original).applyfunc(sp.simplify)


# --- Part 1: clock on two paths ----------------------------------------------------------------


def clock_overlap(delta_e, potential_1, potential_2, time, hbar=1.0, description="geometry", rest_energy=0.0):
    """|<clock_1|clock_2>| of an equal superposition of two levels E0 = rest_energy and E0 + delta_e.

    The lapse on path i is N_i = 1 + potential_i. Only the difference of the two paths matters, and it is formed
    before multiplying by the (huge) phases, so that the computation does not lose precision.

    description = "geometry": the clock keeps its levels E_a and runs for the proper time N_i T, so the
        relative phase of level a on path 2 against path 1 is E_a (tau_2 - tau_1) / hbar with
        tau_i = N_i T, tau_2 - tau_1 = (potential_2 - potential_1) T.
    description = "matter": the time is T on both paths and the Hamiltonian is N_i diag(E_a); the relative phase
        of level a is (E_a N_2 - E_a N_1) T / hbar.
    """
    levels = np.array([rest_energy, rest_energy + delta_e], dtype=float)
    if description == "geometry":
        proper_time_difference = (potential_2 - potential_1) * time
        relative_phase = levels * proper_time_difference / hbar
    elif description == "matter":
        energy_difference = levels * (potential_2 - potential_1)
        relative_phase = energy_difference * time / hbar
    else:
        raise ValueError(description)
    state_1 = np.ones(2) / np.sqrt(2)
    state_2 = np.exp(-1j * relative_phase) / np.sqrt(2)
    return abs(np.vdot(state_1, state_2))


def first_dark_time(delta_e, potential_1, potential_2, hbar):
    """First T at which |cos(dE (N1 - N2) T / (2 hbar))| = 0, with N_i = 1 + potential_i."""
    return np.pi * hbar / (delta_e * abs(potential_1 - potential_2))


# --- Part 2: packets in (k, m) ---------------------------------------------------------------------


def gauss_hermite_2d(center, covariance, order=40):
    """Nodes and weights of the Gaussian density with the given mean and covariance (weights sum to one)."""
    nodes, weights = np.polynomial.hermite_e.hermegauss(order)
    weights = weights / weights.sum()
    chol = np.linalg.cholesky(covariance)
    z = np.array([(a, b) for a in nodes for b in nodes])
    w = np.array([wa * wb for wa in weights for wb in weights])
    return np.asarray(center) + z @ chol.T, w


def growth_matrix(gradient, center, sigma_matrix, order=40):
    """Cov of grad(omega) over the density |a|^2 = N(center, Sigma); equal to (C(t) - C(0)) / t^2 exactly.

    The covariance of the position-space density of (x, s) at time t is C(t) = Sigma^-1/4 + t^2 Cov(grad omega)
    when a is the real Gaussian exp(-(1/4) d^T Sigma^-1 d); the derivation is in proofs/D1-099.md.
    """
    pts, w = gauss_hermite_2d(center, sigma_matrix, order)
    g = np.array([gradient(k, m) for k, m in pts])
    mean = w @ g
    d = g - mean
    return (d * w[:, None]).T @ d


def packet_density(omega, center, sigma_matrix, t, kgrid, mgrid, xgrid, sgrid):
    """|psi(x, s, t)|^2 on a grid, psi = sum a(k, m) exp(i (k x + m s - omega t)), a = exp(-(1/4) d^T Sigma^-1 d).

    Direct quadrature on the (k, m) grid, no expansion of omega. Returns an array of shape (len(xgrid), len(sgrid)).
    """
    kk, mm = np.meshgrid(kgrid, mgrid, indexing="ij")
    d = np.stack([kk - center[0], mm - center[1]], axis=-1)
    inv = np.linalg.inv(sigma_matrix)
    a = np.exp(-0.25 * np.einsum("...i,ij,...j->...", d, inv, d))
    amp = a * np.exp(-1j * omega(kk, mm) * t)
    ex = np.exp(1j * np.outer(xgrid, kgrid))  # (x, k)
    es = np.exp(1j * np.outer(mgrid, sgrid))  # (m, s)
    psi = ex @ amp @ es
    return np.abs(psi) ** 2


def density_moments(density, xgrid, sgrid):
    """Mean and covariance of (x, s) under a gridded density."""
    xx, ss = np.meshgrid(xgrid, sgrid, indexing="ij")
    w = density / density.sum()
    mean = np.array([(w * xx).sum(), (w * ss).sum()])
    dx, ds = xx - mean[0], ss - mean[1]
    cov = np.array([[(w * dx * dx).sum(), (w * dx * ds).sum()], [(w * dx * ds).sum(), (w * ds * ds).sum()]])
    return mean, cov


def hessian_determinant_walk():
    """det H of omega = arccos(cos k cos m): closed form and its series for small k, m."""
    k, m = sp.symbols("k m", real=True)
    omega = sp.acos(sp.cos(k) * sp.cos(m))
    hess = sp.hessian(omega, (k, m))
    det = sp.simplify(hess.det())
    return det, k, m


def two_level_overlap(delta, ds_value):
    """|<psi(s1)|psi(s2)>| for (|m0 - Delta/2> + |m0 + Delta/2>)/sqrt 2 translated by ds = s2 - s1 in carried time."""
    m_levels = np.array([-delta / 2, delta / 2])
    a = np.ones(2) / np.sqrt(2)
    b = np.exp(1j * m_levels * ds_value) / np.sqrt(2)
    return abs(np.vdot(a, b))
