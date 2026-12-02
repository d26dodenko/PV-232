import pytest

from delivery import calculate_delivery_cost


@pytest.mark.parametrize(
    "amount,distance,premium,expected",
    [
        pytest.param(0, 0, False, 200, id="TC01-zero-inputs"),
        pytest.param(1000, 3, False, 200, id="TC02-short"),
        pytest.param(1000, 4.99, False, 200, id="TC03-before-5"),
        pytest.param(1000, 5, False, 200, id="TC04-at-5"),
        pytest.param(1000, 5.01, False, 500, id="TC05-after-5"),
        pytest.param(1000, 10, False, 500, id="TC06-middle"),
        pytest.param(1000, 19.99, False, 500, id="TC07-before-20"),
        pytest.param(1000, 20, False, 500, id="TC08-at-20"),
        pytest.param(1000, 20.01, False, 500.3, id="TC09-after-20"),
        pytest.param(1000, 30, False, 800, id="TC10-long"),
        pytest.param(4999.99, 10, False, 500, id="TC11-before-5000"),
        pytest.param(5000, 10, False, 0, id="TC12-at-5000"),
        pytest.param(5000.01, 30, False, 0, id="TC13-after-5000"),
        pytest.param(1000, 5, True, 100, id="TC14-premium-short"),
        pytest.param(1000, 10, True, 250, id="TC15-premium-middle"),
        pytest.param(1000, 30, True, 400, id="TC16-premium-long"),
        pytest.param(5000, 30, True, 0, id="TC17-premium-free"),
    ],
)
def test_delivery_cost(amount, distance, premium, expected):
    assert calculate_delivery_cost(amount, distance, premium) == pytest.approx(expected)


@pytest.mark.parametrize(
    "amount,distance,message",
    [
        pytest.param(-0.01, 10, "order_amount must be >= 0", id="TC18-negative-amount"),
        pytest.param(1000, -0.01, "distance_km must be >= 0", id="TC19-negative-distance"),
        pytest.param(5000, -1, "distance_km must be >= 0", id="TC20-free-invalid-distance"),
        pytest.param(-1, -1, "order_amount must be >= 0", id="TC21-both-negative"),
    ],
)
def test_invalid_inputs(amount, distance, message):
    with pytest.raises(ValueError) as error:
        calculate_delivery_cost(amount, distance, False)
    assert str(error.value) == message
