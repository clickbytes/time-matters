"""Verify #8 calibration, record views and channels against spectral replay."""

import argparse
import csv
import math
from itertools import product
from pathlib import Path

from hrcm import record_persistence_replication as b

PROB = 1e-10
MATRIX = 1e-12


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def number(row, field):
    value = float(row[field])
    require(math.isfinite(value), f"{field}: must be finite")
    return value


def compare(row, field, target, tolerance=PROB):
    if target is None:
        require(not row[field], f"{field}: not applicable but value supplied")
        return 0.
    actual = number(row, field)
    require(abs(actual-target) <= tolerance,
            f"{field}: {actual:.16g} differs from independent {target:.16g}")
    return abs(actual-target)


def flag(row, field, value):
    require(row[field].lower() == str(value).lower(), f"{field}: inconsistent effect flag")


def load(path, key, expected, fields):
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        require(reader.fieldnames is not None and set(reader.fieldnames) == set(fields)
                and len(reader.fieldnames) == len(fields), f"{path.name}: malformed header")
        table = {}
        for row in reader:
            require(None not in row and None not in row.values(), f"{path.name}: malformed row")
            setting = key(row)
            require(setting not in table, f"{path.name}: duplicate {setting}")
            table[setting] = row
    require(table.keys() == expected,
            f"{path.name}: missing {expected-table.keys()}, extra {table.keys()-expected}")
    return table


def ref_name(ref):
    return "identity" if ref is None else f"ref{ref}"


def storage_key(setting):
    s, copied, mode, g, t = setting
    return s, "copy" if copied else "no_copy", mode, g, t


def decode_storage_key(row):
    return row["aux"], row["copy"], row["mode"], number(row, "g"), number(row, "t")


CAL_KEYS = ("aux", "reading", "family", "register")
CHANNEL_KEYS = ("aux", "copy", "mode", "g", "t", "reading", "family", "register")
RECORD_KEYS = ("source", "aux", "copy", "mode", "g", "t", "reading", "family")
BINARY_FIELDS = ("p00", "p01", "p10", "p11", "decode0", "decode1")
CAL_FIELDS = (*CAL_KEYS, *BINARY_FIELDS, "tv", "accuracy", "correct0", "correct1",
              "optimal_accuracy", "status", "reason", "transport_error")
CHANNEL_FIELDS = (*CHANNEL_KEYS, *BINARY_FIELDS, "correct0", "correct1", "accuracy", "tv",
                  "optimal_accuracy", "status", "reason", "transport_error")
BOUND_MAP = {"original_A": "a", "original_B": "b", "AB": "ab", "AC": "ac", "BC": "bc"}
RECORD_FIELDS = (
    *RECORD_KEYS, "agreement_AB", "agreement_AC", "agreement_BC", "decode_A", "decode_B",
    "purity", "initial_purity", "trace", "hermiticity_error", "min_eigenvalue", "trace_distance",
    "initial_trace_distance", "copy_inverse_real", "copy_inverse_imag", "copy_inverse_x",
    "echo_real", "echo_imag", "echo_x", "echo_state_error", "transport_error", "unitary_error",
    "copy_action_error", "same_A", "same_B", "same_C", "same_AB", "same_AC", "same_BC",
    *(f"{name}_{suffix}" for name, suffix in product(
        BOUND_MAP, ("initial_failure", "failure", "bound", "status", "reason"))),
    "gapC", "gapA", "gapB", "gapS", "JCA", "JCB", "JCS", "JAB", "JAS", "JBS", "pulse_duration",
    "trace_error", "copy_initial_coherence_error", "echo_coherence_error",
    "status", "reason",
)


def binary_laws(row, law0, law1, decoder):
    d = max(compare(row, k, v) for k, v in zip(BINARY_FIELDS[:4], (*law0, *law1), strict=True))
    for field, expected in zip(BINARY_FIELDS[4:], decoder, strict=True):
        require(int(row[field]) == expected, f"{field}: changed fixed decoder")
    for symbol in "01":
        require(abs(number(row, "p"+symbol+"0")+number(row, "p"+symbol+"1")-1.) <= PROB,
                "conditional law is not normalized")
    return d


def small_error(row, field, tolerance):
    value = number(row, field)
    require(0 <= value <= tolerance, f"{field}: error {value:.3e} exceeds its numerical limit")


def transport(row):
    if row["family"] == "physical":
        small_error(row, "transport_error", PROB)
    else:
        compare(row, "transport_error", None)


def accepted(row, label):
    require(row["status"] == "pass" and bool(row["reason"]), f"{label}: bad status or missing reason")


def calibrations(path):
    expected = {(aux, ref_name(r), fam, reg.upper()): (aux, r, fam, reg)
                for aux, r, fam, reg in product(b.AUXILIARIES, b.REFS, b.FAMILIES, "ab")}
    rows = load(path, lambda row: tuple(row[x] for x in CAL_KEYS), expected.keys(), CAL_FIELDS)
    error = 0.
    for key, row in rows.items():
        aux, ref, fam, reg = expected[key]
        p, q, d = b.calibration(aux, ref, fam, reg)
        tv = sum(abs(i-j) for i, j in zip(p, q, strict=True))/2
        s0, s1 = b.scored(p, d, 0), b.scored(q, d, 1)
        accuracy = (s0+s1)/2
        error = max(error, binary_laws(row, p, q, d), compare(row, "tv", tv),
                    compare(row, "accuracy", accuracy), compare(row, "correct0", s0),
                    compare(row, "correct1", s1), compare(row, "optimal_accuracy", (1+tv)/2))
        transport(row)
        accepted(row, "calibration")
    return len(rows), error


def channels(path):
    expected = {(*storage_key(s), ref_name(r), fam, reg.upper()): (*s, r, fam, reg)
                for s in b.settings() for r, fam, reg in product(b.REFS, b.FAMILIES, "ab")}
    rows = load(path, lambda x: (*decode_storage_key(x), x["reading"], x["family"], x["register"]),
                expected.keys(), CHANNEL_FIELDS)
    error = 0.
    for key, row in rows.items():
        obs = b.channel(*expected[key])
        error = max(error, binary_laws(row, obs["law0"], obs["law1"], obs["decoder"]))
        for k, v in (("correct0", obs["correct"][0]), ("correct1", obs["correct"][1]),
                     ("accuracy", obs["mean"]), ("tv", obs["tv"]), ("optimal_accuracy", obs["optimal"])):
            error = max(error, compare(row, k, v))
        transport(row)
        accepted(row, "channel")
    return len(rows), error


def records(path):
    expected = {("mix" if z == "mixture" else z, *storage_key(s), ref_name(r), fam): (z, *s, r, fam)
                for s in b.settings() for z, r, fam in product(b.SOURCES, b.REFS, b.FAMILIES)}
    rows = load(path, lambda x: (x["source"], *decode_storage_key(x), x["reading"], x["family"]),
                expected.keys(), RECORD_FIELDS)
    error = 0.
    for key, row in rows.items():
        inputs = expected[key]
        obs = b.case(*inputs)
        for field, value in zip(("gapC", "gapA", "gapB", "gapS"), b.GAPS, strict=True):
            compare(row, field, value, MATRIX)
        for i, j, coupling in b.PAIRS:
            compare(row, "J"+"CABS"[i]+"CABS"[j], coupling, MATRIX)
        compare(row, "pulse_duration", 1., MATRIX)
        for k, v in (
            *((f"agreement_{name.upper()}", val) for name, val in obs["agree"].items()),
            *((f"decode_{reg.upper()}", val) for reg, val in obs["decode"].items()),
            ("purity", obs["purity"]), ("initial_purity", obs["purity_initial"]),
            ("trace", obs["trace"]), ("hermiticity_error", obs["hermiticity"]),
            ("min_eigenvalue", obs["min_eigenvalue"]), ("trace_distance", obs["distance"]),
            ("initial_trace_distance", obs["distance_initial"]),
            ("copy_inverse_real", obs["inv_coherence"].real), ("copy_inverse_imag", obs["inv_coherence"].imag),
            ("copy_inverse_x", obs["inv_x"]), ("echo_real", obs["echo_coherence"].real),
            ("echo_imag", obs["echo_coherence"].imag), ("echo_x", obs["echo_x"]),
        ):
            error = max(error, compare(row, k, v, MATRIX if k in ("trace", "hermiticity_error") else PROB))
        for k, v in obs["same_effect"].items():
            flag(row, "same_"+k.rstrip("0").upper(), v)
        for prefix, effect in BOUND_MAP.items():
            result = obs["leak_"+effect]
            require(row[prefix+"_status"] == result["status"], f"{key} {prefix}: unsupported bound verdict")
            require(bool(row[prefix+"_reason"]), f"{key} {prefix}: missing bound reason")
            for suffix, name in (("initial_failure", "initial"), ("failure", "failure"), ("bound", "bound")):
                target = result[name] if row["family"] == "physical" else None
                compare(row, prefix+"_"+suffix, target, MATRIX if name == "initial" else PROB)
        small_error(row, "echo_state_error", PROB)
        transport(row)
        small_error(row, "unitary_error", MATRIX)
        small_error(row, "copy_action_error", MATRIX)
        small_error(row, "trace_error", MATRIX)
        compare(row, "trace_error", abs(number(row, "trace")-1.), MATRIX)
        initial_coherence = .5 if row["source"] == "+" else 0.
        compare(row, "copy_initial_coherence_error", abs(obs["inv_coherence"]-initial_coherence))
        compare(row, "echo_coherence_error", abs(obs["echo_coherence"]-initial_coherence))
        if number(row, "t") == 0:
            small_error(row, "copy_initial_coherence_error", PROB)
        small_error(row, "echo_coherence_error", PROB)
        require(abs(number(row, "trace")-1) <= MATRIX and number(row, "min_eigenvalue") >= -MATRIX,
                f"{key}: density control failed")
        require(abs(number(row, "purity")-number(row, "initial_purity")) <= PROB
                and abs(number(row, "trace_distance")-number(row, "initial_trace_distance")) <= PROB,
                f"{key}: global invariance check failed")
        accepted(row, "record")
    return len(rows), error


def verify(data):
    for filename, compare_table in (("calibration.csv", calibrations),
                                    ("channels.csv", channels), ("records.csv", records)):
        count, discrepancy = compare_table(data/filename)
        print(f"{filename}: {count} independently verified rows; maximum difference {discrepancy:.6g}.")
    print("Physical leakage bounds are checked only for supported initial projectors. "
          "Different coordinate effects and coherent-source N/A values remain distinct.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data", type=Path, required=True)
    args = p.parse_args()
    try:
        verify(args.data)
    except (OSError, KeyError, ValueError) as exc:
        p.exit(1, f"Artifact verification failed: {exc}\n")


if __name__ == "__main__":
    main()
