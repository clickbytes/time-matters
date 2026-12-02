import numpy as np

from hrcm.gradient_walk import archive_controls, walk


def test_archive_phase_acceleration_and_gapless_control():
    archive = archive_controls()
    assert archive["limit"] == .28125
    np.testing.assert_allclose(archive["rows"][0][-1], .28126175, atol=1e-8)
    gapless = walk(0., 128)
    assert gapless["ballistic_error"] < 1e-10 and gapless["maximum_phase"] == 0


def test_field_response_converges_towards_the_ray():
    for q in (.2, .4):
        small, large = (walk(q, scale) for scale in (128,512))
        assert abs(large["packet_early_acceleration"]/large["ray_early_acceleration"]-1) < .01
        assert large["maximum_phase_error_per_step"] < small["maximum_phase_error_per_step"]/3
        assert large["norm_error"] < 1e-11
        uniform = walk(q, 128, 0.)
        assert abs(uniform["end_centre"]) < 1e-10
