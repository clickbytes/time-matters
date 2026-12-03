"""Writes signal.csv of the daily-signal study (issue #20), method A of protocol.md.

Run with `OPENBLAS_NUM_THREADS=1 uv run python directions/d1-duration/daily-signal/run.py`.

Columns of signal.csv (one row per latitude, axis and separation; numbers are written with format(x, '.10g')):
  latitude_deg   laboratory latitude, degrees north (48.21, 0, 90)
  axis           "vertical" or the azimuth of a horizontal axis in degrees from north towards east (0, 15, ..., 165)
  separation_m   the separation d of the interferometer, in m (2.66e-7 of Fein et al., or 1e-7 = l)
  s_mean         mean of s = sin^2(angle between axis and velocity) over the 1440 sidereal samples
  s_min, s_max   minimum and maximum of s over the day
  t_min_h        sidereal time in hours (L / 15) of the first sample at the minimum of s
  t_max_h        the same for the maximum of s
  depth          (s_max - s_min) / (s_max + s_min)
  vis_at_s_min   visibility ratio exp(-Var / 2) for this separation at the sample of the minimum of s
  vis_at_s_max   the same at the sample of the maximum of s
  vis_mean       mean over the 1440 samples of the visibility ratio computed at each sample
Where s is constant (latitude 90, vertical axis) the two times are set by rounding noise and mean nothing.
"""
import csv
import sys
from pathlib import Path

from hrcm import daily_signal as ds

HERE = Path(__file__).parent
COLUMNS = list(ds.COLUMNS)


def cell(value):
    return value if isinstance(value, str) else format(value, ".10g")


def write_signal(path):
    """Write the table of `ds.table_rows()` to `path`; returns the number of data rows."""
    rows = ds.table_rows()
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(COLUMNS)
        for row in rows:
            writer.writerow([cell(row[name]) for name in COLUMNS])
    return len(rows)


def main():
    target = HERE / "signal.csv"
    count = write_signal(target)
    alpha, delta = ds.velocity_equatorial()
    print(f"wrote {target} ({count} rows); velocity direction alpha = {alpha:.5f} deg, delta = {delta:.5f} deg")
    return 0


if __name__ == "__main__":
    sys.exit(main())
