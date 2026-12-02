"""Fall factor of a weakly bound pair of walkers in a field that scales the gaps (D1-073, D1-101).

Follow-up to `hrcm.composite_fall` (D1-100). The tracked state is the one that
grows out of the lower edge theta1 + theta2 of the band in which both walkers
have positive frequency. One eigenpair of the sparse step on a ring of the
relative coordinate is found by shift-invert; first derivatives come from the
eigenvector (Hellmann-Feynman for a unitary), the inverse inertia from central
differences in K. The protocol is frozen in
directions/d1-duration/weak-pair/protocol.md.
"""
import csv
import math
from pathlib import Path

import numpy as np
import scipy.sparse as sps
from scipy.sparse.linalg import eigs

from . import contact_pair as cp
from .composite_fall import f_single, references
from .dispersion import X, coin

ROOT = Path(__file__).parents[2]
CSV_PATH = ROOT / "directions/d1-duration/weak-pair/results.csv"
BASE_GAPS = (.2, .4)
EQUAL_GAPS = (.2, .2)
INVERSE_LAMBDAS = (1, 2, 4, 8)
PHIS = (.1, .2, .4, .8)
MAX_RING = 16384
RING_START = 256
K_STEPS = (.01, .02)       # times w0
B_STEPS = (1e-4, 1e-3)
TAIL_CAP = 1e-6
THRESHOLD_MARGIN = 1e-12


def operator(size, k, gaps, phi):
    """Sparse version of `contact_pair.operator`."""
    free = np.kron(coin(gaps[0]), coin(gaps[1]))
    sites = np.arange(size)
    rows, cols, data = [], [], []
    for spin, (speed, relative) in enumerate(zip(cp.SPEED, cp.RELATIVE, strict=True)):
        target = (sites+relative) % size
        factors = np.exp(-1j*(k*speed + phi*(target == 0)))
        for col in range(4):
            rows.append(4*target+spin)
            cols.append(4*sites+col)
            data.append(factors*free[spin, col])
    return sps.csr_matrix((np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))),
                          shape=(4*size, 4*size))


def derivative_operators(u, size):
    """dU/dtheta1, dU/dtheta2, dU/dphi and dU/d(eps) of the internal response (all sparse)."""
    eye = sps.identity(size, format="csr")
    g1 = sps.kron(eye, sps.csr_matrix(np.kron(-1j*X, np.eye(2))))
    g2 = sps.kron(eye, sps.csr_matrix(np.kron(np.eye(2), -1j*X)))
    contact = np.zeros(4*size, dtype=complex)
    contact[:4] = -1j
    internal = sps.kron(eye, sps.csr_matrix(-1j*cp.INTERNAL))
    return [u@g1, u@g2, sps.diags(contact)@u, u@internal]


def nearest(u, sigma, count=3, reference=None):
    """Eigenpairs of the sparse unitary nearest to the shift sigma (on the unit circle)."""
    n = u.shape[0]
    vals, vecs = eigs(u.tocsc(), k=min(count, n-2), sigma=sigma, which="LM", tol=0,
                      v0=np.ones(n)/np.sqrt(n))
    vecs = vecs/np.linalg.norm(vecs, axis=0)
    if reference is None:
        return vals, vecs
    pick = int(np.argmax(abs(reference.conj() @ vecs)))
    return vals[pick:pick+1], vecs[:, pick:pick+1]


def phase_derivative(lam, psi, du):
    """d omega for eigenvalue exp(-i omega): Re[i conj(lam) <psi|dU|psi>]."""
    return float((1j*np.conj(lam)*(psi.conj() @ (du @ psi))).real)


def band_top(gaps):
    """Largest free frequency of the two difference bands at K = 0."""
    p = np.linspace(0, 2*np.pi, 20001)
    w1 = np.arccos(np.cos(p/2)*np.cos(gaps[0]))
    w2 = np.arccos(np.cos(p/2)*np.cos(gaps[1]))
    return float(np.max(abs(w1-w2)))


def tail_of(psi, size):
    """Twice the norm of the eigenvector on the two sites opposite the contact (module convention)."""
    return float(2*np.linalg.norm(psi.reshape(size, 4)[[size//2-1, size//2]]))


def candidates(size, gaps, phi, sigmas):
    """Localized states with band top < w < theta1 + theta2, for the shifts in sigmas. Largest w first."""
    u = operator(size, 0., gaps, phi)
    edge, top = sum(gaps), band_top(gaps)
    found = {}
    for sigma in sigmas:
        vals, vecs = nearest(u, sigma, 4)
        for lam, psi in zip(vals, vecs.T, strict=True):
            w = float(-np.angle(lam))
            if top < w < edge-THRESHOLD_MARGIN:
                found[round(w, 13)] = (w, lam, psi, tail_of(psi, size))
    return sorted(found.values(), key=lambda c: -c[0])


def shift_grid(gaps, scales=(1.0, .4, .16, .064, .0256, 1e-2, 4e-3, 1.6e-3, 6.4e-4, 2.6e-4, 1e-4, 4e-5, 1.6e-5, 6e-6)):
    """Shifts below the threshold at distances scales * (theta1 + theta2) * 0.5."""
    edge = sum(gaps)
    return [np.exp(-1j*(edge-.5*edge*s)) for s in scales]


def hint_shifts(lam, eps):
    """Shifts around a previous eigenvalue lam of binding eps (on a smaller ring)."""
    return [lam*np.exp(-1j*d*eps) for d in (0., .5, -.5)]


def weak_state(size, gaps, phi, hint=None):
    """The weakly bound state on one ring by the rule of the protocol, or the best candidate.

    The candidate is the largest w in (band top, threshold). Returns a dict with w, eigenvalue,
    eigenvector, tail and `accepted`, whether the tail rule (c) holds; None if there is no candidate.
    `hint` is a previous state (smaller ring): its eigenvalue replaces the grid of shifts.
    """
    edge = sum(gaps)
    sigmas = shift_grid(gaps) if hint is None else hint_shifts(hint["lam"], edge-hint["w"])
    cand = candidates(size, gaps, phi, sigmas)
    if not cand:
        return None
    w, lam, psi, tail = cand[0]
    return dict(w=w, lam=lam, psi=psi, tail=tail, accepted=tail <= min(TAIL_CAP, (edge-w)/10))


def ring_for(gaps, phi, start=RING_START, limit=MAX_RING):
    """Smallest ring in 256, 512, ... meeting the tail rule, with its state; None if above the limit."""
    size, hint = start, None
    while size <= limit:
        state = weak_state(size, gaps, phi, hint)
        if state is not None and state["accepted"]:
            return size, state
        hint = state if state is not None else None
        size *= 2
    return None, None


def solve_at(size, k, gaps, phi, lam0, psi0, offset):
    """Eigenpair at other parameters, picked by overlap with psi0; shift offset from lam0."""
    u = operator(size, k, gaps, phi)
    vals, vecs = nearest(u, lam0*np.exp(-1j*offset), 3, reference=psi0)
    return u, vals[0], vecs[:, 0]


def point(size, gaps, phi, state=None):
    """W_A, J, F_A, E_A, references and the two-step cross-checks on one ring."""
    if state is None:
        return None
    w0, lam0, psi0 = state["w"], state["lam"], state["psi"]
    edge = sum(gaps)
    eps = edge-w0
    offset = .01*eps
    u = operator(size, 0., gaps, phi)
    d1, d2, dphi, dint = (phase_derivative(lam0, psi0, d) for d in derivative_operators(u, size))
    w_a = gaps[0]*d1 + gaps[1]*d2
    js = []
    for step in K_STEPS:
        h = step*w0
        w = [float(-np.angle(solve_at(size, s*h, gaps, phi, lam0, psi0, offset)[1])) for s in (-1, 1)]
        js.append((w[0]+w[1]-2*w0)/h**2)
    exps = []
    for h in B_STEPS:
        rates = []
        for s in (1, -1):
            g = tuple((1+s*h)*x for x in gaps)
            uu, lam, psi = solve_at(size, 0., g, phi, lam0, psi0, offset)
            rates.append(phase_derivative(lam, psi, derivative_operators(uu, size)[3]))
        exps.append(1 + (math.log(abs(rates[0]))-math.log(abs(rates[1])))/(math.log(1+h)-math.log(1-h)))
    refs = references(gaps, w0)
    return dict(size=size, gap1=gaps[0], gap2=gaps[1], phi=phi, w0=w0, eps=eps, fraction=eps/edge,
                tail=state["tail"], W_A=w_a, response=dint, d1=d1, d2=d2, dphi=dphi, J=js[0], J_alt=js[1],
                F_A=w_a*js[0], F_A_alt=w_a*js[1], E_A=exps[0], E_A_alt=exps[1],
                F_i=refs["i"], F_i_prime=refs["i'"], F_ii=refs["ii"])


def case(gaps, phi):
    """Both rings (N1 and 2 N1) of one case; None if there is no state or the ring exceeds the limit."""
    size, state = ring_for(gaps, phi)
    if size is None:
        return None
    first = point(size, gaps, phi, state)
    bigger = weak_state(2*size, gaps, phi, state)
    if bigger is None or not bigger["accepted"]:
        return None            # not converged: the tail rule must hold on both rings
    second = point(2*size, gaps, phi, bigger)
    return first, second


def uncertainty(first, second, key):
    """Larger of the difference between the rings and between the two difference steps."""
    alt = {"F_A": "F_A_alt", "E_A": "E_A_alt"}[key]
    return max(abs(first[key]-second[key]), abs(second[key]-second[alt]))


# ---------------------------------------------------------------- study

def both_signs(gaps, phi_abs):
    """Cases for +|phi| and -|phi|, the primary one by the protocol: the sign with the smaller binding."""
    out = {sign: case(gaps, sign*phi_abs) for sign in (1, -1)}
    found = {s: r for s, r in out.items() if r is not None}
    if not found:
        return out, None
    return out, min(found, key=lambda s: found[s][1]["eps"])


def connection_check(gaps=BASE_GAPS, phis=(.05, .1, .2, .4, .8), sign=-1):
    """Follow the state from the smallest |phi| upward with the previous eigenvalue as the shift.

    On one ring (the ring of the smallest |phi|, doubled) the tracked eigenvalue is compared with the
    state found by the rule of the protocol (the grid of shifts). Returns rows and the verdicts.
    """
    size, _ = ring_for(gaps, sign*phis[0])
    size *= 2
    edge = sum(gaps)
    prev, rows = None, []
    for phi in phis:
        u = operator(size, 0., gaps, sign*phi)
        if prev is None:
            tracked = weak_state(size, gaps, sign*phi)
            w, psi = tracked["w"], tracked["psi"]
        else:
            # the previous eigenvalue, moved by the weak-coupling law eps ~ phi^2, is the shift;
            # among the nearest eigenstates the one with the largest overlap with the previous state is kept
            predicted = edge-(edge-prev["w"])*(phi/prev["phi"])**2
            vals, vecs = nearest(u, np.exp(-1j*predicted)*np.exp(-1e-9j), 4, reference=prev["psi"])
            w, psi = float(-np.angle(vals[0])), vecs[:, 0]
        prev = dict(w=w, psi=psi, phi=phi)
        rule = candidates(size, gaps, sign*phi, shift_grid(gaps))
        rows.append(dict(phi=sign*phi, size=size, w_tracked=w, eps=edge-w,
                         w_rule=rule[0][0] if rule else None,
                         same=bool(rule) and abs(rule[0][0]-w) < 1e-10))
    eps = [r["eps"] for r in rows]
    ratio = [r["eps"]/r["phi"]**2 for r in rows]
    verdict = dict(all_same=all(r["same"] for r in rows),
                   monotone=all(a < b for a, b in zip(eps, eps[1:])),
                   quadratic_change=abs(ratio[1]/ratio[0]-1))
    verdict["passed"] = bool(verdict["all_same"] and verdict["monotone"] and verdict["quadratic_change"] < .15)
    return rows, verdict


def order(coarse, fine):
    """log2 of the ratio of two deviations a factor two apart in lambda; None if the sign changes."""
    if coarse*fine <= 0:
        return None
    return math.log2(coarse/fine)


def classify_order(p):
    """Rule (a): first order, second order or unresolved."""
    if p is None:
        return "unresolved"
    return "first order" if .8 <= p <= 1.2 else "second order" if 1.7 <= p <= 2.3 else "unresolved"


def slope(x1, y1, x2, y2):
    """Log-log slope between two points."""
    return math.log(y2/y1)/math.log(x2/x1)


def decisions(table):
    """The frozen rules (a), (b), (c) from the primary points.

    table maps (inverse lambda, |phi|) to (first, second) of the primary sign.
    """
    out = {}
    for phi in sorted({k[1] for k in table}):
        if (4, phi) in table and (8, phi) in table:
            f4, f8 = table[(4, phi)][1], table[(8, phi)][1]
            out[phi] = {"1-F_A": order(1-f4["F_A"], 1-f8["F_A"]),
                        "F_ii-F_A": order(f4["F_ii"]-f4["F_A"], f8["F_ii"]-f8["F_A"]),
                        "1-E_A": order(1-f4["E_A"], 1-f8["E_A"])}
    phis = sorted(k[1] for k in table if k[0] == 8)
    coef = {p: (table[(8, p)][1]["F_ii"]-table[(8, p)][1]["F_A"])*8 for p in phis}
    frac = {p: table[(8, p)][1]["fraction"] for p in phis}
    res = dict(coefficients=coef, fractions=frac)
    if len(phis) >= 2:
        p0, p1 = phis[:2]
        good = coef[p0] > 0 and coef[p1] > 0
        res["s_phi"] = slope(p0, coef[p0], p1, coef[p1]) if good else None
        res["s_f"] = slope(frac[p0], coef[p0], frac[p1], coef[p1]) if good else None
        res["consecutive_s_phi"] = [slope(a, coef[a], b, coef[b]) if coef[a] > 0 and coef[b] > 0 else None
                                    for a, b in zip(phis, phis[1:])]
        res["monotone"] = all(coef[a] < coef[b] for a, b in zip(phis, phis[1:]))
        classes = []
        if res["s_f"] is not None and abs(res["s_f"]-1) <= .2:
            classes.append("like the binding fraction")
        if res["s_phi"] is not None and abs(res["s_phi"]-1) <= .2:
            classes.append("like |phi|")
        if res["s_phi"] is not None and res["s_phi"] <= .2:
            classes.append("not at all")
        res["vanishes"] = bool(res["monotone"] and res["s_phi"] is not None and res["s_phi"] >= .8)
        res["class"] = classes[0] if len(classes) == 1 else "ambiguous" if classes else "other power"
    holds = True
    for inv in sorted({k[0] for k in table}):
        if (inv, .2) not in table:
            holds = None
            break
        a, b = table[(inv, .2)]
        holds = holds and abs(b["F_A"]-b["F_ii"]) <= .2*(1-b["F_ii"])+3*uncertainty(a, b, "F_A")
    res["c_holds"] = holds
    return out, res


def fit_form(table, inverse_lambda):
    """ln[(1 - F_A) / w0] = ln c + s ln f over |phi| at one lambda; None if fewer than three points."""
    pts = [(math.log(v[1]["fraction"]), math.log((1-v[1]["F_A"])/v[1]["w0"]))
           for k, v in sorted(table.items()) if k[0] == inverse_lambda and v[1]["F_A"] < 1]
    if len(pts) < 3:
        return None
    x, y = np.array(pts).T
    coeffs = np.polyfit(x, y, 1)
    resid = y-np.polyval(coeffs, x)
    n = len(x)
    sigma2 = float(np.sum(resid**2)/(n-2)) if n > 2 else float("nan")
    sxx = float(np.sum((x-x.mean())**2))
    return dict(s=float(coeffs[0]), ln_c=float(coeffs[1]), c=math.exp(coeffs[1]),
                s_err=math.sqrt(sigma2/sxx), ln_c_err=math.sqrt(sigma2*(1/n+x.mean()**2/sxx)),
                rms=float(math.sqrt(np.mean(resid**2))), points=n)


FIELDS = ["row", "family", "inverse_lambda", "phi", "ring", "primary", "w0", "eps", "fraction", "tail",
          "W_over_w0", "J_w0", "F_A", "one_minus_F_A", "one_minus_F_ii", "F_A_minus_F_ii", "E_A", "one_minus_E_A",
          "F_i", "F_i_prime", "F_ii", "u_F", "u_E", "note"]


def point_row(p, family, inv, which, primary, pair):
    """One csv row for a ring; the 2 N1 row carries the uncertainties."""
    row = dict(row="ring_"+which, family=family, inverse_lambda=inv, phi=p["phi"], ring=p["size"],
               primary=primary, w0=p["w0"], eps=p["eps"], fraction=p["fraction"], tail=p["tail"],
               W_over_w0=p["W_A"]/p["w0"], J_w0=p["J"]*p["w0"], F_A=p["F_A"], one_minus_F_A=1-p["F_A"],
               one_minus_F_ii=1-p["F_ii"], F_A_minus_F_ii=p["F_A"]-p["F_ii"], E_A=p["E_A"],
               one_minus_E_A=1-p["E_A"], F_i=p["F_i"], F_i_prime=p["F_i_prime"], F_ii=p["F_ii"])
    if which == "2N1":
        row["u_F"], row["u_E"] = uncertainty(*pair, "F_A"), uncertainty(*pair, "E_A")
    return row


def study_rows(base=BASE_GAPS, family="0.2:0.4", inverse_lambdas=INVERSE_LAMBDAS, phis=PHIS):
    """All case rows (both rings, both signs) and the primary table for the decision rules."""
    rows, table = [], {}
    for inv in inverse_lambdas:
        gaps = tuple(g/inv for g in base)
        for phi_abs in phis:
            results, primary = both_signs(gaps, phi_abs)
            for sign, pair in results.items():
                if pair is None:
                    rows.append(dict(row="none", family=family, inverse_lambda=inv, phi=sign*phi_abs,
                                     primary=False, note="no weakly bound state within the ring limit"))
                    continue
                for name, p in zip(("N1", "2N1"), pair, strict=True):
                    rows.append(point_row(p, family, inv, name, sign == primary, pair))
                if sign == primary:
                    table[(inv, phi_abs)] = pair
    return rows, table


def decision_rows(table, family="0.2:0.4"):
    """Rows for rules (a), (b), (c) and the fits."""
    out, res = decisions(table)
    rows = []
    for phi, orders in out.items():
        for name, p in orders.items():
            rows.append(dict(row="order", family=family, phi=phi, note=f"{name}: p={p}, {classify_order(p)}"))
    for key, value in res.items():
        rows.append(dict(row="rule_b_c", family=family, note=f"{key}: {value}"))
    for inv in (4, 8):
        rows.append(dict(row="fit", family=family, inverse_lambda=inv, note=str(fit_form(table, inv))))
    return rows


def write_csv(rows, path=CSV_PATH):
    with open(path, "w", newline="") as handle:
        writer = csv.DictWriter(handle, FIELDS, restval="")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: (repr(float(v)) if isinstance(v, (float, np.floating)) else v)
                             for k, v in row.items()})


def main():
    rows, table = study_rows()
    rows += decision_rows(table)
    conn, verdict = connection_check()
    for r in conn:
        rows.append(dict(row="connect", family="0.2:0.4", inverse_lambda=1, phi=r["phi"], ring=r["size"],
                         w0=r["w_tracked"], eps=r["eps"], note=f"rule w={r['w_rule']} same={r['same']}"))
    rows.append(dict(row="connect_verdict", family="0.2:0.4", note=str(verdict)))
    write_csv(rows)
    for row in rows:
        if row["row"] != "ring_N1":
            print({k: v for k, v in row.items() if v not in ("", None)})


if __name__ == "__main__":
    main()
