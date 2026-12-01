"""Regular-lattice controls: Green's functions, dispersion, radial Poisson (HRCM 0.3, 0.5, 0.7).

The lattices are deliberate controls with the dimension put in by hand. They
show what a local balance rule yields once a geometry is given; they do not
derive the geometry.
"""

import numpy as np
from scipy.linalg import solve_banded


def periodic_green_axis(size, dim):
    """Potential u(x, 0, ..., 0), x = 0..size-1, of a compensated point source.

    Solves  sum_{j~i} (u_i - u_j) = delta_{i,0} - 1/size^dim  on the periodic
    hypercubic lattice in the zero-mean gauge. The uniform background removes
    the zero mode that otherwise makes a net source inconsistent on a closed
    graph (HRCM 0.3, section 6).
    """
    k = 2 * np.pi * np.arange(size) / size
    lam1 = 2 - 2 * np.cos(k)
    lam = lam1.reshape((size,) + (1,) * (dim - 1))
    for axis in range(1, dim):
        shape = [1] * dim
        shape[axis] = size
        lam = lam + lam1.reshape(shape)
    inv = np.zeros_like(lam)
    np.divide(1.0, lam, out=inv, where=lam > 0)
    weight = inv.reshape(size, -1).sum(axis=1)
    return np.cos(np.outer(np.arange(size), k)) @ weight / size**dim


def central_gradient(u, r):
    """Field strength -du/dr at distance r along the axis, by central difference."""
    n = len(u)
    return (u[(r - 1) % n] - u[(r + 1) % n]) / 2


def decay_exponent(g1, g2, r1, r2):
    """p in g ~ r^-p fitted through two points."""
    return -np.log(g2 / g1) / np.log(r2 / r1)


def dispersion(k, kappa=1.0, mu=1.0, omega0=0.0, a=1.0):
    """omega(k) of the wave equation on a hypercubic lattice; k has shape (..., dim)."""
    k = np.asarray(k, dtype=float)
    return np.sqrt(omega0**2 + 4 * kappa / mu * np.sum(np.sin(k * a / 2) ** 2, axis=-1))


def propagation_speed(kappa, mu, a=1.0):
    """Long-wavelength speed c0 = a sqrt(kappa / mu)."""
    return a * np.sqrt(kappa / mu)


def phase_velocity_anisotropy(q, dim=3):
    """Relative excess of the phase velocity along the body diagonal over an axis at |k| a = q."""
    axis = np.zeros(dim)
    axis[0] = q
    diagonal = np.full(dim, q / np.sqrt(dim))
    return dispersion(diagonal) / dispersion(axis) - 1


def uniform_ball_exact(x):
    """Potential of a uniform ball of radius 1 in units of GM/a: (x^2 - 3)/2 inside, -1/x outside."""
    x = np.asarray(x, dtype=float)
    return np.where(x < 1, (x**2 - 3) / 2, -1 / np.maximum(x, 1e-300))


def uniform_ball_shells(cells, outer=10.0):
    """Finite-volume solution on `cells` concentric shells out to x = `outer`.

    Graph Laplacian with weights (contact area) / (centre distance), the
    discretisation of the functional F[N] in HRCM 0.3, section 6. The exact
    exterior value is imposed at the outer face. Returns (cell centres, psi).
    """
    h = outer / cells
    faces = np.arange(cells + 1) * h
    centres = (np.arange(cells) + 0.5) * h
    source = np.clip(faces[1:], 0, 1) ** 3 - np.clip(faces[:-1], 0, 1) ** 3
    w = faces[1:-1] ** 2 / h
    w_outer = outer**2 / (h / 2)
    diag = np.zeros(cells)
    diag[:-1] -= w
    diag[1:] -= w
    diag[-1] -= w_outer
    rhs = source.copy()
    rhs[-1] += w_outer / outer
    banded = np.zeros((3, cells))
    banded[0, 1:] = w
    banded[1] = diag
    banded[2, :-1] = w
    return centres, solve_banded((1, 1), banded, rhs)
