"""D1-060 to D1-062: the rate of a carried process as the binding of the two directions of motion."""

import csv
import json
import runpy
from pathlib import Path

import numpy as np
import pytest
from scipy.linalg import expm

from hrcm import binding, dilation
from hrcm.survival import ParentSpectrum

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/binding-rate"
study = runpy.run_path(str(folder / "reproduce.py"))

THETA = 0.3
X, Y, Z = dilation.PAULI
X_PLUS, X_MINUS, GENERIC = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2), np.array([0.6, 0.8j])
SOURCE = ParentSpectrum([-0.07, 0.01, 0.05], [0.2, 0.5, 0.3])
PAIR = ParentSpectrum([-0.04, 0.09], [0.35, 0.65])


def branch_phase(matrix, near):
    """Eigenphase of a unitary 2x2 matrix on the branch whose eigenvalue is closest to exp(-i near)."""
    values = np.linalg.eigvals(matrix)
    return -np.angle(values[np.argmin(np.abs(values - np.exp(-1j * near)))])


def test_velocity_and_rate_are_expectations_of_direction_and_binding():
    for theta in (0.3, 0.9):
        for k in (-1.3, -0.4, 0.12, 0.45, 1.2):
            plus, minus = dilation.branch_spinors(k, theta)
            vector = binding.branch_vector(k, theta)
            rate, speed = dilation.gap_rate(k, theta), dilation.group_velocity(k, theta)
            np.testing.assert_allclose(binding.expectations(plus), vector, atol=1e-13)
            np.testing.assert_allclose(binding.expectations(minus), -vector, atol=1e-13)
            np.testing.assert_allclose(vector, [rate, speed * np.tan(theta), speed], atol=1e-13)
            # The Lorentz factor of D1-043 is the unit length of this vector.
            assert np.linalg.norm(vector) == pytest.approx(1)
            assert rate**2 + (speed / np.cos(theta)) ** 2 == pytest.approx(1)
            # With half of the coin on either side of the shift the vector lies in the plane of X and Z.
            half = expm(-0.5j * theta * X)
            np.testing.assert_allclose(half @ dilation.free_step(k, theta) @ half.conj().T,
                                       half @ expm(-1j * k * Z) @ half, atol=1e-14)
            np.testing.assert_allclose(binding.expectations(half @ plus), [rate, 0, speed / np.cos(theta)], atol=1e-13)
    # At rest the two directions are fully bound; towards the limiting speed the binding is lost.
    np.testing.assert_allclose(binding.branch_vector(0., THETA), [1, 0, 0], atol=1e-15)
    assert binding.branch_vector(np.pi / 2 - 1e-4, THETA)[0] < 1e-3
    # Without a coin a moving excitation has no binding and no rate.
    assert dilation.gap_rate(0.7, 1e-9) < 2e-9
    np.testing.assert_allclose(binding.expectations([1, 0]), [0, 0, 1], atol=1e-15)
    with pytest.raises(ValueError):
        binding.expectations([0, 0])


def test_rate_of_a_coupled_process_is_the_expectation_of_its_coupling_operator():
    rng = np.random.default_rng(5)
    h = 1e-6
    for k in (0.12, 0.45, -0.9):
        omega = dilation.eigenphase(k, THETA)
        for _ in range(4):
            vector, b = rng.normal(size=3), rng.normal()
            pair = binding.coupled_steps(k, THETA, [-h, h], vector, b)
            slope = (branch_phase(pair[1], omega) - branch_phase(pair[0], omega)) / (2 * h)
            assert slope == pytest.approx(binding.coupling_rate(k, THETA, vector, b), abs=1e-8)
            plus = dilation.branch_spinors(k, THETA)[0]
            assert slope == pytest.approx(b + vector @ binding.expectations(plus), abs=1e-8)
        # Through the binding operator the statement is exact in every fibre, not only at zero shift.
        for a, b, x in ((1., 0., 0.08), (0.4, 0.6, -0.11)):
            pair = binding.coupled_steps(k, THETA, [x - h, x + h], (a, 0, 0), b)
            near = b * x + dilation.eigenphase(k, THETA + a * x)
            slope = (branch_phase(pair[1], near) - branch_phase(pair[0], near)) / (2 * h)
            fibre = dilation.branch_spinors(k, THETA + a * x)[0]
            assert slope == pytest.approx(b + a * binding.expectations(fibre)[0], abs=1e-8)
            assert slope == pytest.approx(dilation.branch_rates(k, THETA + a * x, a, b)[0], abs=1e-8)
    np.testing.assert_allclose(binding.coupling_rate(np.array([0.2, 0.7]), THETA, (1, 0, 0)),
                               dilation.gap_rate(np.array([0.2, 0.7]), THETA), atol=1e-14)
    with pytest.raises(ValueError):
        binding.coupled_steps(0.1, THETA, [0.1], (1, 0))


def test_coupled_return_agrees_with_the_family_of_two_couplings():
    steps = np.arange(41)
    for k in (0., 0.45, -0.9):
        for a, b in ((1., 0.), (0., 1.), (0.4, 0.6), (-1., 0.)):
            for spinor in (X_PLUS, GENERIC):
                np.testing.assert_allclose(binding.coupled_return(SOURCE, k, THETA, steps, (a, 0, 0), b, spinor),
                                           dilation.family_return(SOURCE, k, THETA, steps, a, b, spinor), atol=1e-12)
    # Against explicit matrix powers for a coupling outside that family.
    vector, b, k = np.array([0.3, -0.5, 0.8]), 0.2, 0.45
    returns = []
    for n in steps[:8]:
        amplitude = sum(w * np.linalg.matrix_power(
            np.exp(-1j * b * x) * dilation.free_step(k, THETA) @ expm(-1j * x * np.tensordot(vector, dilation.PAULI, axes=1)),
            int(n)) @ GENERIC for x, w in zip(SOURCE.shifts, SOURCE.weights))
        returns.append(np.sum(np.abs(amplitude) ** 2))
    np.testing.assert_allclose(binding.coupled_return(SOURCE, k, THETA, steps[:8], vector, b, GENERIC), returns, atol=1e-12)
    with pytest.raises(ValueError):
        binding.coupled_return(SOURCE, k, THETA, steps, vector, b, [1, 1])


def test_rest_data_leave_the_binding_operator_and_the_identity():
    steps = np.arange(13)
    rest = PAIR.rest(steps)
    spinors = (X_PLUS, X_MINUS, GENERIC, np.array([1, 0]))

    def distance(vector, b, upto=None):
        return max(np.max(np.abs(binding.coupled_return(PAIR, 0., THETA, steps, vector, b, s) - rest)[:upto])
                   for s in spinors)

    for vector, b in (((1, 0, 0), 0.), ((-1, 0, 0), 0.), ((0, 0, 0), 1.), ((0, 0, 0), -1.)):
        assert distance(vector, b) < 1e-12
    # One step excludes a mixture of the two and a wrong strength; two steps exclude every other axis.
    for vector, b in (((0.5, 0, 0), 0.5), ((0.9, 0, 0), 0.1), ((0.8, 0, 0), 0.), ((0, 0, 0), 1.2), ((0.6, 0.8, 0), 0.3)):
        assert distance(vector, b, upto=2) > 1e-4
    rng = np.random.default_rng(11)
    for vector in ((0, 1, 0), (0, 0, 1), (np.cos(0.4), np.sin(0.4), 0), *rng.normal(size=(6, 3))):
        unit = np.asarray(vector) / np.linalg.norm(vector)
        assert distance(unit, 0., upto=2) < 1e-12
        assert distance(unit, 0., upto=3) > 1e-4
        # The criterion of the proof: the coin must leave the axis of the coupling in place.
        turned = np.real(np.trace(expm(1j * THETA * X) @ np.tensordot(unit, dilation.PAULI, axes=1) @ expm(-1j * THETA * X)
                                  @ np.tensordot(unit, dilation.PAULI, axes=1))) / 2
        assert turned < 1 - 1e-4


def test_on_the_positive_branch_rest_data_leave_a_line_of_couplings():
    steps = np.arange(61)
    rest = SOURCE.rest(steps)
    k = 0.45
    plus = dilation.branch_spinors(k, THETA)[0]
    rate = dilation.gap_rate(k, THETA)
    moving = []
    for b in (0., 0.25, 0.6, 1.):
        np.testing.assert_allclose(dilation.family_return(SOURCE, 0., THETA, steps, 1 - b, b, X_PLUS), rest, atol=1e-13)
        if 0 < b < 1:
            assert np.max(np.abs(dilation.family_return(SOURCE, 0., THETA, steps, 1 - b, b, X_MINUS) - rest)) > 0.05
        assert dilation.branch_rates(k, THETA, 1 - b, b)[0] == pytest.approx(b + (1 - b) * rate)
        assert binding.coupling_rate(k, THETA, (1 - b, 0, 0), b) == pytest.approx(b + (1 - b) * rate)
        # At the limiting speed only the share on the step is left.
        assert binding.coupling_rate(np.pi / 2 - 1e-6, THETA, (1 - b, 0, 0), b) == pytest.approx(b, abs=1e-5)
        moving.append(dilation.family_return(SOURCE, k, THETA, steps, 1 - b, b, plus))
        # The rate is of first order in the shifts, and this source is wide.
        assert np.max(np.abs(moving[-1] - SOURCE.rest((b + (1 - b) * rate) * steps))) < 0.03
    # Motion tells the members of the line apart.
    assert min(np.max(np.abs(first - second)) for i, first in enumerate(moving) for second in moving[i + 1:]) > 0.05


def test_the_gap_enters_a_path_through_its_turns():
    steps = 24
    for k in (0., 0.45, 1.2, -0.8):
        plus = dilation.branch_spinors(k, THETA)[0]
        amplitudes = binding.turn_amplitudes(k, THETA, steps, plus)
        omega = dilation.eigenphase(k, THETA)
        assert amplitudes.sum() == pytest.approx(np.exp(-1j * omega * steps), abs=1e-12)
        mean = (np.arange(steps + 1) @ amplitudes) / amplitudes.sum()
        assert mean == pytest.approx(steps * binding.turn_fraction(k, THETA), abs=1e-11)
        assert -mean.imag / (steps * np.sin(THETA) * np.cos(THETA)) == pytest.approx(dilation.gap_rate(k, THETA), abs=1e-12)
    # A path with R turns carries the factor cos(theta)^(n - R) (-i sin(theta))^R and nothing else from the gap.
    spinor, k = GENERIC, 0.45
    counts = np.arange(steps + 1)
    stripped = [binding.turn_amplitudes(k, theta, steps, spinor) / (np.cos(theta) ** (steps - counts) * (-1j * np.sin(theta)) ** counts)
                for theta in (0.3, 0.8)]
    np.testing.assert_allclose(stripped[0], stripped[1], atol=1e-9)
    # Without a coin no path turns.
    straight = binding.turn_amplitudes(k, 0., steps, spinor)
    assert abs(straight[0]) > 0.1 and np.all(straight[1:] == 0)


def test_share_interval_from_a_measured_lengthening():
    low, high = binding.share_interval(29.33, 2e-3)
    assert low == pytest.approx(-7.05e-5, abs=1e-7) and high == pytest.approx(7.07e-5, abs=1e-7)
    for b in (low, high):
        lengthening = 1 / (b + (1 - b) / 29.33)
        assert abs(lengthening / 29.33 - 1) == pytest.approx(2e-3, rel=1e-9)
    with pytest.raises(ValueError):
        binding.share_interval(1., 1e-3)
    with pytest.raises(ValueError):
        binding.share_interval(2., 0.)


def test_saved_study_and_headline_numbers():
    rows, summary = study["experiment"]()
    saved = json.loads((folder / "results.json").read_text(encoding="utf-8"))
    with (folder / "vectors.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        assert tuple(next(reader)) == study["VECTOR_HEADER"]
        np.testing.assert_allclose(rows, np.array(list(reader), dtype=float), rtol=2e-6, atol=1e-9)

    def compare(new, old):
        if isinstance(old, dict):
            assert new.keys() == old.keys()
            for key in old:
                compare(new[key], old[key])
        elif isinstance(old, list):
            assert len(new) == len(old)
            for x, y in zip(new, old):
                compare(x, y)
        elif isinstance(old, str):
            assert new == old
        elif isinstance(old, float) and abs(old) < 1e-9:
            assert abs(new) < 1e-9
        else:
            assert new == pytest.approx(old, rel=2e-6, abs=1e-9)

    compare(summary, saved)
    table = {name: rows[:, i] for i, name in enumerate(study["VECTOR_HEADER"])}
    np.testing.assert_allclose(table["rate"], [0.9259, 0.7167, 0.5219, 0.2759, 0.1141], atol=5e-5)
    np.testing.assert_allclose(table["rate"] ** 2 + table["second_component"] ** 2 + table["group_velocity"] ** 2, 1, atol=1e-12)
    assert np.all(table["expectation_error"] < 1e-12) and np.all(table["turn_count_error"] < 1e-11)
    np.testing.assert_allclose(table["turns_per_step_real"], np.sin(THETA) ** 2, atol=1e-12)
    np.testing.assert_allclose(-table["turns_per_step_imaginary"] / (np.sin(THETA) * np.cos(THETA)), table["rate"], atol=1e-12)
    rest = {row["coupling"]: row for row in summary["rest_distance"]}
    for name in ("binding operator", "binding operator, mirrored", "identity"):
        assert max(rest[name][key] for key in ("positive_branch", "negative_branch", "generic_spinor")) < 1e-12
    for name in ("second axis", "direction of motion"):
        assert rest[name]["positive_branch"] == pytest.approx(0.723, abs=1e-3)
    assert rest["tilted by 0.4 from the binding"]["generic_spinor"] == pytest.approx(0.0323, abs=1e-4)
    mixture = rest["half binding, half identity"]
    assert mixture["positive_branch"] < 1e-12 and mixture["negative_branch"] == pytest.approx(0.785, abs=1e-3)
    assert rest["nine tenths binding, one tenth identity"]["negative_branch"] == pytest.approx(0.0852, abs=1e-4)
    first, second = summary["share"]
    assert (first["step"], second["step"]) == (265, 538)
    assert first["moving_return"] == pytest.approx(0.5013, abs=1e-4) and first["slope"] == pytest.approx(-0.3222, abs=1e-4)
    assert first["standard_deviation"]["26249"] == pytest.approx(0.0096, abs=1e-4)
    assert first["standard_deviation"]["1000"] == pytest.approx(0.0491, abs=1e-4)
    assert second["standard_deviation"]["26249"] == pytest.approx(0.0080, abs=1e-4)
    assert max(np.abs(summary["storage_ring_share"])) == pytest.approx(7.07e-5, abs=1e-7)
    assert summary["ion_lorentz_factor"] == pytest.approx(1.0625, abs=1e-4)
    assert max(np.abs(summary["ion_share"])) == pytest.approx(3.68e-8, abs=1e-10)
