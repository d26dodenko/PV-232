"""Простой калькулятор с проверкой входных данных."""
def calculate(a: float, b: float, operation: str) -> float:
    """Выполняет арифметическую операцию.

    Поддерживаемые операции: +, -, *, /.
    """
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b
    else:
        raise ValueError(f"Неизвестная операция: {operation}")

def classify_number(x: float) -> str:
    """Возвращает словесную классификацию числа."""
    if x > 0:
        return "Positive"
    elif x == 0:
        return "Zero"
    else:
        return "Negative"