import numpy as np
import pytest

from hrcm.clock_transfer import transfer_readings


@pytest.mark.parametrize("detuning", [0.0, 0.01, 0.1, -0.1])
@pytest.mark.parametrize("epoch", [0.0, 2.5])
def test_fixed_preparation_and_epoch_dependence(detuning, epoch):
    spread, rows = transfer_readings(detuning, epoch)
    time, error_a, error_b = rows.T
    np.testing.assert_allclose(error_a, 0, atol=1e-14)
    np.testing.assert_allclose(error_b, abs(np.sin(detuning * (time - epoch) / 2)), atol=1e-14)
    assert spread == pytest.approx(abs(detuning) / 2)


def test_first_failure_is_a_resolved_tick_of_the_calibrated_clock():
    _, rows = transfer_readings(0.1)
    assert np.flatnonzero(rows[:, 2] > 0.1)[0] == 11
    assert rows[10, 2] == pytest.approx(0.09801714)
    assert rows[11, 2] == pytest.approx(0.10778246)
    assert transfer_readings(0.01)[1][:, 2].max() < 0.1


def test_stationary_selection_rule_by_energy_blocks():
    # Integer energy units avoid a floating-point degeneracy threshold.
    levels, omega = 8, 10
    clock = np.arange(levels)
    occupations = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    history = np.zeros((levels, 4))
    history[4 - occupations @ [1, 3], np.arange(4)] = 0.5
    density = np.outer(history.ravel(), history.ravel())
    for gap_b, expected_b in [(30, 0.5), (31, 0.0)]:
        energies = (omega * clock[:, None] + occupations @ [omega, gap_b]).ravel()
        stationary = np.where(energies[:, None] == energies[None, :], density, 0)
        for k in range(levels):
            pointer = np.exp(2j * np.pi * clock * k / levels) / np.sqrt(levels)
            joint = np.einsum("i,iajb,j->ab", pointer, stationary.reshape(levels, 4, levels, 4),
                              pointer.conj()).reshape(2, 2, 2, 2)
            assert joint.reshape(4, 4).trace() == pytest.approx(1 / levels)
            rho_a = levels * np.trace(joint, axis1=1, axis2=3)
            rho_b = levels * np.trace(joint, axis1=0, axis2=2)
            assert abs(rho_a[0, 1]) == pytest.approx(0.5)
            assert abs(rho_b[0, 1]) == pytest.approx(expected_b)
