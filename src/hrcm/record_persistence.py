"""Primary density-operator calculation for the frozen #8 record study."""

from itertools import product
from math import isfinite, pi

import numpy as np
from scipy.linalg import expm

SYMBOLS = ("0", "1")
SOURCES = ("0", "1", "+", "mix")
AUXILIARIES = ("0", "1", "+")
COPIES = ("copy", "no_copy")
MODES = ("source", "register")
STRENGTHS = (0., .001, .01)
TIMES = (0., .25, 1., 4.)
READINGS = ("identity", "ref0", "ref1", "ref2", "ref3")
FAMILIES = ("physical", "coordinate")
REGISTERS = ("A", "B")
PAIRS = ("AB", "AC", "BC")
MATRIX_TOL = 1e-12
PROB_TOL = 1e-10
MASKS = 1 << np.arange(3, -1, -1)
SIZE = 16
I = np.eye(SIZE)
PARAMETERS = dict(gapC=.7, gapA=1., gapB=1.31, gapS=1.73,
                  JCA=.7/16, JCB=.7*1.31/16, JCS=.7*1.73/16,
                  JAB=.057, JAS=.083, JBS=.12, pulse_duration=1.)


def bits():
    return (np.arange(SIZE)[:, None] & MASKS) != 0


def permutation(reading):
    labels = bits()
    if reading != "identity":
        k = READINGS.index(reading)-1
        labels[:, np.arange(4) != k] ^= labels[:, k, None]
    return I[labels @ MASKS].T


def transport(p, matrix):
    return p @ matrix @ p.T


def x_operator(index):
    return I[np.arange(SIZE) ^ MASKS[index]]


def shift_density(unitary, rho):
    return unitary @ rho @ unitary.conj().T


def qubit_state(label):
    if label == "0":
        return np.diag([1., 0.])
    if label == "1":
        return np.diag([0., 1.])
    if label == "+":
        return np.full((2, 2), .5)
    if label == "mix":
        return np.eye(2)/2
    raise ValueError(f"unknown preparation {label}")


def prepare(source, aux):
    register = np.diag([1., 0., 0., 0.])
    return np.kron(np.kron(qubit_state(source), register), qubit_state(aux))


def classical_effects():
    b = bits()
    local = {name: np.diag(b[:, i]) for i, name in enumerate("CAB")}
    agree = {a+b_: np.diag(b[:, "CAB".index(a)] == b[:, "CAB".index(b_)])
             for a, b_ in PAIRS}
    coherent = np.zeros((SIZE, SIZE))
    for j in np.flatnonzero(~b[:, 0]):
        coherent[j ^ MASKS[0], j] = 1.
    return {**local, **agree, "coherence": coherent}


def diagonal_h():
    n = bits().astype(float)
    gaps = np.array([PARAMETERS["gap"+key] for key in "CABS"])
    j = np.zeros((4, 4))
    j[1, 2], j[1, 3], j[2, 3] = (PARAMETERS[key] for key in ("JAB", "JAS", "JBS"))
    j[0, 1:] = [PARAMETERS[key] for key in ("JCA", "JCB", "JCS")]
    return np.diag(n @ gaps - np.einsum("ni,ij,nj->n", n, j, n))


def copy_h():
    return (pi/2) * np.diag(bits()[:, 0]) @ (2*I-x_operator(1)-x_operator(2))


def copy_truth():
    labels = np.arange(SIZE)
    # This identity check is not the propagator used for the pulse.
    outputs = labels ^ (bits()[:, 0]*(MASKS[1] | MASKS[2]))
    return I[outputs].T


def storage_h(mode, strength):
    transition = x_operator(0) if mode == "source" else x_operator(1)+x_operator(2)
    return diagonal_h() + strength*transition


def entry_error(a, b):
    return float(np.max(abs(a-b)))


def observe(rho, effect):
    return np.einsum("ij,ji->", effect, rho)


def prob(rho, effect):
    return float(observe(rho, effect).real)


def outcomes(rho, effect):
    return np.array([prob(rho, I-effect), prob(rho, effect)])


def trace_distance(a, b):
    d = a-b
    return .5*float(abs(np.linalg.eigvalsh((d+d.conj().T)/2)).sum())


def purity(rho):
    return float(np.trace(rho @ rho).real)


def state_controls(rho):
    tr = np.trace(rho)
    herm = entry_error(rho, rho.conj().T)
    minimum = float(np.linalg.eigvalsh((rho+rho.conj().T)/2)[0])
    return float(tr.real), float(abs(tr-1)), herm, minimum


def probability_checks(values):
    return all(isfinite(x) and -PROB_TOL <= x <= 1+PROB_TOL for x in values)


def decide(reasons):
    return dict(status="unresolved" if reasons else "pass",
                reason=" | ".join(reasons) if reasons else "all required checks passed")


def decoder(laws):
    """Freeze the decoder on exact ideal calibration law values.

    Every law here is dyadic with denominator two from the prepared ideal
    copy and auxiliary basis populations. Verify that exact support/weight
    structure to the matrix tolerance before resolving exact ties to zero.
    """
    exact = np.rint(2*laws)/2
    if (not probability_checks(exact.flat) or entry_error(exact, laws) > MATRIX_TOL
            or entry_error(exact.sum(axis=1), np.ones(2)) > MATRIX_TOL):
        return None
    return (exact[1] > exact[0]).astype(int)


def scoring(laws, mapping):
    tv = .5*float(abs(laws[1]-laws[0]).sum())
    base = dict(p00=laws[0, 0], p01=laws[0, 1], p10=laws[1, 0], p11=laws[1, 1],
                tv=tv, optimal_accuracy=(1+tv)/2)
    if mapping is None:
        return dict(**base, decode0=None, decode1=None, correct0=None, correct1=None,
                    accuracy=None)
    correct = [float(laws[z, mapping == z].sum()) for z in range(2)]
    return dict(**base, decode0=int(mapping[0]), decode1=int(mapping[1]),
                correct0=correct[0], correct1=correct[1], accuracy=sum(correct)/2)


def leakage(expected_support, applicable, initial, failure, bound):
    if not applicable:
        return "ineligible", "no applicable physical support projector"
    if not expected_support:
        return "ineligible", "preparation has no exact initial support"
    if not isfinite(initial) or abs(initial) > MATRIX_TOL:
        return "fail", "prescribed initial support check failed"
    if not probability_checks((failure,)) or failure > bound+PROB_TOL:
        return "fail", "physical leakage bound exceeded or probability invalid"
    return "pass", "within physical leakage bound"


def bound_fields(prefix, expected_support, applicable, initial, failure, bound):
    status, reason = leakage(expected_support, applicable, initial, failure, bound)
    return {f"{prefix}_initial_failure": initial, f"{prefix}_failure": failure,
            f"{prefix}_bound": bound if status != "ineligible" else None,
            f"{prefix}_status": status, f"{prefix}_reason": reason}


class Reading:
    def __init__(self, label, canonical_pulse):
        self.label = label
        self.p = permutation(label)
        local = classical_effects()
        self.physical = {name: self.transform(op) for name, op in local.items()}
        self.effects = {"physical": self.physical, "coordinate": local}
        self.same = {key: entry_error(self.physical[key], local[key]) <= MATRIX_TOL
                     for key in ("A", "B", "C", *PAIRS)}
        self.pulse = expm(-1j*self.transform(copy_h()))
        self.copy_action_error = entry_error(self.pulse, self.transform(copy_truth()))
        self.copy_transport_error = entry_error(self.pulse, self.transform(canonical_pulse))

    def transform(self, matrix):
        return transport(self.p, matrix)

    def storage(self, mode, strength, time):
        return expm(-1j*time*self.transform(storage_h(mode, strength)))


def calibrate(readings):
    """Read both symbols before the storage grid and fix all 60 maps."""
    data, mappings = [], {}
    original = {}
    for reading in readings:
        for aux in AUXILIARIES:
            copied = [shift_density(reading.pulse, reading.transform(prepare(z, aux)))
                      for z in SYMBOLS]
            for family, register in product(FAMILIES, REGISTERS):
                op = reading.effects[family][register]
                laws = np.array([outcomes(rho, op) for rho in copied])
                key = (aux, reading.label, family, register)
                mapping = decoder(laws)
                mappings[key] = mapping
                score = scoring(laws, mapping)
                reasons = []
                error = None
                if family == "physical":
                    if reading.label == "identity":
                        original[aux, register] = laws
                    error = entry_error(laws, original[aux, register])
                    if error > PROB_TOL:
                        reasons.append("physical calibration transport")
                    if entry_error(laws, np.eye(2)) > PROB_TOL:
                        reasons.append("physical copied calibration not disjoint")
                if family == "coordinate" and reading.label == "ref0":
                    if entry_error(laws, np.array([[1., 0.], [1., 0.]])) > PROB_TOL:
                        reasons.append("reference-C local calibration not both zero")
                if mapping is None:
                    reasons.append("invalid calibration laws")
                row = dict(zip(("aux", "reading", "family", "register"), key, strict=True))
                data.append(dict(**row, **score, transport_error=error, **decide(reasons)))
    return data, mappings


def conditional_row(setting, reading, family, register, states, mapping, inherited, reference):
    laws = np.array([outcomes(states[z], reading.effects[family][register]) for z in SYMBOLS])
    score = scoring(laws, mapping)
    reasons = []
    err = None
    if inherited != "pass":
        reasons.append("calibration check failed")
    if not probability_checks(laws.flat) or entry_error(laws.sum(axis=1), np.ones(2)) > PROB_TOL:
        reasons.append("invalid conditional probabilities")
    if family == "physical":
        if reference is not None:
            err = entry_error(laws, reference)
            if err > PROB_TOL:
                reasons.append("physical conditional transport")
        else:
            err = 0.
        if setting["g"] == 0 and setting["copy"] == "copy":
            if (abs(1-score["tv"]) > PROB_TOL or score["accuracy"] is None
                    or abs(1-score["accuracy"]) > PROB_TOL):
                reasons.append("diagonal storage disjoint-support/decoder check failed")
        if setting["g"] == 0 and setting["copy"] == "no_copy":
            if score["tv"] > PROB_TOL:
                reasons.append("diagonal no-copy information control failed")
    elif reading.label == "ref0" and setting["g"] == 0 and setting["copy"] == "copy":
        if entry_error(laws, np.array([[1., 0.], [1., 0.]])) > PROB_TOL:
            reasons.append("reference-C coordinate support")
    return dict(**setting, reading=reading.label, family=family, register=register,
                **score, transport_error=err, **decide(reasons)), laws


def physical_controls(start, stored, echoed, inverse, distance, initial_distance, effects):
    tr, trace_error, herm, minimum = state_controls(stored)
    coherence = effects["coherence"]
    a = observe(inverse, coherence)
    b = observe(echoed, coherence)
    initial = observe(start, coherence)
    return dict(
        purity=purity(stored), initial_purity=purity(start), trace=tr,
        trace_error=trace_error, hermiticity_error=herm, min_eigenvalue=minimum,
        trace_distance=distance, initial_trace_distance=initial_distance,
        copy_inverse_real=float(a.real), copy_inverse_imag=float(a.imag),
        copy_inverse_x=float(2*a.real), echo_real=float(b.real), echo_imag=float(b.imag),
        echo_x=float(2*b.real), echo_state_error=entry_error(echoed, start),
        copy_initial_coherence_error=float(abs(a-initial)),
        echo_coherence_error=float(abs(b-initial)),
    )


def physical_reasons(controls, setting, errors):
    p = controls
    checks = [
        ("trace", p["trace_error"], MATRIX_TOL),
        ("Hermiticity", p["hermiticity_error"], MATRIX_TOL),
        ("positivity", -p["min_eigenvalue"], MATRIX_TOL),
        ("purity", abs(p["purity"]-p["initial_purity"]), PROB_TOL),
        ("global trace distance", abs(p["trace_distance"]-p["initial_trace_distance"]), PROB_TOL),
        ("echo state", p["echo_state_error"], PROB_TOL),
        ("echo coherence", p["echo_coherence_error"], PROB_TOL),
        *errors,
    ]
    if setting["t"] == 0:
        checks.append(("copy-only inverse coherence at t=0", p["copy_initial_coherence_error"], PROB_TOL))
    return [label for label, error, threshold in checks
            if not isfinite(error) or error > threshold]


def run_study():
    canonical_pulse = expm(-1j*copy_h())
    readings = [Reading(label, canonical_pulse) for label in READINGS]
    calibration, mappings = calibrate(readings)
    calibration_status = {(c["aux"], c["reading"], c["family"], c["register"]): c["status"]
                          for c in calibration}
    records, channels = [], []
    storage_cache = {}
    for mode, g, t in product(MODES, STRENGTHS, TIMES):
        for reading in readings:
            storage_cache[reading.label, mode, g, t] = reading.storage(mode, g, t)
    compare_keys = ("agreement_AB", "agreement_AC", "agreement_BC", "decode_A", "decode_B",
                    "purity", "trace_distance", "copy_inverse_real", "copy_inverse_imag",
                    "copy_inverse_x", "echo_real", "echo_imag", "echo_x",
                    *(f"{name}_{suffix}" for name in (*PAIRS, "original_A", "original_B")
                      for suffix in ("initial_failure", "failure")))
    for aux, copy, mode, g, t in product(AUXILIARIES, COPIES, MODES, STRENGTHS, TIMES):
        setting = dict(aux=aux, copy=copy, mode=mode, g=g, t=t)
        reference_channel, reference_records = {}, {}
        canonical_u = storage_cache["identity", mode, g, t]
        for reading in readings:
            u = storage_cache[reading.label, mode, g, t]
            pulse = reading.pulse if copy == "copy" else I
            pulse_dag = pulse.conj().T
            u_dag = u.conj().T
            starts = {s: reading.transform(prepare(s, aux)) for s in SOURCES}
            after = {s: shift_density(pulse, rho) for s, rho in starts.items()}
            states = {s: shift_density(u, rho) for s, rho in after.items()}
            inverse = {s: shift_density(pulse_dag, rho) for s, rho in states.items()}
            # Undo storage before undoing the pulse. The copy-only inverse
            # is a separate operation and intentionally retains storage phase.
            echoed = {s: shift_density(pulse_dag @ u_dag, rho) for s, rho in states.items()}
            matrix_error = max(entry_error(u_dag @ u, I), entry_error(pulse_dag @ pulse, I),
                               entry_error(u, reading.transform(canonical_u)),
                               reading.copy_transport_error if copy == "copy" else 0.)
            copy_error = reading.copy_action_error if copy == "copy" else 0.
            dist = trace_distance(states["+"], states["mix"])
            init_dist = trace_distance(starts["+"], starts["mix"])
            shared = {s: physical_controls(starts[s], states[s], echoed[s], inverse[s],
                                           dist, init_dist, reading.physical) for s in SOURCES}
            for family in FAMILIES:
                effects = reading.effects[family]
                decoded_rows = {}
                for reg in REGISTERS:
                    key = (aux, reading.label, family, reg)
                    ch, laws = conditional_row(setting, reading, family, reg, states,
                                               mappings[key], calibration_status[key],
                                               reference_channel.get(reg))
                    if reading.label == "identity" and family == "physical":
                        reference_channel[reg] = laws
                    decoded_rows[reg] = ch
                    channels.append(ch)
                for s in SOURCES:
                    rho = states[s]
                    controls = shared[s]
                    row = dict(source=s, **setting, reading=reading.label, family=family,
                               **PARAMETERS, **controls,
                               unitary_error=matrix_error, copy_action_error=copy_error)
                    row.update({f"same_{key}": val for key, val in reading.same.items()})
                    for pair in PAIRS:
                        row[f"agreement_{pair}"] = prob(rho, effects[pair])
                    for reg, ch in decoded_rows.items():
                        row[f"decode_{reg}"] = (None if s == "+" else ch["accuracy"] if s == "mix"
                                                 else ch[f"correct{s}"])
                    bound = min(1., (t*g*(1 if mode == "source" else 2))**2)
                    can_measure = family == "physical"
                    for pair in PAIRS:
                        initial = 1-prob(after[s], effects[pair]) if can_measure else None
                        failure = 1-row[f"agreement_{pair}"] if can_measure else None
                        row.update(bound_fields(pair, copy == "copy" or pair == "AB" or s == "0",
                                                can_measure, initial, failure, bound))
                    for reg in REGISTERS:
                        initial = failure = None
                        if can_measure and s in SYMBOLS:
                            initial = 1-outcomes(after[s], effects[reg])[int(s)]
                            failure = 1-outcomes(rho, effects[reg])[int(s)]
                        row.update(bound_fields(f"original_{reg}", copy == "copy",
                                                can_measure and copy == "copy" and s in SYMBOLS,
                                                initial, failure, bound))
                    tr_error = None
                    if can_measure:
                        if reading.label == "identity":
                            reference_records[s] = row
                        tr_error = max(abs(row[k]-reference_records[s][k]) for k in compare_keys
                                       if row[k] is not None and reference_records[s][k] is not None)
                    row["transport_error"] = tr_error
                    errors = [("unitary / storage transport", matrix_error, MATRIX_TOL),
                              ("copy action", copy_error, MATRIX_TOL)]
                    if tr_error is not None:
                        errors.append(("physical record transport", tr_error, PROB_TOL))
                    reasons = physical_reasons(controls, setting, errors)
                    if any(ch["status"] != "pass" for ch in decoded_rows.values()):
                        reasons.append("required conditional channel unresolved")
                    for key in (*PAIRS, "original_A", "original_B"):
                        if row[f"{key}_status"] == "fail":
                            reasons.append(f"{key}: {row[f'{key}_reason']}")
                    if not probability_checks(row[f"agreement_{pair}"] for pair in PAIRS):
                        reasons.append("invalid agreement probability")
                    if (family == "coordinate" and reading.label == "ref0"
                            and g == 0 and copy == "copy" and abs(1-row["agreement_AB"]) > PROB_TOL):
                        reasons.append("reference-C coordinate agreement")
                    row.update(decide(reasons))
                    records.append(row)
    return calibration, records, channels
