"""D1-073: distinguishable walkers with a contact phase on the even separation sector."""

import json

import numpy as np
from scipy.linalg import schur

from .dispersion import X, coin

SPEED = np.array([1., 0, 0, -1.])
RELATIVE = (0, 1, -1, 0)
INTERNAL = (np.kron(X, np.eye(2)) + np.kron(np.eye(2), X))/2
PHASES = (-np.pi/2, -np.pi/3, 0., np.pi/3, np.pi/2)
MOMENTA = np.linspace(0, .6, 13)
SIZES = (16, 32, 64)


def operator(size, k, gaps, contact):
    free = np.kron(coin(gaps[0]), coin(gaps[1]))
    u = np.zeros((4*size, 4*size), dtype=complex)
    sites = np.arange(size)
    for spin, (speed, relative) in enumerate(zip(SPEED, RELATIVE, strict=True)):
        rows = (sites+relative) % size
        indices = 4*rows+spin
        factors = np.exp(-1j*(k*speed + contact*(rows == 0)))
        for col in range(4):
            u[indices, 4*sites+col] = factors*free[spin, col]
    return u


def continuum(k, gaps, samples=4096):
    p = 2*np.pi*np.arange(samples)/samples
    w1 = np.arccos(np.cos((k+p)/2)*np.cos(gaps[0]))
    w2 = np.arccos(np.cos((k-p)/2)*np.cos(gaps[1]))
    return np.exp(-1j*np.concatenate((w1+w2, w1-w2, w2-w1, -w1-w2)))


def predict(gap, v):
    limit = abs(np.cos(gap))
    return float(np.sqrt(1-(v/limit)**2)) if abs(v) < limit else None


def velocity_prediction(k, gap):
    return float(np.sin(k)*np.cos(gap)/np.hypot(np.sin(k), np.cos(k)*np.sin(gap)))


def trace_band(size, gaps, contact, momenta=MOMENTA):
    prev = None
    result = []
    for k in momenta:
        form, vectors = schur(operator(size, k, gaps, contact), output="complex")
        eig = form.diagonal()
        spectrum = continuum(k, gaps)
        # Bound continuum distance by sampling and the unit relative-speed norm.
        separation = np.abs(eig[:, None]-spectrum).min(axis=1)-np.pi/4096
        at_contact = np.sum(abs(vectors[:4])**2, axis=0)
        if prev is None:
            eligible = separation > 0
            if not np.any(eligible):
                return []
            # Select the isolated eigenstate most concentrated at contact at rest.
            pick = np.argmax(np.where(eligible, at_contact, -1.))
            rest = abs(np.angle(eig[pick]))
        else:
            pick = np.argmax(abs(prev.conj() @ vectors))
        prev = vectors[:, pick]
        psi = prev.reshape(size, 4)
        # Cut the relative ring opposite the defect. Across the two cut edges
        # the infinite-walk residual is at most twice the edge input norm.
        tail = 2*np.linalg.norm(psi[[size//2-1, size//2]])
        v = float(np.sum(abs(psi)**2*SPEED))
        omega = float(-np.angle(eig[pick]))
        rate = float(np.sign(omega)*np.einsum("ni,ij,nj->", psi.conj(), INTERNAL, psi).real)
        rest_rate = rate if not result else result[0]["rate"]
        result.append(dict(k=float(k), phase=omega, velocity=v, rate=rate,
                           normalized_rate=rate/rest_rate if abs(rest_rate) > 1e-10 else None,
                           sum_prediction=predict(sum(gaps), v), bound_prediction=predict(rest, v),
                           sum_velocity=np.sign(omega)*velocity_prediction(k, sum(gaps)),
                           bound_velocity=np.sign(omega)*velocity_prediction(k, rest),
                           contact=float(at_contact[pick]), cut_residual=float(tail),
                           isolation_lower=float(separation[pick]-tail)))
    return result


def experiment():
    rows = []
    for gaps in ((.2, .2), (.2, .4)):
        for contact in PHASES:
            results = {str(size): trace_band(size, gaps, contact) for size in SIZES}
            rows.append(dict(rest_phases=gaps, contact=contact, rings=results))
    for row in rows:
        contact = row["contact"]
        if contact > 0:
            dense = trace_band(SIZES[-1], row["rest_phases"], contact, np.linspace(0, .6, 121))
            row["refined_isolation"] = [{k: r[k] for k in ("k", "isolation_lower", "cut_residual")} for r in dense]
            row["connected_isolation_radius"] = connected_radius(dense)
    for row in rows:
        if row["contact"] < 0:
            # Conjugation, a Z on each coin, and reflection with both
            # directions reversed give the opposite contact phase at fixed K.
            row["connected_isolation_radius"] = next(r["connected_isolation_radius"] for r in rows
                if r["rest_phases"] == row["rest_phases"] and r["contact"] == -row["contact"])
    return rows


def connected_radius(rows):
    """Union the open K-neighborhoods with a certified discrete spectrum."""
    intervals = sorted((r["k"]-r["isolation_lower"]/2, r["k"]+r["isolation_lower"]/2)
                       for r in rows if r["isolation_lower"] > 0)
    endpoint = 0.
    for left, right in intervals:
        if left > endpoint:
            break
        endpoint = max(endpoint, right)
    return min(.6, endpoint)


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2))
