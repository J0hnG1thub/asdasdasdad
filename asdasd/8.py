matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

try:
    print("Исходная матрица:")
    for row in matrix:
        print(row)

    row = int(input("Введите номер строки (0-2): "))
    col = int(input("Введите номер столбца (0-2): "))

    value = input("Введите новое значение: ")

    if not value.isdigit():
        raise TypeError("Новое значение должно быть целым числом!")

    if row < 0 or row >= len(matrix):
        raise IndexError("Такой строки не существует!")

    if col < 0 or col >= len(matrix[row]):
        raise IndexError("Такого столбца не существует!")

    matrix[row][col] = int(value)

    print("\nИзменённая матрица:")
    for row in matrix:
        print(row)

except ValueError:
    print("Ошибка: индексы должны быть целыми числами!")

except IndexError as e:
    print("Ошибка:", e)

except TypeError as e:
    print("Ошибка:", e)
