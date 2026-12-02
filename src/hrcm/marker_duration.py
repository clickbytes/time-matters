"""Which durations a set of irreversible marker banks can identify (D3-013).

A history spends the time t_i at the activity level a_i. A bank with the
response f accumulates the hazard sum_i t_i f(a_i), and the law of every
record depends on the history through these sums alone. A duration is
therefore identifiable exactly when it is a function of them.

The D3-010 banks have the responses a**j / 64. The functions below work
with the integrated powers S_j = sum_i t_i a_i**j = 64 H_j, so a reader
(c_1, ..., c_J) reports sum_j c_j S_j.
"""
import math

import sympy as sp

HAZARD_SCALE = 64


def power_responses(levels, banks):
    """Matrix with the entry a_i**j in row j - 1 and column i."""
    return sp.Matrix(banks, len(levels), lambda j, i: sp.nsimplify(levels[i]) ** (j + 1))


def integrated_powers(times, levels, banks):
    return list(power_responses(levels, banks) * sp.Matrix(times))


def linear_reader(responses):
    """Coefficients c with sum_j c_j f_j(a_i) = 1 at every level, or None."""
    responses = sp.Matrix(responses)
    unknowns = sp.symbols(f"c:{responses.rows}")
    solutions = sp.linsolve((responses.T, sp.ones(responses.cols, 1)), *unknowns)
    if not solutions:
        return None
    return [value.subs(dict.fromkeys(unknowns, 0)) for value in next(iter(solutions))]


def alias_histories(responses):
    """Two positive histories with equal hazards and different durations.

    Returns None when the all-ones row lies in the row space, which is the
    case in which linear_reader succeeds.
    """
    responses = sp.Matrix(responses)
    for shift in responses.nullspace():
        if sum(shift) != 0:
            base = sp.ones(responses.cols, 1) * (1 + max(abs(x) for x in shift))
            return list(base), list(base + shift)
    return None


def power_reader(levels, banks):
    """Exact reader for power banks on distinct positive levels, or None.

    It is read off 1 - prod_i (1 - a / a_i), which has no constant term
    and equals one on every level. It exists exactly when banks >= levels.
    """
    levels = [sp.nsimplify(a) for a in levels]
    if banks < len(levels) or min(levels) <= 0:
        return None
    a = sp.symbols("a")
    polynomial = sp.Poly(1 - sp.prod(1 - a / level for level in levels), a)
    return [polynomial.coeff_monomial(a**j) for j in range(1, banks + 1)]


def power_alias(levels):
    """Occupation times of two histories on J + 1 levels that J banks confuse.

    The weights 1 / (a_i prod_{l != i} (a_i - a_l)) annihilate the powers
    1, ..., J and alternate in sign. Their positive and negative parts are
    the two histories; the first one returned is the longer.
    """
    levels = [sp.nsimplify(a) for a in levels]
    weights = [1 / (a * sp.prod(a - b for b in levels if b != a)) for a in levels]
    plus = [sp.Max(w, 0) for w in weights]
    minus = [sp.Max(-w, 0) for w in weights]
    return (plus, minus) if sum(plus) > sum(minus) else (minus, plus)


def _kappa(low, high):
    low, high = sp.nsimplify(low), sp.nsimplify(high)
    if not 0 < low < high:
        raise ValueError("the activity interval must satisfy 0 < low < high")
    return low, high, (high + low) / (high - low)


def chebyshev_error(banks, low, high):
    """Smallest worst-case relative duration error of J power banks on [low, high]."""
    return 1 / sp.chebyshevt(banks, _kappa(low, high)[2])


def chebyshev_levels(banks, low, high):
    """The J + 1 activity levels on which the best reader errs by the full amount."""
    low, high, _ = _kappa(low, high)
    return [(high + low) / 2 - (high - low) / 2 * sp.cos(sp.pi * i / banks) for i in range(banks + 1)]


def chebyshev_reader(banks, low, high):
    """Coefficients of the reader whose relative error never exceeds chebyshev_error."""
    low, high, kappa = _kappa(low, high)
    a = sp.symbols("a")
    remainder = sp.chebyshevt(banks, (high + low - 2 * a) / (high - low)) / sp.chebyshevt(banks, kappa)
    polynomial = sp.Poly(sp.expand(1 - remainder), a)
    if polynomial.coeff_monomial(1) != 0:
        raise ArithmeticError("the reader must not contain a constant term")
    return [polynomial.coeff_monomial(a**j) for j in range(1, banks + 1)]


def reader_noise(coefficients, times, levels, markers):
    """Large-bank standard deviation of a linear reader on one history.

    Each hazard is estimated by minus the logarithm of the blank fraction
    of an independent bank. For many markers its variance tends to
    (exp(H_j) - 1) / markers.
    """
    powers = integrated_powers(times, levels, len(coefficients))
    variance = sum(
        (HAZARD_SCALE * float(c)) ** 2 * math.expm1(float(s) / HAZARD_SCALE) / markers
        for c, s in zip(coefficients, powers)
    )
    return math.sqrt(variance)
