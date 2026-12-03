"""Numerical steps of proofs/D1-120.md: the sum rule of the walk barrier, T tau^T + R tau^R = N.

The identity (K) of the proof is

    conj(t) dt/dl + conj(r) dr/dl = sum over the barrier of psi^+ (M^+ dM/dl) psi,   M_x = P_x C_x,

so that for l = V (potential) the right side is -i N_D and for l = theta (mass) it is -i N_S, with
N_D = sum psi^+ psi and N_S = sum psi^+ X psi over the barrier sites. The tests check it at 40
digits with a fourth-order stencil. The solver is a copy of paradoxes/P01/replication.scatter
that takes one theta_x and one V_x for every barrier site, so that barriers that are neither
uniform nor symmetric are covered. Checked against the library solver on a uniform barrier.
"""

import mpmath as mp
import pytest

from paradoxes.P01 import replication as rep

mp.mp.dps = 40
I = mp.mpc(0, 1)
H = mp.mpf("1e-6")


def scatter_gen(omega, theta0, thetas, vs):
    """Copy of rep.scatter with theta_x and V_x given site by site on the barrier."""
    omega, theta0 = mp.mpf(omega), mp.mpf(theta0)
    thetas = [mp.mpf(a) for a in thetas]
    vs = [mp.mpf(a) for a in vs]
    L = len(thetas)
    k, (ru, rd), (lu, ld) = rep.outside(omega, theta0)
    xl, xr = -2, L + 1
    ew = mp.e ** (-I * omega)

    def col(x, comp):
        return 2 * (x - xl) + comp

    def local(x):
        if 0 <= x < L:
            th, ph = thetas[x], mp.e ** (-I * vs[x])
        else:
            th, ph = theta0, mp.mpf(1)
        return mp.cos(th), mp.sin(th), ph

    det = ru * ld - rd * lu
    inv0 = (ld / det, -lu / det)
    rows, rhs = [{col(xl, 0): inv0[0], col(xl, 1): inv0[1]}], [mp.e ** (I * k * xl)]
    for x in range(xl, xr):
        c, s, ph = local(x + 1)
        rows.append({col(x, 1): ew, col(x + 1, 0): I * ph * s, col(x + 1, 1): -ph * c})
        rhs.append(mp.mpf(0))
        c, s, ph = local(x)
        rows.append({col(x + 1, 0): ew, col(x, 0): -ph * c, col(x, 1): I * ph * s})
        rhs.append(mp.mpf(0))
    rows.append({col(xr, 1): mp.mpf(1), col(xr, 0): -rd / ru})
    rhs.append(mp.mpf(0))
    sol = rep._solve(rows, rhs)
    psi = {x: (sol[col(x, 0)], sol[col(x, 1)]) for x in range(xl, xr + 1)}
    t = psi[xr][0] * mp.e ** (-I * k * (xr - L)) / ru
    inv1 = (-rd / det, ru / det)
    r = (inv1[0] * psi[xl][0] + inv1[1] * psi[xl][1]) * mp.e ** (I * k * xl)
    return t, r, [psi[x] for x in range(0, L)]


def dwell_sums(psi, weights):
    """N_D = sum w psi^+ psi and N_S = sum w psi^+ X psi over the barrier sites."""
    nd = sum(w * (abs(u) ** 2 + abs(d) ** 2) for w, (u, d) in zip(weights, psi))
    ns = sum(w * 2 * mp.re(mp.conj(u) * d) for w, (u, d) in zip(weights, psi))
    return nd, ns


def derivative(omega, theta0, thetas, vs, weights, kind):
    """(dt/dl, dr/dl) by a fourth-order central difference; l shifts V_x (kind V) or theta_x (TH)
    on every barrier site by l times its weight."""

    def f(lam):
        if kind == "V":
            t, r, _ = scatter_gen(omega, theta0, thetas, [v + lam * w for v, w in zip(vs, weights)])
        else:
            t, r, _ = scatter_gen(omega, theta0, [a + lam * w for a, w in zip(thetas, weights)], vs)
        return t, r

    p1, m1, p2, m2 = f(H), f(-H), f(2 * H), f(-2 * H)
    return [(8 * (a - b) - (c - d)) / (12 * H) for a, b, c, d in zip(p1, m1, p2, m2)]


def sum_rule_residuals(omega, theta0, thetas, vs, weights, kind):
    """Residual of the complex identity (K) and of its imaginary part (the sum rule)."""
    t, r, psi = scatter_gen(omega, theta0, thetas, vs)
    nd, ns = dwell_sums(psi, weights)
    n = nd if kind == "V" else ns
    dt, dr = derivative(omega, theta0, thetas, vs, weights, kind)
    complex_residual = abs(mp.conj(t) * dt + mp.conj(r) * dr + I * n)
    tau_t, tau_r = -mp.im(dt / t), -mp.im(dr / r)
    sum_rule = abs(abs(t) ** 2 * tau_t + abs(r) ** 2 * tau_r - n)
    return complex_residual, sum_rule


UNIFORM = [(0.1, 0.5, 4, 0.5), (0.2, 0.8, 3, 0.75), (0.1, 0.3, 1, 0.5), (0.1, 0.5, 8, 0.25)]
GENERAL = [
    # label, omega, theta0, thetas, vs, weights
    ("non-uniform theta", 0.2, 0.1, [0.5, 0.9, 0.3, 0.7], [0, 0, 0, 0], [1, 1, 1, 1]),
    ("non-uniform theta and background potential", 0.2, 0.1, [0.5, 0.9, 0.3, 0.7], [0.3, -0.2, 0.5, 0.1], [1, 1, 1, 1]),
    ("weighted direction", 0.2, 0.1, [0.5, 0.9, 0.3, 0.7], [0.3, -0.2, 0.5, 0.1], [1, 0.3, -0.5, 2]),
    ("asymmetric barrier of three sites", 0.35, 0.2, [0.2, 0.8, 0.5], [0, 0, 0], [1, 1, 1]),
    ("one-site well inside the barrier", 0.3, 0.1, [0.6, 0.02, 0.7], [0, 0.4, 0], [1, 1, 1]),
    ("omega above the barrier", 0.8, 0.1, [0.5, 0.5, 0.4, 0.5, 0.6], [0] * 5, [1] * 5),
    ("one site varied alone", 0.2, 0.1, [0.5, 0.9, 0.3, 0.7], [0, 0, 0, 0], [0, 0, 1, 0]),
]


def test_general_solver_reproduces_the_library_on_a_uniform_barrier():
    for theta0, thetab, L, f in UNIFORM:
        omega = mp.mpf(theta0) + mp.mpf(f) * (mp.mpf(thetab) - mp.mpf(theta0))
        t1, r1, psi1 = rep.scatter(omega, theta0, thetab, L)
        t2, r2, psi2 = scatter_gen(omega, theta0, [thetab] * L, [0] * L)
        assert max(abs(t1 - t2), abs(r1 - r2)) < 1e-30
        assert max(abs(a - b) for p, q in zip(psi1, psi2) for a, b in zip(p, q)) < 1e-30


@pytest.mark.parametrize("kind", ["V", "TH"])
def test_sum_rule_on_the_uniform_barriers(kind):
    for theta0, thetab, L, f in UNIFORM:
        omega = mp.mpf(theta0) + mp.mpf(f) * (mp.mpf(thetab) - mp.mpf(theta0))
        complex_residual, sum_rule = sum_rule_residuals(omega, theta0, [thetab] * L, [0] * L, [1] * L, kind)
        assert complex_residual < 1e-18 and sum_rule < 1e-18, (theta0, thetab, L, f, kind)


@pytest.mark.parametrize("kind", ["V", "TH"])
def test_sum_rule_needs_neither_symmetry_nor_uniformity(kind):
    for label, omega, theta0, thetas, vs, weights in GENERAL:
        complex_residual, sum_rule = sum_rule_residuals(omega, theta0, thetas, vs, weights, kind)
        assert complex_residual < 1e-18 and sum_rule < 1e-18, (label, kind)


def test_flux_is_conserved_for_every_barrier():
    for label, omega, theta0, thetas, vs, weights in GENERAL:
        t, r, _ = scatter_gen(omega, theta0, thetas, vs)
        assert abs(abs(t) ** 2 + abs(r) ** 2 - 1) < 1e-30, label


# ---------------------------------------------------------------------------------------------
# Steps S1 to S3 of proofs/D1-120.md: the weight, the opaque limit and the mirror lemma.
# ---------------------------------------------------------------------------------------------
def chi_dec(omega, thetab):
    """Unit-norm decaying eigenvector of the uniform walk at k = i kappa, with u = i s e^{-ik}, d = c e^{-ik} - e^{-i omega}."""
    omega, thetab = mp.mpf(omega), mp.mpf(thetab)
    kappa = mp.acosh(mp.cos(omega) / mp.cos(thetab))
    a = mp.e**kappa
    u = I * mp.sin(thetab) * a
    d = mp.cos(thetab) * a - mp.e ** (-I * omega)
    norm = mp.sqrt(abs(u) ** 2 + abs(d) ** 2)
    return kappa, (u / norm, d / norm)


def bulk_residual(chi, k, thetab, omega):
    """Residual of D(k) C(theta) chi = exp(-i omega) chi with D(k) = diag(e^{-ik}, e^{ik})."""
    u, d = chi
    c, s = mp.cos(thetab), mp.sin(thetab)
    lam = mp.e ** (-I * omega)
    return max(
        abs(mp.e ** (-I * k) * (c * u - I * s * d) - lam * u),
        abs(mp.e ** (I * k) * (-I * s * u + c * d) - lam * d),
    )


def weight(chi):
    u, d = chi
    return 2 * mp.re(mp.conj(u) * d) / (abs(u) ** 2 + abs(d) ** 2)


S1_PAIRS = [(0.2, 0.5), (0.3, 0.5), (0.65, 0.8), (0.15, 0.3), (0.4, 0.9)]


def test_s1_weight_of_the_decaying_and_the_growing_mode_and_its_inverse_in_the_dispersion():
    for omega, thetab in S1_PAIRS:
        omega, thetab = mp.mpf(omega), mp.mpf(thetab)
        kappa, chi = chi_dec(omega, thetab)
        xchi = (chi[1], chi[0])
        w = mp.tan(omega) / mp.tan(thetab)
        assert bulk_residual(chi, I * kappa, thetab, omega) < 1e-35
        assert bulk_residual(xchi, -I * kappa, thetab, omega) < 1e-35  # X chi is the growing mode
        assert abs(weight(chi) - w) < 1e-35 and abs(weight(xchi) - w) < 1e-35
        assert abs(rep.evanescent_weight(omega, thetab)[0] - w) < 1e-30
        # bi-orthogonal norm xi^+ chi with xi = X chi is w chi^+ chi
        bi = mp.conj(xchi[0]) * chi[0] + mp.conj(xchi[1]) * chi[1]
        assert abs(bi - w) < 1e-35
        # the rate d omega / d theta at fixed k = i kappa is the inverse of the weight
        rate = mp.cosh(kappa) * mp.sin(thetab) / mp.sin(omega)
        assert abs(rate - 1 / w) < 1e-35 and abs(rate - mp.tan(thetab) / mp.tan(omega)) < 1e-35
        assert w < 1 < 1 / w


def left_eigenvector_residual(omega, thetab):
    """M(k)^+ xi = conj(lambda) xi for xi = X chi at k = i kappa (D is not unitary there)."""
    kappa, chi = chi_dec(omega, thetab)
    k = I * kappa
    c, s = mp.cos(thetab), mp.sin(thetab)
    m = mp.matrix([[mp.e ** (-I * k) * c, -I * s * mp.e ** (-I * k)], [-I * s * mp.e ** (I * k), c * mp.e ** (I * k)]])
    xi = mp.matrix([chi[1], chi[0]])
    lhs = m.H * xi
    return max(abs(lhs[i] - mp.conj(mp.e ** (-I * mp.mpf(omega))) * xi[i]) for i in range(2))


def test_s1_the_left_eigenvector_of_the_decaying_mode_is_the_growing_mode():
    for omega, thetab in S1_PAIRS:
        assert left_eigenvector_residual(omega, thetab) < 1e-35


S2_SETS = [(0.1, 0.5, 0.5), (0.2, 0.8, 0.25), (0.2, 0.5, 0.5), (0.1, 0.8, 0.75)]


def split_mode(psi_site, chi):
    """Coefficients (alpha, beta) of psi_site = alpha chi + beta X chi."""
    m = mp.matrix([[chi[0], chi[1]], [chi[1], chi[0]]])
    sol = mp.lu_solve(m, mp.matrix([psi_site[0], psi_site[1]]))
    return sol[0], sol[1]


def test_s2_ratio_of_scalar_dwell_to_dwell_is_exact_and_tends_to_the_weight():
    for theta0, thetab, f in S2_SETS:
        omega = mp.mpf(theta0) + mp.mpf(f) * (mp.mpf(thetab) - mp.mpf(theta0))
        kappa, chi = chi_dec(omega, thetab)
        w = mp.tan(omega) / mp.tan(thetab)
        eta = None
        for L in (4, 9, 14):
            t, _, psi = scatter_gen(omega, theta0, [thetab] * L, [0] * L)
            # the barrier solution is exactly A e^{-kappa x} chi + B e^{-kappa (L-1-x)} X chi
            alpha0, beta0 = split_mode(psi[0], chi)
            a_coef = alpha0
            b_coef = beta0 * mp.e ** (kappa * (L - 1))
            for x in range(L):
                fit = (
                    a_coef * mp.e ** (-kappa * x) * mp.matrix(chi)
                    + b_coef * mp.e ** (-kappa * (L - 1 - x)) * mp.matrix([chi[1], chi[0]])
                )
                assert max(abs(fit[0] - psi[x][0]), abs(fit[1] - psi[x][1])) < 1e-30
            # the right end fixes psi_{L-1} = t * eta with eta independent of L
            this_eta = [psi[L - 1][0] / t, psi[L - 1][1] / t]
            if eta is None:
                eta = this_eta
            assert max(abs(this_eta[0] - eta[0]), abs(this_eta[1] - eta[1])) < 1e-25
            alpha, beta = split_mode(eta, chi)
            # exact formula for the ratio
            nd, ns = dwell_sums(psi, [1] * L)
            g = (1 - mp.e ** (-2 * kappa * L)) / (1 - mp.e ** (-2 * kappa))
            eps = 2 * L * mp.re(mp.conj(a_coef) * b_coef) * mp.e ** (-kappa * (L - 1)) / ((abs(a_coef) ** 2 + abs(b_coef) ** 2) * g)
            assert abs(ns / nd - (w + eps) / (1 + w * eps)) < 1e-30
            assert abs(eps) <= 1
            # rigorous bound with the L-free numbers alpha, beta
            bound = (1 + abs(w)) * 2 * L * abs(beta / alpha) * mp.e ** (-2 * kappa * (L - 1))
            assert abs(ns / nd - w) <= bound
        # leading coefficient
        cinf = 2 * (1 - w**2) * (mp.e ** (2 * kappa) - 1) * mp.re(beta / alpha)
        L = 22
        _, _, psi = scatter_gen(omega, theta0, [thetab] * L, [0] * L)
        nd, ns = dwell_sums(psi, [1] * L)
        scaled = (ns / nd - w) / (L * mp.e ** (-2 * kappa * L))
        assert abs(scaled - cinf) < 2e-3 * max(1, abs(cinf)), (theta0, thetab, f, scaled, cinf)


def test_s2_the_ratio_of_the_two_clocks_is_the_ratio_of_the_two_dwells_and_the_weight():
    for theta0, thetab, L, f in [(0.1, 0.5, 4, 0.5), (0.2, 0.8, 3, 0.75), (0.1, 0.5, 8, 0.25), (0.1, 0.5, 16, 0.5)]:
        c = rep.clocks(theta0, thetab, L, f)
        assert abs(c["tau_th"] / c["tau_y"] - c["tau_S"] / c["tau_D"]) < 1e-9
    c = rep.clocks(0.1, 0.5, 32, 0.5)
    assert abs(c["tau_th"] / c["tau_y"] - mp.tan(c["omega"]) / mp.tan(mp.mpf("0.5"))) < 1e-7


def mirror_quantities(omega, theta0, thetas, vs):
    t, r, _ = scatter_gen(omega, theta0, thetas, vs)
    return t, r, mp.re(t * mp.conj(r)) / (abs(t) * abs(r))


def test_s3_mirror_symmetric_barrier_has_transmission_and_reflection_phases_locked():
    mirror = [(0.1, 0.2, 0.5, 4, 0.0), (0.1, 0.2, 0.8, 4, 0.3), (0.1, 0.2, 0.8, 3, -0.2), (0.1, 0.2, 0.5, 8, 0.0)]
    for theta0, omega_or_f, thetab, L, v in mirror:
        omega = mp.mpf(theta0) + (mp.mpf(thetab) - mp.mpf(theta0)) * mp.mpf("0.5")
        _, _, cosine = mirror_quantities(omega, theta0, [thetab] * L, [v] * L)
        assert abs(cosine) < 1e-30  # Re(t conj r) = 0
    # symmetric but not uniform: the lemma needs mirror symmetry only
    sym_thetas, sym_vs = [0.5, 0.9, 0.9, 0.5], [0.2, 0.0, 0.0, 0.2]
    _, _, cosine = mirror_quantities(0.2, 0.1, sym_thetas, sym_vs)
    assert abs(cosine) < 1e-30
    sym5 = [0.4, 0.7, 0.9, 0.7, 0.4]
    _, _, cosine = mirror_quantities(0.2, 0.1, sym5, [0] * 5)
    assert abs(cosine) < 1e-30


def test_s3_without_the_mirror_symmetry_the_phases_are_not_locked():
    _, _, cosine = mirror_quantities(0.2, 0.1, [0.5, 0.9, 0.3, 0.7], [0, 0, 0, 0])
    assert abs(cosine) > 1e-2
    # and then the transmission and reflection times differ
    omega, theta0, thetas, vs, ones = 0.2, 0.1, [0.5, 0.9, 0.3, 0.7], [0] * 4, [1] * 4
    t, r, _ = scatter_gen(omega, theta0, thetas, vs)
    dt, dr = derivative(omega, theta0, thetas, vs, ones, "V")
    assert abs(mp.im(dt / t) - mp.im(dr / r)) > 1e-3


def test_s3_derivatives_of_the_two_phases_agree_for_the_uniform_barrier():
    for theta0, thetab, L, f in UNIFORM:
        omega = mp.mpf(theta0) + mp.mpf(f) * (mp.mpf(thetab) - mp.mpf(theta0))
        for kind in ("V", "TH"):
            t, r, _ = scatter_gen(omega, theta0, [thetab] * L, [0] * L)
            dt, dr = derivative(omega, theta0, [thetab] * L, [0] * L, [1] * L, kind)
            # the fourth-order stencil with h = 1e-6 has truncation error of order 1e-22, so the
            # tolerance is the one of the other derivative tests of this file
            assert abs(mp.im(dt / t) - mp.im(dr / r)) < 1e-18, (theta0, thetab, L, f, kind)
    # with the lemma, the clocks of the transmitted wave are the dwell sums themselves
    for theta0, thetab, L, f in UNIFORM:
        c = rep.clocks(theta0, thetab, L, f)
        assert abs(c["tau_y"] - c["tau_D"]) < 1e-9 and abs(c["tau_th"] - c["tau_S"]) < 1e-9


def test_the_original_float_model_agrees_with_the_dwell_sums_to_1e_9():
    """paradoxes/P01/model.py is the original implementation (float64, central differences)."""
    import numpy as np

    from paradoxes.P01 import model

    cases = [(0.1, 0.5, 4, 0.5), (0.2, 0.8, 3, 0.75), (0.1, 0.3, 1, 0.5), (0.1, 0.5, 8, 0.25), (0.2, 0.5, 6, 0.5), (0.1, 0.8, 5, 0.25)]
    for theta0, thetab, L, f in cases:
        c = model.clocks(model.case_omega(theta0, thetab, f), theta0, thetab, L)
        assert abs(c["tau_y"] - c["tau_D"]) < 1e-9, (theta0, thetab, L, f)
        assert abs(c["tau_theta"] - c["tau_S"]) < 1e-9, (theta0, thetab, L, f)
        # the same dwell sums from the 40-digit solver
        omega = mp.mpf(model.case_omega(theta0, thetab, f))
        _, _, psi = scatter_gen(omega, theta0, [thetab] * L, [0] * L)
        nd, ns = dwell_sums(psi, [1] * L)
        assert abs(float(nd) - float(np.real(c["tau_D"]))) < 1e-9 and abs(float(ns) - float(np.real(c["tau_S"]))) < 1e-9
