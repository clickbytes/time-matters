"""Independent R02c replay from CURRENT-PLAN.md. No imports from the primary study."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt

# H50, He50, H250, He250. Units of 1/10000 s^-1 and of 1/1000 absolute share.
EC = (51, 33, 52, 36)
ERR_EC = (2, 4, 2, 1)
BP = (127, 132, 126, 141)
ERR_BP = (10, 16, 3, 6)
SHARE = (287, 200, 291, 203)
ERR_SHARE = (25, 34, 16, 11)


def cross(a, b, c, d):
    return Q(c*b, a*d)


def interaction(*rates):
    return cross(*rates[:4])/cross(*rates[4:])


def share_interaction(*values):
    return cross(*(Q(x, 1000-x) for x in values))


def report(tag, ratio, values, errors):
    center = ratio(*values)
    # Evaluate all half-digit perturbation vertices rather than optimizing signs.
    box = [ratio(*(x+Q(z,2) for x,z in zip(values,corner)))
           for corner in product((-1,1), repeat=len(values))]
    # Absolute log sensitivity of a rate is 1/x, of odds is 1/x+1/(1000-x).
    lens = [Q(e, x) + (Q(e, 1000-x) if ratio is share_interaction else 0)
            for x,e in zip(values,errors)]
    # Unknown correlations permit the full range of vector-sum lengths.
    floor = max(0, 2*max(lens)-sum(lens))
    print(tag, center, 'central', float(center),
          'round', float(min(box)), float(max(box)),
          'sd_log independent', sqrt(sum(x*x for x in lens)),
          'sd_log range', float(floor), float(sum(lens)))
    return min(box), max(box)


if __name__ == '__main__':
    report('EC', cross, EC, ERR_EC)
    report('BP', cross, BP, ERR_BP)
    lo, hi = report('I', interaction, EC+BP, ERR_EC+ERR_BP)
    lo2, hi2 = report('I_odds', share_interaction, SHARE, ERR_SHARE)
    assert max(lo,lo2) <= min(hi,hi2)
    raw = EC+BP
    base = interaction(*raw)
    for gains in ((Q(143,100),)*8, (1,1,3,3,1,1,9,9), (2,3,5,7)*2):
        assert interaction(*(x*g for x,g in zip(raw,gains))) == base
    perturbed = list(raw)
    perturbed[2] *= Q(101,100)
    assert interaction(*perturbed) == Q(101,100)*base
    print('PASS rounding overlap and exact gain controls')
