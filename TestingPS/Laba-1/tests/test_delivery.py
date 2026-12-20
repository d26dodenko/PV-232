import pytest

from delivery import calculate_delivery_cost


@pytest.mark.parametrize(
    "amount,distance,expected",
    [
        (5000, 10, 0.0),
        (4999.99, 10, 500.0),
        (0, 5, 200.0),
        (100, 5, 200.0),
        (100, 5.01, 500.0),
        (100, 20, 500.0),
        (100, 30, 800.0),
        (100, 0, 200.0),
        (100, 100, 2900.0),
    ],
)
def test_standard_delivery_cases(amount, distance, expected):
    assert calculate_delivery_cost(amount, distance, False) == expected


def test_premium_discount_is_applied():
    assert calculate_delivery_cost(100, 10, True) == 250.0


def test_premium_does_not_change_free_delivery():
    assert calculate_delivery_cost(5000, 30, True) == 0.0


@pytest.mark.parametrize("amount,distance", [(-0.01, 1), (100, -0.01)])
def test_negative_inputs_are_rejected(amount, distance):
    with pytest.raises(ValueError):
        calculate_delivery_cost(amount, distance, False)
