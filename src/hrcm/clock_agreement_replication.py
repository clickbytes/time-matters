"""Independent full-state replication for the #17 clock agreement protocol."""

import math
from itertools import combinations, product

import numpy as np
from scipy.linalg import expm

EPSILONS = (0., .01, .1, .25)
TIMES = (.25, 1., 2., 4.)
PATTERNS = {"common": (1, 1, 1), "different": (-1, 0, 1)}
NOMINAL = (1., 2., 4.)
LAMBDAS = (0., 1/64, 1/16)
GAPS = (1., 1.31, 1.73, .7)
VARIANTS = ("standard", "source_ground", "single_probe_defect", "uniform_scale")
REFERENCES = (None, 0, 1, 2, 3)
PAIRS = ((0, 1, .057), (0, 2, .083), (1, 2, .12))
SAMPLE_TIMES = np.arange(101)/100


def rotor_observation(pattern, epsilon, time, clock):
    s = PATTERNS[pattern][clock]
    nominal = NOMINAL[clock]
    kinetic = nominal*(1+s*epsilon)
    reading = time*math.sqrt(kinetic/nominal)
    mismatch = abs(kinetic-nominal)
    eligible = kinetic > 0 and mismatch <= kinetic/2
    ratio = mismatch/kinetic
    bound = time*ratio*(.5+(4*math.sqrt(2)-5)*ratio)
    error = abs(reading-time)
    return dict(nominal=nominal, kinetic=kinetic, sensitivity=s, mismatch=mismatch,
                ratio=ratio, angle=math.sqrt(2*kinetic)*time, rate=reading/time,
                reading=reading, bound=bound, error=error, eligible=eligible,
                success=eligible and error <= bound+1e-12)


def rotor_pair(pattern, epsilon, time, i, j):
    left = rotor_observation(pattern, epsilon, time, i)
    right = rotor_observation(pattern, epsilon, time, j)
    error = abs(left["reading"]-right["reading"])
    bound = left["bound"]+right["bound"]
    eligible = left["eligible"] and right["eligible"]
    return dict(error=error, bound=bound, eligible=eligible, success=eligible and error <= bound+1e-12)


def turning_point(time):
    return dict(time=time, nominal=1.01, energy=1., minimum_kinetic=0.,
                mismatch=abs(1.-1.01), eligible=False, bound=None)


def index(bits):
    return sum(bit << (3-i) for i, bit in enumerate(bits))


def perm_matrix(reference):
    matrix = np.zeros((16, 16))
    for bits in product(range(2), repeat=4):
        mapped = list(bits)
        if reference is not None and bits[reference]:
            for i in range(4):
                if i != reference:
                    mapped[i] ^= 1
        matrix[index(mapped), index(bits)] = 1.
    return matrix


def hamiltonian(source_coupling, variant):
    terms = [*PAIRS]
    for i, gap in enumerate(GAPS[:3]):
        multiplier = 2 if i == 0 and variant == "single_probe_defect" else 1
        terms.append((i, 3, multiplier*source_coupling*gap*GAPS[3]))
    energies = []
    for bits in product(range(2), repeat=4):
        value = sum(a*b for a, b in zip(GAPS, bits, strict=True))
        value -= sum(c*bits[i]*bits[j] for i, j, c in terms)
        energies.append(value*(2 if variant == "uniform_scale" else 1))
    return np.diag(energies)


def evolve(h, ground, excited):
    """Matrix-exponential propagation and density-matrix transition readout."""
    state = (ground+excited).astype(complex)/math.sqrt(2)
    step = expm((-1j/100)*h)
    populations = []
    coherence = []
    for _ in SAMPLE_TIMES:
        populations.append(np.abs(state)**2)
        # Equivalent to Tr(rho |ground><excited|).
        coherence.append(np.vdot(ground, state).conjugate()*np.vdot(excited, state))
        state = step @ state
    pops = np.array(populations)
    values = np.array(coherence)
    phase = np.unwrap(np.angle(values))
    centered = SAMPLE_TIMES-SAMPLE_TIMES.mean()
    frequency = -float(centered @ phase/(centered @ centered))
    return dict(
        phase_frequency=frequency,
        norm_error=float(np.max(np.abs(pops.sum(axis=1)-1))),
        magnitude_error=float(np.max(np.abs(np.abs(values)-.5))),
        populations=pops,
        coherence=values,
    )


def frequency(h, start, end):
    return float(end @ h @ end-start @ h @ start)


def endpoints(probe, variant):
    source = int(variant != "source_ground")
    eye = np.eye(16)
    return eye[:, source], eye[:, source ^ (1 << (3-probe))]


def clock_case(source_coupling, variant, reference, probe):
    h = hamiltonian(source_coupling, variant)
    p = perm_matrix(reference)
    ground, excited = endpoints(probe, variant)
    baseline = evolve(h, ground, excited)
    hm = p @ h @ p.T
    u, excited_mapped = p @ ground, p @ excited
    start = int(u.argmax())
    coordinate_end = start ^ (1 << (3-probe))
    v = np.eye(16)[:, coordinate_end]
    physical = evolve(hm, u, excited_mapped)
    coordinate = evolve(hm, u, v)
    expected = frequency(hm, u, excited_mapped)
    frequency_transport_error = abs(expected-frequency(h, ground, excited))
    coordinate_expected = frequency(hm, u, v)
    physical_gap = abs(physical["phase_frequency"]-expected)
    coordinate_gap = abs(coordinate["phase_frequency"]-coordinate_expected)
    pop_error = float(np.max(np.abs(physical["populations"]-baseline["populations"] @ p.T)))
    coh_error = float(np.max(np.abs(physical["coherence"]-baseline["coherence"])))
    phi_ok = physical_gap <= 1e-10
    coord_phi_ok = coordinate_gap <= 1e-10
    population_ok, coherence_ok = pop_error <= 1e-12, coh_error <= 1e-12
    mag_ok, norm_ok = physical["magnitude_error"] <= 1e-12, physical["norm_error"] <= 1e-12
    coord_mag_ok, coord_norm_ok = coordinate["magnitude_error"] <= 1e-12, coordinate["norm_error"] <= 1e-12
    physical_ok = phi_ok and population_ok and coherence_ok and mag_ok and norm_ok
    physical_ok &= frequency_transport_error <= 1e-12
    coordinate_ok = coord_phi_ok and coord_mag_ok and coord_norm_ok
    delta = abs(expected-coordinate_expected)
    if not (physical_ok and coordinate_ok):
        comparison = "unresolved"
    elif delta <= 1e-10:
        comparison = "numerically_compatible"
    elif delta > 1e-8:
        comparison = "resolved_difference"
    else:
        comparison = "unresolved"
    return dict(
        physical=expected, physical_phase=physical["phase_frequency"], physical_gap=physical_gap,
        coordinate=coordinate_expected, coordinate_phase=coordinate["phase_frequency"],
        coordinate_gap=coordinate_gap, frequency_difference=delta,
        physical_rate=expected/GAPS[probe], coordinate_rate=coordinate_expected/GAPS[probe],
        norm_error=physical["norm_error"], magnitude_error=physical["magnitude_error"],
        coordinate_norm_error=coordinate["norm_error"], coordinate_magnitude_error=coordinate["magnitude_error"],
        population_error=pop_error, coherence_error=coh_error,
        frequency_transport_error=frequency_transport_error,
        phase_ok=phi_ok, coordinate_phase_ok=coord_phi_ok, population_ok=population_ok,
        coherence_ok=coherence_ok, magnitude_ok=mag_ok, norm_ok=norm_ok,
        coordinate_magnitude_ok=coord_mag_ok, coordinate_norm_ok=coord_norm_ok,
        physical_ok=physical_ok, coordinate_ok=coordinate_ok, collective=reference == probe,
        comparison=comparison, ground=int(ground.argmax()), excited=int(excited.argmax()),
        mapped_ground=start, mapped_excited=int(excited_mapped.argmax()), coordinate_end=coordinate_end,
        coordinate_changed_bits=(int((p.T @ v).argmax()) ^ int(ground.argmax())).bit_count(),
    )


def rank_info(matrix, allowed=True):
    values = np.asarray(matrix)
    if not np.all(np.isfinite(values)):
        return dict(ratio=None, status="unresolved", singular_values=None)
    singular = np.linalg.svd(values, compute_uv=False)
    if singular[0] == 0:
        return dict(ratio=None, status="unresolved", singular_values=singular)
    ratio = float(singular[1]/singular[0])
    if not allowed or 1e-10 < ratio < 1e-6:
        status = "unresolved"
    elif ratio <= 1e-10:
        status = "compatible_rank_one"
    else:
        status = "resolved_incompatibility"
    return dict(ratio=ratio, status=status, singular_values=singular)


def rotor_rate_rank(observations):
    """Finite rotor rates have a separate rank verdict from bound success."""
    matrix = [[observations[e, i]["rate"] for i in range(3)] for e in EPSILONS]
    return dict(rank_info(matrix), matrix=matrix)


def compute():
    rotors = {(k, e, t, i): rotor_observation(k, e, t, i)
              for k, e, t, i in product(PATTERNS, EPSILONS, TIMES, range(3))}
    pairs = {(k, e, t, i, j): rotor_pair(k, e, t, i, j)
             for k, e, t in product(PATTERNS, EPSILONS, TIMES) for i, j in combinations(range(3), 2)}
    quantum = {(v, r, l, i): clock_case(l, v, r, i)
               for v, r, l, i in product(VARIANTS, REFERENCES, LAMBDAS, range(3))}
    rotor_ranks = {}
    for name in PATTERNS:
        rotor_ranks[name] = rotor_rate_rank(
            {(e, i): rotors[name, e, TIMES[0], i] for e, i in product(EPSILONS, range(3))}
        )
    quantum_ranks = {}
    for v, r, kind in product(VARIANTS, REFERENCES, ("physical", "coordinate")):
        matrix = [[quantum[v, r, l, i][kind+"_rate"] for i in range(3)] for l in LAMBDAS]
        valid = all(quantum[v, r, l, i][kind+"_ok"] for l, i in product(LAMBDAS, range(3)))
        quantum_ranks[v, r, kind] = dict(rank_info(matrix, valid), matrix=matrix)
    return rotors, pairs, quantum, rotor_ranks, quantum_ranks


def selfcheck():
    rotors, pairs, quantum, rr, qr = compute()
    assert len(rotors) == len(pairs) == 96
    assert all(x["success"] for x in (*rotors.values(), *pairs.values()))
    assert all(not turning_point(t)["eligible"] for t in TIMES)
    assert len(quantum) == 180
    assert all(x["physical_ok"] and x["coordinate_ok"] for x in quantum.values())
    assert all(x["collective"] == (x["coordinate_changed_bits"] == 4) for x in quantum.values())
    assert rr["common"]["status"] == "compatible_rank_one"
    assert rr["different"]["status"] == "resolved_incompatibility"
    for v, r in product(VARIANTS, REFERENCES):
        expected = "resolved_incompatibility" if v == "single_probe_defect" else "compatible_rank_one"
        assert qr[v, r, "physical"]["status"] == expected
    error_fields = ("physical_gap", "coordinate_gap", "norm_error", "coordinate_norm_error",
                    "magnitude_error", "coordinate_magnitude_error", "population_error", "coherence_error")
    print("B controls: 96 individual rotor, 96 pairwise rotor, 4 ineligible turning-point intervals, "
          "180 quantum cases and 42 rank matrices")
    print("Max errors:", {k: max(x[k] for x in quantum.values()) for k in error_fields})
    print("Rotor ratios:", {k: v["ratio"] for k, v in rr.items()})
    print("Quantum ranks:", {str(k): (v["ratio"], v["status"]) for k, v in qr.items()})
    print("Resolved collective changes:", sum(x["comparison"] == "resolved_difference" for x in quantum.values()))


if __name__ == "__main__":
    selfcheck()
