"""Independent truth-table and spectral implementation of the #8 protocol."""

import math
from functools import lru_cache
from itertools import product

import numpy as np

SOURCES = ("0", "1", "+", "mixture")
AUXILIARIES = ("0", "1", "+")
COPIES = (False, True)
MODES = ("source", "register")
STRENGTHS = (0., .001, .01)
TIMES = (0., .25, 1., 4.)
REFS = (None, 0, 1, 2, 3)
FAMILIES = ("physical", "coordinate")
GAPS = (.7, 1., 1.31, 1.73)
BASIS = np.arange(16)
BIT = ((BASIS[:, None] >> np.arange(3, -1, -1)) & 1)
PAIRS = ((1, 2, .057), (1, 3, .083), (2, 3, .12),
         *((0, i, GAPS[0]*GAPS[i]/16) for i in range(1, 4)))
AGREEMENTS = {"ab": (1, 2), "ac": (1, 0), "bc": (2, 0)}


@lru_cache(maxsize=None)
def copy_permutation(copied=True):
    """Conditional XOR of the two target bits, no extra phase."""
    perm = BASIS ^ (6*BIT[:, 0]) if copied else BASIS
    return np.eye(16)[perm, :].T


@lru_cache(maxsize=None)
def relabel(ref):
    if ref is None:
        return np.eye(16)
    inverse = BASIS ^ (BIT[:, ref]*(15 ^ (1 << (3-ref))))
    return np.eye(16)[inverse, :].T


def hamiltonian(mode, g):
    diagonal = BIT @ GAPS
    for i, j, coupling in PAIRS:
        diagonal -= coupling*BIT[:, i]*BIT[:, j]
    h = np.diag(diagonal)
    for target in ((0,) if mode == "source" else (1, 2)):
        h[BASIS ^ (1 << (3-target)), BASIS] += g
    return h


@lru_cache(maxsize=None)
def spectrum(mode, g):
    return np.linalg.eigh(hamiltonian(mode, g))


@lru_cache(maxsize=None)
def storage(mode, g, t):
    e, states = spectrum(mode, g)
    return (states*np.exp(-1j*e*t)) @ states.T


def qubit_state(label):
    if label == "mixture":
        return np.eye(2)/2
    if label == "+":
        return np.ones((2, 2))/2
    return np.diag([1., 0.] if label == "0" else [0., 1.])


@lru_cache(maxsize=None)
def prepared(symbol, aux, copied):
    init = np.kron(qubit_state(symbol), np.kron(np.diag([1., 0., 0., 0.]), qubit_state(aux)))
    pulse = copy_permutation(copied)
    return pulse @ init @ pulse.T


@lru_cache(maxsize=None)
def stored(symbol, aux, copied, mode, g, t):
    u = storage(mode, g, t)
    return u @ prepared(symbol, aux, copied) @ u.conj().T


def conjugate(u, rho):
    return u @ rho @ u.conj().T


def trace_distance(a, b):
    return float(np.abs(np.linalg.eigvalsh(a-b)).sum()/2)


def source_coherence(rho):
    return np.trace(rho[:8, 8:])


@lru_cache(maxsize=None)
def masks(ref, family):
    # Work in the displayed coordinates. Physical observable bit labels must
    # be moved there with precisely the same permutation as the state.
    bits = relabel(ref) @ BIT if family == "physical" else BIT
    return dict(ab=bits[:, 1] == bits[:, 2], ac=bits[:, 1] == bits[:, 0],
                bc=bits[:, 2] == bits[:, 0], a0=bits[:, 1] == 0,
                b0=bits[:, 2] == 0, c0=bits[:, 0] == 0)


@lru_cache(maxsize=None)
def effect_identities(ref):
    physical = masks(ref, "physical")
    coordinate = masks(ref, "coordinate")
    return {k: bool(np.array_equal(physical[k], coordinate[k])) for k in physical}


def p_of(rho, mask):
    return float(np.real(np.trace(rho[np.ix_(mask, mask)])))


def law(rho, mask):
    return p_of(rho, mask), p_of(rho, ~mask)


def decode(law0, law1):
    return tuple(int(b > a) for a, b in zip(law0, law1, strict=True))


def scored(distribution, decoder, symbol):
    return sum(p for p, decoded in zip(distribution, decoder, strict=True) if decoded == symbol)


@lru_cache(maxsize=None)
def calibration(aux, ref, family, register):
    p = relabel(ref)
    mask = masks(ref, family)[register+"0"]
    law0 = law(conjugate(p, prepared("0", aux, True)), mask)
    law1 = law(conjugate(p, prepared("1", aux, True)), mask)
    return law0, law1, decode(law0, law1)


@lru_cache(maxsize=None)
def channel(aux, copied, mode, g, t, ref, family, register):
    p = relabel(ref)
    mask = masks(ref, family)[register+"0"]
    laws = [law(conjugate(p, stored(symbol, aux, copied, mode, g, t)), mask) for symbol in ("0", "1")]
    decoder = calibration(aux, ref, family, register)[2]
    tv = sum(abs(a-b) for a, b in zip(*laws, strict=True))/2
    correct = [scored(l, decoder, i) for i, l in enumerate(laws)]
    return dict(law0=laws[0], law1=laws[1], decoder=decoder, tv=tv, correct=correct,
                optimal=(1+tv)/2, mean=sum(correct)/2,
                same_effect=effect_identities(ref)[register+"0"])


def leak(now, initial, applicable, limit):
    supported = applicable and initial <= 1e-12
    return dict(initial=initial, failure=now, applicable=supported,
                bound=limit if supported else None,
                status=("pass" if now <= limit+1e-10 else "fail") if supported else "ineligible")


def case(symbol, aux, copied, mode, g, t, ref, family):
    source_state = prepared(symbol, aux, copied)
    p = relabel(ref)
    rho = conjugate(p, stored(symbol, aux, copied, mode, g, t))
    after_pulse = conjugate(p, source_state)
    conditional = {r: channel(aux, copied, mode, g, t, ref, family, r) for r in "ab"}
    measure = masks(ref, family)
    copier = p @ copy_permutation(copied) @ p.T
    stored_u = p @ storage(mode, g, t) @ p.T
    inv = conjugate(p.T, conjugate(copier.T, rho))
    echo = conjugate(p.T, conjugate(copier.T, conjugate(stored_u.conj().T, rho)))
    co, echo_co = source_coherence(inv), source_coherence(echo)
    initial = prepared(symbol, aux, False)
    echo_target = source_coherence(initial)
    coherent = conjugate(p, stored("+", aux, copied, mode, g, t))
    mixture = conjugate(p, stored("mixture", aux, copied, mode, g, t))
    out = dict(
        purity=float(np.trace(rho @ rho).real),
        purity_initial=float(np.trace(source_state @ source_state).real),
        trace=float(np.trace(rho).real),
        hermiticity=float(np.max(np.abs(rho-rho.conj().T))),
        min_eigenvalue=float(np.linalg.eigvalsh(rho)[0]),
        distance=trace_distance(coherent, mixture),
        distance_initial=trace_distance(prepared("+", aux, copied), prepared("mixture", aux, copied)),
        inv_coherence=co, inv_x=2*co.real,
        echo_coherence=echo_co, echo_x=2*echo_co.real, echo_target=2*echo_target.real,
        echo_state_error=float(np.max(np.abs(echo-initial))),
        unitary_error=float(np.max(np.abs(stored_u @ stored_u.conj().T-np.eye(16)))),
        agree={name: p_of(rho, measure[name]) for name in AGREEMENTS},
        same_effect=effect_identities(ref),
        decode={r: (val["correct"][int(symbol)] if symbol in ("0", "1") else val["mean"]
                    if symbol == "mixture" else None) for r, val in conditional.items()},
        channel=conditional,
    )
    limit = min(1., (t*g*(1 if mode == "source" else 2))**2)
    for name in AGREEMENTS:
        out["leak_"+name] = leak(1-out["agree"][name], 1-p_of(after_pulse, measure[name]),
                                 family == "physical", limit)
    for r in "ab":
        if symbol in ("0", "1"):
            index = int(symbol)
            mask = measure[r+"0"] if index == 0 else ~measure[r+"0"]
            out["leak_"+r] = leak(1-p_of(rho, mask), 1-p_of(after_pulse, mask),
                                   family == "physical" and copied, limit)
        else:
            out["leak_"+r] = dict(initial=None, failure=None, applicable=False,
                                   bound=None, status="ineligible")
    return out


def settings():
    return product(AUXILIARIES, COPIES, MODES, STRENGTHS, TIMES)


def selfcheck():
    # Check the ordered pulse on every basis vector and every preparation.
    c = copy_permutation(True)
    np.testing.assert_array_equal(c @ c.T, np.eye(16))
    np.testing.assert_array_equal(c.argmax(axis=0), BASIS ^ (6*BIT[:, 0]))
    for mode, g, t in product(MODES, STRENGTHS, TIMES):
        u = storage(mode, g, t)
        np.testing.assert_allclose(u @ u.conj().T, np.eye(16), atol=1e-12, rtol=0)
    for aux, ref, fam, r in product(AUXILIARIES, REFS, FAMILIES, "ab"):
        a, b, dec = calibration(aux, ref, fam, r)
        if fam == "physical":
            assert (a, b, dec) == ((1., 0.), (0., 1.), (0, 1))
        elif ref == 0:
            assert (a, b, dec) == ((1., 0.), (1., 0.), (0, 0))
        elif ref == 3 and aux == "+":
            assert (a, b, dec) == ((.5, .5), (.5, .5), (0, 0))
    n = 0
    maxima = dict(transport=0., trace=0., hermiticity=0., purity=0., distance=0., echo=0.,
                  leakage_excess=0., minimum_eigenvalue=0.)
    eligible = {x: 0 for x in ("a", "b", *AGREEMENTS)}
    for setting in settings():
        aux, copied, mode, g, t = setting
        for symbol in SOURCES:
            n += 1
            baseline = case(symbol, *setting, None, "physical")
            for ref, fam in product(REFS, FAMILIES):
                detail = case(symbol, *setting, ref, fam)
                for k, err in (
                    ("trace", abs(detail["trace"]-1)),
                    ("hermiticity", detail["hermiticity"]),
                    ("purity", abs(detail["purity"]-detail["purity_initial"])),
                    ("distance", abs(detail["distance"]-detail["distance_initial"])),
                    ("echo", max(abs(detail["echo_x"]-detail["echo_target"]), detail["echo_state_error"])),
                ):
                    maxima[k] = max(maxima[k], err)
                maxima["minimum_eigenvalue"] = min(maxima["minimum_eigenvalue"], detail["min_eigenvalue"])
                if fam == "physical":
                    errors = [abs(detail["agree"][x]-baseline["agree"][x]) for x in AGREEMENTS]
                    errors += [abs(detail[x]-baseline[x]) for x in
                               ("purity", "distance", "inv_coherence", "echo_coherence")]
                    errors += [abs(detail["decode"][r]-baseline["decode"][r])
                               for r in "ab" if symbol != "+"]
                    errors += [abs(detail["channel"][r][k]-baseline["channel"][r][k])
                               for r, k in product("ab", ("tv", "mean", "optimal"))]
                    maxima["transport"] = max(maxima["transport"], *errors)
                    for observable in eligible:
                        result = detail["leak_"+observable]
                        if result["applicable"]:
                            eligible[observable] += 1
                            maxima["leakage_excess"] = max(maxima["leakage_excess"], result["failure"]-result["bound"])
                            assert result["status"] == "pass"
                    if g == 0 and copied:
                        assert all(abs(detail["channel"][r]["tv"]-1) <= 1e-10 for r in "ab")
                        if symbol != "+":
                            assert all(abs(detail["decode"][r]-1) <= 1e-10 for r in "ab")
                if t == 0:
                    assert abs(detail["inv_x"]-detail["echo_target"]) <= 1e-10
                if g == 0 and not copied:
                    assert abs(detail["agree"]["ab"]-1) <= 1e-10
                    if fam == "physical":
                        assert all(detail["channel"][r]["tv"] <= 1e-10 for r in "ab")
    assert n == 576
    for k in ("transport", "purity", "distance", "echo", "leakage_excess"):
        assert maxima[k] <= 1e-10, (k, maxima[k])
    for k in ("trace", "hermiticity"):
        assert maxima[k] <= 1e-12
    assert maxima["minimum_eigenvalue"] >= -1e-12
    print(f"B independent grid: {n} physical cases, {n*10} views and 60 calibrations.")
    print("Maximum errors:", maxima)
    print("Eligible physical leakage checks:", eligible)


if __name__ == "__main__":
    selfcheck()
