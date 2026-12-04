import csv
from pathlib import Path
import runpy

import numpy as np
import pytest

from hrcm import contact_pair, ranged_pair as rp
from hrcm.dispersion import coin


def curvature(f, h=1e-3):
    return (-f(2*h) + 16*f(h) - 30*f(0) + 16*f(-h) - f(-2*h)) / (12*h*h)


def test_target_phase_step_unitarity_and_contact_recovery():
    n, k, gaps = 14, .037, (.2, .4)
    test = rp.operator(k, gaps, rp.phase_profile(n, .5, 6)).toarray()
    assert np.linalg.norm(test.conj().T @ test - np.eye(4*n), ord=2) < 1e-12
    phase = np.zeros(n)
    phase[0] = -.2
    ours = rp.operator(k, gaps, phase).toarray()
    assert np.max(abs(ours - contact_pair.operator(n, k, gaps, -.2))) < 1e-12
    r = rp.signed_sites(n)
    assert np.array_equal(r, [0, 1, 2, 3, 4, 5, 6, -7, -6, -5, -4, -3, -2, -1])
    assert rp.phase_profile(n, .5, 6)[6] == 0


def test_single_phase_and_curvature():
    theta, k = .2, .13
    step = np.diag(np.exp(-1j * np.array([k, -k]))) @ coin(theta)
    phases = -np.angle(np.linalg.eigvals(step))
    expected = np.arccos(np.cos(k)*np.cos(theta))
    assert max(phases) == pytest.approx(expected, abs=1e-12, rel=0.)
    assert rp.single_phase(k, theta) == pytest.approx(expected, abs=1e-12, rel=0.)
    assert curvature(lambda q: rp.single_phase(q, theta)) == pytest.approx(
        1 / np.tan(theta), abs=1e-6, rel=0.)


def test_free_pair_fixed_mode_and_moving_edge():
    n, gaps = 8, (.2, .4)

    def fixed(k):
        steps = [np.diag(np.exp(-.5j * k * np.array([1, -1]))) @ coin(theta)
                 for theta in gaps]
        w = sum(max(-np.angle(np.linalg.eigvals(u))) for u in steps)
        assert w == pytest.approx(sum(rp.single_phase(k/2, theta) for theta in gaps),
                                  abs=1e-12, rel=0.)
        return w

    def edge(k):
        return rp.free_arcs(k, gaps)[0][0]

    k = .013
    phases = -np.angle(np.linalg.eigvals(rp.operator(k, gaps, np.zeros(n)).toarray()))
    assert min(abs(phases - fixed(k))) < 1e-12
    assert curvature(fixed) == pytest.approx(sum(1/np.tan(g) for g in gaps)/4,
                                             abs=1e-6, rel=0.)
    assert curvature(edge) == pytest.approx(1/sum(np.tan(g) for g in gaps),
                                            abs=1e-6, rel=0.)
    assert edge(k) < fixed(k)
    p = np.linspace(-np.pi, np.pi, 8193)
    for (a, b), (lo, hi) in zip(((1, 1), (1, -1), (-1, 1), (-1, -1)),
                               rp.free_arcs(k, gaps), strict=True):
        w = a*rp.single_phase((k+p)/2, gaps[0]) + b*rp.single_phase((k-p)/2, gaps[1])
        assert w.min() >= lo-1e-12 and w.max() <= hi+1e-12
        assert w.min() - lo < 1e-6 and hi - w.max() < 1e-6


def test_saved_contact_phase_and_q():
    table = Path(__file__).parents[1] / "directions/d1-duration/weak-pair/results.csv"
    with table.open(newline="") as f:
        saved = next(r for r in csv.DictReader(f) if r["row"] == "ring_2N1"
                     and r["family"] == "0.2:0.4" and int(r["inverse_lambda"]) == 1
                     and float(r["phi"]) == -.2 and r["primary"] == "True")
    n, gaps = int(saved["ring"]), (.2, .4)
    phase = np.zeros(n)
    phase[0] = -.2
    pairs, complete = rp.nearest(rp.operator(0., gaps, phase), .5925)
    assert complete
    rest = max((x for x in pairs if .2 < x.w < .6), key=lambda x: x.w)
    assert rest.w == pytest.approx(float(saved["w0"]), abs=1e-9, rel=0.)
    h = .01 * rest.w
    velocities = []
    for k in (-h, h):
        pairs, complete = rp.nearest(rp.operator(k, gaps, phase), rest.w+.0001)
        assert complete
        tracked = max(pairs, key=lambda x: rp.overlap(rest.psi, x.psi))
        velocities.append(np.sum(abs(tracked.psi.reshape(-1, 4))**2 * rp.SPEED))
    q = rest.w * (velocities[1] - velocities[0])/(2*h)
    assert q == pytest.approx(float(saved["J_w0"]), abs=1e-4, rel=0.)


def test_ring_overlap_uses_centered_interval():
    a = np.zeros((10, 4), dtype=complex)
    b = np.zeros((20, 4), dtype=complex)
    a[0, 1], a[-1, 2] = .6, .8j
    b[0, 1], b[-1, 2] = .3, .4j
    b[5, 0] = np.sqrt(.75)  # Just outside [-5, 4].
    assert rp.ring_overlap(a.ravel(), b.ravel()) == pytest.approx(1.)


def test_missing_candidate_preserves_row_and_reason(monkeypatch):
    monkeypatch.setattr(rp, "nearest", lambda *args: ([], True))
    small = rp.solve_ring(1., 8, 8)
    large = rp.solve_ring(1., 8, 16)
    rp.compare_rings(small, large)
    script = Path(__file__).parents[1] / "directions/d1-duration/ranged-pair/reproduce.py"
    output_row = runpy.run_path(str(script))["output_row"]
    for n, data in zip((8, 16), (small, large), strict=True):
        row = output_row(data)
        assert (row["lambda"], row["R"], row["N"]) == (1., 8, n)
        assert row["status"] == "unresolved"
        assert "no candidate in rest gap" in row["decision_reason"]
        assert row["candidate_count"] == 0
        assert row["candidate_phase_01"] is row["Q_exploratory"] is row["u_Q_certified"] is None
