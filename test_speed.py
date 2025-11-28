from speed import get_speed_info   # change 'speed' to your filename

def test_speed():
    result = get_speed_info(100, 10)
    assert "Speed: 10.0" in result


def test_zero_time():
    result = get_speed_info(50, 0)
    assert result == "Error: Time cannot be zero."