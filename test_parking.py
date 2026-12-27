from parking import parking_fee, is_valid_code


def test_free_hours_175():
    assert parking_fee(0) == 0
    assert parking_fee(2) == 0


def test_parking_fee_175():
    assert parking_fee(3) == 5
    assert parking_fee(6) == 20
    assert parking_fee(7) == 25
    assert parking_fee(8) == 25


def test_valid_code_175():
    assert is_valid_code("123456789") is True
    assert is_valid_code("1234567890123") is True


def test_invalid_code_175():
    assert is_valid_code("12345678") is False
    assert is_valid_code("12345678901234") is False
    assert is_valid_code("123 56789") is False