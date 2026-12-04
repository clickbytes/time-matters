"""Verify the frozen #14 replay artifacts without certifying the physics."""

import argparse
import csv
import math
from pathlib import Path

from hrcm.ranged_pair_transfer import INV_LAMBDAS, RANGES, STEPS, replication_row, stencils

AB_Q, AB_E = 2e-7, 1e-8
AP = (0., -.01, -.005, -.0025, .0025, .005, .01)
CP = {*AP, -.00125, .00125}
TOLS = {(1e-10, 1e-12), (1e-12, 1e-14)}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def number(row, field):
    value = float(row[field])
    require(math.isfinite(value), f"{field}: must be finite")
    return value


def close(actual, expected, label, atol=1e-10, rtol=1e-9):
    require(math.isclose(actual, expected, abs_tol=atol, rel_tol=rtol),
            f"{label}: {actual!r} != {expected!r}")


def flag(row, field, expected):
    require(row[field] == str(expected), f"{field}: inconsistent flag")


def inventory(path, key, expected):
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        fields = reader.fieldnames or []
        require(len(fields) == len(set(fields)), f"{path.name}: duplicate columns")
        table = {}
        for row in reader:
            require(None not in row and None not in row.values(), f"{path.name}: malformed row")
            setting = key(row)
            require(setting not in table, f"{path.name}: duplicate {setting}")
            table[setting] = row
    require(table.keys() == expected,
            f"{path.name}: missing {expected-table.keys()}, extra {table.keys()-expected}")
    return table


def primary(data):
    expected = {(1/i, r, n*i) for i in (1, 2, 4, 8, 16, 32)
                for r in RANGES for n in (256, 512)}
    table = inventory(data/"results.csv",
                      lambda r: (number(r, "lambda"), int(r["R"]), int(r["N"])), expected)
    failures = {"tail": 0, "diagnostic Q error": 0}
    for (scale, radius, ring), row in table.items():
        key = f"A ({scale}, {radius}, {ring})"
        def val(field):
            return number(row, field)
        for field, value in (("gap1", .2*scale), ("gap2", .4*scale),
                             ("nominal_depth", -.04),
                             ("physical_ring_length", 2*scale*ring),
                             ("w0", scale*val("E0")), ("binding", .6-val("E0")),
                             ("binding_fraction", val("binding")/.6)):
            close(val(field), value, f"{key} {field}")
        candidate_count = int(row["candidate_count"])
        fields = [f"candidate_phase_{i:02}" for i in range(1, 33)]
        phases = [number(row, x) for x in fields if row[x]]
        require(len(phases) == candidate_count > 0 and int(row["rest_ritz_count"]) <= 32,
                f"{key} candidate/shift count")
        close(max(phases), val("w0"), f"{key} highest detected candidate")
        flag(row, "highest_certified", False)
        flag(row, "isolation_certified", False)
        require(row["status"] == "unresolved", f"{key}: unsupported promotion")
        require(not row["u_Q_certified"] and not row["u_E0_certified"], f"{key}: unsupported error")
        require("highest candidate not certified" in row["decision_reason"]
                and "no lower spectral gap bound" in row["decision_reason"], f"{key}: missing failures")
        velocities = {}
        for p in AP:
            pre = f"P{p:+g}_"
            w, energy, lo, hi, rho, eta, delta, vel, overlap, ring_overlap = (
                val(pre+x) for x in ("w", "energy", "mixed_top", "upper_edge", "rho", "eta",
                                     "delta_observed", "velocity", "overlap_adjacent", "overlap_ring"))
            require(not row[pre+"delta_lower"], f"{key} {p}: unsupported gap")
            require(0 <= eta <= 2 and rho >= 0 and delta > 0 and abs(vel) <= 1
                    and .95 <= overlap <= 1+1e-12 and .95 <= ring_overlap <= 1+1e-12,
                    f"{key} {p}: invalid diagnostics")
            close(w, scale*energy, f"{key} {p}: momentum phase units")
            if p == 0:
                close(w, val("w0"), f"{key}: rest stencil")
            for branch in ("mm", "mp", "pm", "pp"):
                require(val(pre+f"free_arcs_{branch}_lo") <= val(pre+f"free_arcs_{branch}_hi"),
                        f"{key} {p}: inverted free arc")
            flag(row, pre+"gap_member", lo < w < hi)
            flag(row, pre+"residual_ok", rho <= 1e-12)
            flag(row, pre+"separation_observed_ok", delta > 100*rho)
            tail_ok = eta <= min(1e-10, delta/100)
            flag(row, pre+"tail_observed_ok", tail_ok)
            failed_label = f"P={p:g}: tail_observed_ok failed"
            require((failed_label in row["decision_reason"]) == (not tail_ok),
                    f"{key} {p}: inconsistent tail failure text")
            failures["tail"] += not tail_ok
            close(val(pre+"phase_uncertainty_observed"), rho+eta, f"{key} phase indicator")
            close(val(pre+"velocity_uncertainty_observed"), 4*(rho+eta)/delta,
                  f"{key} velocity indicator")
            velocities[p] = vel
        raw = {}
        for h in (.0025, .005, .01):
            raw[h] = (velocities[h]-velocities[-h])/(2*h)
            close(val(f"D_{h:g}"), raw[h], f"{key} raw velocity stencil")
            close(val(f"Q_raw_{h:g}"), raw[h]*val("E0"), f"{key} raw Q")
            u_d = sum(val(f"P{p:+g}_velocity_uncertainty_observed") for p in (-h, h))/(2*h)
            close(val(f"u_D_observed_{h:g}"), u_d, f"{key}: velocity stencil error indicator")
        for h in (.005, .01):
            rich = (4*raw[h/2]-raw[h])/3
            close(val(f"R_{h:g}"), rich, f"{key} Richardson")
            close(val(f"Q_R_{h:g}"), rich*val("E0"), f"{key} Richardson Q")
        close(val("J_exploratory"), val("R_0.005")/scale, f"{key}: estimated phase curvature")
        close(val("Q_exploratory"), val("Q_R_0.005"), f"{key}: estimated Q")
        close(val("one_minus_Q_exploratory"), 1-val("Q_exploratory"), f"{key}: estimated shortfall")
        close(val("differentiation_error"), abs(val("Q_R_0.005")-val("Q_R_0.01")),
              f"{key}: differentiation indicator")
        u_e = val("P+0_phase_uncertainty_observed")/scale
        u_j = (4*val("u_D_observed_0.0025")+val("u_D_observed_0.005"))/3
        close(val("u_E0_observed"), u_e, f"{key}: rest error indicator")
        close(val("u_Q_local_observed"), u_j*(abs(val("E0"))+u_e)+abs(val("R_0.005"))*u_e,
              f"{key}: local Q error indicator")
        close(val("u_Q_total_observed"),
              val("u_Q_local_observed")+val("differentiation_error")+val("ring_error"),
              f"{key}: total Q error indicator")
        flag(row, "binding_fraction_ok", .001 <= val("binding_fraction") <= .10)
        flag(row, "J_positive", val("J_exploratory") > 0)
        error_ok = val("u_Q_total_observed") <= 1e-7
        flag(row, "u_Q_total_observed_ok", error_ok)
        require(("diagnostic total Q error exceeds 1e-7" in row["decision_reason"]) == (not error_ok),
                f"{key}: inconsistent diagnostic Q failure text")
        failures["diagnostic Q error"] += not error_ok
    for scale, radius, ring in expected:
        lower = int(256/scale)
        absolute = abs(number(table[scale, radius, lower], "Q_exploratory")
                       -number(table[scale, radius, lower*2], "Q_exploratory"))
        close(number(table[scale, radius, ring], "ring_error"), absolute, "A ring refinement")
    return table, failures


def continuum(data):
    table = inventory(data/"continuum.csv",
                      lambda r: (int(r["radius"]), number(r, "integration_tol"),
                                 number(r, "root_tol"), number(r, "momentum")),
                      {(r, it, rt, p) for r in RANGES for it, rt in TOLS for p in CP})
    for (radius, it, rt, p), row in table.items():
        def val(field):
            return number(row, field)
        require(row["status"] == "unresolved"
                and "no validated enclosure" in row["decision_reason"], "C: unsupported promotion")
        close(val("lower_edge"), math.hypot(.2, p), "C moving mixed-band top")
        close(val("upper_edge"), math.hypot(.6, p), "C moving positive threshold")
        root = val("energy")
        root_lo, root_hi = val("root_low"), val("root_high")
        require(val("lower_edge") < root_lo <= root <= root_hi < val("upper_edge"),
                "C: invalid energy bracket")
        require(root_hi-root_lo <= rt*1.001, "C: energy bracket wider than numerical target")
        close(root, (root_lo+root_hi)/2, "C numerical bracket midpoint", atol=1e-15, rtol=0)
        lowest = math.floor(val("phase_lower")/math.pi)+1
        highest = math.ceil(val("phase_upper")/math.pi)-1
        selected = int(row["selected_level"])
        require(highest == selected and int(row["level_count"]) == highest-lowest+1 > 0,
                "C: inconsistent numerical phase count")
        require(bool(row["lower_level_upper"]) == (highest > lowest),
                "C: inconsistent lower level endpoint")
        previous = val("lower_level_upper") if row["lower_level_upper"] else val("lower_edge")
        require(val("lower_edge") <= previous < root_lo, "C: overlapping detected levels")
        close(val("gap_diagnostic"), min(root_lo-previous, val("upper_edge")-root_hi),
              "C numerical gap diagnostic", atol=1e-14)
        require(val("root_phase_low") <= 0 <= val("root_phase_high"),
                "C: phase bracket omits zero")
        require(val("root_phase_low")-1e-8 <= val("phase_residual") <= val("root_phase_high")+1e-8,
                "C: residual inconsistent with the numerical bracket")
        if row["overlap_previous"]:
            require(.95 <= val("overlap_previous") <= 1+1e-12, "C: overlap outside study bounds")
        frac = (val("upper_edge")-root)/val("upper_edge")
        close(val("binding"), val("upper_edge")-root, "C binding")
        close(val("binding_fraction"), frac, "C binding fraction")
        require(bool(row["energy_error_empirical"]) == (it == 1e-12),
                "C: missing or unexpected empirical energy error")
        if it == 1e-12:
            coarse = number(table[radius, 1e-10, 1e-12, p], "energy")
            close(val("energy_error_empirical"), (root_hi-root_lo)/2+math.ulp(root)+abs(root-coarse),
                  "C empirical energy indicator", atol=1e-15)
    for radius in RANGES:
        coarse = {p: number(table[radius, 1e-10, 1e-12, p], "energy") for p in CP}
        fine = {p: number(table[radius, 1e-12, 1e-14, p], "energy") for p in CP}
        raw, rich = stencils(fine)
        _, rich_coarse = stencils(coarse)
        anchor = table[radius, 1e-12, 1e-14, 0.]
        for i, value in enumerate(raw):
            close(number(anchor, f"j_raw_h{i}"), value, "C raw energy stencil", atol=2e-10)
        q = rich[-1]*fine[0.]
        close(number(anchor, "j_richardson"), rich[-1], "C Richardson", atol=2e-10)
        close(number(anchor, "q"), q, "C exploratory Q", atol=2e-10)
        close(number(anchor, "q_delta_step"), abs(rich[-1]-rich[0])*fine[0.],
              "C differentiation indicator", atol=2e-10)
        close(number(anchor, "q_delta_tolerance"), abs(q-rich_coarse[-1]*coarse[0.]),
              "C tolerance indicator", atol=2e-10)
        errors = {p: number(table[radius, 1e-12, 1e-14, p], "energy_error_empirical") for p in CP}
        def amp(h):
            return (errors[-2*h]+16*errors[-h]+30*errors[0.]+16*errors[h]+errors[2*h])/(12*h*h)
        u_j = (16*amp(STEPS[2])+amp(STEPS[1]))/15
        close(number(anchor, "q_propagated_empirical"),
              abs(fine[0.])*u_j+(abs(rich[-1])+u_j)*errors[0.],
              "C propagated empirical error", atol=1e-12)
        parts = sum(number(anchor, field) for field in
                    ("q_delta_step", "q_delta_tolerance", "q_propagated_empirical"))
        close(number(anchor, "q_total_empirical"), parts, "C diagnostic error total", atol=1e-14)
        close(number(anchor, "one_minus_q"), 1-q, "C exploratory shortfall", atol=2e-10)
        require(parts > 1e-7, "C: sealed empirical target failure missing")
    return table


def compare_transfer(data, a):
    expected = {(i, r) for i in INV_LAMBDAS for r in RANGES}
    b = inventory(data/"replication.csv", lambda r: (int(r["inverse_lambda"]), int(r["range"])), expected)
    comparisons = {}
    for inv, radius in sorted(expected):
        stored = b[inv, radius]
        fresh = replication_row(inv, radius)
        require(stored.keys() == fresh.keys(), f"B ({inv}, {radius}): field mismatch")
        require(fresh["status"] == "unresolved", "B: unsupported promotion")
        for field, expected_value in fresh.items():
            if isinstance(expected_value, float):
                close(number(stored, field), expected_value, f"B ({inv}, {radius}) {field}")
            else:
                require(stored[field] == str(expected_value), f"B ({inv}, {radius}) {field}: mismatch")
        larger = a[1/inv, radius, 512*inv]
        dq = abs(number(stored, "Q")-number(larger, "Q_exploratory"))
        de = abs(number(stored, "E0")-number(larger, "E0"))
        comparisons[inv, radius] = (dq, de, dq <= AB_Q and de <= AB_E)
    return b, comparisons


def decisions(data, a, b, c, pairs):
    rows = inventory(data/"decisions.csv", lambda r: int(r["R"]), set(RANGES))
    for radius, row in rows.items():
        require(all(row[key] == "unresolved" for key in
                    ("status", "relativistic_order", "discretization_order", "continuum_offset")),
                f"R={radius}: unsupported decision promotion")
        by_range = [x for (_, r, _), x in a.items() if r == radius]
        tail_count = sum(any(x[f"P{p:+g}_tail_observed_ok"] == "False" for p in AP) for x in by_range)
        require(int(row["tail_failed_rings"]) == tail_count > 0, "decision tail-failure count")
        require(int(row["primary_rows"]) == len(by_range) and
                int(row["replication_rows"]) == sum(r == radius for _, r in b), "decision grid counts")
        scores = [score for (_, r), score in pairs.items() if r == radius]
        close(number(row, "max_discrete_Q_difference"), max(s[0] for s in scores),
              "decision max Q difference", atol=1e-14)
        close(number(row, "max_discrete_E0_difference"), max(s[1] for s in scores),
              "decision max E0 difference", atol=1e-14)
        flag(row, "discrete_agreement", all(s[2] for s in scores))
        finest = a[1/32, radius, 512*32]
        anchor = c[radius, 1e-12, 1e-14, 0.]
        qw, qc = number(finest, "Q_exploratory"), number(anchor, "q")
        for field, value in (("Q_finest_exploratory", qw), ("Q_cont_exploratory", qc),
                             ("one_minus_Q_finest_exploratory", 1-qw),
                             ("Q_cont_minus_Q_finest_exploratory", qc-qw),
                             ("one_minus_Q_cont_exploratory", 1-qc),
                             ("primary_error_diagnostic", number(finest, "u_Q_total_observed")),
                             ("continuum_error_empirical", number(anchor, "q_total_empirical"))):
            close(number(row, field), value, f"decision {field}")
        require(row["reason"] == "fixed-ring tail failures; no enclosed level/gap certificate; "
                "continuum error target failed", "decision failed checks not recorded literally")


def verify(data):
    a, failures = primary(data)
    c = continuum(data)
    b, pairs = compare_transfer(data, a)
    decisions(data, a, b, c, pairs)
    print(f"Artifact verification passed: {len(a)} primary, {len(b)} independent transfer, "
          f"{len(c)} continuum and {len(RANGES)} decision rows.")
    for radius in RANGES:
        scores = [score for (_, r), score in pairs.items() if r == radius]
        agree = sum(s[2] for s in scores)
        print(f"R={radius}: {agree}/{len(scores)} A/B comparisons within tolerance; "
              f"max |delta Q|={max(s[0] for s in scores):.6g}, "
              f"max |delta E0|={max(s[1] for s in scores):.6g}.")
    print("Scientific outcome unresolved: "
          f"{failures['tail']} primary momentum tail checks failed, "
          f"{failures['diagnostic Q error']} primary ring diagnostic Q error checks failed, "
          "level/gap/error certification is absent, and both continuum empirical errors exceed target.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    args = parser.parse_args()
    try:
        verify(args.data)
    except (ValueError, KeyError, OSError) as exc:
        parser.exit(1, f"Artifact verification failed: {exc}\n")


if __name__ == "__main__":
    main()
