"""Reference values quoted in HRCM 0.1-0.4."""

import pytest

from hrcm import reference as ref
from hrcm.constants import (
    ARCSEC,
    C,
    DAY,
    GM_EARTH,
    GM_SUN,
    H,
    JULIAN_YEAR,
    M_ELECTRON,
    M_NEUTRON,
    M_PROTON,
    M_SUN,
    R_EARTH,
    R_SUN,
)


@pytest.mark.parametrize(
    "mass, reported", [(M_ELECTRON, 1.24e20), (M_PROTON, 2.27e23), (M_NEUTRON, 2.27e23)]
)
def test_compton_frequency(mass, reported):
    assert ref.compton_frequency(mass) == pytest.approx(reported, rel=5e-3)


def test_height_shift():
    assert ref.weak_field_shift(9.81, 1e-3) == pytest.approx(1.09e-19, rel=5e-3)
    assert ref.weak_field_shift(9.81, 1e3) == pytest.approx(1.09e-13, rel=5e-3)
    assert ref.weak_field_shift(9.81, 1e3) * DAY * 1e9 == pytest.approx(9.43, abs=5e-3)


def test_light_deflection_at_solar_limb():
    assert ref.light_deflection(GM_SUN, R_SUN) / ARCSEC == pytest.approx(1.751, abs=1e-3)
    assert ref.light_deflection(GM_SUN, R_SUN, gamma=0) / ARCSEC == pytest.approx(0.876, abs=1e-3)


def test_earth_and_sun_clock_rates():
    earth = ref.surface_lapse(GM_EARTH, R_EARTH)
    assert (1 - earth) * DAY * 1e6 == pytest.approx(60.1, abs=0.1)
    sun = ref.surface_lapse(GM_SUN, R_SUN)
    assert sun * 100 == pytest.approx(99.999788, abs=1e-6)
    assert (1 - sun) * DAY == pytest.approx(0.183, abs=1e-3)


def test_neutron_star_clock_rate():
    x = 12e3 / ref.schwarzschild_radius(1.4 * M_SUN)
    lapse = float(ref.static_lapse(x))
    assert lapse * 100 == pytest.approx(80.96, abs=0.02)
    assert (1 - lapse) * 24 == pytest.approx(4.57, abs=0.01)


@pytest.mark.parametrize(
    "x, percent, hours", [(3, 81.65, 4.40), (2, 70.71, 7.03), (1.1, 30.15, 16.76), (1.01, 9.95, 21.61)]
)
def test_black_hole_table(x, percent, hours):
    lapse = float(ref.static_lapse(x))
    assert lapse * 100 == pytest.approx(percent, abs=6e-3)
    assert (1 - lapse) * 24 == pytest.approx(hours, abs=6e-3)


@pytest.mark.parametrize(
    "x, lapse, temperature",
    [
        (1.05, 0.218, 4.583),
        (1.1, 0.302, 3.317),
        (1.2, 0.408, 2.449),
        (1.5, 0.577, 1.732),
        (2, 0.707, 1.414),
        (3, 0.816, 1.225),
        (4, 0.866, 1.155),
        (5, 0.894, 1.118),
        (10, 0.949, 1.054),
    ],
)
def test_tolman_table(x, lapse, temperature):
    assert float(ref.static_lapse(x)) == pytest.approx(lapse, abs=6e-4)
    assert float(ref.tolman_factor(x)) == pytest.approx(temperature, abs=6e-4)


def test_conformal_frame_frequency():
    assert float(ref.static_lapse(1.25)) == pytest.approx(0.4472, abs=6e-5)


def test_flat_rotation_exponent():
    assert ref.flat_rotation_exponent(220e3) == pytest.approx(5.38e-7, rel=2e-3)


def test_gravitational_clock_coupling_is_negligible():
    d_e = H * 429e12
    assert d_e == pytest.approx(2.8426e-19, rel=1e-4)
    rate = ref.clock_coupling_phase_rate(d_e, 1e-6)
    assert rate == pytest.approx(6.33e-42, rel=2e-3)
    assert 1 / rate / JULIAN_YEAR == pytest.approx(5.0e33, rel=2e-2)


@pytest.mark.parametrize("eps, radius, shadow_change", [(0, 3.0, 0.0), (0.1, 2.9717, -0.56), (1, 2.6418, -6.74)])
def test_withdrawn_photon_sphere_ansatz(eps, radius, shadow_change):
    r_ph, b_crit = ref.photon_sphere(eps)
    _, b_schwarzschild = ref.photon_sphere(0)
    assert b_schwarzschild == pytest.approx(27**0.5)
    assert r_ph == pytest.approx(radius, abs=6e-5)
    assert (b_crit / b_schwarzschild - 1) * 100 == pytest.approx(shadow_change, abs=0.011)


def test_speed_of_light_is_exact():
    assert C == 299_792_458.0
