"""MG III R02b. Exact power sums and calibration subsets for #50."""

import json
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path

from sympy import Matrix, Rational as R


def switches(n, p):
    """Match two half-signatures in centered odd time coordinates."""
    def half(start):
        powers = [tuple((2*t-n+1)**i for i in range(p+1)) for t in range(start, start+n//2)]
        for x in product((-1, 1), repeat=n//2):
            yield tuple(sum(a*b for a, b in zip(x, col)) for col in zip(*powers)), x

    bucket = defaultdict(list)
    for v, a in half(0):
        bucket[v].append(a)
    for v, b in half(n//2):
        for a in bucket.get(tuple(-k for k in v), ()):
            yield a + b


def scan(p):
    rows = []
    for n in range(4, 33, 4):
        candidates = sorted(switches(n, p))
        choices = []
        for s, h in product(candidates, repeat=2):
            d = tuple(a*b for a, b in zip(s, h))
            if sum(d):
                continue
            lag = sum(s[i-1]*s[i] for i in range(n))
            flips = sum(x[i-1] != x[i] for x in (s, d) for i in range(n))
            choices.append((abs(lag), flips, s, d))
        rows.append(dict(N=n, single_masks=len(candidates), labelled_pairs=len(choices)))
        if choices:
            a, b, s, d = min(choices)
            return dict(search=rows, abs_lag_sum=a, switches=b, s=list(s), d=list(d))
    return dict(search=rows)


def matrix(s, d, p):
    return Matrix([
        [t**i for i in range(p+1)] + [z*t**i for i in range(p+1)] + [x*z, R(x, 2)]
        for t, (x, z) in enumerate(zip(s, d))
    ])


def audit(scan_result, p):
    if 's' not in scan_result:
        return
    s, d = scan_result['s'], scan_result['d']
    x = matrix(s, d, p)
    n = len(s)
    u = Matrix([R(2*i, n) for i in s])
    assert list(u.T*x) == [0]*(x.cols-1)+[1]
    assert x.rank() == x.cols
    v = (x.T*x).inv()[-1, -1]
    assert v == R(4, n)
    deletion = []
    for i in range(n):
        partial = x.copy()
        partial.row_del(i)
        rank = partial.rank()
        if rank == x.cols:
            rel = (partial.T*partial).inv()[-1, -1]/v
        else:
            nuisance = partial[:, :-1]
            rel = None
            if rank > nuisance.rank():
                z = Matrix.hstack(*nuisance.columnspace(), partial[:, -1])
                rel = (z.T*z).inv()[-1, -1]/v
        deletion.append(dict(omitted=i, rank=rank, variance_factor=rel))
    scan_result.update(
        rank=x.cols, baseline_variance_factor=v,
        cyclic_lag_response=u.dot(Matrix([s[-1]]+s[:-1])),
        cold_lag_response=u.dot(Matrix([0]+s[:-1])),
        single_block_deletions=deletion,
    )


def group_table(s, d, label):
    """Variance for estimating a slope on the sign s at a fixed wiring."""
    times = [t for t, z in enumerate(d) if z == label]
    table = {}
    for k in range(len(times)+1):
        for ix in combinations(times, k):
            value = None
            if k >= 4:
                x = Matrix([[1, t, t**2, s[t]] for t in ix])
                g = x.T*x
                if g.det():
                    value = g.inv()[-1, -1]
            table[ix] = value
    return table


def calibrate(s, d):
    # At fixed wiring the unknown polynomials are independent. The two
    # switch slopes are eta/2 ± b. Their sum estimates eta.
    tables = [group_table(s, d, label) for label in (-1, 1)]
    baseline = R(4, len(s))
    scanned = []
    for k in range(len(s)+1):
        candidates, seen = [], 0
        for ix in combinations(range(len(s)), k):
            seen += 1
            q, r = [m[tuple(t for t in ix if d[t] == z)] for m, z in zip(tables, (-1, 1))]
            if q is not None and r is not None:
                candidates.append((baseline + q + r, ix))
        scanned.append([k, seen, len(candidates)])
        if candidates:
            var, best = min(candidates)
            break
    else:
        return dict(search=scanned)
    all_ix = tuple(range(len(s)))
    full = baseline + sum(m[tuple(t for t in all_ix if d[t] == z)] for m, z in zip(tables, (-1, 1)))
    model = matrix(s, d, 2)
    # Combined columns: 7 signal nuisance, 7 reference nuisance, eta, theta.
    u = model[:, :-1]
    v = model[:, -1]
    top = Matrix.hstack(u, Matrix.zeros(len(s), 7), v, v)
    low = Matrix.hstack(Matrix.zeros(len(s), 7), u, v, Matrix.zeros(len(s), 1))
    checks = []
    for ix, expected in ((best, var), (all_ix, full)):
        x = top.col_join(low[list(ix), :])
        assert x.rank() == 16 and (x.T*x).inv()[-1,-1] == expected
        # A transfer-error column on the reference blocks is eta - theta.
        mismatch = Matrix([0]*len(s) + [v[t] for t in ix])
        enlarged = x.row_join(mismatch)
        assert mismatch == x[:, -2] - x[:, -1]
        assert enlarged.rank() == enlarged[:, [*range(15), 16]].rank()
        checks.append(dict(blocks=len(ix), rank=x.rank(), rank_with_mismatch=enlarged.rank()))
    return dict(
        search=scanned, subset=best, minimum_size_best_total_variance=var,
        full_total_variance=full, direct_joint_checks=checks,
    )


def main():
    old = json.loads(Path(__file__).with_name('result.json').read_text())
    a = scan(2)
    for k in ('s', 'd', 'search', 'switches', 'abs_lag_sum'):
        assert a[k] == old[k]
    audit(a, 2)
    assert json.loads(json.dumps(a['single_block_deletions'], default=str)) == old['single_block_deletions']
    b = scan(3)
    audit(b, 3)
    data = dict(quadratic=a, cubic=b, calibration=calibrate(a['s'], a['d']))
    print(json.dumps(data, indent=2, default=str))


if __name__ == '__main__':
    main()
