"""The daily signal of the uneven field, method A (issue #20): checks C1, C2, C3, C4 (landmarks and the two
routes), C6, C7 and C8 of directions/d1-duration/daily-signal/protocol.md, and the convention of the rotations.

C5 (the comparison with method B) is not here. The three-angle route of C4 is written below, independently of
src/hrcm/daily_signal.py, from the spherical triangle north celestial pole - north galactic pole - object.
"""

import importlib.util
import math
from pathlib import Path

import numpy as np
import pytest

from hrcm import daily_signal as ds

ROOT = Path(__file__).resolve().parents[1]
RUN_PY = ROOT / "directions" / "d1-duration" / "daily-signal" / "run.py"

LATITUDES = (48.21, 0.0, 90.0)
AZIMUTHS = [15.0 * k for k in range(12)]
AXES = AZIMUTHS + ["vertical"]

# The three angles of input 2 (the same definition as the Hipparcos matrix).
ALPHA_NGP, DELTA_NGP, L_NCP = 192.85948, 27.12825, 122.93192


def three_angle_route(l_deg, b_deg):
    """(alpha, delta) in degrees of a galactic direction from the pole angles of input 2, by the spherical triangle.

    sin d = sin b sin d_G + cos b cos d_G cos(l_NCP - l)
    cos d sin(a - a_G) = cos b sin(l_NCP - l)
    cos d cos(a - a_G) = sin b cos d_G - cos b sin d_G cos(l_NCP - l)
    """
    lon, b = math.radians(l_deg), math.radians(b_deg)
    ag, dg, t = math.radians(ALPHA_NGP), math.radians(DELTA_NGP), math.radians(L_NCP)
    sin_d = math.sin(b) * math.sin(dg) + math.cos(b) * math.cos(dg) * math.cos(t - lon)
    y = math.cos(b) * math.sin(t - lon)
    x = math.sin(b) * math.cos(dg) - math.cos(b) * math.sin(dg) * math.cos(t - lon)
    return (math.degrees(ag + math.atan2(y, x)) % 360.0, math.degrees(math.asin(sin_d)))


def angle_diff(a, b):
    """Difference of two angles in degrees, wrapped to [-180, 180)."""
    return (a - b + 180.0) % 360.0 - 180.0


def equatorial(alpha_deg, delta_deg):
    a, d = math.radians(alpha_deg), math.radians(delta_deg)
    return np.array([math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)])


# ---------------------------------------------------------------- the convention of the rotations


def test_matrices_are_proper_rotations():
    for latitude in LATITUDES:
        mats = ds.equatorial_to_horizon(latitude, ds.sidereal_grid())
        assert np.allclose(mats @ np.swapaxes(mats, -1, -2), np.eye(3), atol=1e-14)
        assert np.allclose(np.linalg.det(mats), 1.0, atol=1e-14)


@pytest.mark.parametrize("latitude", [48.21, 0.0, 30.0, -35.0, 90.0])
@pytest.mark.parametrize("alpha,delta", [(100.0, 20.0), (250.0, -40.0), (10.0, 60.0)])
def test_object_on_the_meridian(latitude, alpha, delta):
    # hour angle 0: due south of the zenith by phi - delta, no east component
    got = ds.horizon_components(latitude, [alpha], equatorial(alpha, delta))[0]
    p, d = math.radians(latitude), math.radians(delta)
    assert np.allclose(got, [0.0, -math.sin(p - d), math.cos(p - d)], atol=1e-14)


@pytest.mark.parametrize("latitude", [48.21, 0.0, 90.0])
@pytest.mark.parametrize("sidereal", [0.0, 77.0, 213.5])
def test_object_at_the_pole(latitude, sidereal):
    got = ds.horizon_components(latitude, [sidereal], equatorial(123.0, 90.0))[0]
    p = math.radians(latitude)
    assert np.allclose(got, [0.0, math.cos(p), math.sin(p)], atol=1e-14)


def test_zenith_case():
    # declination equal to the latitude, on the meridian: the zenith
    got = ds.horizon_components(48.21, [33.0], equatorial(33.0, 48.21))[0]
    assert np.allclose(got, [0.0, 0.0, 1.0], atol=1e-14)


def test_east_and_west():
    # on the equator seen from the equator: hour angle +90 is due west on the horizon, -90 due east
    west = ds.horizon_components(0.0, [123.0 + 90.0], equatorial(123.0, 0.0))[0]
    east = ds.horizon_components(0.0, [123.0 - 90.0], equatorial(123.0, 0.0))[0]
    assert np.allclose(west, [-1.0, 0.0, 0.0], atol=1e-14)
    assert np.allclose(east, [1.0, 0.0, 0.0], atol=1e-14)


# ---------------------------------------------------------------- C1


def test_c1_unit_vectors_and_range_of_s():
    assert abs(np.linalg.norm(ds.velocity_vector()) - 1.0) < 1e-12
    for axis in AXES:
        assert abs(np.linalg.norm(ds.axis_direction(axis)) - 1.0) < 1e-12
    for latitude in LATITUDES:
        assert np.all(np.abs(np.linalg.norm(ds.horizon_components(latitude), axis=1) - 1.0) < 1e-12)
        for axis in AXES:
            s = ds.axis_s(latitude, axis)
            assert s.shape == (1440,)
            assert s.min() >= 0.0 and s.max() <= 1.0


def test_sidereal_grid():
    grid = ds.sidereal_grid()
    assert len(grid) == 1440 and grid[0] == 0.0 and grid[1] == 0.25 and grid[-1] == 359.75
    assert np.allclose(np.diff(grid), 0.25, atol=1e-12)


# ---------------------------------------------------------------- C2, C3, C7


@pytest.mark.parametrize("latitude", LATITUDES)
def test_c2_mean_of_vertical_axis(latitude):
    _, delta = ds.velocity_equatorial()
    p, d = math.radians(latitude), math.radians(delta)
    expected = 1 - (math.sin(p) ** 2 * math.sin(d) ** 2 + math.cos(p) ** 2 * math.cos(d) ** 2 / 2)
    assert abs(ds.axis_s(latitude, "vertical").mean() - expected) < 1e-9


@pytest.mark.parametrize("latitude", LATITUDES)
def test_c3_extremes_of_vertical_axis(latitude):
    """C3 as the protocol states it needs a_up to keep one sign over the day, which is checked here.

    a_up = sin(phi) sin(delta) + cos(phi) cos(delta) cos(H) changes sign exactly when |tan phi tan delta| < 1.
    Then the velocity crosses the horizon plane, the vertical axis is perpendicular to it at some sample and the
    maximum of s is 1, not 1 - min(cos^2(phi -+ delta)); addendum 1 of the protocol states C3 in this corrected form.
    """
    _, delta = ds.velocity_equatorial()
    p, d = math.radians(latitude), math.radians(delta)
    a_up = ds.horizon_components(latitude)[:, 2]            # from the rotation matrices
    one_sign = bool(a_up.min() > 0 or a_up.max() < 0)
    assert one_sign == (abs(math.tan(p) * math.tan(d)) >= 1.0)
    s = ds.axis_s(latitude, "vertical")
    up_squares = (math.cos(p - d) ** 2, math.cos(p + d) ** 2)  # a_up^2 at H = 0 and H = 180
    if one_sign:
        assert abs(s.min() - (1 - max(up_squares))) < 1e-5
        assert abs(s.max() - (1 - min(up_squares))) < 1e-5
    else:
        # addendum 1 of the protocol: a_up^2 reaches 0 inside the day
        assert abs(s.min() - (1 - max(up_squares))) < 1e-5
        assert abs(s.max() - 1.0) < 1e-5


def test_c3_precondition_is_met_only_at_the_pole():
    held = []
    for latitude in LATITUDES:
        a_up = ds.horizon_components(latitude)[:, 2]
        if a_up.min() > 0 or a_up.max() < 0:
            held.append(latitude)
    assert held == [90.0]


def test_c7_vertical_axis_at_the_pole_is_constant():
    _, delta = ds.velocity_equatorial()
    s = ds.axis_s(90.0, "vertical")
    assert np.all(np.abs(s - math.cos(math.radians(delta)) ** 2) < 1e-12)


# ---------------------------------------------------------------- C4


def test_c4_landmarks():
    for (lon, b), (alpha, delta) in [((0.0, 0.0), (266.405, -28.936)), ((0.0, 90.0), (192.859, 27.128)),
                                   ((123.0, 90.0), (192.859, 27.128))]:
        got_alpha, got_delta = ds.galactic_to_equatorial(lon, b)
        assert abs(angle_diff(got_alpha, alpha)) < 1e-3
        assert abs(got_delta - delta) < 1e-3


def test_c4_matrix_route_equals_three_angle_route():
    got = ds.velocity_equatorial()
    other = three_angle_route(ds.L_GAL, ds.B_GAL)
    assert abs(angle_diff(got[0], other[0])) < 1e-6
    assert abs(got[1] - other[1]) < 1e-6
    # the independent route reproduces the landmarks too, so the comparison is not between two wrong forms
    assert np.allclose(three_angle_route(0.0, 0.0), (266.405, -28.936), atol=1e-3)
    assert np.allclose(three_angle_route(0.0, 90.0), (192.859, 27.128), atol=1e-3)
    # and the two routes agree over the sky, not only at the Planck direction
    for lon in range(0, 360, 37):
        for b in range(-90, 91, 30):
            a1, d1 = ds.galactic_to_equatorial(lon, b)
            a2, d2 = three_angle_route(lon, b)
            if abs(b) < 90:
                assert abs(angle_diff(a1, a2)) < 1e-6
            assert abs(d1 - d2) < 1e-6


def test_planck_direction_input():
    assert (ds.L_GAL, ds.B_GAL) == (264.021, 48.253)
    assert ds.W == 369820.0


# ---------------------------------------------------------------- C6


@pytest.mark.parametrize("latitude", LATITUDES)
def test_c6_opposite_azimuths(latitude):
    for azimuth in AZIMUTHS:
        assert np.all(np.abs(ds.axis_s(latitude, azimuth) - ds.axis_s(latitude, azimuth + 180.0)) < 1e-12)


# ---------------------------------------------------------------- inputs read from files and the table


def test_inputs_from_files():
    mass, time, separation = ds.experiment_inputs()
    assert (mass, time, separation) == (4.4464e-23, 7.5e-3, 2.66e-7)
    sigma = ds.sigma_max(1e-7)
    assert 1.6e-22 < sigma < 1.7e-22
    with pytest.raises(ValueError):
        ds.sigma_max(3.3e-8)  # no such row


def test_table_shape_and_visibility_bounds():
    rows = ds.table_rows()
    assert len(rows) == 3 * 13 * 2
    for row in rows:
        assert row["s_min"] - 1e-12 <= row["s_mean"] <= row["s_max"] + 1e-12
        assert 0.0 < row["vis_mean"] <= 1.0
        # more transverse separation (larger s) means less visibility
        assert row["vis_at_s_max"] - 1e-12 <= row["vis_mean"] <= row["vis_at_s_min"] + 1e-12


# ---------------------------------------------------------------- C8


def load_run_module():
    spec = importlib.util.spec_from_file_location("daily_signal_run", RUN_PY)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_c8_signal_csv_is_reproducible(tmp_path):
    run = load_run_module()
    first, second = tmp_path / "first.csv", tmp_path / "second.csv"
    count = run.write_signal(first)
    run.write_signal(second)
    assert count == 78
    assert first.read_bytes() == second.read_bytes()
    lines = first.read_text(encoding="utf-8").splitlines()
    assert lines[0] == ",".join(ds.COLUMNS) and len(lines) == 79
