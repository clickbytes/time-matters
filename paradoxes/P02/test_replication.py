"""Tests of the independent P02 replication (renewal recursion against sparse matrix powers)."""

import numpy as np
import pytest

from paradoxes.P02 import replication as R

TICKS = 1500
LO = 1400  # segment half-length: round trips from D within 1500 ticks stay inside


@pytest.fixture(scope="module")
def state():
    theta, vel = 0.3, [0.6]
    psi, (k, om, chi, c), xs = R.initial_segment(theta, vel, 10.0, -LO, LO)
    a = R.free_amplitudes(theta, k, om, chi, c, TICKS)
    g = R.return_matrices(theta, TICKS)
    gammas = (0.03, 1.0)
    f = R.renewal(a, g, gammas)
    return theta, psi, (k, c), f, gammas


def test_eigenvector_and_initial_norm(state):
    theta, psi, (k, c), _, _ = state
    om, chi = R.eigvec_plus(0.7, theta)
    u = np.diag([np.exp(-0.7j), np.exp(0.7j)]) @ np.array(
        [[np.cos(theta), -1j * np.sin(theta)], [-1j * np.sin(theta), np.cos(theta)]]
    )
    assert np.allclose(u @ chi, np.exp(-1j * om) * chi, atol=1e-13)
    assert np.sum(np.abs(psi) ** 2) == pytest.approx(1.0, abs=1e-12)


def test_renewal_equals_sparse_matrix_powers(state):
    theta, psi, _, f, gammas = state
    for i, gamma in enumerate(gammas):
        fs = R.sparse_fpt(theta, gamma, psi, TICKS, -LO, LO)
        assert np.abs(f[i] - fs).max() < 1e-12
        assert f[i].sum() == pytest.approx(fs.sum(), rel=1e-10)


def test_pdet_and_tv_against_known_values(state):
    _, _, (k, c), f, _ = state
    p003, p1 = f[0].sum(), f[1].sum()
    # values of the full 6000-tick run; a tail of 9e-5 is detected after tick 1500
    assert p1 == pytest.approx(0.738936, abs=2e-4)
    assert 0.0504 < p003 < 0.0506
    tv = R.tv(f[0], f[1])
    assert 0.08 < tv < 0.10
    # Zeno-like reflection at gamma = 1: stationary scattering has T = 0, A = 2v/(1+v)
    plane = float(np.sum(np.abs(c) ** 2 * R.plane_wave_detection(k, 0.3)))
    assert p1 == pytest.approx(plane, abs=2e-4)


def test_no_detection_before_the_light_cone(state):
    _, psi, _, f, _ = state
    prob = np.sum(np.abs(psi.reshape(-1, 2)) ** 2, axis=1)
    xs = np.arange(-LO, LO + 1)
    cone = -int(xs[np.nonzero(prob > 1e-20)[0].max()])
    first = int(np.nonzero(f[1] > 1e-12)[0][0]) + 1
    assert first > cone
    assert np.all(f[:, : cone - 1] < 1e-15)


def test_projective_detection_of_a_packet_is_the_average_of_two_v_over_one_plus_v(state):
    """Coordinator's check of the plane-wave formula A = 2v/(1+v) on the theta = 0.3, v0 = 0.6 packet."""
    theta, _, (k, c), f, gammas = state
    predicted = float(np.sum(np.abs(c) ** 2 * R.plane_wave_detection(k, theta)))
    measured = float(f[list(gammas).index(1.0)].sum())
    # within 1500 ticks the slowest components have not all arrived, so the measured value lies just below
    assert 0 <= predicted - measured < 1e-3
