import numpy as np
import pytest

from hrcm import clock_agreement as ca


def test_unwrapped_rotor_path_and_theorem_hypotheses():
    sample = ca.rotor_observation(4., 5., 4.)
    assert sample["angle"] > 2*np.pi
    assert sample["read"] == pytest.approx(4*np.sqrt(1.25))
    assert abs(sample["read"]-4) < sample["bound"]
    assert ca.rotor_observation(2., .5, 1.)["bound"] is None
    assert ca.comparison(True, .3, .2, "")[0] == "fail"
    assert ca.comparison(False, .3, None, "test failed assumption")[0] == "ineligible"


def test_coordinate_reference_bit_can_start_excited_and_reverse_frequency():
    data = ca.quantum_case("standard", 0., "ref0", 0)
    synthetic_h = np.diag(np.arange(16, dtype=float))
    m = np.zeros((16, 16))
    # The signed control convention does not reorder an excited coordinate bit.
    m[8, 0] = 1
    phase = ca.phase_evolution(synthetic_h, ca.prepared_pair(8, 0), m)
    assert phase["w"] == pytest.approx(-8., abs=1e-10)
    assert data["physical_v"] ^ data["u"] == 15
    assert data["coordinate_v"] ^ data["u"] == 8
    assert data["coordinate_kind"] == "collective"
    assert data["physical_status"] == data["coordinate_status"] == "pass"


def test_transport_signed_control_and_full_hamiltonian_scale():
    for reading in ("identity", "ref1", "ref3"):
        standard = ca.quantum_case("standard", 1/64, reading, 1)
        scale = ca.quantum_case("uniform_scale", 1/64, reading, 1)
        assert standard["physical_w_energy"] == pytest.approx(1.31*(1-.7/64), abs=1e-10)
        assert standard["physical_w_phase"] == pytest.approx(standard["physical_w_energy"], abs=1e-10)
        assert standard["coherence_transport_error"] <= 1e-12
        assert standard["population_transport_error"] <= 1e-12
        assert scale["coordinate_w_phase"] == pytest.approx(2*standard["coordinate_w_energy"], abs=1e-10)
        assert scale["physical_w_phase"] == pytest.approx(2*standard["physical_w_energy"], abs=1e-10)
        assert scale["a1"] == standard["a1"]
        if reading != "ref1":
            assert standard["coordinate_kind"] == "local"
            assert standard["comparison"] == "numerically_compatible"


def test_rank_thresholds_and_scoped_invalidity(monkeypatch):
    assert ca.rank_diagnostic(np.diag([1., 1e-10, 0.]))[2] == "compatible"
    assert ca.rank_diagnostic(np.diag([1., 1e-8, 0.]))[2] == "unresolved"
    assert ca.rank_diagnostic(np.diag([1., 1e-6, 0.]))[2] == "incompatible"
    assert ca.rank_diagnostic(np.zeros((3, 3)))[2] == "unresolved"
    assert ca.rank_diagnostic(np.diag([1., np.nan, 0.]))[2] == "unresolved"
    assert ca.frequency_comparison(0., True, False) == "unresolved"
    assert ca.frequency_comparison(1e-9, True, True) == "unresolved"
    # Small synthetic rank case: a failed coordinate-only check does not
    # invalidate a physical matrix from those same experiments.
    monkeypatch.setattr(ca, "PATTERNS", {})
    monkeypatch.setattr(ca, "VARIANTS", ("standard",))
    monkeypatch.setattr(ca, "READINGS", ("identity",))
    rows = [dict(variant="standard", reading="identity", probe=i,
                 physical_w_energy=ca.GAPS[i], coordinate_w_energy=ca.GAPS[i],
                 physical_status="pass",
                 coordinate_status="fail" if strength == 0 and i == 0 else "pass",
                 **{"lambda": strength})
            for strength in ca.LAMBDAS for i in range(3)]
    physical, coordinate = ca.rank_rows([], rows)
    assert physical["status"] == "compatible"
    assert coordinate["status"] == "unresolved"
