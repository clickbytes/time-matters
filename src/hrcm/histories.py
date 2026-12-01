"""Unlabelled histories of a unitary step: what a set of states fixes without a time variable.

A history is the sequence U^n psi_0. Its pile is the set of rays it visits,
with the labels n forgotten (D1-049). The functions compare the states of a
pile, find the orderings in which every step has the same size, and build
the histories of D1-007 excitations used in D1-050 and D1-051.

The step U and the tensor factors are inputs. Nothing here derives the pile
from a rule that has no succession in it.
"""

import numpy as np

from . import dilation


def transition_probabilities(states):
    """abs(<a|b>)^2 for every pair of unit vectors; the first index runs over the states."""
    flat = np.asarray(states).reshape(len(states), -1)
    return np.abs(flat.conj() @ flat.T) ** 2


def _walk(neighbours, start, second):
    visited = [start, second]
    while True:
        onward = [j for j in neighbours[visited[-1]] if j != visited[-2]]
        if not onward or onward[0] == start:
            return visited
        visited.append(onward[0])


def step_orderings(probabilities, tolerance=1e-9):
    """Orderings of a pile in which every consecutive pair has one transition probability.

    Pairs are grouped by equal probability. A group that is a single path
    through all states gives a linear ordering, listed from its lower-indexed
    end. A group that is a single cycle through all states gives a cyclic
    ordering, listed from index 0 towards its lower-indexed neighbour.
    Returns (paths, cycles); an ordering and its reverse are listed once.
    """
    matrix = np.asarray(probabilities, dtype=float)
    size = len(matrix)
    if matrix.shape != (size, size) or size < 3:
        raise ValueError("supply a square matrix for at least three states")
    rows, cols = np.triu_indices(size, 1)
    values = matrix[rows, cols]
    order = np.argsort(values, kind="stable")
    breaks = np.flatnonzero(np.diff(values[order]) > tolerance) + 1
    paths, cycles = [], []
    for group in np.split(order, breaks):
        if len(group) not in (size - 1, size):
            continue
        neighbours = [[] for _ in range(size)]
        for i, j in zip(rows[group], cols[group]):
            neighbours[i].append(int(j))
            neighbours[j].append(int(i))
        degrees = [len(found) for found in neighbours]
        if len(group) == size - 1:
            ends = [i for i, degree in enumerate(degrees) if degree == 1]
            if len(ends) != 2 or max(degrees) > 2:
                continue
            visited, target = _walk(neighbours, min(ends), neighbours[min(ends)][0]), paths
        else:
            if set(degrees) != {2}:
                continue
            visited, target = _walk(neighbours, 0, min(neighbours[0])), cycles
        if len(visited) == size:
            target.append(tuple(visited))
    return paths, cycles


def carried_history(spectrum, k, theta, steps, spinor, a=1.0, b=0.0):
    """States of one D1-007 excitation in the eigenbasis of G: shape (steps, levels, 2).

    The fibre of an eigenvalue x evolves by exp(-i b x) W(k, theta + a x) and
    starts in spinor times parent. Gap coupling is a = 1, b = 0.
    """
    steps = np.asarray(steps)
    spinor = np.asarray(spinor, dtype=complex)
    if steps.ndim != 1 or not np.issubdtype(steps.dtype, np.integer) or np.any(steps < 0):
        raise ValueError("supply a one-dimensional array of nonnegative integer steps")
    if spinor.shape != (2,) or not np.isclose(np.linalg.norm(spinor), 1, atol=1e-12, rtol=0):
        raise ValueError("supply a unit direction spinor")
    gaps = theta + a * spectrum.shifts
    axis = np.stack((np.cos(k) * np.sin(gaps), np.sin(k) * np.sin(gaps), np.sin(k) * np.cos(gaps)), axis=-1)
    length = np.linalg.norm(axis, axis=-1)
    phase = np.arctan2(length, np.cos(k) * np.cos(gaps))
    unit = np.divide(axis, length[:, None], out=np.zeros_like(axis), where=length[:, None] != 0)
    turned_spinor = np.einsum("xa,aij,j->xi", unit, dilation.PAULI, spinor)
    angle = np.multiply.outer(steps, phase)
    amplitude = (np.sqrt(spectrum.weights) * np.exp(-1j * b * np.multiply.outer(steps, spectrum.shifts)))[..., None]
    return amplitude * (np.cos(angle)[..., None] * spinor - 1j * np.sin(angle)[..., None] * turned_spinor)


def parent_return(states, spectrum):
    """Return probability of the parent for states of carried_history, summed over direction."""
    amplitude = np.einsum("x,nxs->ns", np.sqrt(spectrum.weights), states)
    return np.sum(np.abs(amplitude) ** 2, axis=-1)


def path_length(states):
    """Sum of the Fubini-Study angles arccos(abs(<a|b>)) between consecutive states."""
    flat = np.asarray(states).reshape(len(states), -1)
    steps = np.abs(np.sum(flat[:-1].conj() * flat[1:], axis=1))
    return float(np.sum(np.arccos(np.minimum(1.0, steps))))


def branch_step_angle(spectrum, k, theta, a=1.0, b=0.0):
    """Fubini-Study angle of one step when every fibre starts on its positive branch."""
    phases = b * spectrum.shifts + dilation.eigenphase(k, theta + a * spectrum.shifts)
    return float(np.arccos(min(1.0, abs(np.exp(-1j * phases) @ spectrum.weights))))
