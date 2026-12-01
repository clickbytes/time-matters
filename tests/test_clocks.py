"""Clock network of HRCM 0.3."""

import numpy as np
import pytest

from hrcm import clocks

DELTAS = [1.0, 1.3, 1.7]
COUPLINGS = {(0, 1): 0.12, (1, 2): 0.08}
OMEGA = 0.02
J0 = 0.12


@pytest.fixture(scope="module")
def energies():
    return clocks.network_energies(DELTAS, COUPLINGS)


def test_energies_are_multiples_of_omega(energies):
    q = energies / OMEGA
    assert np.allclose(q, np.rint(q), atol=1e-9)
    assert sorted(np.rint(q).astype(int)) == [0, 50, 65, 85, 109, 135, 146, 190]


def test_history_state_satisfies_constraint(energies):
    history, e_total = clocks.history_state(energies, clocks.plus_state(3), OMEGA, d=256)
    assert e_total == pytest.approx(3.8)
    assert clocks.constraint_residual(history, energies, OMEGA, e_total) < 1e-13
    assert np.allclose(clocks.network_marginal(history), np.eye(8) / 8)


def test_conditional_states_reproduce_schroedinger_evolution(energies):
    psi0 = clocks.plus_state(3)
    d = 256
    history, e_total = clocks.history_state(energies, psi0, OMEGA, d=d)
    worst = 1.0
    for k in range(d):
        t = clocks.reading_time(k, d, OMEGA)
        chi = clocks.conditional_state(history, k)
        assert np.vdot(chi, chi).real / d == pytest.approx(1 / 256)
        assert np.allclose(chi, np.exp(1j * e_total * t) * clocks.evolve(energies, psi0, t), atol=1e-12)
        worst = min(worst, clocks.fidelity(chi, clocks.evolve(energies, psi0, t)))
    assert worst > 1 - 1e-12
    assert clocks.reading_time(d, d, OMEGA) == pytest.approx(100 * np.pi)


def test_reference_clock_too_small_is_rejected(energies):
    with pytest.raises(ValueError):
        clocks.history_state(energies, clocks.plus_state(3), OMEGA, d=100)
    with pytest.raises(ValueError):
        clocks.history_state(energies, clocks.plus_state(3), 0.03)


def test_conditional_rate_of_clock_zero():
    mean, sigma = clocks.clock_frequency_moments(DELTAS, COUPLINGS, clocks.plus_state(3), 0)
    assert mean == pytest.approx(0.94)
    assert sigma == pytest.approx(0.06)


@pytest.mark.parametrize(
    "t, v0, v1, v2, s0",
    [
        (0, 1, 1, 1, 0),
        (10, 0.8253, 0.7602, 0.9211, 0.4275),
        (20, 0.3624, 0.2525, 0.6967, 0.9031),
        (26.1799, 0, 0, 0.5, 1),
        (52.3599, 1, 0.5, 0.5, 0),
    ],
)
def test_contrast_table(energies, t, v0, v1, v2, s0):
    psi = clocks.evolve(energies, clocks.plus_state(3), t)
    got = [clocks.visibility(psi, i) for i in range(3)]
    assert got == pytest.approx([v0, v1, v2], abs=1e-4)
    assert float(clocks.clock_entropy(got[0])) == pytest.approx(s0, abs=2e-4)
    # closed form: V_i = prod_j |cos(J_ij t / 2)|
    assert got[1] == pytest.approx(abs(np.cos(0.06 * t) * np.cos(0.04 * t)), abs=1e-12)


@pytest.mark.parametrize(
    "n, sigma, contrast",
    [(1, 0.06, 0.362358), (16, 0.015, 0.955957), (256, 0.00375, 0.997191), (1024, 0.001875, 0.999297)],
)
def test_many_independent_sources(n, sigma, contrast):
    assert clocks.rate_sigma_independent(J0, n) == pytest.approx(sigma)
    assert clocks.visibility_independent(J0, n, 20) == pytest.approx(contrast, abs=2e-6)


@pytest.mark.parametrize("n", [1, 3, 6])
def test_independent_sources_brute_force(n):
    deltas = [1.0] + [0.0] * n
    couplings = {(0, j): J0 / n for j in range(1, n + 1)}
    energies = clocks.network_energies(deltas, couplings)
    psi0 = clocks.plus_state(n + 1)
    mean, sigma = clocks.clock_frequency_moments(deltas, couplings, psi0, 0)
    assert mean == pytest.approx(1 - J0 / 2)
    assert sigma == pytest.approx(clocks.rate_sigma_independent(J0, n))
    for t in (5.0, 20.0, 47.0):
        v = clocks.visibility(clocks.evolve(energies, psi0, t), 0)
        assert v == pytest.approx(clocks.visibility_independent(J0, n, t), abs=1e-12)


@pytest.mark.parametrize("n", [2, 5, 8])
def test_ghz_sources_do_not_average_out(n):
    deltas = [1.0] + [0.0] * n
    couplings = {(0, j): J0 / n for j in range(1, n + 1)}
    energies = clocks.network_energies(deltas, couplings)
    ghz = np.zeros(2**n, dtype=complex)
    ghz[0] = ghz[-1] = 2**-0.5
    psi0 = np.kron(clocks.plus_state(1), ghz)
    _, sigma = clocks.clock_frequency_moments(deltas, couplings, psi0, 0)
    assert sigma == pytest.approx(0.06)
    for t in (5.0, 20.0, 47.0):
        v = clocks.visibility(clocks.evolve(energies, psi0, t), 0)
        assert v == pytest.approx(clocks.visibility_ghz(J0, t), abs=1e-12)
        assert v == pytest.approx(abs(np.cos(0.06 * t)), abs=1e-12)


def test_dilation_is_universal_exactly_for_energy_energy_coupling():
    """D5-012: two different clocks at one place shift by the same fraction iff J_ij = kappa_j gap_i h_j."""
    source_gaps = np.array([0.7, 1.1, 1.9])
    kappa = np.array([0.02, 0.05, 0.03])
    sources = clocks.occupations(3)  # every configuration of the three sources

    def fractional_shifts(gap, couplings_to_sources):
        return sources @ couplings_to_sources / gap

    clock_gaps = (1.0, 2.5)
    # energy-energy coupling: J_ij proportional to the gap of the clock and to the gap of the source
    universal = [fractional_shifts(g, kappa * g * source_gaps) for g in clock_gaps]
    assert universal[0] == pytest.approx(universal[1])
    assert universal[0] == pytest.approx(sources @ (kappa * source_gaps))
    # a coupling that ignores the gap of the clock dilates the two clocks differently
    other = [fractional_shifts(g, kappa * source_gaps) for g in clock_gaps]
    assert not np.allclose(other[0], other[1])
    assert other[0] == pytest.approx(2.5 * other[1])


def test_dephasing_does_not_prove_entanglement():
    """Clock A sees the same contrast whether B is in |+> (entangling) or in I/2 (separable)."""
    j = 0.12
    energies = clocks.network_energies([1.0, 1.3], {(0, 1): j})
    for t in (3.0, 11.0, np.pi / j):
        pure = clocks.evolve(energies, clocks.plus_state(2), t)
        branches = []
        for b_level in (0, 1):
            b_state = np.zeros(2)
            b_state[b_level] = 1
            psi = clocks.evolve(energies, np.kron(clocks.plus_state(1), b_state), t)
            branches.append(clocks.reduced_clock(psi, 0))
        mixed_contrast = 2 * abs((0.5 * (branches[0] + branches[1]))[0, 1])
        assert clocks.visibility(pure, 0) == pytest.approx(mixed_contrast, abs=1e-12)
        assert mixed_contrast == pytest.approx(
            clocks.visibility_from_shifts([0.0, -j], [0.5, 0.5], t), abs=1e-12
        )
    # at J t = pi the pure state is maximally entangled, the mixture never is
    assert float(clocks.clock_entropy(clocks.visibility(pure, 0))) == pytest.approx(1.0)
