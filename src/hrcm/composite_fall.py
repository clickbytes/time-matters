"""Fall factor of a contact-bound pair of walkers in a field that scales the gap (D1-073, D1-100).

A single carrier of rest phase theta in a field that multiplies its gap by
b(x) has weight theta (ln b)', inertia tan(theta) and the fall factor
theta cot(theta) (D1-097). This module asks which reading a bound pair of
walkers (the model of D1-090, `hrcm.contact_pair`) follows: one carrier with
the measured rest phase, one carrier with the summed rest phase, or separate
constituents with added weights and inertias. The protocol is frozen in
directions/d1-duration/composite-fall/protocol.md.

Conventions. The eigenvalue of the step is exp(-i omega) and the tracked
phase is w = s omega with s the sign of omega at K = 0, so w0 > 0. K = k1 + k2
is conjugate to the common translation by one site: dw/dK is the velocity of
the centre. Weight W = d w / d ln b at b = 1, inverse inertia J = d^2 w / dK^2,
fall factor F = W J.
"""
import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy.linalg import schur

from . import contact_pair as cp
from .dispersion import X, split_step

ROOT = Path(__file__).parents[2]
CSV_PATH = ROOT / "directions/d1-duration/composite-fall/results.csv"
SAVED_PAIR = ROOT / "output/contact-pair.json"
CASES = tuple((gaps, phi) for gaps in ((.2, .2), (.2, .4)) for phi in (-np.pi/2, -np.pi/3, np.pi/3, np.pi/2))
RINGS = (16, 32, 64, 128)
STEP_K = (.01, .02)
STEP_PARAM = (1e-4, 1e-3)
FLOOR = 1e-4
SKIP = 1e-9


# ---------------------------------------------------------------- generic derivatives

def eigen_derivatives(u, index, first, d_k, dd_k):
    """Eigenphase of state `index` of a unitary and its derivatives.

    u is the unitary, `first` a list of dU/dx for parameters x, d_k = dU/dK and
    dd_k = d^2U/dK^2. The eigenvalue is exp(-i omega). Returns omega, the
    first derivatives, d omega / dK and d^2 omega / dK^2 (second-order
    perturbation theory over the other states of the Schur basis).
    """
    form, vectors = schur(u, output="complex")
    return _derivatives(form.diagonal(), vectors, index, first, d_k, dd_k)


def _derivatives(eig, vectors, index, first, d_k, dd_k):
    lam, psi = eig[index], vectors[:, index]

    def dphase(m):
        return float((1j*np.conj(lam)*(psi.conj() @ m @ psi)).real)

    omega = float(-np.angle(lam))
    grads = [dphase(m) for m in first]
    v = dphase(d_k)
    a = vectors.conj().T @ (d_k @ psi)       # <n|U'|psi>
    b = psi.conj() @ d_k @ vectors           # <psi|U'|n>
    gap = lam - eig
    mask = abs(gap) > SKIP
    mask[index] = False
    lam2 = (psi.conj() @ dd_k @ psi + np.sum(abs(a[mask])**2/np.conj(gap[mask]))
            + np.sum(b[mask]*a[mask]/gap[mask]))
    jj = float((1j*(lam2/lam + v**2)).real)
    return omega, grads, v, jj


def overlap_index(vectors, reference):
    """Index of the Schur vector with the largest overlap with the reference state."""
    return int(np.argmax(abs(reference.conj() @ vectors)))


# ---------------------------------------------------------------- the pair

def rest_state(size, gaps, phi):
    """State chosen as in `trace_band` at K = 0: most contact among the isolated states."""
    form, vectors = schur(cp.operator(size, 0., gaps, phi), output="complex")
    eig = form.diagonal()
    separation = np.abs(eig[:, None]-cp.continuum(0., gaps)).min(axis=1)-np.pi/4096
    contact = np.sum(abs(vectors[:4])**2, axis=0)
    eligible = separation > 0
    if not np.any(eligible):
        return None
    return vectors[:, int(np.argmax(np.where(eligible, contact, -1.)))]


def pair_matrices(size, k, gaps, phi):
    """U and dU/dtheta1, dU/dtheta2, dU/dphi, dU/d(eps), then dU/dK and d^2U/dK^2."""
    u = cp.operator(size, k, gaps, phi)
    n = 4*size
    eye = np.eye(size)
    g1 = np.kron(eye, np.kron(-1j*X, np.eye(2)))
    g2 = np.kron(eye, np.kron(np.eye(2), -1j*X))
    d_phi = np.diag(np.where(np.arange(n) < 4, -1j, 0.))
    speed = np.tile(cp.SPEED, size)
    d_k = np.diag(-1j*speed)
    internal = np.kron(eye, -1j*cp.INTERNAL)
    return u, [u@g1, u@g2, d_phi@u, u@internal], d_k@u, np.diag(-speed**2)@u


def pair_solution(size, k, gaps, phi, reference, sign):
    """w, derivatives in theta1, theta2, phi, the internal response, v and d^2w/dK^2 of the tracked state."""
    u, first, d_k, dd_k = pair_matrices(size, k, gaps, phi)
    form, vectors = schur(u, output="complex")
    index = overlap_index(vectors, reference)
    omega, grads, v, jj = _derivatives(form.diagonal(), vectors, index, first, d_k, dd_k)
    return dict(w=sign*omega, d1=sign*grads[0], d2=sign*grads[1], dphi=sign*grads[2],
                response=sign*grads[3], v=sign*v, j=sign*jj)


def rest_sign(size, gaps, phi):
    """Reference state at K = 0 and the sign s of omega there."""
    psi = rest_state(size, gaps, phi)
    if psi is None:
        return None, None
    omega = -np.angle(psi.conj() @ cp.operator(size, 0., gaps, phi) @ psi)
    return psi, float(np.sign(omega))


def response_at(size, scale, gaps, phi, variant, reference, sign):
    """Internal response at gaps scale*theta and contact scale*phi (variant B) or phi (A)."""
    g = tuple(scale*x for x in gaps)
    return pair_solution(size, 0., g, scale*phi if variant == "B" else phi, reference, sign)["response"]


def analyse_pair(size, gaps, phi, sign_flip=1.):
    """Exact and finite-difference weights, inertia, fall factors and red-shift exponents.

    sign_flip = -1 applies w -> -w consistently (a test: F and E must not change).
    """
    psi, sign = rest_sign(size, gaps, phi)
    if psi is None:
        return None
    sign *= sign_flip
    ex = pair_solution(size, 0., gaps, phi, psi, sign)
    w0 = ex["w"]
    parts = (gaps[0]*ex["d1"], gaps[1]*ex["d2"])
    out = dict(w0=abs(w0), v0=ex["v"], response=ex["response"], j=ex["j"],
               W_A=sum(parts), W_B=sum(parts)+phi*ex["dphi"])
    out["F_A"], out["F_B"] = out["W_A"]*out["j"], out["W_B"]*out["j"]
    jfd = []
    for hk in STEP_K:
        w = [pair_solution(size, s*hk, gaps, phi, psi, sign)["w"] for s in (-1, 1)]
        jfd.append((w[0]+w[1]-2*w0)/hk**2)
    wfd = {"A": [], "B": []}
    for h in STEP_PARAM:
        deriv = []
        for j in (0, 1):
            w = [pair_solution(size, 0., tuple(g+(s*h if i == j else 0) for i, g in enumerate(gaps)), phi,
                               psi, sign)["w"] for s in (-1, 1)]
            deriv.append(gaps[j]*(w[1]-w[0])/(2*h))
        w = [pair_solution(size, 0., gaps, phi+s*h, psi, sign)["w"] for s in (-1, 1)]
        wfd["A"].append(sum(deriv))
        wfd["B"].append(sum(deriv)+phi*(w[1]-w[0])/(2*h))
    out["j_fd"] = jfd
    for v in "AB":
        out[f"W_{v}_fd"] = wfd[v]
        # step pairs (K step, parameter step) are taken in the same order
        out[f"F_{v}_fd"] = [a*b for a, b in zip(wfd[v], jfd)]
        out[f"u_fd_F_{v}"] = max(abs(out[f"F_{v}"]-f) for f in out[f"F_{v}_fd"])
        exps = []
        for h in STEP_PARAM:
            hi, lo = (response_at(size, 1+s*h, gaps, phi, v, psi, sign) for s in (1, -1))
            exps.append(1+(math.log(abs(hi))-math.log(abs(lo)))/(math.log(1+h)-math.log(1-h)))
        out[f"E_{v}"] = exps[0]
        out[f"u_fd_E_{v}"] = abs(exps[0]-exps[1])
    return out


# ---------------------------------------------------------------- controls

def carrier_analysis(theta):
    """Single carrier through the same derivative code: W, J, F and the red-shift exponent."""
    z = np.diag([1., -1.])

    def solve(th):
        u = split_step(0., th, 0.)
        form, vectors = schur(u, output="complex")
        eig = form.diagonal()
        index = int(np.argmax(-np.angle(eig)))     # positive branch, omega = theta at rest
        return _derivatives(eig, vectors, index, [u@(-1j*X)], -1j*z@u, -np.eye(2)@u)
    omega, grads, v, jj = solve(theta)
    h = 1e-4
    hi, lo = (solve((1+s*h)*theta)[1][0] for s in (1, -1))
    exponent = 1+(math.log(abs(hi))-math.log(abs(lo)))/(math.log(1+h)-math.log(1-h))
    return dict(w0=omega, v0=v, W=theta*grads[0], J=jj, F=theta*grads[0]*jj, E=exponent)


def free_pair_analysis(size, gaps):
    """Contact phase 0, the p = 0 state of the ring: w = w1(K/2) + w2(K/2)."""
    u, first, d_k, dd_k = pair_matrices(size, 0., gaps, 0.)
    form, vectors = schur(u, output="complex")
    eig = form.diagonal()
    index = int(np.argmin(abs(eig-np.exp(-1j*sum(gaps)))))
    omega, grads, v, jj = _derivatives(eig, vectors, index, first, d_k, dd_k)
    return dict(w0=omega, W=gaps[0]*grads[0]+gaps[1]*grads[1], J=jj, v0=v,
                J_expected=(1/math.tan(gaps[0])+1/math.tan(gaps[1]))/4)


# ---------------------------------------------------------------- references and decision

def f_single(theta):
    """Fall factor of one carrier, theta cot(theta)."""
    return theta/math.tan(theta)


def references(gaps, w0):
    """The three readings: measured rest phase, summed rest phase, separate constituents."""
    return {"i": f_single(w0), "i'": f_single(sum(gaps)),
            "ii": sum(gaps)/sum(math.tan(g) for g in gaps)}


def decide(f, u, refs):
    """Fitting readings and the outcome of one case: the unique reading, 'ambiguous' or 'neither'."""
    tol = max(3*u, FLOOR)
    fits = [name for name, value in refs.items() if abs(f-value) <= tol]
    outcome = fits[0] if len(fits) == 1 else "ambiguous" if fits else "neither"
    return fits, outcome


def overall(outcomes):
    """A reading is supported only if it is the unique fit in every eligible case."""
    if outcomes and len(set(outcomes)) == 1 and outcomes[0] in ("i", "i'", "ii"):
        return outcomes[0]
    return "none supported"


def eligibility(gaps, phi):
    """Module isolation test at K = 0 on ring 64 and the saved connected radius (at least 0.4)."""
    row = cp.trace_band(64, gaps, phi, (0.,))
    saved = json.loads(SAVED_PAIR.read_text())
    radius = next(r["connected_isolation_radius"] for r in saved
                  if tuple(r["rest_phases"]) == tuple(gaps) and abs(r["contact"]-phi) < 1e-12)
    ok = bool(row) and row[0]["isolation_lower"] > 0 and radius >= .4
    return ok, (row[0]["isolation_lower"] if row else None), radius


# ---------------------------------------------------------------- study

FIELDS = ["row", "gap1", "gap2", "contact", "variant", "ring", "eligible", "w0", "W", "J", "F", "F_minus_1",
          "u_ring", "u_fd", "u", "F_i", "F_i_prime", "F_ii", "fits", "outcome", "E", "E_minus_1", "u_E", "E_met"]


def case_rows(gaps, phi, rings=RINGS):
    """Ring rows, case rows (largest ring, with uncertainty and decision) for both variants."""
    ok, _, _ = eligibility(gaps, phi)
    results = {size: analyse_pair(size, gaps, phi) for size in rings}
    rows = []
    for v in "AB":
        for size in rings:
            r = results[size]
            rows.append(dict(row="ring", gap1=gaps[0], gap2=gaps[1], contact=phi, variant=v, ring=size,
                             eligible=ok, w0=r["w0"], W=r[f"W_{v}"], J=r["j"], F=r[f"F_{v}"],
                             F_minus_1=r[f"F_{v}"]-1, u_fd=r[f"u_fd_F_{v}"], E=r[f"E_{v}"]))
        a, b = results[rings[-2]], results[rings[-1]]
        u = max(abs(a[f"F_{v}"]-b[f"F_{v}"]), b[f"u_fd_F_{v}"])
        uE = max(abs(a[f"E_{v}"]-b[f"E_{v}"]), b[f"u_fd_E_{v}"])
        refs = references(gaps, b["w0"])
        fits, outcome = decide(b[f"F_{v}"], u, refs)
        rows.append(dict(row="case", gap1=gaps[0], gap2=gaps[1], contact=phi, variant=v, ring=rings[-1],
                         eligible=ok, w0=b["w0"], W=b[f"W_{v}"], J=b["j"], F=b[f"F_{v}"],
                         F_minus_1=b[f"F_{v}"]-1, u_ring=abs(a[f"F_{v}"]-b[f"F_{v}"]),
                         u_fd=b[f"u_fd_F_{v}"], u=u, F_i=refs["i"], F_i_prime=refs["i'"], F_ii=refs["ii"],
                         fits=" ".join(fits), outcome=outcome, E=b[f"E_{v}"], E_minus_1=b[f"E_{v}"]-1,
                         u_E=uE, E_met=abs(b[f"E_{v}"]-1) <= max(3*uE, FLOOR)))
    return rows


def study(rings=RINGS, cases=CASES):
    """All rows of results.csv, ending with one overall row per variant."""
    rows = []
    for gaps, phi in cases:
        rows += case_rows(gaps, phi, rings)
    for v in "AB":
        outcomes = [r["outcome"] for r in rows if r["row"] == "case" and r["variant"] == v and r["eligible"]]
        rows.append(dict(row="overall", variant=v, outcome=overall(outcomes), fits=" ".join(outcomes)))
    return rows


def write_csv(rows, path=CSV_PATH):
    with open(path, "w", newline="") as handle:
        writer = csv.DictWriter(handle, FIELDS, restval="")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: (repr(float(v)) if isinstance(v, (float, np.floating)) else v)
                             for k, v in row.items()})


# ------------------------------------------- small step (protocol-scaling.md)
SCALING_PATH = ROOT / "directions/d1-duration/composite-fall/scaling.csv"
SCALING_CASES = tuple((gaps, phi) for gaps in ((.2, .2), (.2, .4)) for phi in (np.pi/3, np.pi/2))
SCALING_FIELDS = ["inverse_lambda", "gap1", "gap2", "contact", "ring", "w0", "W_A", "W_B", "J", "F_A", "F_B",
                  "E_A", "E_B", "F_i", "F_i_prime", "F_ii"]
SCALING_STEP = 1e-3


def scaling_rings(inverse_lambda):
    """The two rings of the addendum: 64 and 128 at lambda = 1, otherwise 32/lambda and 64/lambda."""
    return (64, 128) if inverse_lambda == 1 else (32*inverse_lambda, 64*inverse_lambda)


def small_step_point(size, inverse_lambda, base_gaps, phi):
    """The pair at gaps base_gaps / inverse_lambda and the fixed contact phase phi on one ring.

    Exact weight and inverse inertia; the red-shift exponents by one central difference in ln b.
    Returns None if no isolated state is found.
    """
    gaps = tuple(g/inverse_lambda for g in base_gaps)
    psi, sign = rest_sign(size, gaps, phi)
    if psi is None:
        return None
    ex = pair_solution(size, 0., gaps, phi, psi, sign)
    w_a = gaps[0]*ex["d1"] + gaps[1]*ex["d2"]
    w_b = w_a + phi*ex["dphi"]
    refs = references(gaps, ex["w"])
    out = dict(inverse_lambda=inverse_lambda, gap1=gaps[0], gap2=gaps[1], contact=phi, ring=size, w0=ex["w"],
               W_A=w_a, W_B=w_b, J=ex["j"], F_A=w_a*ex["j"], F_B=w_b*ex["j"],
               F_i=refs["i"], F_i_prime=refs["i'"], F_ii=refs["ii"])
    h = SCALING_STEP
    for v in "AB":
        hi, lo = (response_at(size, 1+s*h, gaps, phi, v, psi, sign) for s in (1, -1))
        out[f"E_{v}"] = 1 + (math.log(abs(hi))-math.log(abs(lo)))/(math.log(1+h)-math.log(1-h))
    return out


def small_step_study(inverse_lambdas=(1, 2, 4, 8)):
    """All points of the addendum, both rings each. The points at lambda = 1/8 take about ten minutes."""
    return [small_step_point(ring, inv, gaps, phi) for inv in inverse_lambdas for gaps, phi in SCALING_CASES
            for ring in scaling_rings(inv)]


def scaling_order(deviation_coarse, deviation_fine):
    """Exponent p of a deviation that falls as lambda^p, from two values a factor two apart in lambda."""
    return math.log2(deviation_coarse/deviation_fine)


def write_scaling(rows, path=SCALING_PATH):
    with open(path, "w", newline="") as handle:
        writer = csv.DictWriter(handle, SCALING_FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: (repr(float(row[k])) if isinstance(row[k], (float, np.floating)) else row[k])
                             for k in SCALING_FIELDS})


def first_order_step_illustration(coefficient=1.0):
    """Step at which a fall factor 1 - coefficient * (rest phase of an atom) reaches the MICROSCOPE limit.

    An illustration under a hypothesis, not a bound of the model: it supposes that every atom falls with
    a deviation of first order in its own rest phase, as the contact-bound pair does in the limit of a
    small step. A body of atoms then has the factor 1 - coefficient * kappa * M, with M the mass-weighted
    mean atomic mass and kappa the rest phase per atomic mass unit.
    """
    from . import fall_composition, walk_fall

    def mean_mass(recipe):
        return sum(fraction*fall_composition.ELEMENTS[symbol][2] for symbol, fraction in recipe.items())

    difference = mean_mass(walk_fall.PTRH10) - mean_mass(walk_fall.TA6V)
    kappa = walk_fall.two_sided_limit(walk_fall.MICROSCOPE)/(coefficient*difference)
    return kappa*walk_fall.STEP_PER_INVERSE_MASS_UNIT


def main():
    rows = study()
    write_csv(rows)
    for row in rows:
        if row["row"] != "ring":
            print({k: v for k, v in row.items() if v != ""})


if __name__ == "__main__":
    main()
