# The daily signal of the uneven field (issue #20, claim D1-119)

**Headline.** If the uneven field of [the uneven-field study](../uneven-field/README.md) exists, the loss of interference of a heavy object is not constant over the day: it follows the angle between the axis of the apparatus and our direction of flight through the cosmic frame, and that angle repeats once per sidereal day (23 h 56 min). For a horizontal east-west axis in Vienna the loss would vary between almost nothing and its full value; for a vertical axis it varies only by a few percent. This is a prediction of what a test of D1-115 would have to look for, not a result about nature.

Protocol: [protocol.md](protocol.md) (frozen before any number, with one addendum that corrects a sign in a check). Results: [signal.csv](signal.csv). Code: `src/hrcm/daily_signal.py` (method A, rotation matrices) and [replication.py](replication.py) (method B, spherical triangles), written by different agents and compared by `tests/test_daily_signal_replication.py`.

## Core question

Where does the uneven field point, and how large is the daily change? Outcome that would change the text of the hypothesis: none. The result is a table of predictions.

## What was computed

Direction of the motion: galactic longitude 264.021 and latitude 48.253 degrees (Planck 2018), which is right ascension 167.942 and declination -6.944 degrees, at 369.82 km/s. For each laboratory latitude (0, 48.21 and 90 degrees north) and each axis (horizontal at azimuths 0, 15, ..., 165 degrees, and vertical), `s = sin^2(angle between the axis and the velocity)` was sampled every minute of sidereal time. By part 6 of D1-115 a separation along the axis loses interference by its part across the velocity, `d sqrt(s)`. The visibility ratio was then computed for the molecule of Fein et al. 2019 (26,777 atomic mass units, 7.5 ms) at the **largest strength the measurements allow** (D1-117, `sigma` = 1.67e-22 at a grain size of 100 nm), for the separation of that experiment (266 nm) and for a separation equal to the grain size (100 nm).

## Result (latitude 48.21 degrees north, separation 266 nm)

| Axis | `s` over the day | Visibility ratio over the day | Mean | Sidereal hour of least / most loss |
|---|---|---|---|---|
| vertical | 0.44 to 1.00 | 0.852 down to 0.820 | 0.829 | 23.2 / 5.7 |
| horizontal, north-south (azimuth 0) | 0.33 to 1.00 | 0.870 down to 0.820 | 0.833 | 11.2 / 4.8 |
| horizontal, east-west (azimuth 90) | 0.015 to 1.00 | 0.990 down to 0.820 | 0.872 | 5.2 / 11.2 |
| widest swing (azimuth 105) | 0.0027 to 1.00 | 0.998 down to 0.820 | 0.868 | 5.95 / 23.9 |

With a separation of 100 nm the same axes give 0.961 to 0.923 (vertical) and 0.9985 to 0.923 (east-west).

- The loss is at most the value for an axis across the flight, 0.820 here, and it saturates: a separation much larger than the grain size already loses everything it can, so the vertical axis, which is never closer than about 41 degrees to the line of flight at this latitude, varies by only 3 percentage points.
- The horizontal axis at azimuth 90 degrees gets almost parallel to the flight at sidereal hour 5.2, so that the interference survives (0.990); six hours later it is across it (0.820).
- At the equator the north-south axis is the Earth's rotation axis and has a constant angle to the flight (`s` = cos^2 of the declination = 0.985): no daily change. At the pole the vertical axis is the same.

## How it was checked

Eight checks stated in advance, all passed: unit vectors, the mean over the day (exact formula), the extremes of the vertical axis (after addendum 1), landmarks of the galactic frame (galactic centre and pole), opposite azimuths, the constant case at the pole, reproducibility byte for byte, and the agreement of the two independent methods to 1e-6 in `s` at all 1440 samples, three latitudes and 13 axes. The Hipparcos matrix quoted to ten digits is not orthogonal to 1e-12, so the direction vector is normalised, as the protocol's definitions say.

**One error in the protocol, found by the author of method B.** Check C3 had a sign wrong: at hour angle 180 degrees the vertical component is minus cos(latitude + declination), so over the day it changes sign and the maximum of `s` is 1. Addendum 1 corrects it. The error was in a closed formula and was found before any table existed; no tolerance was changed.

## Limits

- The visibility ratio uses the largest strength allowed by D1-117, so it is the **largest** effect that the idea allows, not a prediction of the strength. The grain size is not known. If the field does not exist, nothing here is seen.
- Only the velocity of the Sun is used. The Earth moves round the Sun at about 30 km/s, which changes the velocity by up to 8 percent over the year (a yearly signal) and is not included.
- The visibility ratio is the factor of one loss only; a real apparatus has other losses, and a test would look for the modulation with the sidereal period, not for the absolute value.
- A real axis is not exactly horizontal or vertical, and the molecule beam of a real apparatus has its own geometry; which axis counts for a given apparatus is for its builders.

## Novelty

`reformulation` (geometry of known quantities applied to part 6 of D1-115). Not `new`. A daily modulation of decoherence from a motion through a medium is the idea of dark-matter searches (Riedel 2013; Riedel and Yavin 2017); the second literature search ([Section G of the literature note](../uneven-field/literature.md)) found no such proposal for collapse-type or frozen random noise.

## Reproduction

~~~sh
OPENBLAS_NUM_THREADS=1 uv run python directions/d1-duration/daily-signal/run.py
OPENBLAS_NUM_THREADS=1 uv run pytest tests/ -k daily_signal
~~~
