import pytest

from calculator import calculate


@pytest.mark.parametrize("a,b,operation,expected", [
    (2, 3, "+", 5), (2, 3, "-", -1), (2, 3, "*", 6), (6, 3, "/", 2),
    (0, 0, "+", 0), (-2, 3, "+", 1), (-2, -3, "*", 6),
    (0.1, 0.2, "+", 0.3), (1, 3, "/", 1 / 3), (0, 2, "/", 0),
    (1e100, 1e100, "*", 1e200), (5, 0, "*", 0),
])
def test_operations(a, b, operation, expected):
    assert calculate(a, b, operation) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,operation,error", [
    (1, 0, "/", ZeroDivisionError), (0, 0, "/", ZeroDivisionError),
    (1, 2, "%", ValueError), ("2", 3, "+", TypeError),
    (2, None, "+", TypeError), (True, 1, "+", TypeError),
    (1, False, "+", TypeError), (float("nan"), 1, "+", ValueError),
    (1, float("inf"), "+", ValueError),
    (1e308, 1e308, "*", OverflowError),
])
def test_invalid_inputs(a, b, operation, error):
    with pytest.raises(error):
        calculate(a, b, operation)
