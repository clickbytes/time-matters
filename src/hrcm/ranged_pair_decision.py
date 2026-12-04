"""Frozen, conservative decisions for #14; no eigenvalue calculation here."""

import math
import csv


def convergence_order(differences, uncertainties):
    """Classify the two adjacent ratios on exactly the three finest meshes.

    Absolute input uncertainties are interval bounds. The shared continuum
    uncertainty may be correlated; independent endpoint combinations here
    deliberately enclose that case as well.
    """
    if len(differences) != 3 or len(uncertainties) != 3:
        raise ValueError("Exactly three finest-mesh values are required")
    values = tuple(float(x) for x in differences)
    errors = tuple(float(x) for x in uncertainties)
    unresolved = {"order": "unresolved", "intervals": []}
    if any(not math.isfinite(x) for x in (*values, *errors)) or any(u < 0 for u in errors):
        return {**unresolved, "reason": "invalid or missing numerical uncertainty"}
    if any(abs(x) <= 5*u for x, u in zip(values, errors, strict=True)):
        return {**unresolved, "reason": "signal does not exceed five times uncertainty"}
    if not (all(x > 0 for x in values) or all(x < 0 for x in values)):
        return {**unresolved, "reason": "differences do not have a constant nonzero sign"}
    intervals = []
    for i in range(2):
        a, b = abs(values[i]), abs(values[i+1])
        ua, ub = errors[i:i+2]
        intervals.append((math.log2((a-ua)/(b+ub)), math.log2((a+ua)/(b-ub))))
    for label, low, high in (("first order", .8, 1.2), ("second order", 1.7, 2.3)):
        if all(low <= a <= b <= high for a, b in intervals):
            return {"order": label, "intervals": intervals, "reason": "both adjacent intervals satisfy frozen range"}
    return {"order": "unresolved", "intervals": intervals, "reason": "adjacent intervals do not both satisfy one frozen range"}


def continuum_offset(q, error, independently_converged):
    """A small offset is unresolved, never evidence of exact equality."""
    if not all(math.isfinite(x) for x in (q, error)) or not 0 <= error <= 1e-7:
        return "unresolved", "continuum uncertainty is missing or exceeds 1e-7"
    if not independently_converged:
        return "unresolved", "independent convergence/selection/isolation checks incomplete"
    if abs(1-q) > 5e-7:
        return "nonunit continuum factor", "offset exceeds 5e-7 with required accuracy and convergence"
    return "unresolved", "offset not resolved at the frozen precision; equality is not established"


def discrete_agreement(q_a, q_b, energy_a, energy_b):
    if not all(math.isfinite(x) for x in (q_a, q_b, energy_a, energy_b)):
        return False
    return abs(q_a-q_b) <= 2e-7 and abs(energy_a-energy_b) <= 1e-8


def decision_rows(directory):
    """Record the frozen-grid execution limit without promoting diagnostics.

    Every implementation has explicitly unresolved certificates. This entry
    point fails closed if a future table tries to change that status; a new
    iteration needs its own reviewed acceptance path.
    """
    def read(name):
        with (directory / name).open(newline="", encoding="utf-8") as stream:
            return list(csv.DictReader(stream))

    primary, replica, continuum = map(read, ("results.csv", "replication.csv", "continuum.csv"))
    if not all(r["status"] == "unresolved" for r in primary + replica + continuum):
        raise ValueError("An accepted result requires new reviewed certificate handling")
    for radius in (8, 16):
        a = [r for r in primary if int(r["R"]) == radius]
        b = [r for r in replica if int(r["range"]) == radius]
        c = next(r for r in continuum if int(r["radius"]) == radius
                 and float(r["integration_tol"]) == 1e-12 and float(r["momentum"]) == 0)
        finest = next(r for r in a if float(r["lambda"]) == 1/32 and int(r["N"]) == 16384)
        dq, de = [], []
        for r in b:
            inv = int(r["inverse_lambda"])
            p = next(p for p in a if float(p["lambda"]) == 1/inv and int(p["N"]) == 512*inv)
            dq.append(abs(float(r["Q"])-float(p["Q_exploratory"])))
            de.append(abs(float(r["E0"])-float(p["E0"])))
        q, qc = float(finest["Q_exploratory"]), float(c["q"])
        yield dict(R=radius, status="unresolved", primary_rows=len(a), replication_rows=len(b),
                   tail_failed_rings=sum(any(r[k] == "False" for k in r if k.endswith("_tail_observed_ok")) for r in a),
                   max_discrete_Q_difference=max(dq), max_discrete_E0_difference=max(de),
                   discrete_agreement=max(dq) <= 2e-7 and max(de) <= 1e-8,
                   Q_finest_exploratory=q, Q_cont_exploratory=qc,
                   one_minus_Q_finest_exploratory=1-q,
                   Q_cont_minus_Q_finest_exploratory=qc-q,
                   one_minus_Q_cont_exploratory=1-qc,
                   primary_error_diagnostic=float(finest["u_Q_total_observed"]),
                   continuum_error_empirical=float(c["q_total_empirical"]),
                   relativistic_order="unresolved", discretization_order="unresolved",
                   continuum_offset="unresolved",
                   reason="fixed-ring tail failures; no enclosed level/gap certificate; continuum error target failed")
