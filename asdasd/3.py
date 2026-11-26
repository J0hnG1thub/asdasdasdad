filename = "f.txt"
total_sum = 0
try:
    with open(filename, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            clean_line = line.strip()

            if not clean_line:
                continue

            try:
                number = float(clean_line)
                total_sum += number
            except ValueError:
                print(f"Ошибка данных в строке №{line_number}: невозможно преобразовать '{clean_line}' в число.")
                break
        else:
            print("Сумма чисел:", total_sum)
except FileNotFoundError:
    print(f"Ошибка: файл '{filename}' не найден.")
except PermissionError:
    print("Ошибка: нет прав доступа для чтения файла")
except Exception as e:
    print("Что-то пошло не так", e)