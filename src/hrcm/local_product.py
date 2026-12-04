"""Exact symbolic convention checks for the frozen #16 two-step product."""

import sympy as sp


def coin(angle):
    """Return exp(-i angle X) in the repository position-component basis."""
    c, s = sp.cos(angle), sp.sin(angle)
    return sp.Matrix([[c, -sp.I*s], [-sp.I*s, c]])


def split_laurent(z, first_angle, second_angle):
    """One split step, using the formal momentum variable z = exp(i k)."""
    plus = sp.diag(1, z)
    minus = sp.diag(1/z, 1)
    return plus @ coin(second_angle) @ minus @ coin(first_angle)


def product_laurent(z, angles):
    """Compose the second split step after the first."""
    first, second, third, fourth = angles
    return split_laurent(z, third, fourth) @ split_laurent(z, first, second)


def half_trace_laurent(z, angles):
    """Half trace in harmonics 0, ±1, ±2, for arbitrary coin angles."""
    a, b, c, d = angles
    product = sp.prod(sp.cos(x) for x in angles)
    cross = sp.sin(a+c)*sp.sin(b+d)
    return (sp.cos(a+b+c+d) + product*(z**2+z**-2-2)/2
            - cross*(z+z**-1-2)/2)


def quartic_trace(k, m, coefficients):
    """Taylor polynomial of total degree four, without imposing normalization."""
    a, b, c, d = coefficients
    total = sum(coefficients)
    mixed = sum(x*x for x in coefficients) + (a+c)*(b+d)/2
    return (1 - 2*k*k - total**2*m*m/2 + sp.Rational(2, 3)*k**4
            + mixed*k*k*m*m + total**4*m**4/24)
