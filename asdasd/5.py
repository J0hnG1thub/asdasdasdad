try:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))

    op = input("Введите операцию (+, -, *, /, //, %, **): ")

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        result = a / b
    elif op == "//":
        result = a // b
    elif op == "%":
        result = a % b
    elif op == "**":
        result = a ** b
    else:
        raise ValueError("Неизвестная операция!")

    if abs(result) > 1e100:
        raise OverflowError("Получен слишком большой результат!")

    print("Результат:", result)

except ValueError as e:
    print("Ошибка:", e)

except ZeroDivisionError:
    print("Ошибка: деление на ноль!")

except OverflowError:
    print("Ошибка: слишком большой результат!")

except OverflowError:
    print("Ошибка: переполнение числа!")
