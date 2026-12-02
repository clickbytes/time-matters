import numpy as np
import pytest

from hrcm.trace_clocks import read_order, simulate_pairs


def _pairs(schedule):
    return simulate_pairs(np.random.default_rng(814), 64, 250, schedule)


def test_persistent_markers_identify_order_in_shuffled_pairs():
    first, second, swapped = _pairs([(16, 1)])
    observed = read_order(first, second)
    clear = observed != 0
    np.testing.assert_array_equal(observed[clear], np.where(swapped[clear], -1, 1))
    with pytest.raises(ValueError):
        read_order(np.array([[[1]]]), np.array([[[2]]]))


def test_equal_first_channel_and_unobservable_pause():
    base = _pairs([(16, 1)])
    fast = _pairs([(8, 2)])
    for a, b in zip(base[:2], fast[:2]):
        np.testing.assert_array_equal(a[:, 0], b[:, 0])
    active = _pairs([(8, 1), (8, 2)])
    paused = _pairs([(8, 1), (12, 0), (8, 2)])
    for a, b in zip(active, paused):
        np.testing.assert_array_equal(a, b)

