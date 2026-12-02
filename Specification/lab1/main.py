from calculator.calculator import calculate

def main():
    print("Калькулятор: введите два числа и операцию (+, -, *, /)")
    try:
        a = float(input("Первое число: "))
        operation = input("Операция: ").strip()
        b = float(input("Второе число: "))
        print("Результат:", calculate(a, b, operation))
    except (ValueError, ZeroDivisionError) as error:
        print("Ошибка:", error)

if __name__ == "__main__":
    main()
