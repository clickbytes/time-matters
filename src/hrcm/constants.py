"""Physical constants in SI units (CODATA via scipy) and nominal astronomical values."""

import math

from scipy import constants as _sc

C = _sc.c
G = _sc.G
H = _sc.h
HBAR = _sc.hbar
M_ELECTRON = _sc.m_e
M_PROTON = _sc.m_p
M_NEUTRON = _sc.m_n

GM_SUN = 1.327_124_4e20  # m^3 s^-2, IAU 2015 nominal
R_SUN = 6.957e8  # m, IAU 2015 nominal
M_SUN = GM_SUN / G
GM_EARTH = 3.986_004e14  # m^3 s^-2, IAU 2015 nominal
R_EARTH = 6.371e6  # m, mean radius

ARCSEC = math.pi / 648_000  # rad
DAY = 86_400.0  # s
JULIAN_YEAR = 365.25 * DAY  # s
