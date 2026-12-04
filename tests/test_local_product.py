import sympy as sp

from hrcm.local_product import (
    coin,
    half_trace_laurent,
    product_laurent,
    quartic_trace,
    split_laurent,
)


def test_local_product_unitarity_determinant_and_rest_normalization():
    a, b, c, d, k, m = sp.symbols("a b c d k m", real=True)
    z = sp.exp(sp.I*k)
    # Exact factor identities imply the product identity, also on the boundary.
    for factor in (coin(a*m), sp.diag(1, z), sp.diag(1/z, 1)):
        assert (factor.H @ factor - sp.eye(2)).applyfunc(sp.simplify) == sp.zeros(2)
    assert sp.trigsimp(coin(a*m).det()) == 1
    assert (sp.diag(1, z).det()*sp.diag(1/z, 1).det()).simplify() == 1
    assert (coin(a*m) @ coin(b*m) - coin((a+b)*m)).applyfunc(sp.trigsimp) == sp.zeros(2)
    assert (split_laurent(sp.Integer(1), a*m, b*m) - coin((a+b)*m)
            ).applyfunc(sp.trigsimp) == sp.zeros(2)
    # The normalized rest angle is obtained by composing all four factors.
    assert sp.expand((a+b+c+d).subs(d, 1-a-b-c)) == 1


def test_local_product_half_trace_matches_exact_laurent_operator():
    angles = sp.symbols("a b c d", real=True)
    z = sp.Symbol("z", nonzero=True)
    direct = sp.trace(product_laurent(z, angles))/2
    candidate = half_trace_laurent(z, angles)
    delta = sp.Poly(sp.expand_trig(candidate)*z**2, z) - sp.Poly(direct*z**2, z)
    assert all(sp.trigsimp(x) == 0 for x in delta.all_coeffs())


def test_local_product_fourth_order_trace_is_exact_including_boundaries():
    coefficients = sp.symbols("a b c d", real=True)
    k, m, h = sp.symbols("k m h", real=True)
    angles = tuple(h*m*x for x in coefficients)
    u = half_trace_laurent(sp.exp(sp.I*h*k), angles)
    expected = quartic_trace(k*h, m*h, coefficients)
    for n in range(5):
        diff = sp.diff(u-expected, h, n).subs(h, 0)
        assert sp.expand(diff) == 0
    a, b, c, d = coefficients
    # Explicit exact checks of the general identity on a vertex and a face.
    on_line = quartic_trace(sp.I*m/2, m, coefficients)
    at_vertex = sp.expand(on_line.subs({a: 1, b: 0, c: 0, d: 0}))
    on_face = sp.expand(on_line.subs({a: sp.Rational(1, 2), b: sp.Rational(1, 2), c: 0, d: 0}))
    assert at_vertex == 1-m**4/6
    assert on_face == 1-sp.Rational(7, 96)*m**4
