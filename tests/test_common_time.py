"""A common time as rank one of the matrix of rates (ARC-058, D1-068 to D1-072)."""

import json
from pathlib import Path

import numpy as np
import pytest
from scipy import constants

from hrcm import common_time as ct
from hrcm import dilation

STUDY = Path(__file__).resolve().parents[1] / "directions" / "d1-duration" / "common-time"
THETA = 0.3
MOMENTA = np.array([0.12, 0.28, 0.45, 0.80, 1.20])
SHARES = np.array([0.0, 0.0, 0.1, 0.3, 1.0])
GAPS = np.array([0.1, 0.3, 0.6, 0.9])
SPEEDS = np.array([0.1, 0.2, 0.4, 0.6])
MEV = constants.mega * constants.electron_volt
MUON = 105.6583755 * MEV
LITHIUM_ION = (7.0160034 * constants.atomic_mass - constants.electron_mass) * constants.c**2


# --- D1-068: processes carried by one excitation ------------------------------------------


def test_minors_on_one_carrier_are_share_difference_times_rate_difference():
    rates = dilation.gap_rate(MOMENTA, THETA)
    found = ct.minors(ct.shared_carrier_rates(SHARES, MOMENTA, THETA))
    expected = np.einsum("ik,jl->ikjl", SHARES[:, None] - SHARES[None, :], rates[None, :] - rates[:, None])
    assert np.abs(found - expected).max() < 1e-15
    assert np.abs(found[0, 1]).max() < 1e-15 and abs(found[0, 2, 0, 4]) > 0.05


@pytest.mark.parametrize("dispersion", ["walk", "dirac"])
def test_one_carrier_has_a_common_time_exactly_for_equal_shares(dispersion):
    equal = ct.shared_carrier_rates(np.full(4, 0.2), MOMENTA, THETA, dispersion)
    mixed = ct.shared_carrier_rates(SHARES, MOMENTA, THETA, dispersion)
    assert ct.singular_values(equal)[1] < 1e-15
    assert ct.cross_ratios(equal) == pytest.approx(1)
    values = ct.singular_values(mixed)
    assert values[1] > 0.05 and values[2] < 1e-15


def test_the_rate_from_eigenphases_tends_to_the_first_order_matrix():
    first = ct.shared_carrier_rates(SHARES, MOMENTA, THETA)
    errors = []
    for energy in (1e-2, 1e-3, 1e-4):
        finite = ct.finite_rates(np.full(len(SHARES), energy), SHARES, MOMENTA, THETA)
        errors.append(np.abs(finite - first).max())
    assert errors[0] < 0.02 and errors[1] == pytest.approx(errors[0] / 10, rel=0.05)
    assert errors[2] == pytest.approx(errors[1] / 10, rel=0.05)


def test_unequal_internal_energies_break_rank_one_at_second_order():
    energies = np.array([0.002, 0.004, 0.008, 0.016])
    for dispersion in ("walk", "dirac"):
        small = ct.singular_values(ct.finite_rates(energies, np.zeros(4), MOMENTA, THETA, dispersion))[1]
        large = ct.singular_values(ct.finite_rates(4 * energies, np.zeros(4), MOMENTA, THETA, dispersion))[1]
        assert 0 < small < 5e-3 and large == pytest.approx(4 * small, rel=0.1)


# --- D1-069: carriers of different gaps at equal speeds -----------------------------------


def test_momentum_at_speed_inverts_the_group_velocity():
    for theta in GAPS:
        speeds = SPEEDS[SPEEDS < np.cos(theta)]
        k = ct.momentum_at_speed(speeds, theta)
        assert dilation.group_velocity(k, theta) == pytest.approx(speeds, abs=1e-14)
        assert dilation.gap_rate(k, theta) == pytest.approx(np.sqrt(1 - speeds**2 / np.cos(theta) ** 2), abs=1e-12)
    with pytest.raises(ValueError):
        ct.momentum_at_speed(0.9, 0.6)


def test_squared_rates_of_different_carriers_have_rank_two():
    squares = ct.carrier_rates(GAPS, SPEEDS) ** 2
    assert squares == pytest.approx(1 - np.outer(1 / np.cos(GAPS) ** 2, SPEEDS**2), abs=1e-15)
    inverse = 1 / np.cos(GAPS) ** 2
    expected = np.einsum(
        "ik,jl->ikjl", inverse[:, None] - inverse[None, :], SPEEDS[None, :] ** 2 - SPEEDS[:, None] ** 2
    )
    assert np.abs(ct.minors(squares) - expected).max() < 1e-15
    values = ct.singular_values(squares)
    assert values[1] > 0.01 and values[2] < 1e-15


def test_different_gaps_have_no_common_time_and_equal_gaps_have_one():
    rates = ct.carrier_rates(GAPS, SPEEDS)
    ratios = ct.cross_ratios(rates)
    for i in range(len(GAPS)):
        for k in range(i + 1, len(GAPS)):
            for j in range(len(SPEEDS)):
                for m in range(j + 1, len(SPEEDS)):
                    assert ratios[i, k, j, m] < 1 - 1e-4  # the larger gap is slowed more at the larger speed
    assert ct.singular_values(rates)[1] > 1e-3
    assert ct.singular_values(ct.carrier_rates(np.full(4, 0.6), SPEEDS))[1] < 1e-15
    assert ct.singular_values(ct.carrier_rates(GAPS, SPEEDS, dispersion="dirac"))[1] < 1e-15


def test_small_gaps_break_the_common_time_by_the_square_of_the_rest_phase():
    gaps = np.array([1e-3, 2e-3, 3e-3])
    rates = ct.carrier_rates(gaps, SPEEDS)
    boost = SPEEDS**2 / (1 - SPEEDS**2)
    logs = np.log(ct.cross_ratios(rates))
    expected = -0.5 * np.einsum("ik,jl->ikjl", (gaps**2)[:, None] - (gaps**2)[None, :], boost[:, None] - boost[None, :])
    assert logs == pytest.approx(expected, rel=1e-4, abs=1e-12)
    # deviations of three carriers stand in the ratio of differences of squared rest phases
    assert logs[0, 1, 0, 3] / logs[0, 2, 0, 3] == pytest.approx((1 - 4) / (1 - 9), rel=1e-4)


def test_returns_of_a_two_level_process_give_the_same_rates():
    for theta in (0.3, 0.6):
        for speed in (0.2, 0.6):
            k = float(ct.momentum_at_speed(speed, theta))
            found = ct.beat_rate(k, theta, 0.01, 1200)
            assert found == pytest.approx(np.sqrt(1 - speed**2 / np.cos(theta) ** 2), rel=0.01)
    slow, fast = (float(ct.momentum_at_speed(v, 0.3)) for v in (0.2, 0.6))
    other_slow, other_fast = (float(ct.momentum_at_speed(v, 0.6)) for v in (0.2, 0.6))
    ratio = ct.beat_rate(slow, 0.3, 0.01, 1200) * ct.beat_rate(other_fast, 0.6, 0.01, 1200)
    ratio /= ct.beat_rate(fast, 0.3, 0.01, 1200) * ct.beat_rate(other_slow, 0.6, 0.01, 1200)
    assert ratio == pytest.approx(ct.cross_ratios(ct.carrier_rates([0.3, 0.6], [0.2, 0.6]))[0, 1, 0, 1], rel=0.02)
    assert ratio < 0.92


# --- D1-072: two measurements read through one step ---------------------------------------


def test_ion_clocks_bound_the_step_and_fix_what_muons_may_show():
    tangent = ct.tangent_bound(0.338, 2.3e-9)
    assert tangent == pytest.approx(3.566e-8, rel=1e-3)
    assert ct.rate_deficit(0.338, tangent) == pytest.approx(2.3e-9, rel=1e-6)
    step = ct.common_step(0.338, 2.3e-9, LITHIUM_ION)
    assert step == pytest.approx(1.902e-29, rel=1e-3)
    assert step * constants.c == pytest.approx(5.70e-21, rel=2e-3)
    muon_gap = ct.gap_for_step(step, MUON)
    assert muon_gap == pytest.approx(3.053e-6, rel=1e-3)
    muon_speed = np.sqrt(1 - 1 / 29.33**2)
    assert ct.rate_deficit(muon_speed, np.tan(muon_gap) ** 2) == pytest.approx(4.0e-9, rel=0.01)
    # the muon measurement alone allows a step about seven hundred times longer
    alone = ct.common_step(muon_speed, 2e-3, MUON)
    assert alone / step == pytest.approx(705, rel=0.01)
    assert alone == pytest.approx(dilation.step_duration(dilation.gap_bound(29.33, 2e-3), MUON), rel=2e-3)


def test_saved_tables_are_reproduced():
    saved = json.loads((STUDY / "results.json").read_text(encoding="utf-8"))
    shared = ct.shared_carrier_rates(saved["shares"], saved["momenta"], saved["theta"])
    assert np.asarray(saved["shared_rates"]) == pytest.approx(shared, abs=1e-12)
    carriers = ct.carrier_rates(saved["gaps"], saved["speeds"])
    assert np.asarray(saved["carrier_rates"]) == pytest.approx(carriers, abs=1e-12)
    assert saved["carrier_singular_values"] == pytest.approx(ct.singular_values(carriers), abs=1e-12)
    assert saved["step_seconds"] == pytest.approx(ct.common_step(0.338, 2.3e-9, LITHIUM_ION), rel=1e-9)
