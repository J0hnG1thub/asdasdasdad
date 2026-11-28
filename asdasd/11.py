from datetime import datetime

try:
    a = int(input("Введите текущий баланс: "))
    b = int(input("Введите сумму снятия: "))

    if a < 0:
        raise ValueError("Баланс не может быть отрицательным!")

    if b < 0:
        raise ValueError("Сумма снятия не может быть отрицательной!")

    if a < b:
        raise ValueError("Сумма снятия превышает баланс!")

    f = a - b

    print("Оставшийся баланс:", f)

except ValueError as e:
    print("Ошибка:", e)

    with open("errors.log", "a", encoding="utf-8") as file:
        date_time = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        file.write(
            f"Дата и время: {date_time}\n"
            f"Тип ошибки: {type(e).__name__}\n"
            f"Описание: {e}\n"
            f"-------------------------\n"
        )
