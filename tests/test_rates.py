from rates import price


def test_a_parcel_to_the_north():
    assert price(3, "north") == 19.5


def test_a_parcel_to_the_south():
    assert price(3, "south") == 22.5


def test_a_heavy_parcel():
    assert price(20, "north") == 72
