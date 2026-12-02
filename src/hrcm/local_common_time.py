"""D1-077 exact local tests at the resting branch."""

import sympy as sp


def split_branch_obstruction(first, second):
    """Coefficient of m^4 in half-trace minus one on k=i*m/2."""
    m = sp.symbols("m")
    eye = sp.eye(2)
    x = sp.Matrix([[0, 1], [1, 0]])
    matrices = []
    for pair in (second, first):
        a, b = pair
        # All matrices below are truncated Taylor series at m=0.
        def coeffs(f):
            return [f(n) / sp.factorial(n) for n in range(5)]

        matrices.extend((
            [sp.diag(int(n == 0), (-sp.Rational(1, 2))**n) / sp.factorial(n) for n in range(5)],
            coeffs(lambda n: (-sp.I*b)**n * (eye if n % 2 == 0 else x)),
            [sp.diag(sp.Rational(1, 2)**n, int(n == 0)) / sp.factorial(n) for n in range(5)],
            coeffs(lambda n: (-sp.I*a)**n * (eye if n % 2 == 0 else x)),
        ))
    total = [eye] + [sp.zeros(2) for _ in range(4)]
    for factor in matrices:
        total = [sum((total[j] @ factor[n-j] for j in range(n+1)), sp.zeros(2)) for n in range(5)]
    return tuple(sp.simplify(sp.trace(term)/2) for term in total)


def four_band_obstruction():
    """Implicit characteristic derivatives on the branch omega(0,m)=m."""
    m, z, t = sp.symbols("m z t")
    i = sp.I
    # Coin eigenbasis: eigenvalues t,t^-1,-it,-it^-1 for t=exp(-im).
    coin = sp.diag(t, 1/t, -i*t, -i/t)
    speed = sp.kronecker_product(sp.Matrix([[sp.Rational(3, 2), sp.Rational(-1, 2)],
                                            [sp.Rational(-1, 2), sp.Rational(3, 2)]]),
                                 sp.Matrix([[0, 1], [1, 0]]))
    # For F=det(zI-U), first k derivative vanishes at k=0. Implicitly
    # omega_kk = -F_kk/(F_z*(-iz)). Obtain F_kk via multilinearity.
    initial = z*sp.eye(4) - coin
    first, second = i*speed*coin, speed**2*coin
    fk2 = 0
    for col in range(4):
        term = initial.copy()
        term[:, col] = second[:, col]
        fk2 += term.det()
        for other in range(col):
            term = initial.copy()
            term[:, col] = first[:, col]
            term[:, other] = first[:, other]
            fk2 += 2*term.det()
    fz = sp.diff(initial.det(), z)
    rational = sp.factor((-fk2 / (fz*(-i*z))).subs(z, t))
    a = (9*sp.cot(m) + sp.cot(m-sp.pi/4))/4
    as_rational = (9*i*(1+t**2)/(1-t**2) + i*(1+i*t**2)/(1-i*t**2))/4
    assert sp.cancel(rational-as_rational) == 0
    hessian_coefficient = sp.simplify((a*sp.diff(a, m, 2)/2-sp.diff(a, m)**2).subs(m, sp.pi/8))
    return a, hessian_coefficient


if __name__ == "__main__":
    pairs = ((sp.Rational(1,4), sp.Rational(1,4)), (sp.Rational(1,3), sp.Rational(1,6)))
    for p, q in ((pairs[0], pairs[0]), pairs, (pairs[1], pairs[1])):
        print(p, q, split_branch_obstruction(p, q))
    print(four_band_obstruction())
