"""Computational backend for the HRCM research programme.

The model modules implement the archive controls and subsequent research
iterations. Each states its assumptions and is paired with regression tests.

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
survival  : gap-coupled quantum walks and parent-sector survival (D1)
spectroscopy : resolved-mode spacings and parent weights (D1)
dilation  : limiting speed of the walk and the family spanned by its two couplings (D1)
histories : what the set of states of a history fixes without a time variable (D1)
stationary : stationary states of the walk on a line and decay along position (D1)
binding   : the rate of a carried process as an expectation on the direction register (D1)
inertia   : the rate of a carried process against the inertia of its internal energy (D1)
common_time : a common time as rank one of the matrix of rates of the walk (D1)
dispersion : a common time for all rest phases as a condition on the dispersion; the split-step walk (D1)
conformal : change of units and what it cannot remove (D3)
archive_checks : exact results reported in archive 0.36-0.67, recomputed from their definitions

The package version equals the hypothesis version (see WORKFLOW.md).
"""

__version__ = "0.10.60"
