"""Check C5 of the frozen protocol of the daily signal: method A (matrices, src/hrcm/daily_signal.py)
and method B (spherical triangles, directions/d1-duration/daily-signal/replication.py), written
independently, agree in s = sin^2(alpha) to 1e-6 at every sample, for every axis and latitude."""
import importlib.util
from pathlib import Path

import numpy as np

from hrcm import daily_signal

PATH = Path(__file__).resolve().parents[1] / "directions" / "d1-duration" / "daily-signal" / "replication.py"
spec = importlib.util.spec_from_file_location("daily_signal_replication", PATH)
replication = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replication)

LATITUDES = [0.0, 48.21, 90.0]
AXES = ["vertical"] + [float(a) for a in range(0, 180, 15)]


def test_methods_agree_at_every_sample_axis_and_latitude():
    worst = 0.0
    for latitude in LATITUDES:
        for axis in AXES:
            a = np.asarray(daily_signal.axis_s(latitude, axis))
            b = np.asarray(replication.s_curve(latitude, axis))
            assert a.shape == b.shape == (1440,)
            worst = max(worst, float(np.max(np.abs(a - b))))
    assert worst < 1e-6, worst


def test_the_two_routes_to_the_equatorial_direction_agree():
    alpha_a, delta_a = daily_signal.velocity_equatorial()
    alpha_b, delta_b = replication.equatorial(264.021, 48.253)
    assert abs(alpha_a - alpha_b) < 1e-6 and abs(delta_a - delta_b) < 1e-6
    assert abs(alpha_a - 167.94) < 0.01 and abs(delta_a + 6.944) < 0.01
