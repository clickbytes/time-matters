from pathlib import Path
import runpy

import numpy as np
import pytest
from scipy.linalg import expm

from hrcm import record_persistence_replication as b


def test_truth_table_is_the_frozen_copy_pulse_without_symbol_phase():
    pulse_h = np.zeros((16, 16))
    for z in range(8, 16):
        pulse_h[z, z] = np.pi
        pulse_h[z, z ^ 4] = -np.pi/2
        pulse_h[z, z ^ 2] = -np.pi/2
    expected = expm(-1j*pulse_h)
    np.testing.assert_allclose(b.copy_permutation(), expected, atol=1e-12, rtol=0)


def test_fixed_decoder_reference_c_has_agreement_but_no_information():
    setting = ("+", True, "source", 0., 4.)
    physical = b.case("mixture", *setting, 0, "physical")
    coordinate = b.case("mixture", *setting, 0, "coordinate")
    assert physical["decode"]["a"] == pytest.approx(1.)
    assert coordinate["decode"]["a"] == pytest.approx(.5)
    assert coordinate["channel"]["a"]["decoder"] == (0, 0)
    assert coordinate["channel"]["a"]["tv"] <= 1e-10
    assert coordinate["agree"]["ab"] == pytest.approx(1.)
    assert not coordinate["same_effect"]["a0"] and coordinate["same_effect"]["ab"]
    assert physical["same_effect"] == coordinate["same_effect"]
    assert not physical["same_effect"]["ac"]


def test_no_copy_gate_and_source_agreement_lapse_are_distinct():
    absent = b.case("1", "0", False, "source", .01, 4., None, "physical")
    assert absent["leak_ab"]["status"] == "pass"
    assert absent["leak_ac"]["status"] == "ineligible"
    assert absent["leak_a"]["status"] == "ineligible"
    present = b.case("1", "0", True, "source", .01, 4., None, "physical")
    assert present["leak_a"]["status"] == "pass"
    assert present["decode"]["a"] == pytest.approx(1.)
    assert present["agree"]["ac"] < 1.


def test_copy_only_and_full_echo_do_not_test_same_reversal():
    coherent = b.case("+", "+", True, "register", .01, 4., 1, "physical")
    incoherent = b.case("mixture", "+", True, "register", .01, 4., 1, "physical")
    assert coherent["distance"] == pytest.approx(.5)
    assert coherent["decode"]["a"] is None
    assert coherent["echo_x"] == pytest.approx(1.)
    assert incoherent["echo_x"] == pytest.approx(0., abs=1e-10)
    assert abs(coherent["inv_x"]-coherent["echo_x"]) > 1e-3


def test_mixture_uses_current_conditionals_with_calibrated_decoder():
    args = ("+", True, "register", .01, 4., 3, "physical")
    basis0 = b.case("0", *args)
    basis1 = b.case("1", *args)
    mixed = b.case("mixture", *args)
    assert mixed["decode"]["a"] == pytest.approx((basis0["decode"]["a"]+basis1["decode"]["a"])/2)
    assert mixed["decode"]["a"] < 1
    assert mixed["channel"]["a"]["decoder"] == (0, 1)


def _verifier():
    path = Path(__file__).resolve().parents[1]/"directions/d5-subsystems/records/verify.py"
    return runpy.run_path(str(path))


@pytest.mark.parametrize(("payload", "message"),
                         [("key,value\na,1\n", "missing"),
                          ("key,value\na,1\na,2\n", "duplicate")])
def test_verifier_rejects_bad_inventory(tmp_path, payload, message):
    p = tmp_path/"example.csv"
    p.write_text(payload, encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        _verifier()["load"](p, lambda row: row["key"], {"a", "b"}, ("key", "value"))


def test_verifier_rejects_changed_decoder_and_coherent_symbol_score():
    methods = _verifier()
    row = dict(p00="1", p01="0", p10="1", p11="0", decode0="0", decode1="1")
    with pytest.raises(ValueError, match="changed fixed decoder"):
        methods["binary_laws"](row, (1., 0.), (1., 0.), (0, 0))
    with pytest.raises(ValueError, match="not applicable"):
        methods["compare"]({"decode_A": "1"}, "decode_A", None)
