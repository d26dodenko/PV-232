import pytest

from calculator.calculator import calculate, classify_number

@pytest.mark.parametrize(
    "a,b,operation,expected",
    [
        (7, 3, "+", 10),
        (7, 3, "-", 4),
        (7, 3, "*", 21),
        (8, 2, "/", 4),
        (-5, 2, "+", -3),
        (2.5, 2, "*", 5.0),
    ],
)
def test_calculate_valid_operations(a, b, operation, expected):
    assert calculate(a, b, operation) == expected

def test_division_by_zero():
    with pytest.raises(ZeroDivisionError, match="Деление на ноль"):
        calculate(5, 0, "/")

def test_unknown_operation():
    with pytest.raises(ValueError, match="Неизвестная операция"):
        calculate(2, 3, "%")

@pytest.mark.parametrize(
    "number,expected",
    [(10, "Positive"), (0, "Zero"), (-4, "Negative")],
)

def test_classify_number(number, expected):
    assert classify_number(number) == expected