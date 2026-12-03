"""Numerical steps of proofs/D1-121.md and proofs/D1-122.md (issue #7, WP8).

D1-121 (theta = 0): the shift U = S has a position-type time operator T1 = sigma_z tensor position with
U^dagger T1 U = T1 + 1 exactly; the arrival tick at a fully absorbing site is the site minus the initial
position, so the arrival distribution is the shifted initial position distribution (to 1e-12 here).

D1-122 (theta in (0, pi/2)): a self-adjoint T with the covariance U^dagger exp(isT) U = exp(is) exp(isT)
would force sigma(U) to be the whole circle; the walk has a gap of width 2 theta around 1. The tests check
the gap on a Bloch grid and that the position candidate T1 is not covariant for theta > 0.

Convention (src/hrcm/dispersion.py, paradoxes/P01/protocol.md): U = S C(theta), C = cos(theta) I - i sin(theta) X,
u moves one site to the right and d one site to the left.
"""

import numpy as np

RNG = np.random.default_rng(20261203)


def coin(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -1j * s], [-1j * s, c]])


def step(psi, theta):
    """U psi: coin on every site, then u moves right and d moves left (open boundary, zeros outside)."""
    c = coin(theta)
    phi = psi @ c.T  # phi[x] = C psi[x]
    out = np.zeros_like(phi)
    out[1:, 0] = phi[:-1, 0]  # u_x <- u_{x-1}
    out[:-1, 1] = phi[1:, 1]  # d_x <- d_{x+1}
    return out


def step_dagger(psi, theta):
    """U^dagger psi: shifts back, then the adjoint coin."""
    phi = np.zeros_like(psi)
    phi[:-1, 0] = psi[1:, 0]
    phi[1:, 1] = psi[:-1, 1]
    return phi @ coin(theta).conj()  # C^dagger applied to each site


def position(n_sites):
    return np.arange(n_sites) - n_sites // 2


def t1(psi, n_sites):
    x = position(n_sites)
    return np.stack([x * psi[:, 0], -x * psi[:, 1]], axis=1)


def random_state(n_sites, lo, hi, rng=RNG):
    psi = np.zeros((n_sites, 2), dtype=complex)
    psi[lo:hi] = rng.normal(size=(hi - lo, 2)) + 1j * rng.normal(size=(hi - lo, 2))
    return psi / np.linalg.norm(psi)


# ---------------------------------------------------------------- D1-121: theta = 0, sharp arrival

def test_d1_121_covariance_of_the_position_time_operator_at_theta_zero():
    n = 100
    worst = 0.0
    for seed in range(4):
        psi = random_state(n, 20, 60, np.random.default_rng(seed))
        lhs = step_dagger(t1(step(psi, 0.0), n), 0.0)  # U^dagger T1 U psi
        rhs = t1(psi, n) + psi  # (T1 + 1) psi
        worst = max(worst, np.max(np.abs(lhs - rhs)))
    assert worst < 1e-12, worst


def test_d1_121_the_sign_is_plus_one_and_minus_one_fails():
    n = 100
    psi = random_state(n, 20, 60)
    lhs = step_dagger(t1(step(psi, 0.0), n), 0.0)
    assert np.max(np.abs(lhs - (t1(psi, n) - psi))) > 0.5


def test_d1_121_arrival_tick_is_the_site_minus_the_initial_position():
    """A fully absorbing detector at site d absorbs at tick k the amplitude that reaches d at tick k.
    Then Pi_k = |psi0_u(d - k)|^2 exactly (test to 1e-12)."""
    n, d = 100, 80
    psi0 = random_state(n, 10, 40)  # right-movers only: support left of the detector
    psi = psi0.copy()
    worst = 0.0
    total = 0.0
    for k in range(1, 71):  # the leftmost right-mover (site 10) reaches the detector at tick 70
        psi = step(psi, 0.0)
        pi_k = float(np.sum(np.abs(psi[d]) ** 2))
        psi[d] = 0.0  # fully absorbing site
        total += pi_k
        expected = float(np.abs(psi0[d - k, 0]) ** 2) if d - k >= 0 else 0.0
        worst = max(worst, abs(pi_k - expected))
    assert worst < 1e-12, worst
    assert abs(total - float(np.sum(np.abs(psi0[:, 0]) ** 2))) < 1e-12


# ---------------------------------------------------------------- D1-122: theta > 0, no covariant T

def bloch_matrix(k, theta):
    """U(k) = diag(e^{-ik}, e^{ik}) C(theta) for psi_x = e^{ikx} chi."""
    return np.diag([np.exp(-1j * k), np.exp(1j * k)]) @ coin(theta)


def test_d1_122_spectrum_of_the_walk_has_a_gap_of_width_two_theta_at_one():
    for theta in (0.3, 0.7, 1.2):
        ks = 2 * np.pi * np.arange(300) / 300
        dist = min(
            np.min(np.abs(np.linalg.eigvals(bloch_matrix(k, theta)) - 1.0)) for k in ks
        )
        assert abs(dist - 2 * np.sin(theta / 2)) < 1e-12, (theta, dist)
        assert dist > 0


def test_d1_122_eigenphases_satisfy_the_dispersion_relation():
    theta = 0.5
    for k in np.linspace(-np.pi, np.pi, 41):
        eig = np.linalg.eigvals(bloch_matrix(k, theta))
        omegas = np.sort(np.abs(np.angle(eig)))
        assert np.allclose(np.cos(omegas), np.abs(np.cos(k) * np.cos(theta)), atol=1e-12) or np.allclose(
            np.cos(omegas[0]), np.cos(k) * np.cos(theta), atol=1e-12
        )
        assert np.min(np.abs(eig - 1)) >= 2 * np.sin(theta / 2) - 1e-12


def test_d1_122_position_candidate_is_not_covariant_for_theta_positive():
    """The candidate of D1-121 is not a time operator of the walk with theta > 0."""
    n = 100
    psi = random_state(n, 20, 60)
    for theta in (0.3, 0.7):
        lhs = step_dagger(t1(step(psi, theta), n), theta)
        residual = np.max(np.abs(lhs - (t1(psi, n) + psi)))
        assert residual > 0.1, (theta, residual)


def test_d1_122_arrival_distribution_is_not_sharp_for_theta_positive():
    """With theta > 0 the detector arrival distribution is not the shifted initial distribution."""
    n, d, theta = 100, 80, 0.3
    psi0 = random_state(n, 10, 40)
    psi = psi0.copy()
    worst = 0.0
    for k in range(1, 46):
        psi = step(psi, theta)
        pi_k = float(np.sum(np.abs(psi[d]) ** 2))
        psi[d] = 0.0
        expected = float(np.abs(psi0[d - k, 0]) ** 2) if d - k >= 0 else 0.0
        worst = max(worst, abs(pi_k - expected))
    assert worst > 1e-3, worst
