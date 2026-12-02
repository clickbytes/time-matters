import sympy as sp

from hrcm.local_common_time import four_band_obstruction, split_branch_obstruction


def test_higher_range_branch_points_and_four_band_hessian():
    a = (sp.Rational(1,4), sp.Rational(1,4))
    b = (sp.Rational(1,3), sp.Rational(1,6))
    for p, q, obstruction in ((a, a, -sp.Rational(1,96)), (a, b, -sp.Rational(5,384)),
                               (b, a, -sp.Rational(5,384)), (b, b, -sp.Rational(1,72))):
        assert split_branch_obstruction(p, q) == (1, 0, 0, 0, obstruction)
    _, coefficient = four_band_obstruction()
    assert coefficient == -70-44*sp.sqrt(2)
