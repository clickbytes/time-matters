"""Verify all frozen #17 rows against the independent full-state computation."""

import argparse
import csv
import math
from itertools import product
from pathlib import Path

from hrcm import clock_agreement_replication as b

PATTERNS = {"common": "common", "different": "split"}
VARIANTS = {v: "defect" if v == "single_probe_defect" else v for v in b.VARIANTS}
READINGS = {r: "identity" if r is None else f"ref{r}" for r in b.REFERENCES}
RANK_STATUS = {"compatible_rank_one": "compatible",
               "resolved_incompatibility": "incompatible", "unresolved": "unresolved"}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def num(row, field):
    value = float(row[field])
    require(math.isfinite(value), f"{field}: must be finite")
    return value


def close(row, field, expected, tolerance):
    actual = num(row, field)
    require(abs(actual-expected) <= tolerance,
            f"{field}: {actual!r} differs from independent {expected!r} by more than {tolerance:g}")
    return abs(actual-expected)


def binary(row, field, expected):
    require(row[field].lower() == str(expected).lower(), f"{field}: inconsistent flag")


def load(path, key, expected, columns):
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        require(reader.fieldnames is not None and set(reader.fieldnames) == set(columns)
                and len(reader.fieldnames) == len(columns), f"{path.name}: malformed header")
        table = {}
        for row in reader:
            require(None not in row and None not in row.values(), f"{path.name}: malformed row")
            setting = key(row)
            require(setting not in table, f"{path.name}: duplicate {setting}")
            table[setting] = row
    require(table.keys() == expected,
            f"{path.name}: missing {expected-table.keys()}, extra {table.keys()-expected}")
    return table


ROTOR_FIELDS = ["kind", "pattern", "epsilon", "t", "clock_i", "clock_j",
                *(f"{name}_{label}" for label in "ij"
                  for name in ("E0", "T_min", "delta_E", "angle", "read", "bound")),
                "difference", "bound_sum", "eligible", "status", "reason"]
QUANTUM_FIELDS = [
    "variant", "lambda", "reading", "probe", "a0", "a1", "a2", "aS", "J01", "J02", "J12",
    "J0S", "J1S", "J2S", "hamiltonian_scale", "source", "n_samples", "dt",
    "z0", "z1", "u", "physical_v", "coordinate_v", "coordinate_kind",
    "physical_w_energy", "physical_w_phase", "coordinate_w_energy", "coordinate_w_phase",
    "physical_phase_error", "coordinate_phase_error", "physical_magnitude_error",
    "coordinate_magnitude_error", "physical_norm_error", "coordinate_norm_error",
    "population_transport_error", "coherence_transport_error", "frequency_transport_error",
    "frequency_difference", "physical_status", "physical_reason", "coordinate_status",
    "coordinate_reason", "comparison",
]
RANK_FIELDS = ["family", "variant", "reading", "mode", "n_conditions", "n_clocks",
               *(f"condition_{i}" for i in range(4)),
               *(f"rate_{i}{j}" for i, j in product(range(4), range(3))),
               "sigma1", "sigma2", "sigma3", "ratio", "status", "reason"]


def rotor_key(row):
    return (row["kind"], row["pattern"], float(row["epsilon"]) if row["epsilon"] else None,
            num(row, "t"), int(row["clock_i"]) if row["clock_i"] else None,
            int(row["clock_j"]) if row["clock_j"] else None)


def rotor_table(path, individuals, pairs):
    expected = {("individual", PATTERNS[k], e, t, i, None): v for (k, e, t, i), v in individuals.items()}
    expected.update({("pair", PATTERNS[k], e, t, i, j): v for (k, e, t, i, j), v in pairs.items()})
    expected.update({("oscillator", "", None, t, None, None): b.turning_point(t) for t in b.TIMES})
    rows = load(path, rotor_key, expected.keys(), ROTOR_FIELDS)
    pattern_for = {v: k for k, v in PATTERNS.items()}
    max_difference = 0.
    for (kind, pattern, epsilon, t, i, j), row in rows.items():
        evaluation = expected[kind, pattern, epsilon, t, i, j]
        binary(row, "eligible", evaluation["eligible"])
        if kind == "oscillator":
            require(row["status"] == "ineligible" and bool(row["reason"]), "turning point was promoted")
            for field, value in (("E0_i", 1.01), ("T_min_i", 0), ("delta_E_i", abs(1.-1.01))):
                close(row, field, value, 1e-12)
            require(all(not row[k] for k in ("bound_i", "bound_j", "bound_sum")), "ineligible bound populated")
            continue
        pattern = pattern_for[pattern]
        status = "pass" if evaluation["success"] else "fail" if evaluation["eligible"] else "ineligible"
        require(row["status"] == status, "rotor result disagrees with independent calculation")
        require(bool(row["reason"]), "rotor row missing reason")
        for n, label in ((i, "i"), (j, "j")):
            if n is None:
                require(all(not row[f"{stem}_j"] for stem in
                            ("E0", "T_min", "delta_E", "angle", "read", "bound")),
                        "unused rotor endpoint populated")
                continue
            one = individuals[pattern, epsilon, t, n]
            for field, name in (("E0", "nominal"), ("T_min", "kinetic"), ("delta_E", "mismatch"),
                                ("angle", "angle"), ("read", "reading"), ("bound", "bound")):
                max_difference = max(max_difference, close(row, f"{field}_{label}", one[name], 1e-12))
        max_difference = max(max_difference, close(row, "difference", evaluation["error"], 1e-12),
                             close(row, "bound_sum", evaluation["bound"], 1e-12))
    return len(rows), max_difference


def quantum_key(row):
    return row["variant"], row["reading"], num(row, "lambda"), int(row["probe"])


def quantum_table(path, observations):
    expected = {(VARIANTS[v], READINGS[r], l, i): val for (v, r, l, i), val in observations.items()}
    rows = load(path, quantum_key, expected.keys(), QUANTUM_FIELDS)
    max_frequency = 0.
    for key, row in rows.items():
        variant, _, lam, i = key
        controls = expected[key]
        config = dict(zip(("a0", "a1", "a2", "aS"), b.GAPS, strict=True))
        config.update({"J01": .057, "J02": .083, "J12": .12, "dt": .01, "n_samples": 101,
                       "source": int(variant != "source_ground"),
                       "hamiltonian_scale": 2 if variant == "uniform_scale" else 1})
        for j in range(3):
            doubled = 2 if j == 0 and variant == "defect" else 1
            config[f"J{j}S"] = doubled*lam*b.GAPS[j]*b.GAPS[3]
        for field, value in config.items():
            close(row, field, value, 1e-12)
        for field, name in (("z0", "ground"), ("z1", "excited"), ("u", "mapped_ground"),
                            ("physical_v", "mapped_excited"), ("coordinate_v", "coordinate_end")):
            require(int(row[field]) == controls[name], f"{key} {field}: wrong physical endpoint")
        require(row["coordinate_kind"] == ("collective" if controls["collective"] else "local"),
                f"{key}: wrong coordinate identity label")
        for kind in ("physical", "coordinate"):
            for field, name in ((f"{kind}_w_energy", kind), (f"{kind}_w_phase", kind+"_phase")):
                max_frequency = max(max_frequency, close(row, field, controls[name], 1e-10))
            own_phase_error = abs(num(row, f"{kind}_w_phase")-num(row, f"{kind}_w_energy"))
            close(row, f"{kind}_phase_error", own_phase_error, 1e-14)
            require(num(row, f"{kind}_phase_error") >= 0, f"{key}: negative phase error")
        errors = {
            "physical_norm_error": "norm_error", "physical_magnitude_error": "magnitude_error",
            "coordinate_norm_error": "coordinate_norm_error",
            "coordinate_magnitude_error": "coordinate_magnitude_error",
            "population_transport_error": "population_error", "coherence_transport_error": "coherence_error",
            "frequency_transport_error": "frequency_transport_error",
        }
        for field, name in errors.items():
            close(row, field, controls[name], 1e-12)
            require(num(row, field) >= 0, f"{key}: negative diagnostic")
        physical_ok = num(row, "physical_phase_error") <= 1e-10 and all(
            num(row, x) <= 1e-12 for x in errors if not x.startswith("coordinate_"))
        coordinate_ok = num(row, "coordinate_phase_error") <= 1e-10 and all(
            num(row, x) <= 1e-12 for x in errors if x.startswith("coordinate_"))
        for kind, computed in (("physical", physical_ok), ("coordinate", coordinate_ok)):
            require(computed == controls[kind+"_ok"] and row[kind+"_status"] == ("pass" if computed else "fail"),
                    f"{key}: inconsistent {kind} controls")
            require(bool(row[kind+"_reason"]), f"{key}: missing {kind} reason")
        a_diff = abs(num(row, "physical_w_energy")-num(row, "coordinate_w_energy"))
        close(row, "frequency_difference", a_diff, 1e-14)
        observed = "unresolved"
        if physical_ok and coordinate_ok:
            if a_diff <= 1e-10:
                observed = "numerically_compatible"
            elif a_diff > 1e-8:
                observed = "resolved_difference"
        require(row["comparison"] == controls["comparison"] == observed,
                f"{key}: incorrect comparison decision")
    return len(rows), max_frequency


def rank_key(row):
    return tuple(row[k] for k in ("family", "variant", "reading", "mode"))


def ranks_table(path, rotor, quantum):
    expected = {("rotor", PATTERNS[k], "identity", "path"): (b.EPSILONS, v) for k, v in rotor.items()}
    expected.update({("quantum", VARIANTS[v], READINGS[r], m): (b.LAMBDAS, x)
                     for (v, r, m), x in quantum.items()})
    rows = load(path, rank_key, expected.keys(), RANK_FIELDS)
    max_difference = 0.
    for key, row in rows.items():
        conditions, model = expected[key]
        require(int(row["n_conditions"]) == len(conditions) and int(row["n_clocks"]) == 3,
                f"{key}: bad matrix dimensions")
        for i in range(4):
            if i >= len(conditions):
                require(not row[f"condition_{i}"] and all(not row[f"rate_{i}{j}"] for j in range(3)),
                        f"{key}: unexplained extra condition")
                continue
            close(row, f"condition_{i}", conditions[i], 1e-12)
            for j in range(3):
                close(row, f"rate_{i}{j}", model["matrix"][i][j], 1e-10 if key[0] == "quantum" else 1e-12)
        for i, singular in enumerate(model["singular_values"], start=1):
            close(row, f"sigma{i}", singular, 1e-10)
        max_difference = max(max_difference, close(row, "ratio", model["ratio"], 1e-12))
        close(row, "ratio", num(row, "sigma2")/num(row, "sigma1"), 1e-12)
        require(num(row, "sigma1") >= num(row, "sigma2") >= num(row, "sigma3") >= 0,
                f"{key}: unordered singular values")
        require(row["status"] == RANK_STATUS[model["status"]] and bool(row["reason"]),
                f"{key}: unsupported rank decision")
    return len(rows), max_difference


def verify(data):
    individuals, pairs, observations, rr, qr = b.compute()
    rotors, rot_diff = rotor_table(data/"rotor.csv", individuals, pairs)
    quantum, frequency_diff = quantum_table(data/"quantum.csv", observations)
    ranks, ratio_diff = ranks_table(data/"ranks.csv", rr, qr)
    print(f"Artifact verification passed: {rotors} rotor rows, {quantum} quantum rows, {ranks} rank rows.")
    print(f"Independent maxima: rotor {rot_diff:.6g}, frequency {frequency_diff:.6g}, rank ratio {ratio_diff:.6g}.")
    print("Turning-point controls remain ineligible. Rank decisions and transported observables "
          "are separate from bounded agreement and do not establish universality.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data", type=Path, required=True)
    args = p.parse_args()
    try:
        verify(args.data)
    except (OSError, KeyError, ValueError, ZeroDivisionError) as exc:
        p.exit(1, f"Artifact verification failed: {exc}\n")


if __name__ == "__main__":
    main()
