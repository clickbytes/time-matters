"""D1-097 and D1-098: red shift and free fall of the walk in a field that scales the gap."""
import math

import pytest
import sympy as sp
from scipy import constants as sc

from hrcm import walk_fall as wf
from hrcm.gradient_walk import walk


def test_ray_equations_give_universal_red_shift_and_gap_dependent_fall():
    force, inverse_inertia, clock, (q, b, x) = wf.ray_quantities()
    theta = q * b
    assert sp.simplify(force + q * sp.diff(b, x)) == 0  # weight proportional to the rest phase
    assert sp.simplify(inverse_inertia - sp.cot(theta)) == 0  # inertia tan(theta)
    assert sp.simplify(clock - b) == 0  # the rate of a resting clock does not depend on the carrier
    acceleration = force * inverse_inertia
    assert sp.simplify(acceleration + sp.diff(sp.log(b), x) * theta * sp.cot(theta)) == 0


def test_leading_contrast_is_a_third_of_the_difference_of_squares():
    t = sp.symbols("t", positive=True)
    assert sp.series(t * sp.cot(t), t, 0, 6).removeO() == 1 - t**2 / 3 - t**4 / 45
    for a, b in ((1e-3, 2e-3), (0.01, 0.03)):
        assert wf.eotvos(a, b) == pytest.approx((b * b - a * a) / 3, rel=2e-3)
    assert wf.eotvos(0.2, 0.4) == pytest.approx(0.0419533, abs=1e-7)
    assert wf.body_factor([0.3]) == pytest.approx(wf.fall_factor(0.3))
    # Constituents that keep their gaps: the body falls like its parts, not like their sum.
    assert wf.body_factor([0.1, 0.1]) == pytest.approx(wf.fall_factor(0.1))
    assert wf.body_factor([0.1, 0.1]) > wf.fall_factor(0.2)


def test_full_walk_packets_of_two_gaps_fall_differently():
    predicted = wf.eotvos(0.2, 0.4)
    measured = []
    for scale in (128, 256, 512):
        light, heavy = (walk(q, scale) for q in (0.2, 0.4))
        start = [run["start_acceleration"] for run in (light, heavy)]
        assert predicted == pytest.approx(2 * (start[0] - start[1]) / (start[0] + start[1]), rel=1e-12)
        a, b = light["packet_early_acceleration"], heavy["packet_early_acceleration"]
        measured.append(2 * (a - b) / (a + b))
    # The finite-window contrast rises towards the ray value as the field slows.
    assert measured[0] < measured[1] < measured[2] < predicted
    assert measured[2] == pytest.approx(0.0382, abs=5e-4)
    assert abs(measured[2] - predicted) < abs(measured[1] - predicted) / 1.9


def test_step_bounds_from_the_earth_source_contrasts():
    assert wf.STEP_PER_INVERSE_MASS_UNIT == pytest.approx(7.0662e-25, rel=1e-4)
    assert wf.two_sided_limit(wf.MICROSCOPE) == pytest.approx(6.88e-15, rel=1e-3)
    assert wf.mean_square_mass(wf.TA6V) == pytest.approx(2209.6, rel=1e-4)
    assert wf.mean_square_mass(wf.PTRH10) == pytest.approx(35311.1, rel=1e-5)
    # Resolving the platinum isotopes changes the mean by less than one part in a thousand.
    assert wf.mean_square_mass(wf.PTRH10, True) == pytest.approx(wf.mean_square_mass(wf.PTRH10), rel=1e-3)
    atoms = wf.atom_reading()
    assert atoms["microscope"] == pytest.approx(5.58e-34, rel=2e-3)
    assert atoms["eot_wash"] == pytest.approx(1.61e-32, rel=2e-3)
    assert atoms["length"] == pytest.approx(1.673e-25, rel=2e-3)
    # The contrast predicted at the bound is the limit itself.
    kappa = atoms["microscope"] / wf.STEP_PER_INVERSE_MASS_UNIT
    contrast = kappa**2 / 3 * (wf.mean_square_mass(wf.PTRH10) - wf.mean_square_mass(wf.TA6V))
    assert contrast == pytest.approx(wf.two_sided_limit(wf.MICROSCOPE), rel=1e-12)


def test_free_fall_against_the_clock_bound_in_the_same_reading():
    clock = wf.clock_bound()
    assert clock == pytest.approx(1.90e-29, rel=2e-3)  # D1-080
    ratio = wf.atom_reading()["microscope"] / clock
    assert ratio == pytest.approx(2.93e-5, rel=5e-3)
    # Deviations of the single-step walk scale with the square of the step.
    assert 2.3e-9 * ratio**2 == pytest.approx(1.98e-18, rel=1e-2)
    assert 4.0e-9 * ratio**2 == pytest.approx(3.4e-18, rel=2e-2)


def test_constituent_reading_is_weaker_than_the_clock_bound():
    parts = wf.constituent_reading()
    assert parts["x_limit"] == pytest.approx(3.633e-12, rel=1e-3)
    assert parts["separate"] == pytest.approx(4.03e-29, rel=2e-3)
    assert parts["hydrogen_atom"] == pytest.approx(5.67e-29, rel=2e-3)
    assert parts["separate"] > wf.clock_bound() > wf.atom_reading()["microscope"]


def test_a_kilogram_as_one_carrier_and_the_red_shift_of_a_millimetre():
    planck_time = math.sqrt(sc.hbar * sc.G / sc.c**5)
    assert wf.largest_rest_phase_step(1.0) == pytest.approx(1.843e-51, rel=1e-3)
    assert wf.largest_rest_phase_step(1.0) < 1e-7 * planck_time
    assert wf.red_shift_per_height() == pytest.approx(1.0911e-19, rel=1e-4)
    assert wf.red_shift_per_height(theta=0.01) / wf.red_shift_per_height() - 1 == pytest.approx(1e-4 / 3, rel=1e-3)
