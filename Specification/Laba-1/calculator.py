"""Небольшой учебный калькулятор."""


def calculate(a: float, b: float, operation: str) -> float:
    """Выполняет одну из четырёх арифметических операций."""
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b
    raise ValueError(f"Неизвестная операция: {operation}")


def classify_number(value: float) -> str:
    """Классифицирует число по знаку."""
    if value > 0:
        return "Positive"
    if value == 0:
        return "Zero"
    return "Negative"
