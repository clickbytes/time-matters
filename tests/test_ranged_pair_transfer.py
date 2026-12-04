import csv
from pathlib import Path
import runpy

import numpy as np
import pytest

from hrcm.ranged_pair_transfer import (
    free_discriminant,
    free_gap,
    highest_candidate,
    matching,
    original_residual,
    scatter,
    stencils,
    wave_array,
)


def test_local_match_is_unitary_and_its_determinant_phase_agrees():
    s, _, phase = scatter(.55, .01, np.array([-.04, -.03, 0.]), (.2, .4))
    np.testing.assert_allclose(s @ s.conj().swapaxes(-2, -1), np.tile(np.eye(2), (3, 1, 1)),
                               atol=1e-12, rtol=0)
    np.testing.assert_allclose(np.exp(1j*phase), np.linalg.det(s), atol=1e-12, rtol=0)


def test_contact_reconstructs_an_eigenvector_of_the_original_equations():
    theta, k = (.2, .4), .005
    phase = np.array([-.2])
    w, _, _, match = highest_candidate(k, phase, theta)
    psi = wave_array(w, k, 0, phase, theta, 512)
    profile = np.zeros(1024)
    profile[512] = phase[0]
    assert match < 1e-10
    assert original_residual(w, k, theta, profile, psi) < 1e-10


def test_contact_matches_published_row():
    path = Path(__file__).resolve().parents[1]/"directions/d1-duration/weak-pair/results.csv"
    with path.open(newline="") as file:
        target = next(row for row in csv.DictReader(file)
                      if (row["row"], row["family"], row["inverse_lambda"], row["phi"])
                      == ("ring_2N1", "0.2:0.4", "1", "-0.2"))
    theta, phases = (.2, .4), [-.2]
    energy = {p: highest_candidate(p, phases, theta)[0]
              for p in (0., -.01, -.005, -.0025, -.00125, .00125, .0025, .005, .01)}
    assert energy[0.] == pytest.approx(float(target["w0"]), abs=1e-9)
    _, rich = stencils(energy)
    assert energy[0.]*rich[-1] == pytest.approx(float(target["J_w0"]), abs=1e-4)


def test_moving_free_gap_and_lift_on_a_small_control():
    theta = (.2, .4)
    k = .009
    lo, hi = free_gap(k, theta)
    assert hi > sum(theta)
    assert lo > abs(theta[1]-theta[0])
    assert abs(free_discriminant(lo, k, theta)) < 1e-12
    assert abs(free_discriminant(hi, k, theta)) < 1e-12
    points = np.linspace(lo+1e-6, hi-1e-6, 40)
    assert min(free_discriminant(w, k, theta) for w in points) > 0
    phase = [matching(w, k, [-.04, -.02, -.04], theta) for w in points]
    assert min(np.diff(phase)) > 0


ARTIFACTS = Path(__file__).resolve().parents[1]/"directions/d1-duration/ranged-pair"


def _alter(tmp_path, name, mutate):
    with (ARTIFACTS/name).open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        fields = reader.fieldnames
    mutate(rows)
    with (tmp_path/name).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fields)
        writer.writeheader()
        writer.writerows(rows)


def test_verifier_rejects_missing_primary_row(tmp_path):
    verifier = runpy.run_path(str(ARTIFACTS/"verify.py"))
    _alter(tmp_path, "results.csv", lambda rows: rows.pop())
    with pytest.raises(ValueError, match="missing"):
        verifier["primary"](tmp_path)


def test_verifier_rejects_tampered_primary_stencil(tmp_path):
    verifier = runpy.run_path(str(ARTIFACTS/"verify.py"))
    _alter(tmp_path, "results.csv", lambda rows: rows[0].update({"D_0.005": "0"}))
    with pytest.raises(ValueError, match="raw velocity stencil"):
        verifier["primary"](tmp_path)


def test_verifier_rejects_promoted_continuum_row(tmp_path):
    verifier = runpy.run_path(str(ARTIFACTS/"verify.py"))
    _alter(tmp_path, "continuum.csv", lambda rows: rows[0].update(status="accepted"))
    with pytest.raises(ValueError, match="unsupported promotion"):
        verifier["continuum"](tmp_path)
