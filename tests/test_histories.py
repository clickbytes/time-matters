"""D1-049 to D1-051: what a history fixes once the labels of its states are forgotten."""

import csv
import json
import runpy
from math import gcd
from pathlib import Path

import numpy as np
import pytest
from scipy.linalg import expm
from scipy.stats import unitary_group

from hrcm import dilation, histories
from hrcm.survival import ParentSpectrum, error_bound, survival

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/unlabelled-history"
study = runpy.run_path(str(folder / "reproduce.py"))

THETA = 0.3
X_PLUS = np.array([1, 1]) / np.sqrt(2)
SOURCE = ParentSpectrum([-0.07, 0.01, 0.05], [0.2, 0.5, 0.3])


def random_history(seed, size=6, steps=40):
    rng = np.random.default_rng(seed)
    step = unitary_group.rvs(size, random_state=rng)
    state = rng.normal(size=size) + 1j * rng.normal(size=size)
    states = [state / np.linalg.norm(state)]
    for _ in range(steps):
        states.append(step @ states[-1])
    return step, np.array(states)


def in_history_order(found, hidden):
    """True when the ordering of shuffled states is the history order or its reverse."""
    labels = [int(hidden[i]) for i in found]
    return labels in (list(range(len(hidden))), list(range(len(hidden) - 1, -1, -1)))


def test_transition_probabilities_depend_on_the_separation_alone():
    _, states = random_history(1)
    overlaps = histories.transition_probabilities(states)
    for separation in range(len(states)):
        np.testing.assert_allclose(np.diagonal(overlaps, separation), overlaps[0, separation], atol=1e-12, rtol=0)
    np.testing.assert_allclose(overlaps, overlaps.T, atol=1e-14, rtol=0)


def test_a_shuffled_history_is_reordered_up_to_reversal():
    for seed in range(5):
        step, states = random_history(seed)
        hidden = np.random.default_rng(100 + seed).permutation(len(states))
        paths, cycles = histories.step_orderings(histories.transition_probabilities(states[hidden]))
        assert len(paths) == 1 and not cycles and in_history_order(paths[0], hidden)
        # The same set is the history of the inverse step from the last state: no function of it tells them apart.
        backwards = [states[-1]]
        for _ in range(len(states) - 1):
            backwards.append(step.conj().T @ backwards[-1])
        np.testing.assert_allclose(histories.transition_probabilities(np.array(backwards)[::-1]),
                                   histories.transition_probabilities(states), atol=1e-11, rtol=0)
    with pytest.raises(ValueError):
        histories.step_orderings(np.eye(2))


def test_the_next_state_need_not_be_the_nearest_one():
    # A direction spinor that is not an eigenvector precesses: some later state is closer than the next one.
    steps = np.arange(61)
    states = histories.carried_history(SOURCE, 0.45, THETA, steps, np.array([0.6, 0.8j]))
    overlaps = histories.transition_probabilities(states)
    assert overlaps[0, 2:].max() > overlaps[0, 1] + 0.1
    hidden = np.random.default_rng(7).permutation(len(steps))
    paths, cycles = histories.step_orderings(overlaps[np.ix_(hidden, hidden)])
    assert len(paths) == 1 and not cycles and in_history_order(paths[0], hidden)
    nearest = np.argmax(overlaps - np.eye(len(steps)), axis=1)
    assert np.mean(np.abs(nearest - steps) == 1) < 0.5


def test_a_closed_history_has_no_single_order():
    period = study["PERIOD"]
    states = study["closed_history"]()
    overlaps = histories.transition_probabilities(states)
    longer = histories.transition_probabilities(study["closed_history"](3 * period + 5))
    assert np.sum(~np.any(np.triu(longer > 1 - 1e-9, 1), axis=0)) == period
    paths, cycles = histories.step_orderings(overlaps)
    units = [j for j in range(1, period // 2) if gcd(j, period) == 1]
    assert not paths and sorted(cycle[1] for cycle in cycles) == units == [1, 5]
    # Stepping by five lists the same rays as a history of the fifth power of the step.
    stride = np.arange(period) * 5 % period
    assert tuple(stride) in cycles
    fifth_power = study["closed_history"](5 * period)[::5][:period]
    np.testing.assert_allclose(histories.transition_probabilities(np.concatenate((states[stride], fifth_power)))
                               [np.arange(period), period + np.arange(period)], 1, atol=1e-12)


def test_length_of_a_continuous_history_is_spread_times_duration():
    rng = np.random.default_rng(2)
    raw = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
    generator = (raw + raw.conj().T) / 2
    state = rng.normal(size=6) + 1j * rng.normal(size=6)
    state /= np.linalg.norm(state)
    spread = np.sqrt((state.conj() @ generator @ generator @ state).real - (state.conj() @ generator @ state).real ** 2)

    def path(scale, slices):
        step = expm(-1j * scale * generator * 1e-3)
        states = [state]
        for _ in range(slices):
            states.append(step @ states[-1])
        return np.array(states)

    whole = path(1, 1000)
    assert histories.path_length(whole) == pytest.approx(spread, rel=1e-6)
    # Ratios of durations are ratios of lengths, whatever the labels.
    assert histories.path_length(whole[:301]) / histories.path_length(whole[300:]) == pytest.approx(300 / 700, rel=1e-6)
    # Doubling the generator and halving every duration gives the same set of states: the unit is not in it.
    np.testing.assert_allclose(path(2, 500), whole[::2], atol=1e-12)


def test_carried_history_reproduces_the_return_of_the_family():
    steps = np.arange(31)
    for k in (0., 0.45, -0.9):
        for a, b in ((1, 0), (0, 1), (0.4, 0.6)):
            for spinor in (X_PLUS, np.array([0.6, 0.8j])):
                states = histories.carried_history(SOURCE, k, THETA, steps, spinor, a, b)
                np.testing.assert_allclose(np.linalg.norm(states.reshape(len(steps), -1), axis=1), 1, atol=1e-13)
                np.testing.assert_allclose(histories.parent_return(states, SOURCE),
                                           dilation.family_return(SOURCE, k, THETA, steps, a, b, spinor), atol=1e-13)
    with pytest.raises(ValueError):
        histories.carried_history(SOURCE, 0.1, THETA, steps, [1, 1])


def test_relation_between_two_carried_processes_needs_no_labels():
    steps = np.arange(121)
    k = 0.45
    rate = dilation.gap_rate(k, THETA)
    hidden = np.random.default_rng(3).permutation(len(steps))
    for a, b in ((1, 0), (0, 1)):
        rest = histories.carried_history(SOURCE, 0., THETA, steps, X_PLUS, a, b)
        moving = histories.carried_history(SOURCE, k, THETA, steps, X_PLUS, a, b)
        pairs = np.column_stack((histories.parent_return(rest, SOURCE), histories.parent_return(moving, SOURCE)))
        shuffled = np.column_stack((histories.parent_return(rest[hidden], SOURCE),
                                    histories.parent_return(moving[hidden], SOURCE)))
        assert {tuple(row) for row in pairs.round(12)} == {tuple(row) for row in shuffled.round(12)}
        if b:
            np.testing.assert_allclose(pairs[:, 1], pairs[:, 0], atol=1e-13)
        else:
            np.testing.assert_allclose(pairs[:, 0], SOURCE.rest(steps), atol=1e-13)
            assert np.all(np.abs(pairs[:, 1] - SOURCE.rest(rate * steps)) <= error_bound(SOURCE, k, steps) + 1e-13)
            assert np.max(np.abs(pairs[:, 1] - pairs[:, 0])) > 0.3


def test_step_angles_of_carried_processes_have_the_ratio_of_their_rates():
    k = 0.45
    for a, b in ((1., 0.), (0., 1.), (0.4, 0.6), (1., 0.2)):
        expected = abs(dilation.branch_rates(k, THETA, a, b)[0]) / abs(a + b)
        errors = []
        for scale in (1., 0.1, 0.01):
            narrow = ParentSpectrum(scale * SOURCE.shifts, SOURCE.weights)
            ratio = histories.branch_step_angle(narrow, k, THETA, a, b) / histories.branch_step_angle(narrow, 0., THETA, a, b)
            errors.append(abs(ratio - expected))
        assert errors[2] < 2e-4 and errors[2] <= errors[0] + 1e-9
    # The angle is that of a genuine history: every fibre starts in its own positive-branch eigenvector.
    steps = np.arange(25)
    phases = dilation.eigenphase(k, THETA + SOURCE.shifts)
    vectors = []
    for gap, phase in zip(THETA + SOURCE.shifts, phases):
        vector = dilation.branch_spinors(k, gap)[0]
        np.testing.assert_allclose(dilation.free_step(k, gap) @ vector, np.exp(-1j * phase) * vector, atol=1e-13)
        vectors.append(vector)
    states = (np.sqrt(SOURCE.weights)[None, :, None] * np.exp(-1j * np.multiply.outer(steps, phases))[..., None]
              * np.array(vectors)[None])
    assert histories.path_length(states) / (len(steps) - 1) == pytest.approx(
        histories.branch_step_angle(SOURCE, k, THETA), rel=1e-9)


def test_saved_study_and_headline_numbers():
    rows, summary = study["experiment"]()
    saved = json.loads((folder / "results.json").read_text(encoding="utf-8"))
    with (folder / "relation.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        assert tuple(next(reader)) == study["RELATION_HEADER"]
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
        elif isinstance(old, (bool, int)):
            assert new == old
        else:
            assert new == pytest.approx(old, rel=2e-6, abs=1e-9)

    compare(summary, saved)
    rate = summary["rate"]
    assert rate == pytest.approx(dilation.gap_rate(0.45, THETA))
    for name in ("one_branch", "generic_spinor"):
        record = summary["recovery"][name]
        assert record["recovered"] and record["linear_orderings"] == 1 and record["cyclic_orderings"] == 0
        assert record["smallest_gap"] > 1e-7
    assert summary["recovery"]["one_branch"]["one_step"] > summary["recovery"]["one_branch"]["largest_later"]
    generic = summary["recovery"]["generic_spinor"]
    assert (round(generic["one_step"], 3), round(generic["largest_later"], 3), generic["largest_later_separation"]) == (0.675, 0.806, 11)
    # The order of the pairs follows from the resting return alone, and the relation is the dilated rest curve.
    assert np.all(np.diff(rows[:, 0]) < 0) and np.all(rows[:, 4] == rows[:, 0])
    assert summary["largest_distance_from_dilated_rest_curve"] < 0.0024
    assert summary["largest_distance_from_power_law"] == pytest.approx(0.0237, abs=1e-4)
    half = summary["at_resting_return"]["0.5"]
    assert half[0] == pytest.approx(0.7075, abs=1e-4) and half[2] == pytest.approx(0.5**rate, abs=1e-6) and half[3] == 0.5
    sequence = summary["weak_coupling_sequence"]
    assert all(later < 0.56 * earlier for earlier, later in zip(sequence, sequence[1:])) and sequence[-1] < 0.02
    gap_ratios, independent_ratios = np.array(summary["step_angle_ratios"]).T
    np.testing.assert_allclose(gap_ratios, [0.5207, 0.5218, 0.5218, 0.5219], atol=5e-5)
    assert abs(gap_ratios[-1] - rate) < 2e-6 and np.all(np.diff(np.abs(gap_ratios - rate)) < 0)
    np.testing.assert_allclose(independent_ratios, 1, atol=1e-8)
    closed = summary["closed_history"]
    assert closed["linear_orderings"] == 0 and closed["distinct_rays_of_longer_history"] == study["PERIOD"]
    assert sorted(cycle[1] for cycle in closed["cyclic_orderings"]) == [1, 5]
