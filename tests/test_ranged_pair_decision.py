import math

import pytest

from hrcm.ranged_pair_decision import continuum_offset, convergence_order, discrete_agreement


def test_frozen_intervals_require_two_consistent_resolved_ratios():
    assert convergence_order([.04, .02, .01], [1e-7]*3)["order"] == "first order"
    assert convergence_order([-.16, -.04, -.01], [1e-7]*3)["order"] == "second order"
    assert convergence_order([.08, .04, .01], [1e-7]*3)["order"] == "unresolved"
    assert convergence_order([.04, -.02, .01], [1e-7]*3)["order"] == "unresolved"


def test_precision_and_interval_edges_cannot_be_ignored():
    assert convergence_order([4e-7, 2e-7, 1e-7], [1e-7]*3)["order"] == "unresolved"
    # Central estimates have order one, but their uncertainty intervals fail.
    assert convergence_order([.04, .02, .01], [.005, .002, .001])["order"] == "unresolved"
    assert convergence_order([.04, .02, .01], [0, math.nan, 0])["order"] == "unresolved"
    with pytest.raises(ValueError):
        convergence_order([.04, .02], [0, 0])


def test_nonunit_continuum_requires_independent_evidence_and_never_proves_equality():
    assert continuum_offset(.99, 1e-8, True)[0] == "nonunit continuum factor"
    assert continuum_offset(.99, 1e-8, False)[0] == "unresolved"
    assert continuum_offset(.99, 2e-7, True)[0] == "unresolved"
    assert continuum_offset(1., 1e-8, True)[0] == "unresolved"
    assert continuum_offset(math.nan, 0, True)[0] == "unresolved"


def test_discrete_agreement_checks_physical_energy_and_q_separately():
    assert discrete_agreement(.99, .99+1e-7, .59, .59+1e-9)
    assert not discrete_agreement(.99, .99+3e-7, .59, .59)
    assert not discrete_agreement(.99, .99, .59, .59+2e-8)
    assert not discrete_agreement(.99, math.nan, .59, .59)
