import numpy as np

from hrcm.ranged_pair_continuum import (
    bracket_level,
    curvature,
    curvature_uncertainty,
    expand_state,
    exterior,
    shoot,
)


def _free_symbol(p, k):
    flip = np.array([[0, 1], [1, 0]])
    return (
        np.diag([p, 2*k, -2*k, -p])
        + 0.2 * np.kron(flip, np.eye(2))
        + 0.4 * np.kron(np.eye(2), flip)
    )


def test_exterior_solves_full_four_channel_dispersion():
    p, e = 0.073, 0.48
    beta, kappa, omega = exterior(e, p)
    for sign in (-1, 1):
        x = expand_state(e, p, sign*beta, 0., 0.)
        assert np.linalg.norm(_free_symbol(p, omega+1j*sign*kappa) @ x - e*x) < 1e-10
    k = 0.17
    def single(a, s):
        return np.hypot(a, p/2+s*k)
    a, b = single(.2, 1), single(.4, -1)
    np.testing.assert_allclose(
        np.linalg.eigvalsh(_free_symbol(p, k)), sorted([a+b, a-b, -a+b, -a-b]),
        rtol=0, atol=1e-12,
    )


def test_matching_residual_and_isolation_on_small_control():
    p, radius = 0.03, 2.0
    band = (np.hypot(.2, p), np.hypot(.6, p))
    lo, hi, f_lo, f_hi = bracket_level(p, radius, 1e-12, 1e-14, 0, band)
    assert f_lo < 0 < f_hi and hi-lo <= 1e-14
    assert abs(shoot((lo+hi)/2, p, radius, 1e-12)) < 1e-10
    assert -np.pi < shoot(band[0], p, radius, 1e-12) < 0
    assert 0 < shoot(band[1], p, radius, 1e-12) < np.pi


def test_momentum_curvature_stencil_and_error_amplification():
    h = .01
    energies = {i*h: .6 + (i*h)**2 + (i*h)**4 for i in range(-2, 3)}
    assert abs(curvature(energies, h) - 2) < 1e-11
    assert np.isclose(curvature_uncertainty({x: 1e-12 for x in energies}, h),
                      64e-12 / (12*h*h))
