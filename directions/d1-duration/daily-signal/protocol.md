# Protocol: the daily signal of the uneven field (issue #20, work package WP2 of #24)

Frozen before any number is computed. Later changes are dated addenda at the end.

## Core question

Where in the sky does the uneven field of #4 point, and how does the effect on an apparatus change over one sidereal day? Part 6 of D1-115 says that only the part of a separation transverse to our velocity through the cosmic frame loses interference. That velocity is fixed against the stars, so its angle to a fixed axis in the laboratory changes with the rotation of the Earth. Outcome that would change the text of the hypothesis: none. The result is a table of predictions that says what a test of D1-115 would have to look for and how large the daily change is. It uses assumption D1-114 (the lattice frame is the cosmic frame) and part 6 of D1-115; it tests neither.

## Inputs and their sources

1. Direction and speed of the laboratory's motion through the cosmic frame: galactic longitude and latitude `(l_gal, b_gal) = (264.021, 48.253)` degrees, speed `w = 369.82` km/s, which is `w = 369820` m/s in the SI units used below. Source: Planck Collaboration, Astron. Astrophys. 641, A1 (2020), Table 3, as recorded in `directions/d1-duration/uneven-field/experiments.toml` (`[frame]`). The sign of the velocity does not matter, because only `sin^2` of an angle is used. Below, `l` is the correlation length of input 5 and never a galactic longitude.
2. Galactic to equatorial (J2000) frame. Two published forms, one for each method:
   - the matrix of ESA, The Hipparcos and Tycho Catalogues, vol. 1 (1997), section 1.5.3, that takes equatorial components to galactic ones, rows
     `(-0.0548755604, -0.8734370902, -0.4838350155)`, `(+0.4941094279, -0.4448296300, +0.7469822445)`, `(-0.8676661490, -0.1980763734, +0.4559837762)`;
   - the three angles of the same definition: right ascension of the north galactic pole `192.85948` deg, declination of the north galactic pole `27.12825` deg, galactic longitude of the north celestial pole `122.93192` deg.
   Both are quoted from memory and are checked by C4 below, which compares them with each other and with two landmarks.
3. Laboratory latitude: `48.21` deg north, the latitude of Vienna, where the molecule interferometer of Fein et al. 2019 (`experiments.toml`, `[[interferometer]]`) stands. Two other latitudes, `0` and `90` deg, are computed for comparison.
4. Axes in the laboratory: a horizontal axis at azimuth `A = 0, 15, ..., 165` degrees (measured from north towards east) and the vertical axis. An axis and its opposite are the same axis. The step of 15 degrees (12 azimuths over a half turn) is a round grid fixed here, not chosen for a result; the vertical axis is the thirteenth.
5. For the visibility ratio (part 6 of D1-115): molecule of Fein et al. 2019 with mass `m = 4.4464e-23` kg and time `T = 7.5e-3` s from `experiments.toml`; correlation length `l = 1e-7` m; `sigma` (dimensionless) is the value of the column `sigma_max` of the row whose `l_m` equals `1e-7` to a relative `1e-9` in `directions/d1-duration/uneven-field/bounds.csv` (the largest strength allowed by the heating of free atoms, D1-117; it is not a prediction of `sigma`); two separations `d = 2.66e-7` m (the separation of `experiments.toml`) and `d = 1e-7` m (equal to `l`); `w` as above.

## Definitions

- `u` is the unit vector of the velocity in equatorial coordinates, with right ascension `alpha_v` and declination `delta_v` obtained from `(l_gal, b_gal)` of input 1.
- The local sidereal time angle `L` is zero when the vernal equinox (right ascension 0) is on the local meridian, and sidereal hours are `L / 15`. It runs over `0, 0.25, 0.50, ..., 359.75` degrees: 1440 samples, one per minute of sidereal time, the end point excluded. The hour angle of the velocity direction is `H = L - alpha_v`.
- The unit vectors of the local horizon frame (east, north, up) are, at latitude `phi`: `a_up = sin(phi) sin(delta_v) + cos(phi) cos(delta_v) cos(H)`, `a_east = -cos(delta_v) sin(H)`, `a_north = cos(phi) sin(delta_v) - sin(phi) cos(delta_v) cos(H)`. These are the components of `u` along the east, north and up directions. An axis of azimuth `A` has the direction `(sin A, cos A, 0)` and the vertical axis `(0, 0, 1)` in the same basis. This form belongs to method B; method A obtains the same components by composing rotation matrices and may not use these formulas.
- `cos(alpha)` is the scalar product of the axis direction and `u`, and `s = sin^2(alpha) = 1 - cos^2(alpha)`.
- Depth of modulation of an axis: `(s_max - s_min) / (s_max + s_min)` over the 1440 samples.
- Visibility ratio for a separation `d` along the axis at one sample: `exp(-Var / 2)` with `Var = phase_variance(m, sigma, l, T, w, d_perp)` of `src/hrcm/uneven_field.py` and `d_perp = d sqrt(s)`. The condition of that formula is `T >= 1000 max(l, d) / w`, with the larger of the two separations, `2.66e-7` m; it holds (`T = 7.5e-3` s against `1000 max(l, d) / w <= 7.3e-10` s). `phase_variance(m, sigma, l, T, w, d_perp)` takes SI units (kg, a number, m, s, m/s, m) and returns the variance of the phase difference, a number; `visibility_ratio(variance)` is `exp(-variance / 2)`.

## Two methods

- Which rotation conventions and which spherical-triangle formulas each method uses is left to its author, and each author states them in the header of the file; the two agree only if both are right (C5).
- **Method A** composes rotation matrices: the Hipparcos matrix of input 2 (transposed) takes the galactic unit vector of `(l_gal, b_gal)` to equatorial components; the equatorial to horizon step is the product of rotations by the hour angle and by the colatitude of the laboratory, with no formula for `a_up`, `a_east` or `a_north`. Code: `src/hrcm/daily_signal.py`.
- **Method B** uses the three angles of input 2 in the spherical-triangle formulas for `(alpha_v, delta_v)` and the formulas of the definitions for the horizon components. Code: `directions/d1-duration/daily-signal/replication.py`.

The two are written by different agents who do not see each other's text. Method A is the one that fills the tables; method B is a check.

## Checks stated in advance

- **C1.** `u` and every axis direction are unit vectors to `1e-12`, and `0 <= s <= 1`.
- **C2.** For the vertical axis the mean of `s` over the 1440 samples equals `1 - (sin^2(phi) sin^2(delta_v) + cos^2(phi) cos^2(delta_v) / 2)` to `1e-9` (an exact property of a uniform grid).
- **C3.** For the vertical axis the minimum and maximum of `s` equal `1 - max(a_up^2)` and `1 - min(a_up^2)` taken at hour angles `0` and `180` degrees, that is `a_up = cos(phi - delta_v)` and `a_up = cos(phi + delta_v)`, to `1e-5` (the grid does not hit these hour angles exactly). This holds when `a_up` keeps one sign over the day, which is checked.
- **C4.** Landmarks: the galactic centre `(l_gal, b_gal) = (0, 0)` has right ascension `266.405` deg and declination `-28.936` deg, and the north galactic pole `b_gal = 90` has `192.859` and `27.128` deg, each to `1e-3` deg; and the two forms of input 2 give the same `(alpha_v, delta_v)` to `1e-6` deg.
- **C5.** Methods A and B agree in `s` to `1e-6` at all samples, for all axes and all three latitudes.
- **C6.** Azimuths `A` and `A + 180` give the same `s` to `1e-12`.
- **C7.** At latitude `90` deg the vertical axis has constant `s = cos^2(delta_v)` to `1e-12`.
- **C8.** Reproducibility: running the script twice gives byte-identical `signal.csv` (tolerance zero).

A failed check is reported as it is and the tables are not used.

## Outputs

`signal.csv`, one row per latitude, axis and separation: the latitude, the axis (`vertical` or the azimuth), the mean, minimum and maximum of `s`, the sidereal time in hours of the minimum and of the maximum, the depth of modulation, and for each of the two separations the visibility ratio at the minimum of `s`, at the maximum of `s` and its mean over the day, where the mean over the day is the mean of the ratio computed at each of the 1440 samples. Numbers in the file are written with the format `.10g`. A note `README.md` states the result in plain words, including how large the daily change is for the molecule of Fein et al. and for a separation equal to `l`.

## Decision rule

None. The result is a table of predictions. It decides nothing about the hypothesis and carries no requirement that could fail except the checks C1 to C8. Claim kind `computation`, novelty `reformulation` (geometry of known quantities, applied to part 6 of D1-115); never `new`.

## Limits stated in advance

The visibility ratio uses the largest strength allowed by D1-117 and is therefore an upper bound on the effect, not a prediction of it. The correlation length `l` is not measured. The model is a Gaussian phase with the correlation function of D1-113. The motion of the Earth around the Sun (a change of the velocity of up to 30 km/s with the season, which is a yearly signal) is not included; the velocity is the one of the Sun.

## Addendum 1 (2026-12-03, written after method B had run and printed its numbers)

**C3 was wrong as written.** It stated that for the vertical axis `a_up` equals `cos(phi - delta_v)` at hour angle 0 and `cos(phi + delta_v)` at hour angle 180 degrees. The closed formula of the Definitions section gives `a_up = sin(phi) sin(delta_v) + cos(phi) cos(delta_v) cos(H)`, so at `H = 180` degrees it is `-cos(phi + delta_v)`, with a minus sign. At latitude `48.21` degrees and `delta_v` of about `-6.9` degrees, `a_up` runs from about `-0.75` to `+0.57` and changes sign during the day, so the condition that C3 itself stated ("`a_up` keeps one sign over the day") does not hold there, and the maximum of `s` is 1. The error is in the closed formula, found by the author of method B; it does not come from a computed table, and no tolerance is changed.

**C3, corrected.** For the vertical axis, `a_up` ranges over `[-cos(phi + delta_v), cos(phi - delta_v)]` when `phi + delta_v` and `phi - delta_v` are both in `[0, 90]` degrees (the range of the first sign-changing case) and in general between the values at hour angles 0 and 180 degrees. Then, to `1e-5`:

- `s_min = 1 - max(cos^2(phi - delta_v), cos^2(phi + delta_v))`;
- `s_max = 1` if the interval `[-cos(phi + delta_v), cos(phi - delta_v)]` contains 0 (that is, if the two end values have opposite signs), and `s_max = 1 - min(cos^2(phi - delta_v), cos^2(phi + delta_v))` otherwise.

The tolerance `1e-5` is that of the original C3; it covers the sampling of the grid, which does not hit the extreme hour angles exactly (the largest miss of `0.125` degrees changes `s` by less than `1e-5`).

Nothing else in the protocol changes. The tables were not yet produced when this addendum was written.
