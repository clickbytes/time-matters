import numpy as np
import pytest

from hrcm.boson_probes import ground_point


@pytest.mark.parametrize("m", [0, 1, 5, 6, 11])
def test_free_ring(m):
    k = 2*np.pi*m/12
    point = ground_point(12, 1, 4, m)
    np.testing.assert_allclose([point.energy, point.cos1, point.cos2, point.velocity],
                               [-2*np.cos(k), np.cos(k), np.cos(2*k), 2*np.sin(k)],
                               atol=1e-12)


def test_dimer_and_weak_probe():
    L, U, m = 24, 4., 3
    k = 2*np.pi*m/L
    point = ground_point(L, 2, U, m)
    assert point.energy == pytest.approx(-np.sqrt(U**2 + (4*np.cos(k/2))**2), abs=1e-8)
    eps = 1e-5
    for j, expectation in enumerate([point.cos1, point.cos2]):
        perturbation = eps*np.eye(2)[j]
        plus = ground_point(L, 2, U, m, probe=perturbation).energy
        minus = ground_point(L, 2, U, m, probe=-perturbation).energy
        assert (plus-minus)/(2*eps) == pytest.approx(expectation, abs=1e-8)
    assert point.residual < 1e-10

