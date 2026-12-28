import pytest
from discount import apply_discount

@pytest.mark.parametrize("price, percent, expected", [
    (100, 0, 100),
    (100, 50, 50),
    (100, 100, 0),
    (50, 25, 37.5),
    (80, 10, 72),
])
def test_discount_calculation(price, percent, expected):
    assert apply_discount(price, percent) == expected