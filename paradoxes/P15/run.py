"""Full run of P15: ``uv run python -m paradoxes.P15.run`` writes paradoxes/P15/results/*.csv.

Every decision of protocol.md is one row of decisions.csv with its value, its limit and whether it passed.
"""

import csv
import math
from pathlib import Path

import numpy as np

from paradoxes.P01 import model as p01
from paradoxes.P15 import model

RESULTS = Path(__file__).resolve().parent / "results"

E1A_THETAS = (0.3, 0.5, 0.9)
E1A_LIMIT = 1e-12
E1B_THETA0 = (0.2, 0.4, 0.7, 1.1)
E1B_FRACTIONS = (0.1, 0.3, 0.45, 0.7, 0.9)
FLUX_LIMIT = 1e-12
FORMULA_LIMIT = 1e-9
METHOD_LIMIT = 1e-3

E2_ALPHAS = (0.0, 0.5, 0.9, 1.0)  # in units of pi
E2_CASES = ((1, 0), (2, 1), (4, 1), (4, 2), (8, 3), (16, 5))
E2_WRAP = ((4, 4), (8, 8))
E2_LIMIT = 1e-9
E2_WEIGHT_ZERO = 1e-12
E2_CONTROL_LIMIT = 1e-12
E2_ITERATION_LIMIT = 1e-3
E2_ITERATIONS = 20000
E2_EXPLICIT_CASES = ((0.5, 4, 1), (0.5, 8, 8), (1.0, 1, 0), (0.9, 2, 1))

E3_THETAS = (0.1, 0.3, 0.5, 0.9)
E3_KS = (0, 1, 2, 4, 8, 16)
E3_NS = (30, 60, 120)
E3_STEP, E3_FLOOR, E3_MIN_THETAS = 0.1, 0.9, 3
E3_LIMIT = 1e-12
E3_ENUMERATION_THETAS = (0.3, 0.9)
E3_ENUMERATION_N, E3_ENUMERATION_K = 10, 2


def write(name, rows, out):
    out.mkdir(parents=True, exist_ok=True)
    with open(out / name, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def run_e1(decisions, out):
    rows_a = [dict(theta=t, defect=model.reversal_defect(t)) for t in E1A_THETAS]
    write("e1a_reversal.csv", rows_a, out)
    worst = max(r["defect"] for r in rows_a)
    decisions.append(dict(decision="E1a_reversal", value=worst, limit=E1A_LIMIT, passed=int(worst <= E1A_LIMIT)))

    rows = []
    for theta0 in E1B_THETA0:
        for family, thetab in (("flip", -theta0), ("zero", 0.0)):
            for f in E1B_FRACTIONS:
                omega = model.band_omega(theta0, f)
                v = p01.group_velocity(omega, theta0)
                r, t = model.interface(omega, theta0, thetab)
                r2 = model.interface_slab(omega, theta0, thetab)
                formula = model.formula_flip(v) if family == "flip" else model.formula_zero(v)
                rows.append(dict(family=family, theta0=theta0, thetab=thetab, f=f, omega=omega, v=v, R=r, T=t,
                                 flux_defect=abs(r + t - 1), R_slab=r2, formula=formula,
                                 dev_formula=abs(r - formula), dev_methods=abs(r - r2)))
    write("e1b_interface.csv", rows, out)
    flux = max(r["flux_defect"] for r in rows)
    meth = max(r["dev_methods"] for r in rows)
    decisions.append(dict(decision="E1b_flux", value=flux, limit=FLUX_LIMIT, passed=int(flux <= FLUX_LIMIT)))
    decisions.append(dict(decision="E1b_methods", value=meth, limit=METHOD_LIMIT, passed=int(meth <= METHOD_LIMIT)))
    for family in ("flip", "zero"):
        dev = max(r["dev_formula"] for r in rows if r["family"] == family)
        decisions.append(dict(decision=f"E1b_formula_{family}", value=dev, limit=FORMULA_LIMIT,
                              passed=int(dev <= FORMULA_LIMIT)))


def e2_iteration_residual(case):
    """Independent check: the time average of E^t(rho_0) from a fixed random state is nearly a fixed point of E."""
    u, d_b = case["u"], case["d_b"]
    rng = np.random.default_rng(0)
    a = rng.normal(size=(d_b, d_b)) + 1j * rng.normal(size=(d_b, d_b))
    rho = a @ a.conj().T
    rho = rho / np.trace(rho).real
    ch = model.deutsch_channel(u, d_b)
    vec, total = rho.reshape(-1), np.zeros(d_b * d_b, dtype=complex)
    for _ in range(E2_ITERATIONS):
        vec = ch @ vec
        total += vec
    mean = (total / E2_ITERATIONS).reshape(d_b, d_b)
    residual = float(np.linalg.norm((ch @ mean.reshape(-1)).reshape(d_b, d_b) - mean))
    smallest = float(np.linalg.eigvalsh((mean + mean.conj().T) / 2).min())
    return residual, smallest


def run_e2(decisions, out):
    w0 = model.e2_case(0.0, 1, 0)["w"]
    rows, worst_trace = [], 0.0
    for wrap, cases in ((0, E2_CASES), (1, E2_WRAP)):
        for a in E2_ALPHAS:
            for d, delta in cases:
                c = model.e2_case(a * math.pi, d, delta)
                worst_trace = max(worst_trace, c["trace_defect"])
                rows.append(dict(alpha_over_pi=a, d=d, delta=delta, wrap=wrap, gcd=math.gcd(delta, d), n_fix=c["n_fix"],
                                 r_unif=c["r_unif"], p_kill_d=c["p_kill_d"], u_count=c["u_count"],
                                 w_rel=c["w"] / w0, cos2=math.cos(a * math.pi / 2) ** 2,
                                 p_kill_p="" if c["p_kill_p"] != c["p_kill_p"] else c["p_kill_p"]))
    write("e2_grid.csv", rows, out)

    r_unif = max(r["r_unif"] for r in rows)
    decisions.append(dict(decision="E2_uniform_fixed", value=r_unif, limit=E2_LIMIT, passed=int(r_unif <= E2_LIMIT)))
    coprime = [r for r in rows if not r["wrap"] and r["d"] > 1 and r["gcd"] == 1]
    u_count = max(r["u_count"] for r in coprime)
    decisions.append(dict(decision="E2_count_uniform_coprime", value=u_count, limit=E2_LIMIT, passed=int(u_count <= E2_LIMIT)))
    multiple = [r for r in rows if r["wrap"] or r["d"] == 1]
    dev = max(abs(r["w_rel"] - r["cos2"]) for r in multiple)
    decisions.append(dict(decision="E2_weight_wrap", value=dev, limit=E2_LIMIT, passed=int(dev <= E2_LIMIT)))
    nonwrap = [r for r in rows if not r["wrap"] and r["d"] > 1]
    zero = max(abs(r["w_rel"]) for r in nonwrap)
    decisions.append(dict(decision="E2_weight_zero_nonwrap", value=zero, limit=E2_WEIGHT_ZERO, passed=int(zero <= E2_WEIGHT_ZERO)))
    pi_case = next(r for r in rows if r["alpha_over_pi"] == 1.0 and r["d"] == 1)
    decisions.append(dict(decision="E2_lloyd_pi_kills_d", value=abs(pi_case["p_kill_d"] - 1), limit=E2_LIMIT,
                          passed=int(abs(pi_case["p_kill_d"] - 1) <= E2_LIMIT)))
    decisions.append(dict(decision="E2_lloyd_pi_weight_p", value=abs(pi_case["w_rel"]), limit=E2_WEIGHT_ZERO,
                          passed=int(abs(pi_case["w_rel"]) <= E2_WEIGHT_ZERO)))
    # controls
    zero_case = next(r for r in rows if r["alpha_over_pi"] == 0.0 and r["d"] == 1)
    c1 = max(abs(zero_case["p_kill_d"]), abs(zero_case["w_rel"] - 1) * 0)  # kill probability at alpha = 0 is 0
    p_kill_p0 = model.lloyd_weight(model.circuit(0.0, 1, 0), 2)[1]
    c1 = max(c1, abs(p_kill_p0))
    decisions.append(dict(decision="E2_C1_alpha0_no_kill", value=c1, limit=E2_CONTROL_LIMIT, passed=int(c1 <= E2_CONTROL_LIMIT)))
    decisions.append(dict(decision="E2_C2_trace", value=worst_trace, limit=E2_CONTROL_LIMIT, passed=int(worst_trace <= E2_CONTROL_LIMIT)))
    smallest, residual = 0.0, 0.0
    for a, d, delta in E2_EXPLICIT_CASES:
        c = model.e2_case(a * math.pi, d, delta)
        res, small = e2_iteration_residual(c)
        smallest, residual = min(smallest, small), max(residual, res)
    decisions.append(dict(decision="E2_C2_positive", value=-smallest, limit=E2_CONTROL_LIMIT, passed=int(-smallest <= E2_CONTROL_LIMIT)))
    decisions.append(dict(decision="E2_C2_iteration", value=residual, limit=E2_ITERATION_LIMIT, passed=int(residual <= E2_ITERATION_LIMIT)))
    explicit = 0.0
    for a, d, delta in E2_EXPLICIT_CASES:
        u = model.circuit(a * math.pi, d, delta)
        explicit = max(explicit, float(np.abs(model.lloyd_amplitude_explicit(u, 2 * d)
                                              - model.lloyd_amplitude_operator(u, 2 * d)[:, 0]).max()))
    decisions.append(dict(decision="E2_C3_explicit_projection", value=explicit, limit=E2_CONTROL_LIMIT, passed=int(explicit <= E2_CONTROL_LIMIT)))
    # rule of decision for Q
    p_forbids = int(zero <= E2_WEIGHT_ZERO)
    d_uniform = int(u_count <= E2_LIMIT)
    decisions.append(dict(decision="E2_R1_P_forbids_every_nonwrap_loop", value=zero, limit=E2_WEIGHT_ZERO, passed=p_forbids))
    decisions.append(dict(decision="E2_R2_D_count_uniform_every_coprime_case", value=u_count, limit=E2_LIMIT, passed=d_uniform))


def run_e3(decisions, out):
    rows, controls = [], []
    table = {}
    for theta in E3_THETAS:
        for k in E3_KS:
            res = model.echo_tape(k, theta, E3_NS)
            for n in E3_NS:
                r = res[n]
                table[(theta, k, n)] = r["M"]
                rows.append(dict(theta=theta, k=k, n=n, M=r["M"], trace=r["trace"], hermitian_defect=r["hermitian_defect"],
                                 beyond_light_cone=r["beyond_light_cone"]))
    write("e3_echo.csv", rows, out)
    c1 = max(abs(table[(t, 0, n)] - 1) for t in E3_THETAS for n in E3_NS)
    decisions.append(dict(decision="E3_C1_no_detector", value=c1, limit=E3_LIMIT, passed=int(c1 <= E3_LIMIT)))
    c2 = max(max(abs(r["trace"] - 1), r["hermitian_defect"]) for r in rows)
    decisions.append(dict(decision="E3_C2_trace_hermitian", value=c2, limit=E3_LIMIT, passed=int(c2 <= E3_LIMIT)))
    c4 = max(r["beyond_light_cone"] for r in rows)
    decisions.append(dict(decision="E3_C4_light_cone", value=c4, limit=E3_LIMIT, passed=int(c4 <= E3_LIMIT)))
    c3 = 0.0
    for theta in E3_ENUMERATION_THETAS:
        dense = model.echo_tape_dense(E3_ENUMERATION_K, E3_ENUMERATION_N, theta)
        brute = model.echo_tape_enumeration(E3_ENUMERATION_K, E3_ENUMERATION_N, theta)
        controls.append(dict(theta=theta, n=E3_ENUMERATION_N, k=E3_ENUMERATION_K, dense=dense, enumeration=brute,
                             deviation=abs(dense - brute)))
        c3 = max(c3, abs(dense - brute))
    write("e3_controls.csv", controls, out)
    decisions.append(dict(decision="E3_C3_enumeration", value=c3, limit=E3_LIMIT, passed=int(c3 <= E3_LIMIT)))
    # decision on the number of records, at n = 120
    n = max(E3_NS)
    prev = {1: 0, 2: 1, 4: 2, 8: 4, 16: 8}
    steps = {}
    for k, kp in prev.items():
        count = sum(1 for t in E3_THETAS if table[(t, k, n)] / table[(t, kp, n)] < E3_STEP)
        steps[k] = count
        decisions.append(dict(decision=f"E3_step_at_k{k}", value=count, limit=E3_MIN_THETAS, passed=int(count >= E3_MIN_THETAS)))
    floor = sum(1 for t in E3_THETAS if table[(t, 16, n)] / table[(t, 8, n)] >= E3_FLOOR)
    decisions.append(dict(decision="E3_floor", value=floor, limit=E3_MIN_THETAS, passed=int(floor >= E3_MIN_THETAS)))
    k4 = {t: table[(t, 4, n)] for t in E3_THETAS}
    decisions.append(dict(decision="E3_theta_of_smallest_M_k4", value=min(k4, key=k4.get), limit=0, passed=1))


def main(out=RESULTS):
    decisions = []
    run_e1(decisions, out)
    run_e2(decisions, out)
    run_e3(decisions, out)
    write("decisions.csv", decisions, out)
    for d in decisions:
        print(f"{d['decision']:45s} value={d['value']!s:>24}  limit={d['limit']!s:>10}  {'pass' if d['passed'] else 'FAIL'}")


if __name__ == "__main__":
    main()
