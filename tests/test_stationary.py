"""D1-054 to D1-056: decay and its lengthening in one stationary state of the walk."""

import csv
import json
import runpy
from pathlib import Path

import numpy as np
import pytest

from hrcm import dilation, stationary
from hrcm.survival import ParentSpectrum

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/stationary-state"
study = runpy.run_path(str(folder / "reproduce.py"))

THETA = 0.3
SOURCE = ParentSpectrum([-0.07, -0.02, 0.01, 0.05, 0.09], [0.15, 0.2, 0.3, 0.25, 0.1])
FAMILY = ((1., 0.), (0., 1.), (0.4, 0.6))


def history(row, gaps, steps):
    """Rows 0..steps of the pattern that position_step produces from one row of sites."""
    rows = [row]
    for _ in range(steps):
        rows.append(stationary.position_step(rows[-1], gaps))
    return np.array(rows)


def random_row(seed, fibres, sites):
    rng = np.random.default_rng(seed)
    return rng.normal(size=(fibres, sites, 2)) + 1j * rng.normal(size=(fibres, sites, 2))


def test_position_step_is_the_walk_of_the_fibres():
    sites, gaps, phases = 64, np.array([0.3, -0.2, 0.0]), np.array([0.0, 0.4, -0.1])
    r = np.arange(sites)
    for mode in (3, -11):
        k = 2 * np.pi * mode / sites
        spinor = np.array([0.6, 0.8j])
        field = np.exp(1j * k * r)[None, :, None] * spinor * np.ones((3, 1, 1))
        moved = stationary.position_step(field, gaps, phases)
        for fibre in range(3):
            expected = np.exp(-1j * phases[fibre]) * dilation.free_step(k, gaps[fibre]) @ spinor
            np.testing.assert_allclose(moved[fibre], np.exp(1j * k * r)[:, None] * expected, atol=1e-13)
    row = random_row(0, 3, sites)
    np.testing.assert_allclose(np.linalg.norm(stationary.position_step(row, gaps, phases)), np.linalg.norm(row))
    with pytest.raises(ValueError):
        stationary.position_step(row, gaps[:2])


def test_a_beam_is_stationary_under_the_local_rule():
    sites = np.arange(-40, 41)
    for a, b in FAMILY:
        for k in (0.45, 0.9, 2.3):
            omega = dilation.eigenphase(k, THETA)
            field = stationary.beam_field(SOURCE, omega, THETA, sites, a, b)
            moved = stationary.position_step(field, THETA + a * SOURCE.shifts, b * SOURCE.shifts)
            # The ring closes the window at its two ends only; every other site obeys the rule.
            np.testing.assert_allclose(moved[:, 1:-1], np.exp(-1j * omega) * field[:, 1:-1], atol=1e-13)
            waves, spinors = stationary.fibre_waves(SOURCE, omega, THETA, a, b)
            assert np.all(waves.imag == 0) and np.all(waves.real > 0)
            np.testing.assert_allclose(np.linalg.norm(spinors, axis=1), 1, atol=1e-14)
            assert np.all((spinors.conj() @ stationary.central_wave(omega, THETA)[1]).real > 0.99)
            np.testing.assert_allclose((spinors.conj() @ stationary.central_wave(omega, THETA)[1]).imag, 0, atol=1e-14)
            np.testing.assert_allclose(stationary.parent_weight(field, SOURCE),
                                       stationary.beam_weight(SOURCE, omega, THETA, sites, a, b), atol=1e-13)
    with pytest.raises(ValueError):
        stationary.fibre_waves(SOURCE, 3.5, THETA)


def test_parent_weight_along_a_beam_is_the_rest_curve_stretched_by_the_decay_length():
    for a, b in FAMILY:
        for k in (0.45, 0.9):
            omega = dilation.eigenphase(k, THETA)
            length = stationary.decay_length(k, THETA, a, b)
            # At fixed quasi-energy the wavenumber of a fibre falls by (b + a D) / v per unit shift.
            h = 1e-6
            pair = stationary.fibre_waves(ParentSpectrum([-h, h], [0.5, 0.5]), omega, THETA, a, b)[0].real
            assert (pair[1] - pair[0]) / (2 * h) == pytest.approx(-1 / length, rel=1e-8)
            assert 1 / length == pytest.approx(dilation.branch_rates(k, THETA, a, b)[0] / dilation.group_velocity(k, THETA))
            errors, bounds = [], []
            for scale in (1., 0.3, 0.1):
                # Narrow the spectrum and lengthen the window, so that the rest curve falls equally far.
                narrow = ParentSpectrum(scale * SOURCE.shifts, SOURCE.weights)
                window = np.arange(int(np.ceil(12 * length / scale)) + 1)
                weight = stationary.beam_weight(narrow, omega, THETA, window, a, b)
                gap = np.abs(weight - narrow.rest(window / length))
                bound = stationary.linear_bound(narrow, omega, THETA, window, a, b)
                assert np.all(gap <= bound + 1e-13) and 0.6 < weight.min() < 0.75
                errors.append(gap.max())
                bounds.append(bound.max())
            # On that window the error and its bound are of first order in the width of the spectrum.
            assert errors[2] < 0.12 * errors[0] and errors[2] < 2e-3
            assert bounds[2] < 0.15 * bounds[0] and bounds[2] < 0.03
    assert stationary.beam_weight(SOURCE, dilation.eigenphase(0.9, THETA), THETA, [0])[0] > 0.999
    with pytest.raises(ValueError):
        stationary.linear_bound(SOURCE, dilation.eigenphase(0.12, THETA), THETA, np.arange(5))


def test_decay_length_is_proportional_to_momentum_for_gap_coupling_alone():
    k = np.linspace(0.05, 1.5, 59)
    energy, momentum = dilation.energy_momentum(dilation.eigenphase(k, THETA), k)
    gap_length = stationary.decay_length(k, THETA)
    np.testing.assert_allclose(gap_length, np.tan(k) / np.tan(THETA), rtol=1e-12)
    np.testing.assert_allclose(gap_length, np.cos(THETA) * momentum / np.sin(THETA), rtol=1e-12)
    independent_length = stationary.decay_length(k, THETA, 0., 1.)
    np.testing.assert_allclose(independent_length, dilation.group_velocity(k, THETA), rtol=1e-12)
    # The independent coupling cannot carry the decay farther than the limiting speed allows.
    assert np.all(independent_length < dilation.limiting_speed(THETA)) and gap_length[-1] > 40
    np.testing.assert_allclose(gap_length / independent_length,
                               1 / dilation.relativity_rate(dilation.group_velocity(k, THETA), np.cos(THETA)), rtol=1e-10)
    np.testing.assert_allclose(gap_length / independent_length, energy / np.sin(THETA), rtol=1e-10)
    # Towards rest the length vanishes for every member of the family.
    assert stationary.decay_length(1e-6, THETA) < 4e-6 and stationary.decay_length(1e-6, THETA, 0.4, 0.6) < 4e-6


def test_the_sum_over_a_history_of_a_pulse_is_the_stationary_beam():
    pulse = dict(ring=1024, centre=150, width=8.0, momentum=0.8, steps=640, window=(80, 280))
    result = study["exposure_check"](SOURCE, pulse)
    for name in ("gap", "independent"):
        record = result[name]
        assert record["amplitude_error"] < 1e-9 * record["largest_amplitude"]
        assert record["weight_error"] < 1e-9
        assert record["weight_range"][1] - record["weight_range"][0] > 0.2


def test_a_stationary_state_at_rest_holds_one_internal_eigenstate():
    sites, shifts = 32, SOURCE.shifts
    for a, b in ((1., 0.), (0., 1.)):
        gaps, phases = THETA + a * shifts, b * shifts
        plus = np.array([1, 1]) / np.sqrt(2)
        uniform = np.sqrt(SOURCE.weights)[:, None, None] * np.ones((1, sites, 1)) * plus
        moved = stationary.position_step(uniform, gaps, phases)
        # Each fibre at zero wavenumber is stationary on its own, with its own eigenvalue ...
        eigenphases = phases + gaps
        np.testing.assert_allclose(moved, np.exp(-1j * eigenphases)[:, None, None] * uniform, atol=1e-14)
        assert np.min(np.diff(np.sort(eigenphases))) > 0.02
        # ... so the parent at rest is not stationary, and one fibre alone has a constant parent weight.
        best = min(np.abs(moved - np.exp(-1j * value) * uniform).max() for value in eigenphases)
        assert best > 1e-3
        for fibre, weight in enumerate(SOURCE.weights):
            alone = np.zeros_like(uniform)
            alone[fibre] = uniform[fibre]
            np.testing.assert_allclose(stationary.parent_weight(alone, SOURCE), weight, atol=1e-14)


def test_histories_obey_a_relation_that_the_gap_alone_makes_asymmetric():
    sites, gaps = 48, np.array([0.0, 0.3, -0.7])
    pattern = history(random_row(1, 3, sites), gaps, sites)
    along_steps = pattern[2:] + pattern[:-2]
    along_sites = np.roll(pattern[1:-1], 1, axis=2) + np.roll(pattern[1:-1], -1, axis=2)
    np.testing.assert_allclose(along_steps, np.cos(gaps)[:, None, None] * along_sites, atol=1e-12)
    # Exchange steps and sites on the square part of the pattern.
    exchanged = pattern[:sites].transpose(2, 1, 0, 3)
    for fibre, gap in enumerate(gaps):
        swapped = exchanged[:, fibre]
        forwards = swapped[1:, 1:, 0] - (np.cos(gap) * swapped[:-1, :-1, 0] - 1j * np.sin(gap) * swapped[:-1, :-1, 1])
        backwards = swapped[1:, :-1, 1] - (-1j * np.sin(gap) * swapped[:-1, 1:, 0] + np.cos(gap) * swapped[:-1, 1:, 1])
        residual = max(np.abs(forwards).max(), np.abs(backwards).max())
        assert residual < 1e-12 if gap == 0 else residual > 0.1
    # A plane wave of a gapped fibre, exchanged, is a history only at the wavenumbers +-pi/2.
    for k in (0.4, 1.1, np.pi / 2):
        omega = dilation.eigenphase(k, THETA)
        defect = abs(np.cos(k) - np.cos(omega) * np.cos(THETA))
        assert defect == pytest.approx(abs(np.cos(k)) * np.sin(THETA) ** 2, abs=1e-15)


def test_transfer_matrix_continues_patterns_and_grows_inside_the_gap():
    sites = np.arange(0, 30)
    omega = dilation.eigenphase(0.12, THETA)
    waves, _ = stationary.fibre_waves(SOURCE, omega, THETA)
    outside = waves.imag > 0
    assert list(outside) == list(THETA + SOURCE.shifts > omega) and outside.any() and not outside.all()
    assert stationary.weight_outside_band(SOURCE, omega, THETA) == pytest.approx(SOURCE.weights[outside].sum())
    field = stationary.beam_field(SOURCE, omega, THETA, sites)
    moved = stationary.position_step(field, THETA + SOURCE.shifts)
    np.testing.assert_allclose(moved[:, 1:-1], np.exp(-1j * omega) * field[:, 1:-1], atol=1e-13)
    for fibre, gap in enumerate(THETA + SOURCE.shifts):
        matrix = stationary.transfer_matrix(omega, gap)
        assert np.linalg.det(matrix) == pytest.approx(1)
        assert np.trace(matrix) == pytest.approx(2 * np.cos(omega) / np.cos(gap))
        np.testing.assert_allclose(field[fibre, 1:], field[fibre, :-1] @ matrix.T, atol=1e-13)
        moduli = np.sort(np.abs(np.linalg.eigvals(matrix)))
        if outside[fibre]:
            growth = np.arccosh(np.cos(omega) / np.cos(gap))
            np.testing.assert_allclose(moduli, np.exp([-growth, growth]), rtol=1e-10)
            assert waves[fibre].imag == pytest.approx(growth)
            # The decaying solution is the only one bounded on the half-line; its density falls as exp(-2 growth r).
            density = np.sum(np.abs(field[fibre]) ** 2, axis=-1)
            np.testing.assert_allclose(density[1:] / density[:-1], np.exp(-2 * growth), rtol=1e-10)
        else:
            np.testing.assert_allclose(moduli, 1, atol=1e-12)
    # Along steps nothing grows: the step of every real wavenumber is unitary, inside the gap or not.
    for k in np.linspace(-3, 3, 13):
        step = dilation.free_step(k, THETA)
        np.testing.assert_allclose(step.conj().T @ step, np.eye(2), atol=1e-14)
    # Without a gap the rule along sites is the rule along steps.
    for value in (0.3, 1.9):
        np.testing.assert_allclose(stationary.transfer_matrix(value, 0.), dilation.free_step(-value, 0.), atol=1e-15)
    assert np.all(np.abs(np.linalg.eigvals(stationary.transfer_matrix(0.1, THETA))).round(6) != 1)


def test_saved_study_and_headline_numbers():
    rows, summary = study["experiment"]()
    saved = json.loads((folder / "results.json").read_text(encoding="utf-8"))
    with (folder / "beams.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        assert tuple(next(reader)) == study["BEAM_HEADER"]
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
        elif isinstance(old, float) and abs(old) < 1e-9:
            assert abs(new) < 1e-9
        else:
            assert new == pytest.approx(old, rel=2e-6, abs=1e-9)

    compare(summary, saved)
    table = {name: rows[:, i] for i, name in enumerate(study["BEAM_HEADER"])}
    np.testing.assert_allclose(table["gap_length"], np.tan(table["k"]) / np.tan(THETA), rtol=1e-9)
    np.testing.assert_allclose(table["independent_length"], table["group_velocity"], rtol=1e-12)
    # From momentum 0.28 upwards the beam carries the rest curve, stretched by the decay length.
    fast = table["k"] >= 0.28
    assert np.all(table["weight_outside_band"][fast] < 1e-3) and table["weight_outside_band"][0] == pytest.approx(0.0302, abs=1e-4)
    assert np.all(np.abs(table["gap_excess"][fast]) < 0.0043) and np.all(np.abs(table["independent_excess"][fast]) < 0.0053)
    assert np.all(table["gap_largest_distance"][fast] < 0.008)
    np.testing.assert_allclose(table["gap_half_distance"], [56.68, 128.47, 215.83, 461.60, 1153.90], atol=6e-3)
    np.testing.assert_allclose(table["independent_half_distance"], [52.04, 92.55, 112.71, 126.89, 131.15], atol=6e-3)
    # Gap coupling: the half-distance grows with tan(k). Independent coupling: it stays below a fixed length.
    assert summary["independent_half_distance_limit"] == pytest.approx(132.01, abs=5e-3)
    assert np.all(table["independent_half_distance"] < summary["independent_half_distance_limit"])
    np.testing.assert_allclose(table["gap_half_distance"][fast] / np.tan(table["k"][fast]),
                               summary["gap_half_distance_per_momentum"], rtol=0.0043)
    np.testing.assert_allclose(table["half_distance_ratio"][fast], table["own_factor"][fast], rtol=0.006)
    # The excess over the first-order law is a property of the preparation: one momentum or one quasi-energy.
    assert table["fixed_momentum_excess"][2] == pytest.approx(0.0045, abs=1e-4)
    assert table["gap_excess"][2] == pytest.approx(0.0002, abs=1e-4)
    slow = summary["towards_rest"]
    assert [round(row["weight_outside_band"], 3) for row in slow] == [0.030, 0.132, 0.333]
    assert [round(row["half_distance_over_first_order"], 2) for row in slow] == [1.05, 1.20, 1.77]
    for name in ("gap", "independent"):
        record = summary["exposure"][name]
        assert record["amplitude_error"] < 1e-9 and record["weight_error"] < 1e-9
