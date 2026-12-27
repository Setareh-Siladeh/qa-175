from parking import member_discount


def test_discount_below_limit():
    assert member_discount(5) == 0


def test_discount_at_limit():
    assert member_discount(6) == 10


def test_discount_above_limit():
    assert member_discount(7) == 10


def test_discount_zero_visits():
    assert member_discount(0) == 0