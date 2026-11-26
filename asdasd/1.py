try:
    a = int(input("Введите текущий баланс:"))
    b = int(input("Введите сумму снятия:"))
    f = a - b
    if a < 0:
        raise Exception("Число баланса не может быть отрицательным!")
    if a < b:
        raise Exception("Число снятия выше числа баланса!")
    else:
        print("Оставшийся баланс:", f)
except TypeError:
    print("Что-то пошло не так")
