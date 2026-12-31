"""MG III R02c. Exact current contrasts, rounding bounds and delta-method scales."""

from fractions import Fraction as F
from itertools import product
from math import hypot, log
from pathlib import Path
import json


def read_table():
    records = Path(__file__).with_name("CURRENT-PLAN.md").read_text(encoding="utf-8").splitlines()
    labels, rows = [], []
    for line in records:
        if line.startswith(("| 50 |", "| 250 |")):
            current, charge, *values = [col.strip() for col in line.strip("|").split("|")]
            labels.append((int(current), charge))
            rows.append(tuple(map(F, values)))
    assert labels == [(50, "H"), (50, "He"), (250, "H"), (250, "He")]
    return list(zip(*rows, strict=True))


def ratio(x):
    return x[2] * x[1] / (x[3] * x[0])


def odds(x):
    return tuple(p / (100-p) for p in x)


def extremes(x, half_digit, contrast):
    corners = [contrast([a + j * half_digit for a, j in zip(x, sign, strict=True)])
               for sign in product((-1, 1), repeat=len(x))]
    return min(corners), max(corners)


def stats(center, envelope, terms):
    lo, hi = envelope
    assert 0 < lo <= center <= hi
    return dict(
        exact=str(center), center=float(center), log_center=log(center),
        rounding=[float(lo), float(hi)], rounding_includes_unity=lo <= 1 <= hi,
        log_sd_independent=hypot(*terms),
        log_sd_psd_range=[float(max(0, 2*max(terms)-sum(terms))), float(sum(terms))],
    )


def main():
    e, se, b, sb, f, sf = read_table()
    ec = ratio(e)
    bp = ratio(b)
    interaction = ec / bp
    e_terms = [err/a for a, err in zip(e, se)]
    b_terms = [err/a for a, err in zip(b, sb)]
    f_terms = [100*err/(a*(100-a)) for a, err in zip(f, sf)]
    half_digit = F("0.00005")
    ge = extremes(e, half_digit, ratio)
    gb = extremes(b, half_digit, ratio)
    gi = extremes(e+b, half_digit, lambda x: ratio(x[:4])/ratio(x[4:]))
    gf = extremes(f, F("0.05"), lambda x: ratio(odds(x)))
    assert gi == (ge[0]/gb[1], ge[1]/gb[0])
    # Post-plan consistency check: every share-derived odds interval
    # fits inside the associated EC/beta rate rounding interval.
    for a, x, p in zip(e, b, f):
        lo, hi = odds([p-F("0.05"), p+F("0.05")])
        assert (a-half_digit)/(x+half_digit) <= lo < hi <= (a+half_digit)/(x-half_digit)
    # A common nominal Lorentz conversion and arbitrary current factors.
    for values in (e, b):
        for factors in ([F(100, 143)]*4, [2, 2, 7, 7]):
            assert ratio([x*g for x, g in zip(values, factors)]) == ratio(values)
    # Row-wise multiplication affects both channels equally.
    g = (2, 3, 5, 7)
    assert ratio([x*y for x, y in zip(e, g)]) / ratio([x*y for x, y in zip(b, g)]) == interaction
    changed = list(e)
    changed[2] *= F(101, 100)
    assert ratio(changed)/bp == F(101, 100)*interaction
    # Shares obtained from unrounded rates would obey this identity.
    assert ratio(odds([100*x/(x+y) for x, y in zip(e, b)])) == interaction
    result = dict(
        EC=stats(ec, ge, e_terms), beta_plus=stats(bp, gb, b_terms),
        interaction=stats(interaction, gi, e_terms+b_terms),
        share_odds_interaction=stats(ratio(odds(f)), gf, f_terms),
        envelopes_overlap=max(gf[0], gi[0]) <= min(gf[1], gi[1]),
        gain_controls=True, single_cell_factor=str(F(101, 100)),
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
