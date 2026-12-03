"""The daily signal of the uneven field, method A: rotation matrices (issue #20, work package WP2 of #24).

The protocol is frozen in directions/d1-duration/daily-signal/protocol.md; this module implements it and
decides nothing. It gives the direction of our velocity through the cosmic frame in the sky, the angle of that
velocity to an axis fixed in a laboratory over one sidereal day, and the visibility ratio of part 6 of D1-115.

Conventions of method A (all rotations are right-handed and the angles are in degrees at the interface):

* Galactic unit vector of (l, b): (cos b cos l, cos b sin l, sin b). The matrix of the Hipparcos catalogue
  (ESA 1997, section 1.5.3), `HIPPARCOS`, takes equatorial components to galactic ones; its transpose takes
  galactic components to equatorial ones.
* Equatorial basis S (J2000): x to the vernal equinox (right ascension 0), y to right ascension 90 deg, z to
  the north celestial pole. An object at (alpha, delta) is (cos d cos a, cos d sin a, sin d).
* Local sidereal angle L: the hour angle of the vernal equinox. The hour angle of an object is H = L - alpha.
* Basis M (the meridian frame), obtained from S by turning the frame about the polar axis by L: x_M towards
  the point where the celestial equator crosses the local meridian (hour angle 0), y_M to the east
  (the sky moves westwards, so an object east of the meridian has alpha > L), z_M to the north celestial pole.
  Components: u_M = Rz(-L) u_S, where Rz(a) is the active rotation by a about the z axis. In M an object is
  (cos d cos H, -cos d sin H, sin d).
* Basis Q (south, east, up), obtained from M by turning the frame about y_M, the east axis, by the colatitude
  theta = 90 deg - phi: u_Q = Ry(-theta) u_M, where Ry(a) is the active rotation by a about the y axis. The
  north celestial pole is then (-cos phi, 0, sin phi) and the equator point of the meridian (hour angle 0,
  declination 0) is (cos theta, 0, sin theta) = (sin phi, 0, cos phi), at the zenith distance phi.
* Horizon basis (east, north, up), the one of the protocol: u_H = Rz(-90 deg) u_Q, a quarter turn that renames
  the axes, east = y_Q, north = -x_Q, up = z_Q.

The whole step is u_H = Rz(-90) Ry(-theta) Rz(-L) u_S, with no formula for the components. Checked by hand
against three cases (they are tests in tests/test_daily_signal.py): an object on the meridian (H = 0) of
declination delta has u_H = (0, -sin(phi - delta), cos(phi - delta)); an object at the north celestial pole has
(0, cos phi, sin phi) at every L; an object with delta = phi on the meridian is the zenith (0, 0, 1).

An axis of azimuth A (from north towards east) is (sin A, cos A, 0) in (east, north, up) and the vertical axis
is (0, 0, 1). With u_H the velocity, cos(alpha) = axis . u_H and s = sin^2(alpha) = 1 - cos^2(alpha), the part of
a separation along the axis that is transverse to the velocity being d sqrt(s).

The Hipparcos matrix is quoted to ten decimals, so it is orthogonal only to about 1e-10 and its transpose
takes a unit vector to one of length 1 +- 1e-11. The direction is kept and the vector normalised (u is "the unit
vector of the velocity"); this changes no angle by more than 1e-9 deg.
"""

import csv
import math
import tomllib
from pathlib import Path

import numpy as np

from .uneven_field import phase_variance, visibility_ratio

ROOT = Path(__file__).resolve().parents[2]
UNEVEN_FIELD = ROOT / "directions" / "d1-duration" / "uneven-field"
EXPERIMENTS_TOML = UNEVEN_FIELD / "experiments.toml"
BOUNDS_CSV = UNEVEN_FIELD / "bounds.csv"

# Input 2: matrix of ESA, The Hipparcos and Tycho Catalogues, vol. 1 (1997), section 1.5.3 (equatorial -> galactic).
HIPPARCOS = np.array([
    (-0.0548755604, -0.8734370902, -0.4838350155),
    (+0.4941094279, -0.4448296300, +0.7469822445),
    (-0.8676661490, -0.1980763734, +0.4559837762),
])

# Input 1: Planck Collaboration, A&A 641, A1 (2020), Table 3.
L_GAL, B_GAL = 264.021, 48.253  # degrees, direction of the motion through the cosmic frame
W = 369820.0                    # m/s, 369.82 km/s

# Inputs 3 to 5.
LATITUDES = (48.21, 0.0, 90.0)  # degrees north: Vienna first, then the two for comparison
AZIMUTHS = tuple(15.0 * k for k in range(12))  # degrees from north towards east, 0 .. 165
AXES = AZIMUTHS + ("vertical",)
CORRELATION_LENGTH = 1e-7       # m, `l` of part 6 of D1-115
SEPARATION_EQUAL_L = CORRELATION_LENGTH  # m, the second separation d = l

N_SAMPLES = 1440
SIDEREAL_STEP = 360.0 / N_SAMPLES  # degrees, one minute of sidereal time (0.25 deg)

COLUMNS = ("latitude_deg", "axis", "separation_m", "s_mean", "s_min", "s_max", "t_min_h", "t_max_h", "depth",
           "vis_at_s_min", "vis_at_s_max", "vis_mean")


# ------------------------------------------------------------------ rotations


def rot_z(angle_deg):
    """Active rotation about the z axis by `angle_deg`; an array of angles gives an array of shape (..., 3, 3)."""
    a = np.radians(np.asarray(angle_deg, dtype=float))
    c, s, z, o = np.cos(a), np.sin(a), np.zeros_like(a), np.ones_like(a)
    return np.stack([np.stack([c, -s, z], -1), np.stack([s, c, z], -1), np.stack([z, z, o], -1)], -2)


def rot_y(angle_deg):
    """Active rotation about the y axis by `angle_deg`; an array of angles gives an array of shape (..., 3, 3)."""
    a = np.radians(np.asarray(angle_deg, dtype=float))
    c, s, z, o = np.cos(a), np.sin(a), np.zeros_like(a), np.ones_like(a)
    return np.stack([np.stack([c, z, s], -1), np.stack([z, o, z], -1), np.stack([-s, z, c], -1)], -2)


# ------------------------------------------------------------------ the velocity in the sky


def galactic_to_equatorial(l_deg, b_deg):
    """(alpha, delta) in degrees, alpha in [0, 360), of a galactic direction, by the transposed Hipparcos matrix."""
    lon, b = math.radians(l_deg), math.radians(b_deg)
    galactic = np.array([math.cos(b) * math.cos(lon), math.cos(b) * math.sin(lon), math.sin(b)])
    x, y, z = HIPPARCOS.T @ galactic
    return math.degrees(math.atan2(y, x)) % 360.0, math.degrees(math.asin(z / math.sqrt(x * x + y * y + z * z)))


def velocity_equatorial():
    """(alpha_deg, delta_deg) of the velocity direction of input 1."""
    return galactic_to_equatorial(L_GAL, B_GAL)


def equatorial_unit_vector(alpha_deg, delta_deg):
    """(cos d cos a, cos d sin a, sin d), exactly of unit length up to rounding."""
    a, d = math.radians(alpha_deg), math.radians(delta_deg)
    return np.array([math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)])


def velocity_vector():
    """The unit vector `u` of the velocity in equatorial components (basis S)."""
    return equatorial_unit_vector(*velocity_equatorial())


# ------------------------------------------------------------------ the sidereal day and the horizon


def sidereal_grid():
    """The 1440 values of L in degrees: 0, 0.25, ..., 359.75 (one per minute of sidereal time, end excluded)."""
    return SIDEREAL_STEP * np.arange(N_SAMPLES)


def equatorial_to_horizon(latitude_deg, sidereal_deg):
    """Matrices Rz(-90) Ry(-theta) Rz(-L) of shape (..., 3, 3): equatorial components -> (east, north, up).

    theta = 90 - latitude is the colatitude and L the local sidereal angle (arrays allowed for L).
    """
    colatitude = 90.0 - latitude_deg
    return rot_z(-90.0) @ rot_y(-colatitude) @ rot_z(-np.asarray(sidereal_deg, dtype=float))


def horizon_components(latitude_deg, sidereal_deg=None, u_equatorial=None):
    """(east, north, up) components of a fixed equatorial vector (default: the velocity), shape (n, 3)."""
    grid = sidereal_grid() if sidereal_deg is None else np.asarray(sidereal_deg, dtype=float)
    u = velocity_vector() if u_equatorial is None else np.asarray(u_equatorial, dtype=float)
    return equatorial_to_horizon(latitude_deg, grid) @ u


def axis_direction(axis):
    """Unit vector of the axis in (east, north, up): "vertical", or an azimuth in degrees from north towards east."""
    if isinstance(axis, str):
        if axis != "vertical":
            raise ValueError(f"axis must be 'vertical' or an azimuth, not {axis!r}")
        return np.array([0.0, 0.0, 1.0])
    a = math.radians(axis)
    return np.array([math.sin(a), math.cos(a), 0.0])


def axis_s(latitude_deg, axis):
    """s = sin^2(alpha) = 1 - cos^2(alpha) at the 1440 samples, alpha the angle between the axis and the velocity."""
    cos_alpha = horizon_components(latitude_deg) @ axis_direction(axis)
    # 1 - cos^2 can only leave [0, 1] by rounding noise of the order of 1e-16; clipping removes just that.
    return np.clip(1.0 - cos_alpha**2, 0.0, 1.0)


# ------------------------------------------------------------------ inputs read from files


def experiment_inputs():
    """(mass_kg, time_s, separation_m) of the molecule of Fein et al. 2019 from experiments.toml."""
    with open(EXPERIMENTS_TOML, "rb") as handle:
        data = tomllib.load(handle)
    fein = [e for e in data["interferometer"] if e["name"].startswith("Fein et al. 2019")]
    if len(fein) != 1:
        raise ValueError("experiments.toml: expected exactly one interferometer of Fein et al. 2019")
    return fein[0]["mass_kg"], fein[0]["time_s"], fein[0]["separation_m"]


def sigma_max(length=CORRELATION_LENGTH):
    """The column sigma_max of the row of bounds.csv whose l_m equals `length` to a relative 1e-9 (input 5)."""
    with open(BOUNDS_CSV, newline="") as handle:
        rows = [r for r in csv.DictReader(handle) if math.isclose(float(r["l_m"]), length, rel_tol=1e-9)]
    if len(rows) != 1:
        raise ValueError(f"bounds.csv: expected one row with l_m = {length}, found {len(rows)}")
    return float(rows[0]["sigma_max"])


# ------------------------------------------------------------------ the table


def visibility_series(s, separation, mass, time, sigma, length=CORRELATION_LENGTH, w=W):
    """Visibility ratio exp(-Var / 2) at every sample of `s`, Var of `phase_variance` with d_perp = d sqrt(s)."""
    return np.array([visibility_ratio(phase_variance(mass, sigma, length, time, w, separation * math.sqrt(x)))
                     for x in s])


def table_rows():
    """Rows of signal.csv, one per latitude, axis and separation, as dicts with the keys of COLUMNS.

    Order: latitude (LATITUDES), axis (the 12 azimuths, then vertical), separation (2.66e-7 m, then l).
    Numbers are floats; `axis` is "vertical" or the azimuth in degrees.
    """
    mass, time, d_fein = experiment_inputs()
    sigma = sigma_max()
    grid = sidereal_grid()
    rows = []
    for latitude in LATITUDES:
        for axis in AXES:
            s = axis_s(latitude, axis)
            i_min, i_max = int(np.argmin(s)), int(np.argmax(s))
            s_min, s_max = float(s[i_min]), float(s[i_max])
            for separation in (d_fein, SEPARATION_EQUAL_L):
                ratio = visibility_series(s, separation, mass, time, sigma)
                rows.append(dict(
                    latitude_deg=latitude, axis=axis, separation_m=separation, s_mean=float(s.mean()),
                    s_min=s_min, s_max=s_max, t_min_h=float(grid[i_min]) / 15.0, t_max_h=float(grid[i_max]) / 15.0,
                    depth=(s_max - s_min) / (s_max + s_min), vis_at_s_min=float(ratio[i_min]),
                    vis_at_s_max=float(ratio[i_max]), vis_mean=float(ratio.mean())))
    return rows
