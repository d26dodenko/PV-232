"""Учебный калькулятор конечных вещественных чисел."""
import math


def calculate(a: float, b: float, operation: str) -> float:
    """Вернуть результат; отклонить недопустимые входы и переполнение."""
    for value in (a, b):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Operands must be numbers")
        if not math.isfinite(value):
            raise ValueError("Operands must be finite")
    if operation == "+":
        result = a + b
    elif operation == "-":
        result = a - b
    elif operation == "*":
        result = a * b
    elif operation == "/":
        if b == 0:
            raise ZeroDivisionError("Division by zero")
        result = a / b
    else:
        raise ValueError("Unknown operation")
    if not math.isfinite(result):
        raise OverflowError("Result must be finite")
    return result
