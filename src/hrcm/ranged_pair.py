"""Primary sparse-ring calculation for the frozen finite-range pair protocol."""

from dataclasses import dataclass
from math import atan2, cos, pi, sin, tan

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import ArpackNoConvergence, eigs

from .dispersion import coin

SPEED = np.array([1., 0., 0., -1.])
SHIFT = np.array([0, 1, -1, 0])
FRACTIONS = (1e-5, 1e-4, .001, .003, .01, .03, .06, .10)
STEPS = (.01, .005, .0025)
MOMENTA = (0., -.0025, -.005, -.01, .0025, .005, .01)


def signed_sites(size):
    return (np.arange(size) + size // 2) % size - size // 2


def phase_profile(size, spacing, radius):
    x = 2 * spacing * signed_sites(size) / radius
    phase = np.zeros(size)
    inside = abs(x) < 1
    phase[inside] = -0.04 * spacing * np.exp(1 - 1 / (1 - x[inside] ** 2))
    return phase


def operator(k, gaps, phase):
    """Target-site scalar kick after the conditional shift and tensor coin."""
    phase = np.asarray(phase)
    size = len(phase)
    c = np.kron(coin(gaps[0]), coin(gaps[1]))
    target = (np.arange(size)[:, None] + SHIFT) % size
    rows = np.broadcast_to((4 * target + np.arange(4))[:, :, None], (size, 4, 4))
    cols = np.broadcast_to((4 * np.arange(size)[:, None] + np.arange(4))[:, None, :],
                           (size, 4, 4))
    data = np.exp(-1j * (k * SPEED + phase[target]))[:, :, None] * c
    return csr_matrix((data.ravel(), (rows.ravel(), cols.ravel())),
                      shape=(4 * size, 4 * size))


def single_phase(k, theta):
    """Stable equivalent of acos(cos(k)*cos(theta))."""
    ct = np.cos(theta)
    return np.arctan2(np.hypot(np.sin(theta), ct * np.sin(k)), ct * np.cos(k))


def free_arcs(k, gaps):
    """Exact extrema of each signed sum on p in [-pi, pi], before wrapping.

    The single-walker velocity is f(sin(k_i)/tan(theta_i)), with f odd and
    strictly increasing for the positive gaps < pi/2 used here. At a
    stationary point, a*v1 = b*v2 for signed branch (a,b), equivalent to
    tan(theta2)*sin((K+p)/2) = a*b*tan(theta1)*sin((K-p)/2).
    """
    a1, a2 = map(tan, gaps)
    arcs = []
    for sign1, sign2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        product = sign1 * sign2
        aa = (a2 - product * a1) * sin(k / 2)
        bb = (a2 + product * a1) * cos(k / 2)
        p = [-pi, pi]
        if aa != 0 or bb != 0:
            root = atan2(-aa, bb)
            for x in (root - pi, root, root + pi):
                if -pi / 2 < x < pi / 2:
                    p.append(2 * x)
        p = np.array(p)
        w = (sign1 * single_phase((k + p) / 2, gaps[0])
             + sign2 * single_phase((k - p) / 2, gaps[1]))
        arcs.append((float(w.min()), float(w.max())))
    return arcs


def free_distance(w, arcs):
    """Distance to the whole free spectral set in unit-circle chord units."""
    angle = min(abs(w - np.clip(w, lo + shift, hi + shift))
                for lo, hi in arcs for shift in (-2 * pi, 0., 2 * pi))
    return float(2 * sin(angle / 2))


@dataclass
class Pair:
    w: float
    z: complex
    psi: np.ndarray
    rho: float


def nearest(u, shift):
    """Four nearest shift-invert Ritz pairs and any shortfall."""
    rng = np.random.default_rng(1404)
    v0 = rng.standard_normal(u.shape[0]) + 1j * rng.standard_normal(u.shape[0])
    try:
        zs, vectors = eigs(u, k=4, sigma=np.exp(-1j * shift), which="LM",
                           v0=v0, tol=2e-14)
    except ArpackNoConvergence as exc:
        zs, vectors = exc.eigenvalues, exc.eigenvectors
    out = []
    for z, psi in zip(zs, vectors.T, strict=True):
        psi = psi / np.linalg.norm(psi)
        z = z / abs(z)
        out.append(Pair(float(-np.angle(z)), z, psi,
                        float(np.linalg.norm(u @ psi - z * psi))))
    return out, len(out) == 4


def merge_candidates(pairs, spacing):
    """Deduplicate phases, retaining multiplicity ambiguity as a diagnostic."""
    groups = []
    for pair in sorted(pairs, key=lambda x: -x.w):
        if not groups or abs(groups[-1][0].w - pair.w) > 1e-10 * spacing:
            groups.append([])
        groups[-1].append(pair)
    return [(min(group, key=lambda x: x.rho), group) for group in groups]


def overlap(a, b):
    return float(abs(np.vdot(a, b)))


def ring_overlap(a, b):
    small = a.reshape(-1, 4)
    large = b.reshape(-1, 4)[signed_sites(len(small))]
    n = np.linalg.norm(large)
    return overlap(small, large / n) if n > 0 else 0.


def point(pair, pairs, arcs, adjacent_overlap, spacing):
    psi = pair.psi.reshape(-1, 4)
    n = len(psi)
    eta = float(2 * np.linalg.norm(psi[[n // 2 - 1, n // 2]]))
    weights = abs(psi) ** 2
    edge = arcs[0][0]
    top = max(arcs[1][1], arcs[2][1])
    free = free_distance(pair.w, arcs)
    other = min((abs(pair.z - q.z) for q in pairs
                 if q is not pair and (abs(pair.w - q.w) > 1e-10 * spacing
                                       or overlap(pair.psi, q.psi) < .95)),
                default=np.inf)
    delta = min(free, other)
    return dict(w=pair.w, energy=pair.w / spacing, upper_edge=edge, mixed_top=top,
                free_arcs=tuple(arcs),
                gap_member=bool(top < pair.w < edge and free > 0),
                rho=pair.rho, eta=eta, free_distance=free, delta_observed=delta,
                delta_lower=None,
                residual_ok=pair.rho <= 1e-12,
                separation_observed_ok=delta > 100 * pair.rho,
                tail_observed_ok=eta <= min(1e-10, delta / 100),
                velocity=float(np.sum(weights * SPEED)),
                rms_separation=float(np.sqrt(np.sum(
                    weights * (2 * spacing * signed_sites(n)[:, None]) ** 2))),
                overlap_adjacent=adjacent_overlap,
                velocity_uncertainty_observed=(4 * (pair.rho + eta) / delta
                                               if delta > 0 else None),
                phase_uncertainty_observed=pair.rho + eta)


def safe_nearest(u, phase, failures, context):
    try:
        pairs, complete = nearest(u, phase)
        if not complete:
            failures.append(f"{context}: fewer than four converged Ritz pairs")
        return pairs
    except (RuntimeError, ValueError) as exc:
        failures.append(f"{context}: {type(exc).__name__}")
        return []


def richardson(coarse, fine):
    return (4 * fine - coarse) / 3


def solve_ring(spacing, radius, size):
    """Generate an exploratory branch and full diagnostics without claiming isolation."""
    gaps = (.2 * spacing, .4 * spacing)
    phase = phase_profile(size, spacing, radius)
    u = operator(0., gaps, phase)
    arcs = free_arcs(0., gaps)
    edge, top = sum(gaps), abs(gaps[1] - gaps[0])
    failures = []
    found = []
    for f in FRACTIONS:
        found.extend(safe_nearest(u, edge * (1 - f), failures, f"shift {f:g}"))
    groups = merge_candidates([p for p in found if top < p.w < edge], spacing)
    row = dict(lambda_=spacing, R=radius, N=size, gap1=gaps[0], gap2=gaps[1],
               nominal_depth=-.04, physical_ring_length=2 * spacing * size,
               candidate_count=len(groups), rest_ritz_count=len(found),
               candidate_phases=tuple(g.w for g, _ in groups),
               E0=None, Q_exploratory=None,
               status="unresolved", highest_certified=False, isolation_certified=False,
               points={}, failures=failures, vectors={})
    failures.extend(["highest candidate not certified", "no lower spectral gap bound"])
    if not groups:
        failures.append("no candidate in rest gap")
        return row
    rest, merged = groups[0]
    if any(overlap(rest.psi, p.psi) < .95 for p in merged):
        failures.append("ambiguous multiplicity among deduplicated rest candidates")
    points = row["points"]
    vectors = row["vectors"]
    points[0.] = point(rest, found, arcs, 1., spacing)
    vectors[0.] = rest.psi
    binding = edge - rest.w
    row.update(w0=rest.w, E0=rest.w / spacing, binding=binding / spacing,
               binding_fraction=binding / edge,
               binding_fraction_ok=.001 <= binding / edge <= .10,
               rms_separation=points[0.]["rms_separation"])
    for sign in (-1, 1):
        prev, prev_p, prev_v = rest, 0., points[0.]["velocity"]
        for h in reversed(STEPS):
            p = sign * h
            k = spacing * p
            uk = operator(k, gaps, phase)
            # Offset the predicted phase to avoid factoring at an eigenvalue.
            shift = prev.w + (p - prev_p) * spacing * prev_v + .01 * binding
            candidates = safe_nearest(uk, shift, failures, f"P={p:g}")
            if not candidates:
                break
            ranking = sorted(((overlap(prev.psi, q.psi), q) for q in candidates),
                             key=lambda item: -item[0])
            ov, chosen = ranking[0]
            if ov < .95:
                failures.append(f"P={p:g}: adjacent overlap below 0.95")
            points[p] = point(chosen, candidates, free_arcs(k, gaps), ov, spacing)
            vectors[p] = chosen.psi
            prev, prev_p, prev_v = chosen, p, points[p]["velocity"]
    for p, sample in points.items():
        for check in ("gap_member", "residual_ok", "separation_observed_ok",
                      "tail_observed_ok"):
            if not sample[check]:
                failures.append(f"P={p:g}: {check} failed")
    if not row["binding_fraction_ok"]:
        failures.append("binding fraction outside frozen interval")
    if len(points) != len(MOMENTA):
        failures.append("incomplete momentum stencil")
        return row
    for h in STEPS:
        curv = (points[h]["velocity"] - points[-h]["velocity"]) / (2 * h)
        errors = [points[p]["velocity_uncertainty_observed"] for p in (h, -h)]
        row[f"D_{h:g}"] = curv
        row[f"Q_raw_{h:g}"] = row["E0"] * curv
        row[f"u_D_observed_{h:g}"] = (sum(errors) / (2 * h)
                                       if all(u is not None for u in errors) else None)
    for h in STEPS[:-1]:
        r = richardson(row[f"D_{h:g}"], row[f"D_{h/2:g}"])
        row[f"R_{h:g}"] = r
        row[f"Q_R_{h:g}"] = row["E0"] * r
    q, curv = row["Q_R_0.005"], row["R_0.005"]
    row.update(Q_exploratory=q, one_minus_Q_exploratory=1 - q,
               J_exploratory=curv / spacing, J_positive=curv > 0,
               differentiation_error=abs(q - row["Q_R_0.01"]))
    if curv <= 0:
        failures.append("nonpositive extrapolated J")
    u1, u2 = row["u_D_observed_0.005"], row["u_D_observed_0.0025"]
    u_e = points[0.]["phase_uncertainty_observed"] / spacing
    row["u_E0_observed"] = u_e
    if u1 is not None and u2 is not None:
        u_curv = (u1 + 4 * u2) / 3
        row["u_Q_local_observed"] = u_curv * (abs(row["E0"]) + u_e) + abs(curv) * u_e
    return row


def compare_rings(small, large):
    for p in MOMENTA:
        if p in small["vectors"] and p in large["vectors"]:
            ov = ring_overlap(small["vectors"][p], large["vectors"][p])
        else:
            ov = None
        for row in (small, large):
            if p in row["points"]:
                row["points"][p]["overlap_ring"] = ov
            if ov is None or ov < .95:
                row["failures"].append(f"P={p:g}: cross-ring overlap missing or below 0.95")
    q1, q2 = (row.get("Q_exploratory") for row in (small, large))
    difference = abs(q1 - q2) if q1 is not None and q2 is not None else None
    for row in (small, large):
        row["ring_error"] = difference
        if difference is not None and "u_Q_local_observed" in row:
            u = row["differentiation_error"] + difference + row["u_Q_local_observed"]
            row["u_Q_total_observed"] = u
            row["u_Q_total_observed_ok"] = u <= 1e-7
            if u > 1e-7:
                row["failures"].append("diagnostic total Q error exceeds 1e-7")
        row["u_Q_certified"] = None
        row["u_E0_certified"] = None
        row["decision_reason"] = " | ".join(row["failures"])
