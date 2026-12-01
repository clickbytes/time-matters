"""Computational backend for the HRCM research programme.

Every module implements a concrete control model from the HRCM 0.1-0.8 archive.
None of them is "the theory": each states what it assumes, and the test suite
pins the numbers reported in the archive.

Modules
-------
reference : standard-physics target values (GR, Newtonian limit, Compton frequency)
clocks    : networks of two-level clocks, Page-Wootters history states (0.3)
jacobi    : timeless Jacobi dynamics, coupled state/binding pair (0.5, 0.7)
lattice   : lattice Green's functions, dispersion, radial Poisson control (0.3, 0.5, 0.7)
graphs    : degree-6 graph families, distances, short cycles, graph Poisson (0.6, 0.7)
symbolic  : sympy derivations (static vacuum equations, photon sphere, boosts)
registry  : the registry of claims in registry/*.toml
readings  : which degrees of freedom of a clock network are "the clocks" (D5)
subclocks : the duration a subsystem reads from its own path (D1)
conformal : change of units and what it cannot remove (D3)

The package version equals the hypothesis version (see WORKFLOW.md).
"""

__version__ = "0.10.0"
