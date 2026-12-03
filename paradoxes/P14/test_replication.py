"""Reduced check of the independent real-space replication of P14 (< 60 s)."""

import sys
from pathlib import Path

import numpy as np

from paradoxes.P14 import replication as rep


def test_case_s_matches_zych_and_coherent():
    n, V, _, _ = rep.visibility("S", 1e-2, 1e-2, nmax=800)
    assert abs(np.max(np.abs(V - rep.v_zych("S", 1e-2, 1e-2, n))) - 1.4069e-7) < 1e-9
    assert np.max(np.abs(V - rep.v_coherent("S", 1e-2, 1e-2, n))) < 1e-12


def test_case_v_matches_coherent_not_plain_zych():
    n, V, _, _ = rep.visibility("V", 0.3, 1e-2, nmax=800)
    assert abs(np.max(np.abs(V - rep.v_zych("V", 0.3, 1e-2, n))) - 1.6543e-4) < 1e-6
    assert np.max(np.abs(V - rep.v_coherent("V", 0.3, 1e-2, n))) < 1e-11
    assert abs(V[-1] - 0.998048) < 1e-6


def test_controls():
    n, V, _, _ = rep.visibility("V", 0.3, 0.0, nmax=200)
    assert np.max(np.abs(V - 1)) < 1e-12
    n, V, _, _ = rep.visibility("V", 0.0, 1e-2, nmax=200)
    assert np.max(np.abs(V - 1)) < 1e-10
