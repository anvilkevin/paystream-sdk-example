from paystream_example import Settlement


def test_fee():
    assert Settlement("k").amount_after_fee(100.0) == 99.75
