"""D3-013: how many marker banks a duration needs, and the error when there are too few."""
import math
import runpy
from pathlib import Path

import numpy as np
import pytest
import sympy as sp
from scipy.optimize import linprog
from scipy.stats import binom

from hrcm import marker_duration as md

R = sp.Rational
LEVEL_SETS = [(1,), (1, 2), (1, R(3, 2), 2), (R(1, 2), 1, 3, 5), (R(1, 3), 1, 2, 4, 7)]
INTERVALS = [(1, 2), (1, 3), (R(1, 2), 5)]


def duration(times):
    return sum(times)


def test_two_levels_give_the_d3_011_reader():
    # 32 (3 H1 - H2) with H_j = S_j / 64 is (3/2) S1 - (1/2) S2.
    assert md.power_reader((1, 2), 2) == [R(3, 2), R(-1, 2)]


@pytest.mark.parametrize("levels", LEVEL_SETS)
@pytest.mark.parametrize("banks", range(1, 7))
def test_power_banks_identify_duration_exactly_when_they_reach_the_number_of_levels(levels, banks):
    responses = md.power_responses(levels, banks)
    # Independent of the product formula: is the all-ones row in the row space?
    in_row_space = responses.rank() == responses.col_join(sp.ones(1, len(levels))).rank()
    assert in_row_space == (banks >= len(levels))
    reader, general, alias = md.power_reader(levels, banks), md.linear_reader(responses), md.alias_histories(responses)
    if in_row_space:
        assert alias is None
        for coefficients in (reader, general):
            assert list(responses.T * sp.Matrix(coefficients)) == [1] * len(levels)
    else:
        assert reader is None and general is None
        first, second = alias
        assert min(first + second) > 0
        assert responses * sp.Matrix(first) == responses * sp.Matrix(second)
        assert duration(first) != duration(second)


@pytest.mark.parametrize("levels", LEVEL_SETS[1:])
def test_explicit_alias_on_one_level_more_than_banks(levels):
    banks = len(levels) - 1
    longer, shorter = md.power_alias(levels)
    assert min(longer + shorter) >= 0
    assert all(a * b == 0 for a, b in zip(longer, shorter))
    assert md.integrated_powers(longer, levels, banks) == md.integrated_powers(shorter, levels, banks)
    # The durations differ by the divided difference of 1/a, 1 / prod(a_i).
    assert duration(longer) - duration(shorter) == sp.Integer(1) / sp.prod(levels)


def test_a_cubic_bank_separates_the_d3_012_pair():
    levels = (1, R(3, 2), 2)
    constant, mixed = (0, 32, 0), (24, 0, 12)
    assert md.integrated_powers(constant, levels, 2) == md.integrated_powers(mixed, levels, 2) == [48, 72]
    assert md.integrated_powers(constant, levels, 3)[2] == 108
    assert md.integrated_powers(mixed, levels, 3)[2] == 120
    reader = md.power_reader(levels, 3)
    assert reader == [R(13, 6), R(-3, 2), R(1, 3)]
    read = lambda times: sum(c * s for c, s in zip(reader, md.integrated_powers(times, levels, 3)))
    assert (read(constant), read(mixed)) == (32, 36)


def test_the_d3_012_pair_is_the_extremal_pair_of_two_banks_on_the_interval():
    levels = md.chebyshev_levels(2, 1, 2)
    assert levels == [1, R(3, 2), 2]
    longer, shorter = md.power_alias(levels)
    assert [12 * t for t in longer] == [24, 0, 12] and [12 * t for t in shorter] == [0, 32, 0]
    error = md.chebyshev_error(2, 1, 2)
    assert error == R(1, 17)
    assert duration(longer) / duration(shorter) == (1 + error) / (1 - error) == R(9, 8)
    # The best reader is the D3-011 reader divided by 17/16.
    assert md.chebyshev_reader(2, 1, 2) == [R(16, 17) * R(3, 2), R(16, 17) * R(-1, 2)]


def test_errors_on_the_interval_from_one_to_two():
    assert [md.chebyshev_error(j, 1, 2) for j in range(1, 6)] == [R(1, 3), R(1, 17), R(1, 99), R(1, 577), R(1, 3363)]


@pytest.mark.parametrize("low, high", INTERVALS)
@pytest.mark.parametrize("banks", range(1, 7))
def test_chebyshev_reader_attains_the_minimax_relative_error(low, high, banks):
    error = md.chebyshev_error(banks, low, high)
    rho = (sp.sqrt(high) + sp.sqrt(low)) / (sp.sqrt(high) - sp.sqrt(low))
    assert 0 < error < 2 * rho**-banks
    reader = [float(c) for c in md.chebyshev_reader(banks, low, high)]
    levels = np.array([float(a) for a in md.chebyshev_levels(banks, low, high)])
    grid = np.union1d(np.linspace(float(low), float(high), 2001), levels)
    powers = np.array([grid**j for j in range(1, banks + 1)])
    # Upper bound: the reader is never off by more than the stated fraction.
    assert np.max(np.abs(reader @ powers - 1)) <= float(error) * (1 + 1e-9)
    # Lower bound: two histories with the same hazards and the stated ratio.
    longer, shorter = (np.array([float(t) for t in h]) for h in md.power_alias(md.chebyshev_levels(banks, low, high)))
    level_powers = np.array([levels**j for j in range(1, banks + 1)])
    np.testing.assert_allclose(level_powers @ longer, level_powers @ shorter, rtol=1e-9)
    assert longer.sum() / shorter.sum() == pytest.approx(float((1 + error) / (1 - error)), rel=1e-9)
    # Independent optimum on a grid holding those levels: among polynomials
    # with a fixed value at zero activity, none has a smaller maximum. The
    # Chebyshev basis and the normalisation keep the linear program well scaled.
    chebyshev = np.polynomial.chebyshev.chebvander
    basis = chebyshev((float(high + low) - 2 * grid) / float(high - low), banks)
    at_zero = chebyshev(float((high + low) / (high - low)), banks)
    best = linprog(np.r_[np.zeros(banks + 1), 1.],
                   A_ub=np.c_[np.r_[basis, -basis], -np.ones(2 * grid.size)], b_ub=np.zeros(2 * grid.size),
                   A_eq=np.c_[at_zero, 0.], b_eq=[1 / float(error)],
                   bounds=[(None, None)] * (banks + 1) + [(0, None)])
    assert best.status == 0 and best.fun == pytest.approx(1, rel=1e-6)


def test_silence_is_invisible_unless_a_bank_runs_without_activity():
    levels = (0, 1, 2)
    powers = md.power_responses(levels, 4)
    assert md.linear_reader(powers) is None
    first, second = md.alias_histories(powers)
    assert powers * sp.Matrix(first) == powers * sp.Matrix(second)
    # The two histories differ only in the time spent at zero activity.
    assert first[1:] == second[1:] and first[0] != second[0]
    # A bank whose rate does not depend on the activity is an ordinary clock.
    with_clock = powers.col_join(sp.ones(1, 3))
    reader = md.linear_reader(with_clock)
    assert list(with_clock.T * sp.Matrix(reader)) == [1, 1, 1]
    assert md.alias_histories(with_clock) is None


def _exact_log_variance(markers, hazard):
    counts = np.arange(1, markers + 1)
    weights = binom.pmf(counts, markers, math.exp(-hazard))
    weights /= weights.sum()
    reading = -np.log(counts / markers)
    return weights @ (reading - weights @ reading) ** 2


def test_a_third_bank_removes_the_bias_and_adds_noise():
    levels, constant, markers = (1, R(3, 2), 2), (0, 32, 0), 256
    two, three = md.power_reader((1, 2), 2), md.power_reader(levels, 3)
    noise_two = md.reader_noise(two, constant, levels, markers)
    noise_three = md.reader_noise(three, constant, levels, markers)
    assert noise_two == pytest.approx(6.97, abs=0.01) and noise_three == pytest.approx(12.91, abs=0.01)
    # The large-bank formula against exact binomial variances of each bank.
    hazards = [float(s) / 64 for s in md.integrated_powers(constant, levels, 3)]
    exact = math.sqrt(sum((64 * float(c)) ** 2 * _exact_log_variance(markers, h) for c, h in zip(three, hazards)))
    assert noise_three == pytest.approx(exact, rel=0.02)
    # The frozen D3-012 design used the same two-bank variance.
    design = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                                "directions/d3-time-and-matter/third-activity/design.py"))
    assert noise_two == pytest.approx(math.sqrt(design["moments"](markers, 1.5)[1]), rel=0.02)
