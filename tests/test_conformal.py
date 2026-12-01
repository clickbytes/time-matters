"""Change of units and its limits (D3-001 to D3-006)."""

import pytest
import sympy as sp

from hrcm import conformal, reference
from hrcm.constants import ARCSEC, C, GM_SUN, R_SUN
from hrcm.symbolic import christoffel

t, r, theta, phi, m = sp.symbols("t r theta phi m", positive=True)
COORDS = (t, r, theta, phi)
F = 1 - 2 * m / r
SCHWARZSCHILD = sp.diag(-F, 1 / F, r**2, r**2 * sp.sin(theta) ** 2)
LAPSE = sp.sqrt(F)
SPATIAL = sp.diag(1 / F, r**2, r**2 * sp.sin(theta) ** 2)
MU_SUN = GM_SUN / (C**2 * R_SUN)


def is_zero(tensor):
    return all(sp.simplify(c) == 0 for c in conformal.components(tensor))


def test_cycle_counts_do_not_depend_on_the_units():
    """D3-001: g -> Omega^2 g with nu -> nu / Omega changes no count of cycles."""
    omega = sp.Function("Omega", positive=True)(t, r, theta, phi)
    nu = sp.symbols("nu", positive=True)
    velocity = sp.symbols("v_r v_theta v_phi", real=True)
    original = conformal.cycle_rate_squared(SCHWARZSCHILD, velocity, nu)
    rescaled = conformal.cycle_rate_squared(omega**2 * SCHWARZSCHILD, velocity, nu / omega)
    assert sp.simplify(original - rescaled) == 0
    # with Omega = 1/N a static clock ticks at coordinate time and carries the dilation in its frequency
    static = conformal.cycle_rate_squared(SCHWARZSCHILD / F, (0, 0, 0), nu * LAPSE)
    assert sp.simplify(static - nu**2 * F) == 0


def test_free_fall_is_the_gradient_of_the_mass_scale():
    """D3-002: the acceleration of a body at rest is -c^2 N^2 h^ab d_b ln N."""
    acceleration = conformal.mass_gradient_acceleration(LAPSE, SPATIAL, (r, theta, phi))
    gamma = christoffel(SCHWARZSCHILD, COORDS)
    for a in range(3):
        assert sp.simplify(acceleration[a] + gamma[a + 1][0][0]) == 0


def test_uniform_time_leaves_the_optical_geometry():
    """D3-002: after the rescaling the time coefficient is constant and space is the optical metric."""
    rescaled = (SCHWARZSCHILD / F).applyfunc(sp.simplify)
    assert rescaled[0, 0] == -1
    optical = conformal.optical_metric(LAPSE, SPATIAL)
    assert (rescaled[1:, 1:] - optical).applyfunc(sp.simplify) == sp.zeros(3, 3)
    # a circle is a light ray of the optical metric where its circumference radius is extremal: r = 3m
    assert sp.solve(sp.diff(optical[1, 1], r), r) == [3 * m]


def test_full_deflection_in_the_uniform_time_description():
    """D3-002: light bending is carried entirely by the optical geometry, and it is the full value."""
    angle = conformal.deflection_angle(conformal.schwarzschild_dlog_index(MU_SUN))
    assert angle / ARCSEC == pytest.approx(1.751, abs=1e-3)
    assert angle == pytest.approx(reference.light_deflection(GM_SUN, R_SUN), rel=1e-5)


def test_weyl_tensor_is_unchanged_by_the_rescaling():
    """D3-003: the curvature of the Schwarzschild exterior cannot be rescaled away."""
    original = conformal.weyl(SCHWARZSCHILD, COORDS)
    rescaled = conformal.weyl((SCHWARZSCHILD / F).applyfunc(sp.simplify), COORDS)
    differences = [a - b for a, b in zip(conformal.components(original), conformal.components(rescaled))]
    assert all(sp.simplify(d) == 0 for d in differences)
    assert sum(c != 0 for c in conformal.components(original)) == 24
    assert sp.simplify(original[0][1][0][1] - 2 * m / (r**2 * (r - 2 * m))) == 0


def test_flat_geometry_with_a_matter_scale_bends_no_light():
    """D3-003: a conformally flat spacetime has no Weyl tensor and a flat optical metric."""
    omega = sp.Function("Omega", positive=True)(r)
    minkowski = sp.diag(-1, 1, r**2, r**2 * sp.sin(theta) ** 2)
    assert is_zero(conformal.weyl(omega**2 * minkowski, COORDS))
    assert conformal.optical_metric(omega, omega**2 * sp.eye(3)) == sp.eye(3)
    assert conformal.deflection_angle(conformal.ppn_dlog_index(MU_SUN, -1)) == 0


@pytest.mark.parametrize("gamma, arcsec", [(1, 1.751), (0, 0.876), (-1, 0.0)])
def test_deflection_of_single_scalar_descriptions(gamma, arcsec):
    """D3-004: deflection is (1 + gamma) 2 GM / (c^2 b)."""
    angle = conformal.deflection_angle(conformal.ppn_dlog_index(MU_SUN, gamma))
    assert angle / ARCSEC == pytest.approx(arcsec, abs=1e-3)
    assert angle == pytest.approx((1 + gamma) * 2 * MU_SUN, rel=1e-5, abs=1e-15)


def test_sagnac_one_form():
    """D3-005: the Sagnac delay comes from g_0i / g_00, which no rescaling changes."""
    c, w = sp.symbols("c omega", positive=True)
    rotating = sp.Matrix([[-(c**2 - w**2 * r**2), 0, w * r**2], [0, 1, 0], [w * r**2, 0, r**2]])  # (t, r, phi)
    one_form = conformal.sagnac_one_form(rotating)
    delay = 2 * sp.integrate(-one_form[1], (phi, 0, 2 * sp.pi))
    assert sp.simplify(delay - 4 * sp.pi * w * r**2 / (c**2 - w**2 * r**2)) == 0
    assert sp.limit(delay / (4 * sp.pi * r**2 * w / c**2), w, 0) == 1  # 4 A omega / c^2 for a slow ring
    scale = sp.Function("Omega", positive=True)(t, r, phi)
    assert conformal.sagnac_one_form(scale**2 * rotating) == one_form
    assert conformal.sagnac_one_form(SCHWARZSCHILD) == [0, 0, 0]


def test_only_differences_between_kinds_of_matter_are_observable():
    """D3-008: clocks of two kinds, compared on the spot, differ by N^(beta_A - beta_B) in every description."""
    lapse, nu_a, nu_b = sp.symbols("N nu_A nu_B", positive=True)
    beta_a, beta_b, beta = sp.symbols("beta_A beta_B beta", real=True)
    omega = sp.symbols("Omega", positive=True)
    rate_a = conformal.species_clock_rate(nu_a, lapse, beta_a)
    rate_b = conformal.species_clock_rate(nu_b, lapse, beta_b)
    ratio = sp.simplify(rate_a / rate_b)
    assert sp.simplify(ratio - (nu_a / nu_b) * lapse ** (beta_a - beta_b)) == 0
    # a change of units multiplies every frequency by the same factor and leaves the ratio alone
    assert sp.simplify((rate_a / omega) / (rate_b / omega) - ratio) == 0
    # a common exponent drops out of the comparison on the spot ...
    common = conformal.species_clock_rate(nu_a, lapse, beta) / conformal.species_clock_rate(nu_b, lapse, beta)
    assert sp.simplify(common - nu_a / nu_b) == 0
    # ... and acts between two places exactly like the lapse N^(1 + beta)
    n1, n2 = sp.symbols("N_1 N_2", positive=True)
    redshift = conformal.species_clock_rate(nu_a, n1, beta) / conformal.species_clock_rate(nu_a, n2, beta)
    assert sp.simplify(redshift - (n1 ** (1 + beta)) / (n2 ** (1 + beta))) == 0


def test_size_of_the_effect_that_clock_comparisons_look_for():
    """D3-009: the annual modulation of the Sun's potential and the bound it gives."""
    modulation = reference.solar_potential_annual_variation()
    assert modulation == pytest.approx(3.3e-10, rel=2e-2)
    # the reported bound on a difference of exponents, about 3e-7, is a ratio stable to about 1e-16
    assert 3e-7 * modulation == pytest.approx(1e-16, rel=0.05)


@pytest.mark.parametrize("k", [0, 1, -1])
def test_homogeneous_universe_has_no_weyl_tensor(k):
    """D3-006: for a Friedmann universe the whole geometry can be moved into the scale of matter."""
    a = sp.Function("a", positive=True)(t)
    friedmann = sp.diag(-1, a**2 / (1 - k * r**2), a**2 * r**2, a**2 * r**2 * sp.sin(theta) ** 2)
    assert is_zero(conformal.weyl(friedmann, COORDS))


def test_cosmological_redshift_as_growth_of_the_matter_scale():
    """D3-006: flat Friedmann universe in conformal time; rescaling by 1/a gives Minkowski space."""
    eta, x, y, z, nu = sp.symbols("eta x y z nu", positive=True)
    a = sp.Function("a", positive=True)(eta)
    friedmann = a**2 * sp.diag(-1, 1, 1, 1)
    assert (friedmann / a**2).applyfunc(sp.simplify) == sp.diag(-1, 1, 1, 1)
    # a comoving clock of frequency nu: in the flat description it ticks nu * a per unit conformal time
    original = conformal.cycle_rate_squared(friedmann, (0, 0, 0), nu)
    flat = conformal.cycle_rate_squared(sp.diag(-1, 1, 1, 1), (0, 0, 0), nu * a)
    assert sp.simplify(original - flat) == 0
