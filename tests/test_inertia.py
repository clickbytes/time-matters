"""D1-065 and D1-066: the rate of a carried process is tied to the inertia of its internal energy."""

import csv
import json
import runpy
from pathlib import Path

import numpy as np
import pytest

from hrcm import binding, dilation, inertia, stationary
from hrcm.survival import ParentSpectrum, error_bound

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/rate-and-inertia"
study = runpy.run_path(str(folder / "reproduce.py"))

THETA = 0.3
Z = dilation.PAULI[2]
WIDE = ParentSpectrum([-0.07, 0.01, 0.05], [0.2, 0.5, 0.3])


def slope(function, at, h=1e-5):
    return (function(at + h) - function(at - h)) / (2 * h)


def test_rate_changes_with_momentum_as_velocity_changes_with_internal_energy():
    for dispersion in ("walk", "dirac"):
        for share in (0., 0.3, 1., -0.4):
            for k in (0.12, 0.45, 1.2, -0.7):
                for x in (0., 0.05, -0.08):
                    # The velocity and the rate are the two first derivatives of one function ...
                    velocity = slope(lambda q: inertia.line_energy(q, THETA, x, share, dispersion), k)
                    rate = slope(lambda y: inertia.line_energy(k, THETA, y, share, dispersion), x)
                    assert inertia.line_velocity(k, THETA, x, share, dispersion) == pytest.approx(velocity, abs=1e-9)
                    assert inertia.line_rate(k, THETA, x, share, dispersion) == pytest.approx(rate, abs=1e-9)
                    # ... so their cross derivatives agree.
                    rate_slope = slope(lambda q: inertia.line_rate(q, THETA, x, share, dispersion), k)
                    velocity_slope = slope(lambda y: inertia.line_velocity(k, THETA, y, share, dispersion), x)
                    assert rate_slope == pytest.approx(velocity_slope, abs=1e-8)
                    if x == 0:
                        assert rate_slope == pytest.approx(inertia.velocity_response(k, THETA, share, dispersion), abs=1e-8)
                    # The rate at momentum k is the rest rate plus the response of the kinetic energy.
                    kinetic = slope(lambda y: inertia.line_energy(k, THETA, y, share, dispersion)
                                    - inertia.line_energy(0., THETA, y, share, dispersion), x)
                    assert inertia.line_rate(k, THETA, x, share, dispersion) == pytest.approx(
                        inertia.line_rate(0., THETA, x, share, dispersion) + kinetic, abs=1e-9)
                    assert inertia.line_rate(0., THETA, x, share, dispersion) == pytest.approx(1)
    with pytest.raises(ValueError):
        inertia.line_energy(0.1, THETA, 0., 0., "other")
    with pytest.raises(ValueError):
        inertia.velocity_response(0.1, THETA, 0., "other")


def test_reciprocity_holds_for_every_coupling_operator():
    rng = np.random.default_rng(3)

    def fibre(k, x, vector, b):
        values, vectors = np.linalg.eig(binding.coupled_steps(k, THETA, [x], vector, b)[0])
        i = np.argmin(np.abs(values - np.exp(-1j * (b * x + dilation.eigenphase(k, THETA)))))
        return vectors[:, i] / np.linalg.norm(vectors[:, i])

    for _ in range(6):
        vector, b = 0.7 * rng.normal(size=3), rng.normal()
        coupling = b * np.eye(2) + np.tensordot(vector, dilation.PAULI, axes=1)
        k, x = rng.uniform(0.2, 1.2), rng.uniform(-0.05, 0.05)
        rate_slope = slope(lambda q: np.vdot(fibre(q, x, vector, b), coupling @ fibre(q, x, vector, b)).real, k)
        velocity_slope = slope(lambda y: np.vdot(fibre(k, y, vector, b), Z @ fibre(k, y, vector, b)).real, x)
        assert rate_slope == pytest.approx(velocity_slope, abs=1e-6)
    # A coupling through the direction of motion shifts the momentum: its rate is the velocity itself.
    for k in (0.3, 0.9):
        assert binding.coupling_rate(k, THETA, (0, 0, 1)) == pytest.approx(dilation.group_velocity(k, THETA))


def test_no_dilation_without_inertia_and_the_share_without_inertia():
    k = np.linspace(-1.4, 1.4, 29)
    for dispersion in ("walk", "dirac"):
        for x in (-0.08, 0.05):
            for share in (0., 0.3, 1.):
                # Every member of the line has the rest energy theta + x ...
                assert inertia.line_energy(0., THETA, x, share, dispersion) == pytest.approx(THETA + x)
                # ... and moves as a free carrier whose gap holds the part (1 - share) x of it.
                np.testing.assert_allclose(inertia.line_energy(k, THETA, x, share, dispersion) - share * x,
                                           inertia.line_energy(k, THETA, (1 - share) * x, 0., dispersion), atol=1e-14)
                np.testing.assert_allclose(inertia.line_velocity(k, THETA, x, share, dispersion),
                                           inertia.line_velocity(k, THETA, (1 - share) * x, 0., dispersion), atol=1e-14)
            # Internal energy without inertia: the motion ignores it and the rate ignores the motion.
            np.testing.assert_allclose(inertia.line_velocity(k, THETA, x, 1., dispersion),
                                       inertia.line_velocity(k, THETA, 0., 1., dispersion), atol=1e-15)
            np.testing.assert_allclose(inertia.line_rate(k, THETA, x, 1., dispersion), 1, atol=1e-15)
            assert np.all(inertia.velocity_response(k, THETA, 1., dispersion) == 0)
    # Full inertia: the rate is that of D1-043 on the walk, and mass over energy for the Dirac control,
    # where the limiting speed is one for every gap.
    np.testing.assert_allclose(inertia.line_rate(k, THETA, 0., 0.), dilation.gap_rate(k, THETA), atol=1e-15)
    for gap in (0.1, 0.3, 0.9):
        rate, speed = inertia.line_rate(k, gap, 0., 0., "dirac"), inertia.line_velocity(k, gap, 0., 0., "dirac")
        np.testing.assert_allclose(rate, gap / np.hypot(k, gap), atol=1e-15)
        np.testing.assert_allclose(rate**2 + speed**2, 1, atol=1e-14)
    # On the walk the inertia tan(gap) is not proportional to the rest phase.
    curvature = slope(lambda q: slope(lambda p: dilation.eigenphase(p, THETA), q, 1e-4), 0., 1e-4)
    assert curvature == pytest.approx(1 / np.tan(THETA), rel=1e-5)


def test_a_branch_packet_moves_at_its_group_velocity():
    ring, centre, width, k, gap, steps = 1024, 250, 14.0, 0.45, 0.31, 300
    field = inertia.branch_packet(ring, centre, width, k, gap)
    assert np.linalg.norm(field) == pytest.approx(1)
    assert inertia.centroid(field) == pytest.approx(centre, abs=0.2)
    moved = stationary.position_step(field[None], [gap])[0]
    momenta = 2 * np.pi * np.fft.fftfreq(ring)
    np.testing.assert_allclose(np.fft.fft(moved, axis=0),
                               np.exp(-1j * dilation.eigenphase(momenta, gap))[:, None] * np.fft.fft(field, axis=0), atol=1e-12)
    weights = np.sum(np.abs(np.fft.fft(field, axis=0)) ** 2, axis=-1)
    mean_velocity = weights @ dilation.group_velocity(momenta, gap) / weights.sum()
    state = field[None]
    for _ in range(steps):
        state = stationary.position_step(state, [gap])
    assert (inertia.centroid(state[0]) - inertia.centroid(field)) / steps == pytest.approx(mean_velocity, abs=1e-9)
    assert mean_velocity == pytest.approx(dilation.group_velocity(k, gap), abs=2e-3)
    with pytest.raises(ValueError):
        inertia.branch_packet(ring, centre, width, k, 0.)


def test_weighing_and_timing_give_the_same_number():
    for share in (0., 0.3, 1.):
        speeds, weighed = study["weigh"](share)
        rate, timed = study["time_process"](share)
        expected = inertia.velocity_response(study["MOMENTUM"], THETA, share)
        assert weighed == pytest.approx(expected, abs=2e-3)
        assert rate == pytest.approx(inertia.line_rate(study["MOMENTUM"], THETA, 0., share), abs=3e-4)
        # Positions alone and returns alone give one number: the tie between rate and inertia.
        assert timed == pytest.approx(weighed, abs=3e-3)
        if share == 1:
            assert abs(weighed) < 1e-12 and abs(timed) < 1e-12 and speeds[0] == pytest.approx(speeds[1], abs=1e-12)
        else:
            assert speeds[1] < speeds[0] - 0.02 and timed < -0.5


def test_return_on_the_line_follows_the_rest_curve_at_its_rate():
    steps = np.arange(121)
    k = 0.45
    plus = dilation.branch_spinors(k, THETA)[0]
    for share in (0., 0.3, 0.7, 1.):
        rate = inertia.line_rate(k, THETA, 0., share)
        gap = np.abs(dilation.family_return(WIDE, k, THETA, steps, 1 - share, share, plus) - WIDE.rest(rate * steps))
        bound = inertia.line_bound(WIDE, k, steps, share)
        assert np.all(gap <= bound + 1e-13)
        if share == 0:
            np.testing.assert_allclose(bound, error_bound(WIDE, k, steps), atol=1e-15)
            assert gap.max() > 0.05
        if share == 1:
            assert bound.max() == 0 and gap.max() < 1e-13


def test_saved_study_and_headline_numbers():
    rows, summary = study["experiment"]()
    saved = json.loads((folder / "results.json").read_text(encoding="utf-8"))
    with (folder / "response.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        assert tuple(next(reader)) == study["RESPONSE_HEADER"]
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
    table = {name: rows[:, i] for i, name in enumerate(study["RESPONSE_HEADER"])}
    for dispersion in ("walk", "dirac"):
        np.testing.assert_allclose(table[f"{dispersion}_rate_slope"], table[f"{dispersion}_velocity_slope"], atol=1e-8)
        np.testing.assert_allclose(table[f"{dispersion}_rate_slope"], table[f"{dispersion}_closed_form"], atol=1e-8)
    np.testing.assert_allclose(table["walk_closed_form"], [-1.1119, -1.3124, -0.9696, -0.5100, -0.3336], atol=5e-5)
    full, part, none = summary["shares"]
    assert (full["share"], part["share"], none["share"]) == (0., 0.3, 1.)
    assert full["weighed_slope"] == pytest.approx(-0.9703, abs=1e-4) and full["timed_slope"] == pytest.approx(-0.9709, abs=1e-4)
    assert full["expected_slope"] == pytest.approx(-0.9696, abs=1e-4)
    assert part["weighed_slope"] == pytest.approx(-0.6796, abs=1e-4) and part["timed_slope"] == pytest.approx(-0.6797, abs=1e-4)
    assert full["timed_rate"] == pytest.approx(0.5216, abs=1e-4) and part["timed_rate"] == pytest.approx(0.6652, abs=1e-4)
    assert abs(none["weighed_slope"]) < 1e-12 and none["timed_rate"] == pytest.approx(1)
    assert summary["weighing_interval"] == pytest.approx([-5.8e-7, 3.0e-7])
    assert summary["walk_inertia_per_rest_energy"] == pytest.approx(1.0957, abs=1e-4)
