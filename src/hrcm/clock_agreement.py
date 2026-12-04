"""Primary path and phase evolution for the frozen #17 agreement study."""

from itertools import combinations
from math import isfinite, sqrt

import numpy as np

EPSILONS = (0., .01, .1, .25)
ROTOR_TIMES = (.25, 1., 2., 4.)
PATTERNS = {"common": (1, 1, 1), "split": (-1, 0, 1)}
NOMINAL = (1., 2., 4.)
GAPS = np.array([1., 1.31, 1.73, .7])
PROBE_COUPLINGS = (.057, .083, .12)
LAMBDAS = (0., 1/64, 1/16)
VARIANTS = ("standard", "source_ground", "defect", "uniform_scale")
READINGS = ("identity", "ref0", "ref1", "ref2", "ref3")
MASKS = 1 << np.arange(3, -1, -1)
PHASE_TIMES = np.arange(101) * .01
BOUND_TOL = 1e-12
PHASE_TOL = 1e-10
TRANSPORT_TOL = 1e-12


def rotor_observation(nominal, kinetic, time):
    """Unwrapped positive rotor path, measured before testing the theorem."""
    angle = sqrt(2 * kinetic) * time
    tau = abs(angle) / sqrt(2 * nominal)
    mismatch = abs(kinetic - nominal)
    eligible = kinetic > 0 and mismatch <= kinetic / 2
    bound = None
    if eligible:
        x = mismatch / kinetic
        bound = (x/2 + 4*(sqrt(2)-5/4)*x*x) * time
    return dict(E0=nominal, T_min=kinetic, delta_E=mismatch, angle=angle,
                read=tau, bound=bound)


def comparison(eligible, difference, bound, invalid_reason):
    if not eligible:
        return "ineligible", invalid_reason
    if isfinite(difference) and isfinite(bound) and difference <= bound + BOUND_TOL:
        return "pass", "within D1-004 bound"
    return "fail", "D1-004 bound exceeded or nonfinite"


def tag_fields(observation, suffix):
    return {f"{key}_{suffix}": value for key, value in observation.items()}


def rotor_rows():
    rows = []
    for pattern, signs in PATTERNS.items():
        for epsilon in EPSILONS:
            for t in ROTOR_TIMES:
                observations = [rotor_observation(e, e * (1 + s*epsilon), t)
                                for e, s in zip(NOMINAL, signs, strict=True)]
                for i, x in enumerate(observations):
                    delta = abs(x["read"] - t)
                    eligible = x["bound"] is not None
                    status, reason = comparison(eligible, delta, x["bound"],
                                                "individual D1-004 assumption failed")
                    rows.append(dict(kind="individual", pattern=pattern, epsilon=epsilon,
                                     t=t, clock_i=i, clock_j=None, **tag_fields(x, "i"),
                                     difference=delta, bound_sum=x["bound"],
                                     eligible=eligible, status=status, reason=reason))
                for (i, x), (j, y) in combinations(enumerate(observations), 2):
                    delta = abs(x["read"] - y["read"])
                    eligible = x["bound"] is not None and y["bound"] is not None
                    bound = x["bound"] + y["bound"] if eligible else None
                    status, reason = comparison(eligible, delta, bound,
                                                "at least one D1-004 assumption failed")
                    rows.append(dict(kind="pair", pattern=pattern, epsilon=epsilon,
                                     t=t, clock_i=i, clock_j=j, **tag_fields(x, "i"),
                                     **tag_fields(y, "j"), difference=delta, bound_sum=bound,
                                     eligible=eligible, status=status, reason=reason))
    for t in ROTOR_TIMES:
        rows.append(dict(kind="oscillator", pattern=None, epsilon=None, t=t,
                         clock_i=None, clock_j=None, E0_i=1.01, T_min_i=0.,
                         delta_E_i=.01, eligible=False, status="ineligible",
                         reason="turning point at t=0 gives T_min=0"))
    return rows


def configuration_bits():
    return (np.arange(16)[:, None] & MASKS) != 0


def permutation(reading):
    """P[new, old]=1 after the specified reference XOR (identity allowed)."""
    labels = configuration_bits()
    if reading != "identity":
        k = READINGS.index(reading)-1
        mask = np.arange(4) != k
        labels[:, mask] ^= labels[:, k, None]
    return np.eye(16)[labels @ MASKS].T


def hamiltonian(variant, strength):
    """The full canonical Hamiltonian and actual input coupling coefficients.

    Couplings are returned before the global Hamiltonian scale, which is a
    separate field. The calibration gaps are never rescaled.
    """
    source = int(variant != "source_ground")
    scale = 2 if variant == "uniform_scale" else 1
    coupling = np.zeros((4, 4))
    coupling[0, 1], coupling[0, 2], coupling[1, 2] = PROBE_COUPLINGS
    coupling[:3, 3] = strength * GAPS[:3] * GAPS[3]
    if variant == "defect":
        coupling[0, 3] *= 2
    n = configuration_bits().astype(float)
    en = n @ GAPS - np.einsum("ni,ij,nj->n", n, coupling, n)
    return np.diag(scale * en), coupling, source, scale


def prepared_pair(u, v):
    psi = np.zeros(16, complex)
    psi[[u, v]] = 1/sqrt(2)
    return psi


def canonical_probe(ground, excited, i):
    """The prepared physical pair and full local effects before transport."""
    ids = np.arange(16)
    unoccupied = ids[(ids & MASKS[i]) == 0]
    transition = np.zeros((16, 16))
    transition[unoccupied, unoccupied | MASKS[i]] = 1
    n = np.diag((ids & MASKS[i]) != 0)
    return prepared_pair(ground, excited), transition, (np.eye(16)-n, n)


def expectation(states, effect):
    return np.einsum("ti,ij,tj->t", states.conj(), effect, states)


def phase_evolution(h, psi, transition, populations=()):
    """Evolve all components, c=<psi|M|psi>, and fit omega=-d arg(c)/dt."""
    states = np.exp(-1j*PHASE_TIMES[:, None]*h.diagonal()) * psi
    coherence = expectation(states, transition)
    phase = np.unwrap(np.angle(coherence))
    centred = PHASE_TIMES - PHASE_TIMES.mean()
    w = -float(np.dot(centred, phase-phase.mean()) / np.dot(centred, centred))
    pop = np.asarray([expectation(states, effect) for effect in populations])
    return dict(w=w, coherence=coherence, populations=pop,
                magnitude_error=float(np.max(abs(abs(coherence)-.5))),
                norm_error=float(np.max(abs(np.linalg.norm(states, axis=1)-1))))


def checks(results):
    failures = [name for name, value, threshold in results
                if not isfinite(value) or value > threshold]
    return ("fail", ", ".join(failures)) if failures else ("pass", "all required controls passed")


def frequency_comparison(diff, physical_valid, coordinate_valid):
    if not physical_valid or not coordinate_valid or not isfinite(diff):
        return "unresolved"
    if diff > 1e-8:
        return "resolved_difference"
    if diff <= 1e-10:
        return "numerically_compatible"
    return "unresolved"


def quantum_case(variant, strength, reading, i):
    h, coupling, source, scale = hamiltonian(variant, strength)
    z0, z1 = source, source | int(MASKS[i])
    psi, effect, populations = canonical_probe(z0, z1, i)
    original = phase_evolution(h, psi, effect, populations)
    original_frequency = float(h[z1, z1] - h[z0, z0])
    p = permutation(reading)
    dp = p @ h @ p.T
    u, vp = (int(np.argmax(p[:, z])) for z in (z0, z1))
    phys = phase_evolution(dp, p @ psi, p @ effect @ p.T,
                           tuple(p @ o @ p.T for o in populations))
    phys_diff = float(dp[vp, vp] - dp[u, u])
    vq = u ^ int(MASKS[i])
    control_effect = np.zeros((16, 16))
    control_effect[u, vq] = 1
    coord = phase_evolution(dp, prepared_pair(u, vq), control_effect)
    coord_diff = float(dp[vq, vq] - dp[u, u])
    mag_orig = original["magnitude_error"]
    norm_orig = original["norm_error"]
    phase_orig = abs(original["w"] - original_frequency)
    phys_phase_error = abs(phys["w"]-phys_diff)
    coord_phase_error = abs(coord["w"]-coord_diff)
    pop_error = float(np.max(abs(phys["populations"]-original["populations"])))
    coh_error = float(np.max(abs(phys["coherence"]-original["coherence"])))
    freq_error = max(abs(phys_diff-original_frequency), abs(phys["w"]-original["w"]))
    physical_status, physical_reason = checks((
        ("original coherence magnitude", mag_orig, TRANSPORT_TOL),
        ("original norm", norm_orig, TRANSPORT_TOL),
        ("original phase", phase_orig, PHASE_TOL),
        ("physical phase", phys_phase_error, PHASE_TOL),
        ("physical coherence magnitude", phys["magnitude_error"], TRANSPORT_TOL),
        ("physical norm", phys["norm_error"], TRANSPORT_TOL),
        ("transported populations", pop_error, TRANSPORT_TOL),
        ("transported coherence", coh_error, TRANSPORT_TOL),
        ("transported frequency", freq_error, PHASE_TOL),
        ("nonpositive physical excitation", float(phys_diff <= 0), 0.),
    ))
    coordinate_status, coordinate_reason = checks((
        ("coordinate phase", coord_phase_error, PHASE_TOL),
        ("coordinate coherence magnitude", coord["magnitude_error"], TRANSPORT_TOL),
        ("coordinate norm", coord["norm_error"], TRANSPORT_TOL),
    ))
    diff = abs(coord_diff-phys_diff)
    return dict(
        variant=variant, lambda_=strength, reading=reading, probe=i,
        a0=GAPS[0], a1=GAPS[1], a2=GAPS[2], aS=GAPS[3],
        J01=coupling[0, 1], J02=coupling[0, 2], J12=coupling[1, 2],
        J0S=coupling[0, 3], J1S=coupling[1, 3], J2S=coupling[2, 3],
        hamiltonian_scale=scale, source=source, n_samples=len(PHASE_TIMES), dt=.01,
        z0=z0, z1=z1, u=u, physical_v=vp, coordinate_v=vq,
        coordinate_kind="local" if vp == vq else "collective",
        physical_w_energy=phys_diff, physical_w_phase=phys["w"],
        coordinate_w_energy=coord_diff, coordinate_w_phase=coord["w"],
        physical_phase_error=phys_phase_error, coordinate_phase_error=coord_phase_error,
        physical_magnitude_error=phys["magnitude_error"],
        coordinate_magnitude_error=coord["magnitude_error"],
        physical_norm_error=phys["norm_error"], coordinate_norm_error=coord["norm_error"],
        population_transport_error=pop_error, coherence_transport_error=coh_error,
        frequency_transport_error=freq_error, frequency_difference=diff,
        physical_status=physical_status, physical_reason=physical_reason,
        coordinate_status=coordinate_status, coordinate_reason=coordinate_reason,
        comparison=frequency_comparison(diff, physical_status == "pass",
                                        coordinate_status == "pass"),
    )


def quantum_rows():
    rows = []
    for variant in VARIANTS:
        for strength in LAMBDAS:
            for reading in READINGS:
                for probe in range(3):
                    row = quantum_case(variant, strength, reading, probe)
                    rows.append({"lambda" if k == "lambda_" else k: v for k, v in row.items()})
    return rows


def rank_diagnostic(matrix, operational_valid=True):
    array = np.asarray(matrix, dtype=float)
    if not np.all(np.isfinite(array)):
        return (None, None, None), None, "unresolved", "nonfinite or missing rate"
    sigma = tuple(float(x) for x in np.linalg.svd(array, compute_uv=False))
    ratio = sigma[1]/sigma[0] if sigma[0] else None
    if ratio is None:
        return sigma, None, "unresolved", "zero rate matrix"
    if not operational_valid:
        return sigma, ratio, "unresolved", "required operational check failed"
    if ratio <= 1e-10:
        return sigma, ratio, "compatible", "ratio at most 1e-10"
    if ratio >= 1e-6:
        return sigma, ratio, "incompatible", "ratio at least 1e-6"
    return sigma, ratio, "unresolved", "ratio between frozen thresholds"


def rank_row(family, variant, reading, mode, conditions, matrix, operational_valid):
    sigmas, ratio, status, reason = rank_diagnostic(matrix, operational_valid)
    out = dict(family=family, variant=variant, reading=reading, mode=mode,
               n_conditions=len(conditions), n_clocks=3, status=status, reason=reason)
    out.update({f"condition_{i}": value for i, value in enumerate(conditions)})
    out.update({f"rate_{i}{j}": value for i, row in enumerate(matrix)
                for j, value in enumerate(row)})
    out.update({f"sigma{i+1}": value for i, value in enumerate(sigmas)})
    out["ratio"] = ratio
    return out


def rank_rows(rotors, quanta):
    result = []
    for pattern in PATTERNS:
        # A single nominal time for rates. Other times are independent checks
        # of the path-length bound, not extra rows in the physical matrix.
        index = {(r["epsilon"], r["clock_i"]): r for r in rotors
                 if r["kind"] == "individual" and r["pattern"] == pattern and r["t"] == 1.}
        matrix = [[index[e, i]["read_i"] / index[e, i]["t"] for i in range(3)]
                  for e in EPSILONS]
        result.append(rank_row("rotor", pattern, "identity", "path", EPSILONS, matrix, True))
    index = {(r["variant"], r["lambda"], r["reading"], r["probe"]): r for r in quanta}
    for variant in VARIANTS:
        for reading in READINGS:
            cases = [[index[variant, strength, reading, i] for i in range(3)]
                     for strength in LAMBDAS]
            for mode in ("physical", "coordinate"):
                rates = [[r[f"{mode}_w_energy"]/GAPS[i] for i, r in enumerate(row)]
                         for row in cases]
                valid = all(r[f"{mode}_status"] == "pass" for row in cases for r in row)
                result.append(rank_row("quantum", variant, reading, mode, LAMBDAS, rates, valid))
    return result
