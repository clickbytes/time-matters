"""Full run of P03: ``uv run python -m paradoxes.P03.run`` writes paradoxes/P03/results/*.csv."""

import csv
from pathlib import Path

import numpy as np

from hrcm import quantum_units as qu
from paradoxes.P03 import model

RESULTS = Path(__file__).resolve().parent / "results"

H1_LIMIT = 1e-12
H2_LIMIT = 1e-12
H3_LIMIT = 1e-10
SEED = 20260306
N_RANDOM = 20
H2_SITES, H2_TICKS, H2_THETA = 16, 32, 0.4
H3_SITES, H3_TICKS, H3_THETAS = 16, 32, (0.3, 0.5)
H3_MOMENTA = (0, 1, 2, 4)  # j: k = 2 pi j / 16

H1_GRID = [(ns, nt, th) for ns in (8, 16, 32) for nt in (8, 16, 32, 64) for th in (0.3, 0.7)]
H1_COMMENSURATE = [(4, 8, np.pi / 4), (8, 24, np.pi / 4), (4, 12, np.pi / 3)]
H1_PERIODS = [(4, np.pi / 4), (8, np.pi / 4), (4, np.pi / 3), (6, np.pi / 3), (8, 0.3), (16, 0.3), (16, 0.7), (7, np.pi / 4)]


def h1_rows():
    rows = []

    def one(kind, ns, nt, theta):
        step = model.ring_step(ns, theta)
        psi = model.gaussian_packet(ns, theta, 0.7, ns / 2, ns / 8)
        measured, closed = model.constraint_defect(step, psi, nt)
        return dict(kind=kind, n_sites=ns, n_ticks=nt, theta=theta, defect=measured, closed_form=closed,
                    abs_err=abs(measured - closed), cond_state_err=model.conditional_state_error(step, psi, nt),
                    min_period=-1)

    for ns, nt, th in H1_GRID:
        rows.append(one("grid", ns, nt, th))
    for ns, nt, th in H1_COMMENSURATE:
        rows.append(one("commensurate", ns, nt, th))
    for ns, th in H1_PERIODS:
        rows.append(dict(kind="period", n_sites=ns, n_ticks=0, theta=th, defect=0.0, closed_form=0.0, abs_err=0.0,
                         cond_state_err=0.0, min_period=model.minimal_period(model.ring_step(ns, th))))
    return rows


def h2_rows():
    """Two sets of N_RANDOM random readings with a fixed seed.

    "literal": x1, x2, n1, n2 drawn uniformly (n1 < n2), as the protocol says. Because the walk moves one site per
    tick, about half of them have the wrong parity of x2 - x1 - (n2 - n1), or lie outside the light cone, and
    then (b) is zero and the test is empty. "reachable": the same draw, kept only if (b) > 1e-3.
    """
    step = model.ring_step(H2_SITES, H2_THETA)
    psi = model.gaussian_packet(H2_SITES, H2_THETA, 0.6, H2_SITES / 2, 2.0)
    hist = model.history_state(step, psi, H2_TICKS)
    rng = np.random.default_rng(SEED)
    rows = []
    for tag, floor in (("literal", 0.0), ("reachable", 1e-3)):
        count = 0
        while count < N_RANDOM:
            x1, x2 = (int(v) for v in rng.integers(0, H2_SITES, 2))
            n1 = int(rng.integers(0, H2_TICKS - 1))
            n2 = int(rng.integers(n1 + 1, H2_TICKS))
            b, weight = model.p_sequential(step, psi, H2_SITES, x1, n1, x2, n2)
            if weight < 1e-8 or b <= floor:
                continue  # the reading (x1, n1) is never found, or (reachable set) the target is not reachable
            a = model.p_naive(hist, H2_SITES, x1, n1, x2, n2)
            hist_m = model.memory_history(step, psi, H2_SITES, H2_TICKS, x1, n1)
            c = model.p_memory(hist_m, H2_SITES, x2, n2)
            rows.append(dict(set=tag, case=count, x1=x1, x2=x2, n1=n1, n2=n2, p_x1=weight, p_naive=a,
                             p_sequential=b, p_memory=c, abs_c_minus_b=abs(c - b)))
            count += 1
    return rows


def h3_rows():
    n_sites, thetas = H3_SITES, H3_THETAS
    weights = np.ones(2) / np.sqrt(2)
    theta_bar = sum(thetas) / 2
    rows = []
    for j in H3_MOMENTA:
        k = 2 * np.pi * j / n_sites
        r = model.rate(k, theta_bar)
        omegas = [float(np.arccos(np.cos(k) * np.cos(t))) for t in thetas]
        mismatch = (omegas[1] - omegas[0]) - r * (thetas[1] - thetas[0])
        dist = {"E1": [], "E2": [], "E3": []}
        dist_free = {"E1": [], "E2": [], "E3": []}
        amp = []
        for n in range(H3_TICKS):
            pw = model.pw_conditional(n_sites, thetas, weights, j, n) @ model.s_bra(thetas, 0.0)
            amp.append(np.linalg.norm(pw))
            tau = n * r
            for tag, (s_read, t_read) in {"E1": (+tau, 0.0), "E2": (-tau, 0.0), "E3": (+tau, n)}.items():
                fifth = model.fifth_conditional(n_sites, thetas, weights, j, s_read, t_read)
                dist[tag].append(np.linalg.norm(fifth - pw))
                overlap = np.vdot(pw, fifth)
                phase = overlap / abs(overlap) if abs(overlap) > 0 else 1.0
                dist_free[tag].append(np.linalg.norm(fifth - phase * pw))
        for tag in ("E1", "E2", "E3"):
            arr, free = np.array(dist[tag]), np.array(dist_free[tag])
            rows.append(dict(case=f"j{j}", j=j, k=k, rate=r, convention=tag, max_dist=arr.max(),
                             n_at_max=int(arr.argmax()), max_amplitude=max(amp), omega_mismatch=mismatch,
                             equal=int(arr.max() <= H3_LIMIT), max_dist_phasefree=free.max(),
                             equal_phasefree=int(free.max() <= H3_LIMIT)))
    # controls: D1-099 two-level overlap against the (ii) construction; the rate against a difference quotient
    delta = thetas[1] - thetas[0]
    err = 0.0
    for ds in np.linspace(0, 12, 25):
        bra0, bra1 = model.s_bra(thetas, 0.0), model.s_bra(thetas, ds)
        overlap = abs(np.vdot(bra0, bra1)) / (np.linalg.norm(bra0) * np.linalg.norm(bra1))
        err = max(err, abs(overlap - qu.two_level_overlap(delta, ds)))
    rows.append(dict(case="control", j=-1, k=0.0, rate=0.0, convention="C_overlap", max_dist=err, n_at_max=0,
                     max_amplitude=0.0, omega_mismatch=0.0, equal=int(err <= H3_LIMIT), max_dist_phasefree=err,
                     equal_phasefree=int(err <= H3_LIMIT)))
    h = 1e-6
    k = 2 * np.pi * 2 / n_sites
    fd = (np.arccos(np.cos(k) * np.cos(theta_bar + h)) - np.arccos(np.cos(k) * np.cos(theta_bar - h))) / (2 * h)
    err = abs(fd - model.rate(k, theta_bar))
    rows.append(dict(case="control", j=-1, k=0.0, rate=0.0, convention="C_rate", max_dist=err, n_at_max=0,
                     max_amplitude=0.0, omega_mismatch=0.0, equal=int(err <= 1e-8), max_dist_phasefree=err,
                     equal_phasefree=int(err <= 1e-8)))
    return rows


def decisions(h1, h2, h3):
    def row(name, value, limit):
        return dict(decision=name, value=value, limit=limit, passed=int(value <= limit))

    grid = [r for r in h1 if r["kind"] == "grid"]
    comm = [r for r in h1 if r["kind"] == "commensurate"]
    out = [row("H1_closed_form", max(r["abs_err"] for r in h1 if r["kind"] != "period"), H1_LIMIT),
           row("H1_cond_states", max(r["cond_state_err"] for r in h1 if r["kind"] != "period"), H1_LIMIT),
           row("H1_commensurate_defect", max(r["defect"] for r in comm), H1_LIMIT),
           dict(decision="H1_largest_grid_defect", value=max(r["defect"] for r in grid), limit=0.0, passed=0),
           row("H2_naive_zero", max(r["p_naive"] for r in h2), H2_LIMIT),
           row("H2_memory_vs_sequential", max(r["abs_c_minus_b"] for r in h2), H2_LIMIT)]
    for tag in ("literal", "reachable"):
        sub = [r for r in h2 if r["set"] == tag]
        out.append(row(f"H2_{tag}_memory_vs_sequential", max(r["abs_c_minus_b"] for r in sub), H2_LIMIT))
        out.append(dict(decision=f"H2_{tag}_nonzero_count", value=sum(r["p_sequential"] > 1e-12 for r in sub),
                        limit=0.0, passed=0))
        out.append(dict(decision=f"H2_{tag}_max_sequential", value=max(r["p_sequential"] for r in sub), limit=0.0,
                        passed=0))
    for tag in ("E1", "E2", "E3"):
        for label, js in (("rest", (0,)), ("moving", (1, 2)), ("zeroRate", (4,))):
            vals = [r["max_dist"] for r in h3 if r["convention"] == tag and r["j"] in js]
            out.append(row(f"H3_{tag}_{label}", max(vals), H3_LIMIT))
            free = [r["max_dist_phasefree"] for r in h3 if r["convention"] == tag and r["j"] in js]
            out.append(row(f"H3_{tag}_{label}_phasefree", max(free), H3_LIMIT))
    return out


def write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(rows[0].keys())
        for row in rows:
            writer.writerow([format(v, ".12g") if isinstance(v, (float, np.floating)) else v for v in row.values()])


def main(out=RESULTS):
    h1, h2, h3 = h1_rows(), h2_rows(), h3_rows()
    write(out / "h1.csv", h1)
    write(out / "h2.csv", h2)
    write(out / "h3.csv", h3)
    write(out / "decisions.csv", decisions(h1, h2, h3))


if __name__ == "__main__":
    main()
