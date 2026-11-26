users = {
    "admin": "admin777",
    "user1": "qwerty",
    "kostya": "shishka"
}
attempts = 3
while attempts > 0:
    try:
        login = input("Логин:").strip()
        passw = input("Пароль:").strip()

        if not login or not passw:
            raise ValueError("Не оставляйте путые поля!")
        if login not in users:
            raise KeyError("Этот логин не существует")
        if users[login] != passw:
            raise PermissionError("Пароль неверный!")
        else:
            print("Добро пожаловать,", login)
            break
    except(ValueError, KeyError, PermissionError) as error:
        attempts -= 1
        print("Ошибка:", error)
        if attempts > 0:
            print("", attempts)
        else:
            print("Количество попыток превышено, вход заблокирован!")