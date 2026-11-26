try:
    a = input("Введите несколько чисел:").strip()
    if not a:
        raise ValueError("Пустой ввод!")
    numbers = [float(item) for item in a.split()]
    f = sum(numbers) / len(numbers)
except ValueError as e:
    print("Текст не допустим!", e)
except ZeroDivisionError:
    print("Невозможно вычислить среднее")
except Exception as e:
    print("Что-то пошло не так", e)
else:
    print("Список чисел:", numbers)
    print("Среднее значение:", f)
