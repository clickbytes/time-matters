"""Method B of the protocol of the daily signal (issue #20, WP2 of #24).

Self-contained: numpy and the standard library only, no import from src/hrcm.

Conventions
-----------
* All angles are in degrees at the interface and in radians inside.
* Right ascension alpha grows eastwards from the vernal equinox, 0 <= alpha < 360.
  Galactic longitude l grows from the direction of the galactic centre, b is the
  galactic latitude; both are in the J2000 frame of ESA, Hipparcos (1997), 1.5.3.
* The galactic frame is defined by THREE ANGLES (input 2 of the protocol):
  right ascension of the north galactic pole  alpha_G = 192.85948,
  declination of the north galactic pole      delta_G = 27.12825,
  galactic longitude of the north celestial pole  l_P = 122.93192.
  No 3x3 matrix is used anywhere in this file.
* Local sidereal time angle L is the right ascension on the local meridian, the hour
  angle is H = L - alpha (positive towards the west). Horizon components of a unit
  vector are (east, north, up); azimuth A runs from north towards east, so the axis of
  azimuth A is (sin A, cos A, 0) and the vertical axis is (0, 0, 1).

Spherical triangle (galactic -> equatorial)
-------------------------------------------
Take the triangle with vertices P (north celestial pole), G (north galactic pole) and
X (the direction with galactic coordinates (l, b), equatorial (alpha, delta)). Its sides
are PG = 90 - delta_G, PX = 90 - delta, GX = 90 - b. The angle at G between the
meridians to P and to X is l_P - l (the galactic longitude of P minus that of X). The
angle at P between the meridians to G and to X is alpha - alpha_G. Then
  cosine rule for the side PX:
      sin(delta) = sin(delta_G) sin(b) + cos(delta_G) cos(b) cos(l_P - l)
  sine rule (angle at P over side GX equals angle at G over side PX):
      cos(delta) sin(alpha - alpha_G) = cos(b) sin(l_P - l)
  five-part formula, sin(PX) cos(P) = cos(GX) sin(PG) - sin(GX) cos(PG) cos(G):
      cos(delta) cos(alpha - alpha_G) = sin(b) cos(delta_G) - cos(b) sin(delta_G) cos(l_P - l)
so alpha = alpha_G + atan2(sin-part, cos-part), delta = asin(sin(delta)). The sign of
the sine rule term is fixed by the landmark below (galactic centre: alpha - alpha_G =
+73.5 deg gives alpha = 266.405, which is the known value).

Landmarks checked in the main block: (l, b) = (0, 0) -> alpha 266.405, delta -28.936;
b = 90 (any l) -> alpha 192.859, delta 27.128.
"""

import numpy as np

# Input 2 of the protocol: the three angles of the galactic frame (degrees).
ALPHA_NGP = 192.85948
DELTA_NGP = 27.12825
L_NCP = 122.93192

# Input 1: direction of the velocity through the cosmic frame (galactic, degrees).
L_GAL_V = 264.021
B_GAL_V = 48.253

# Definitions: sidereal grid of 1440 samples, 0, 0.25, ..., 359.75 degrees.
N_SAMPLES = 1440
L_GRID_DEG = np.arange(N_SAMPLES) * (360.0 / N_SAMPLES)


def equatorial(l_gal_deg, b_gal_deg):
    """Return (alpha_deg, delta_deg) of the galactic direction (l_gal, b_gal).

    Uses the three-angle definition and the spherical-triangle formulas of the header.
    """
    aG = np.radians(ALPHA_NGP)
    dG = np.radians(DELTA_NGP)
    lP = np.radians(L_NCP)
    l = np.radians(l_gal_deg)
    b = np.radians(b_gal_deg)

    dl = lP - l
    sin_delta = np.sin(dG) * np.sin(b) + np.cos(dG) * np.cos(b) * np.cos(dl)
    y = np.cos(b) * np.sin(dl)                                   # cos(delta) sin(alpha - alpha_G)
    x = np.sin(b) * np.cos(dG) - np.cos(b) * np.sin(dG) * np.cos(dl)  # cos(delta) cos(alpha - alpha_G)

    delta = np.arcsin(np.clip(sin_delta, -1.0, 1.0))
    alpha = (aG + np.arctan2(y, x)) % (2.0 * np.pi)
    return float(np.degrees(alpha)), float(np.degrees(delta))


def s_curve(latitude_deg, axis):
    """Return s = sin^2(alpha) on the 1440-point sidereal grid as a numpy array.

    latitude_deg: laboratory latitude, degrees north.
    axis: "vertical" or an azimuth in degrees (from north towards east).
    """
    alpha_v, delta_v = equatorial(L_GAL_V, B_GAL_V)
    phi = np.radians(latitude_deg)
    dv = np.radians(delta_v)
    H = np.radians(L_GRID_DEG - alpha_v)

    a_up = np.sin(phi) * np.sin(dv) + np.cos(phi) * np.cos(dv) * np.cos(H)
    a_east = -np.cos(dv) * np.sin(H)
    a_north = np.cos(phi) * np.sin(dv) - np.sin(phi) * np.cos(dv) * np.cos(H)

    if isinstance(axis, str) and axis == "vertical":
        cos_alpha = a_up
    else:
        A = np.radians(float(axis))
        cos_alpha = np.sin(A) * a_east + np.cos(A) * a_north

    return 1.0 - cos_alpha ** 2


if __name__ == "__main__":
    # Landmarks (protocol C4, tolerance 1e-3 deg).
    ra, de = equatorial(0.0, 0.0)
    assert abs(ra - 266.405) < 1e-3 and abs(de - (-28.936)) < 1e-3, (ra, de)
    print(f"landmark galactic centre : alpha {ra:.4f}  delta {de:.4f}  (expect 266.405, -28.936)")
    for l_test in (0.0, 123.0, 250.0):
        ra, de = equatorial(l_test, 90.0)
        assert abs(ra - 192.859) < 1e-3 and abs(de - 27.128) < 1e-3, (l_test, ra, de)
    print(f"landmark north gal. pole : alpha {ra:.4f}  delta {de:.4f}  (expect 192.859, 27.128)")

    lat = 48.21
    ra_v, de_v = equatorial(L_GAL_V, B_GAL_V)
    print(f"velocity direction (l,b)=({L_GAL_V}, {B_GAL_V}): alpha_v {ra_v:.6f}  delta_v {de_v:.6f}")
    for axis in ("vertical", 0.0, 90.0):
        s = s_curve(lat, axis)
        print(f"latitude {lat}  axis {axis!s:>8}: min {s.min():.9f}  max {s.max():.9f}  mean {s.mean():.9f}")
