import numpy as np
import pytest
from scipy.linalg import expm

from hrcm import record_persistence as rp


def test_pulse_truth_table_and_hermitian_hamiltonians():
    pulse = expm(-1j*rp.copy_h())
    assert rp.entry_error(pulse, rp.copy_truth()) <= rp.MATRIX_TOL
    assert abs(pulse[14, 8]-1) <= rp.MATRIX_TOL  # C=1, AB=00, S=0.
    for mode in rp.MODES:
        h = rp.storage_h(mode, .001)
        assert rp.entry_error(h, h.conj().T) <= rp.MATRIX_TOL
    read = rp.Reading("ref0", pulse)
    assert rp.entry_error(read.pulse, read.transform(pulse)) <= rp.MATRIX_TOL


def test_calibration_ties_and_reference_c_local_unreadability():
    pulse = expm(-1j*rp.copy_h())
    readings = [rp.Reading(label, pulse) for label in ("identity", "ref0")]
    rows, maps = rp.calibrate(readings)
    assert all(r["status"] == "pass" for r in rows)
    for reg in "AB":
        for aux in rp.AUXILIARIES:
            assert tuple(maps[aux, "ref0", "physical", reg]) == (0, 1)
            assert tuple(maps[aux, "ref0", "coordinate", reg]) == (0, 0)
    assert rp.decoder(np.array([[.4, .6], [.6, .4]])) is None


def test_echo_reverses_known_storage_but_copy_only_can_retain_phase():
    pulse = expm(-1j*rp.copy_h())
    rp0 = rp.Reading("identity", pulse)
    rp1 = rp.Reading("ref2", pulse)
    for reading in (rp0, rp1):
        s = reading.transform(rp.prepare("+", "0"))
        m = reading.transform(rp.prepare("mix", "0"))
        u = reading.storage("source", 0., 1.)
        forward = u @ reading.pulse
        stored = rp.shift_density(forward, s)
        stored_mix = rp.shift_density(forward, m)
        assert rp.trace_distance(stored, stored_mix) == pytest.approx(.5, abs=1e-10)
        undo = reading.pulse.conj().T
        inverse = rp.shift_density(undo, stored)
        echo = rp.shift_density(undo @ u.conj().T, stored)
        echo_mix = rp.shift_density(undo @ u.conj().T, stored_mix)
        coh = reading.physical["coherence"]
        assert rp.observe(echo, coh) == pytest.approx(.5, abs=1e-10)
        assert rp.observe(echo_mix, coh) == pytest.approx(0., abs=1e-10)
        assert abs(rp.observe(inverse, coh)-.5) > 1e-3


def test_support_failures_remain_distinct_from_ineligible_cases():
    assert rp.leakage(True, True, 0., .02, .02)[0] == "pass"
    assert rp.leakage(True, True, 1e-9, 0., .02)[0] == "fail"
    assert rp.leakage(True, True, 0., .021, .02)[0] == "fail"
    assert rp.leakage(False, True, .3, .3, .02)[0] == "ineligible"
    assert rp.leakage(False, False, None, None, .02)[0] == "ineligible"


def test_frozen_decoder_is_not_refitted_to_current_reversed_channel():
    mapping = rp.decoder(np.eye(2))
    stats = rp.scoring(np.eye(2)[::-1], mapping)
    assert stats["tv"] == stats["optimal_accuracy"] == 1.
    assert stats["correct0"] == stats["correct1"] == stats["accuracy"] == 0.
