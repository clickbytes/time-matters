"""Free fall and red shift of carriers of the walk in a field that scales their gap (D1-097, D1-098).

The walk has cos(omega) = cos(k) cos(theta). Under D1-096 the gap of every
carrier at the position x is theta(x) = q b(x), with b the local rate of
resting clocks. A carrier at rest then weighs theta and has the inertia
tan(theta), in units of hbar / (c^2 step). Under D1-071 the rest phase of a
carrier of mass m is theta = m c^2 step / hbar.
"""
import math

import sympy as sp
from scipy import constants as _sc

from hrcm import fall_composition
from hrcm.constants import C, HBAR

STEP_PER_INVERSE_MASS_UNIT = HBAR / (_sc.atomic_mass * C**2)  # seconds: the step at a rest phase of 1 per u
MICROSCOPE = (-1.5e-15, math.hypot(2.3e-15, 1.5e-15))  # TA6V minus PtRh10, errors added in quadrature
EOT_WASH = (0.3e-13, 1.8e-13)  # Be minus Ti
TA6V = {"Ti": 0.90, "Al": 0.06, "V": 0.04}
PTRH10 = {"Pt": 0.90, "Rh": 0.10}


def ray_quantities():
    """Force and inverse inertia at rest and the clock response, from the ray equations.

    Returned as expressions in q, b(x) and x. The acceleration from rest is
    the product of the first two.
    """
    k, x, q, w = sp.symbols("k x q omega", positive=True)
    b = sp.Function("b", positive=True)(x)
    theta = q * b
    # Implicit derivatives of cos(omega) = cos(k) cos(theta); at rest omega = theta
    # on the branch 0 < theta < pi / 2.
    by_momentum = sp.sin(k) * sp.cos(theta) / sp.sin(w)
    by_gap = sp.cos(k) * sp.sin(theta) / sp.sin(w)
    rest = {k: 0, w: theta}
    force = (-by_gap * sp.diff(theta, x)).subs(rest)
    inverse_inertia = (sp.diff(by_momentum, k) + sp.diff(by_momentum, w) * by_momentum).subs(rest)
    clock = (by_gap * sp.diff(theta, q)).subs(rest)
    return sp.simplify(force), sp.simplify(inverse_inertia), sp.simplify(clock), (q, b, x)


def fall_factor(theta):
    """Passive weight over inertia of one carrier, theta / tan(theta)."""
    return theta / math.tan(theta) if theta else 1.0


def eotvos(theta_a, theta_b):
    """Relative difference of the accelerations of two carriers, a minus b."""
    a, b = fall_factor(theta_a), fall_factor(theta_b)
    return 2 * (a - b) / (a + b)


def body_factor(thetas, numbers=None):
    """Weight over inertia of a body whose constituents keep their own gaps.

    The weights and the inertias of the constituents are added. This is one
    reading of D1-073 and an assumption about composition.
    """
    numbers = numbers or [1] * len(thetas)
    return sum(n * t for n, t in zip(numbers, thetas)) / sum(n * math.tan(t) for n, t in zip(numbers, thetas))


def mean_square_mass(recipe, resolve_isotopes=False):
    """Mass-weighted mean of the squared atomic mass, in u^2.

    To leading order the factor of a body of atoms is 1 - kappa^2 S / 3, with
    S this mean and kappa the rest phase per atomic mass unit.
    """
    total = 0.0
    for symbol, fraction in recipe.items():
        square = fall_composition.ELEMENTS[symbol][2] ** 2
        if resolve_isotopes and symbol == "Pt":
            pairs = list(zip(fall_composition.PT_NUMBER, fall_composition.PT_MASSES))
            square = sum(n * m**3 for n, m in pairs) / sum(n * m for n, m in pairs)
        total += fraction * square
    return total


def two_sided_limit(observation, level=1.959963984540054):
    """Largest absolute contrast inside the two-sided Gaussian interval."""
    centre, sigma = observation
    return abs(centre) + level * sigma


def step_bound(contrast_limit, square_difference):
    """Largest step, in seconds, with (kappa^2 / 3) |difference| below the limit."""
    return math.sqrt(3 * contrast_limit / abs(square_difference)) * STEP_PER_INVERSE_MASS_UNIT


def atom_reading():
    """Bounds on the step when every atom falls as one carrier (D1-071)."""
    microscope = step_bound(two_sided_limit(MICROSCOPE), mean_square_mass(PTRH10) - mean_square_mass(TA6V))
    torsion = step_bound(two_sided_limit(EOT_WASH), mean_square_mass({"Ti": 1.0}) - mean_square_mass({"Be": 1.0}))
    return dict(microscope=microscope, eot_wash=torsion, length=microscope * C)


def constituent_reading():
    """Bound when protons, electrons and neutrons keep their gaps and binding energy is free.

    In the passive model of ARC-104, x = delta_H - delta_n. With one carrier
    per constituent, delta = -kappa^2 m^2 / 3 for each, and the bound on x of
    ARC-105 holds for every coupling of the binding energy.
    """
    u = _sc.atomic_mass
    proton, electron, neutron = _sc.m_p / u, _sc.m_e / u, _sc.m_n / u
    x_limit = fall_composition.study()["union_projection_bound"][0][1]
    separate = neutron**2 - (proton**3 + electron**3) / (proton + electron)
    hydrogen = fall_composition.MN**2 - fall_composition.MH**2
    return dict(x_limit=x_limit, separate=step_bound(x_limit, separate), hydrogen_atom=step_bound(x_limit, hydrogen))


def clock_bound(mass_u=7.016003434, speed=0.338, agreement=2.3e-9):
    """Step allowed by one moving clock in the single-step walk (D1-080)."""
    g = speed**2 / (1 - speed**2)
    return math.sqrt(2 * agreement / g) / mass_u * STEP_PER_INVERSE_MASS_UNIT


def largest_rest_phase_step(mass_kg):
    """Step above which a body taken as one carrier has no rest phase below pi / 2."""
    return math.pi / 2 * HBAR / (mass_kg * C**2)


def red_shift_per_height(acceleration=9.80665, height=1e-3, theta=0.0):
    """Fractional rate difference of two resting clocks, from the fall of a carrier."""
    return acceleration * height / C**2 / fall_factor(theta)
