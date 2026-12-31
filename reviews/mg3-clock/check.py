"""MG III R02. Exact finite switch search and model controls for #50, stdlib only."""

import itertools
import json
from fractions import Fraction as F


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def balanced_masks(n):
    """Plus entries must carry half each of the 0th, 1st and 2nd moments."""
    targets = [sum(t**p for t in range(n)) for p in (1, 2)]
    return [
        sum(1 << t for t in plus)
        for plus in itertools.combinations(range(n), n // 2)
        if 2 * sum(plus) == targets[0] and 2 * sum(t * t for t in plus) == targets[1]
    ]


def signs(mask, n):
    return tuple(1 if mask & (1 << t) else -1 for t in range(n))


def changes(x):
    return sum(a != b for a, b in zip(x, x[-1:] + x[:-1], strict=True))


def search():
    counts = []
    for n in (4, 8, 12, 16, 20, 24):
        masks = balanced_masks(n)
        designs = []
        # h = s*d. In bit encoding, d is positive iff the bits agree.
        for sm, hm in itertools.product(masks, repeat=2):
            if (sm ^ hm).bit_count() != n // 2:
                continue
            s, d = signs(sm, n), signs(~(sm ^ hm), n)
            designs.append((abs(n - 2 * changes(s)), changes(s) + changes(d), s, d))
        counts.append(dict(N=n, single_masks=len(masks), labelled_pairs=len(designs)))
        if designs:
            score, switches, s, d = min(designs)
            return counts, score, switches, s, d
    return counts, None, None, (), ()


def orthogonalize(v, basis):
    """Unnormalised Gram-Schmidt with exact projections."""
    r = list(v)
    for q in basis:
        a = F(dot(r, q), dot(q, q))
        r = [x - a * y for x, y in zip(r, q, strict=True)]
    return r


def optimal_weights(rows):
    # The last column is s/2. Remove every nuisance direction first.
    cols = list(zip(*rows, strict=True))
    basis = []
    for col in cols[:-1]:
        r = orthogonalize(col, basis)
        if any(r):
            basis.append(r)
    response = orthogonalize(cols[-1], basis)
    if not any(response):
        return len(basis), None
    w = [v / dot(response, response) for v in response]
    assert [dot(w, col) for col in cols] == [0] * (len(cols) - 1) + [1]
    return len(basis) + 1, w


def audit(s, d):
    n = len(s)
    cells = [list(zip(s, d, strict=True)).count(p) for p in itertools.product((-1, 1), repeat=2)]
    assert cells == [n // 4] * 4
    rows = [
        (1, t, t**2, j, j*t, j*t**2, j*i, F(i, 2))
        for t, (i, j) in enumerate(zip(s, d, strict=True))
    ]
    rank, w = optimal_weights(rows)
    assert w == [F(2*i, n) for i in s]
    responses = [dot(w, col) for col in zip(*rows, strict=True)]
    assert responses == [0]*7 + [1]
    theta = F(1, 100)
    injected = [dot(row, [1]*7 + [theta]) for row in rows]
    assert dot(w, injected) == theta

    # Synthetic electronic change before the ratio is formed, in log units.
    la = [F(i, 200) for i in s]
    lb = [F(0)] * n
    common = [F(t**3, 10) for t in range(n)]
    common_record = [a + m - (b + m) for a, b, m in zip(la, lb, common, strict=True)]
    assert common_record == la
    # Alternative pair with theta=0 and a carrier-specific setting bias.
    alias = [F(i, 200) for i in s]
    assert common_record == alias and dot(w, alias) == theta

    var = dot(w, w)
    deletions = []
    for t in range(n):
        partial = rows[:t] + rows[t+1:]
        r, v = optimal_weights(partial)
        relative = dot(v, v) / var if v is not None else None
        if relative is not None:
            assert relative > 1
        deletions.append(dict(omitted=t, rank=r, variance_factor=relative))

    cube = [(F(2*t, n - 1) - 1)**3 for t in range(n)]
    return dict(
        cell_counts=cells, design_rank=rank, unit_responses=responses,
        injected=dot(w, injected), same_readings_alias=dot(w, alias),
        common_log_change_effect=dot(w, common_record) - dot(w, la),
        baseline_variance_factor=var, single_block_deletions=deletions,
        scaled_cubic_P=dot(w, cube),
        scaled_cubic_Q=dot(w, [j*x for j, x in zip(d, cube, strict=True)]),
        lag_unit_response=dot(w, s[-1:] + s[:-1]),
    )


def main():
    counts, score, switches, s, d = search()
    record = dict(search=counts, abs_lag_sum=score, switches=switches, s=s, d=d)
    if s:
        record.update(audit(s, d))
    print(json.dumps(record, indent=2, default=str))


if __name__ == "__main__":
    main()
