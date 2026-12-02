from hrcm.flight_dilation import study


def test_primary_flight_screen_requires_matched_speed_and_more_precision():
    got = study()
    p, m = got["rows"]
    assert 17.4 < got["pion_attenuation_length_m"][0] < 17.5
    assert m["beta"]-p["beta"] > .08
    assert 3e-18 < m["spacing_m"] < 5e-18
    assert 2e-7 < m["lithium_allowed_rate_magnitude"][1] < 3e-7
    assert got["joint_precision_screen"] > 1e4 * max(m["lithium_allowed_rate_magnitude"])
